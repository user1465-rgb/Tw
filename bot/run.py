"""Live-Bot: sucht neue Signale und meldet sie per Telegram.

Aufruf:
  python bot/run.py          normaler Lauf (wird von GitHub Actions alle 15 Min gestartet)
  python bot/run.py --test   schickt ein Test-Signal an Telegram
"""
import json
import os
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(__file__))
import config as C  # noqa: E402
import data  # noqa: E402
import journal  # noqa: E402
import news  # noqa: E402
from strategy import analyze, fmt_price  # noqa: E402
from trade import ZH, gran, allowed, follow, position, is_quiet  # noqa: E402

STATE = os.path.join(os.path.dirname(__file__), "..", "state", "state.json")
MAX_AGE = 40 * 60   # aeltere Signale (z. B. wenn GitHub einen Lauf verspaetet) nicht mehr senden


def send(text):
    token = os.environ.get("TELEGRAM_TOKEN", "").strip().strip("\"'<> ")
    if token.lower().startswith("bot") and ":" in token:
        token = token[3:]
    token = "".join(token.split())
    chat = os.environ.get("TELEGRAM_CHAT_ID", "").strip() or C.TELEGRAM_CHAT_ID
    if not token or not chat:
        print("--- (kein TELEGRAM_TOKEN/TELEGRAM_CHAT_ID, nur Ausgabe) ---\n" + text)
        return
    body = urllib.parse.urlencode({"chat_id": chat, "text": text, "disable_web_page_preview": "true"}).encode()
    req = urllib.request.Request(f"https://api.telegram.org/bot{token}/sendMessage", data=body)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            r.read()
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"Telegram lehnt ab ({e.code}): {e.read().decode()[:200]}") from None


def local(ts):
    return datetime.fromtimestamp(ts, tz=timezone.utc).astimezone(ZH).strftime("%d.%m. %H:%M")


def signal_text(name, kind, s, test=False):
    pos = position(s)
    long = s["side"] == "LONG"
    pct = lambda x: (x / s["entry"] - 1) * 100  # noqa: E731
    unit = name.split("/")[0] if kind == "crypto" else "Stk."
    qty = f"{pos['qty']:.4f}" if kind == "crypto" else f"{pos['qty']:.0f}"
    lines = []
    if test:
        lines.append("🧪 TEST-SIGNAL (nicht handeln, nur Funktionstest)")
    lines += [
        f"{'🟢 LONG' if long else '🔴 SHORT'}  {name}  ({C.TIMEFRAME_MIN} Min)",
        f"Kerze bis {local(s['t'] + gran())} Uhr",
        "",
        f"Einstieg:     {fmt_price(s['entry'])}",
        f"Stop-Loss:    {fmt_price(s['sl'])}  ({pct(s['sl']):+.2f} %)",
        f"Take-Profit:  {fmt_price(s['tp'])}  ({pct(s['tp']):+.2f} %)",
        f"Chance/Risiko: 1:{C.RR:g}",
        f"Grösse: {qty} {unit} (≈ {fmt_price(pos['notional'])} USD)",
        f"Risiko: {pos['risk_usd']:.0f} USD"
        + (" (Position auf Kontogrösse begrenzt)" if pos["capped"] else f" ({C.RISK_PCT:g} % von {C.ACCOUNT_USD:,} USD)".replace(",", "'")),
        "",
        "Begründung:",
    ]
    lines += [f"• {r}" for r in s["reasons"]]
    lines.append("")
    if kind == "stock":
        lines.append("Spätestens zum US-Börsenschluss (22:00) schliessen.")
    else:
        lines.append(f"Nach {C.CRYPTO_MAX_HOURS} Std. ohne Ziel/Stop schliessen.")
    lines.append("Keine Anlageberatung.")
    return "\n".join(lines)


def result_text(name, a, res):
    icon = {"TP": "✅ Take-Profit erreicht", "SL": "❌ Stop-Loss erreicht", "ZEIT": "⏱ Zeit abgelaufen, schliessen"}[res["reason"]]
    return (f"{icon}: {a['side']} {name}\n"
            f"Einstieg {fmt_price(a['entry'])} → {fmt_price(res['price'])}  ({res['r']:+.1f} R)")


def load_state():
    try:
        with open(STATE) as f:
            return json.load(f)
    except FileNotFoundError:
        return {"active": {}, "sent": []}


def save_state(st):
    st["sent"] = st["sent"][-300:]
    os.makedirs(os.path.dirname(STATE), exist_ok=True)
    with open(STATE, "w") as f:
        json.dump(st, f, indent=1, sort_keys=True)
        f.write("\n")


def fetch(kind, sym):
    if kind == "crypto":
        bars = data.closed_only(data.coinbase(sym, pages=6 * C.TIMEFRAME_MIN // 15))
    else:
        bars = data.closed_only(data.stock(sym, "60d"))
    return data.resample(bars, kind, C.TIMEFRAME_MIN)


def main():
    now = time.time()
    if "--test" in sys.argv:
        bars = fetch("crypto", "BTC-USD")
        sigs = analyze(bars, "crypto", dict(use_ema=False, use_adx=False))
        s = next((x for x in reversed(sigs) if x), None)
        if s is None:
            raise SystemExit("Kein Beispiel-Signal gefunden")
        send(signal_text("BTC/USD", "crypto", s, test=True))
        print("Test-Signal gesendet")
        return

    st = load_state()
    errors = 0
    news.refresh(st)

    # Wochenbericht: Sonntag 18 Uhr (Zuerich)
    z = datetime.fromtimestamp(now, tz=timezone.utc).astimezone(ZH)
    week = z.strftime("%G-W%V")
    if z.weekday() == 6 and z.hour >= 18 and st.get("last_report") != week:
        send(journal.weekly_report(now))
        st["last_report"] = week

    brake = journal.losses_today(now) >= C.MAX_LOSSES_PER_DAY
    markets = [(n, "crypto", s) for n, s in C.CRYPTO.items()] + [(n, "stock", s) for n, s in C.STOCKS.items()]
    for name, kind, sym in markets:
        if kind == "stock" and name not in st["active"]:
            ny = datetime.now(news.NY)
            if ny.weekday() >= 5 or not (9 * 60 + 30 <= ny.hour * 60 + ny.minute <= 16 * 60 + 15):
                continue   # Boerse zu: Aktien gar nicht erst abfragen
        try:
            bars = fetch(kind, sym)
        except Exception as e:  # noqa: BLE001
            print(f"{name}: {e}")
            errors += 1
            continue
        if len(bars) < 300:
            print(f"{name}: zu wenige Kerzen ({len(bars)})")
            continue

        # 1) offenen Trade verfolgen
        a = st["active"].get(name)
        if a:
            res = follow(bars, a, kind)
            if res:
                if not is_quiet(now):
                    send(result_text(name, a, res))
                print(f"{name}: Trade beendet {res['reason']} {res['r']:+.2f} R")
                journal.add(name, kind, a, res)
                del st["active"][name]
                if not brake and journal.losses_today(now) >= C.MAX_LOSSES_PER_DAY:
                    brake = True
                    if not is_quiet(now):
                        send(f"🛑 Tagesbremse: {C.MAX_LOSSES_PER_DAY} Verluste heute. Bis morgen keine neuen Signale.")
            else:
                print(f"{name}: Trade läuft noch")
                continue

        # 2) neues Signal auf den letzten beiden geschlossenen Kerzen
        if brake:
            print(f"{name}: Tagesbremse aktiv")
            continue
        why = news.blocked(st, kind, sym, now)
        if why:
            print(f"{name}: News-Pause ({why})")
            continue
        if kind == "crypto" and sum(1 for n in st["active"] if n in C.CRYPTO) >= C.MAX_CRYPTO_OPEN:
            print(f"{name}: schon ein Krypto-Trade offen, kein neues Signal")
            continue
        sigs = analyze(bars, kind)
        for s in sigs[-2:]:
            if not s:
                continue
            key = f"{name}|{s['t']}|{s['side']}"
            if key in st["sent"] or now - (s["t"] + gran()) > MAX_AGE or not allowed(s, kind):
                continue
            if is_quiet(now):
                continue
            send(signal_text(name, kind, s))
            print(f"{name}: Signal {s['side']} gesendet")
            st["sent"].append(key)
            st["active"][name] = {k: s[k] for k in ("side", "entry", "sl", "tp", "risk", "t")}
            break
        else:
            print(f"{name}: kein neues Signal")

    save_state(st)
    if errors == len(markets):
        raise SystemExit("Alle Datenabrufe fehlgeschlagen")


if __name__ == "__main__":
    main()
