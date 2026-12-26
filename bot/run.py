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
import orderflow  # noqa: E402
import strategy  # noqa: E402
from strategy import analyze, fmt_price  # noqa: E402
from trade import ZH, gran, allowed, follow, position, is_quiet, tp1_time  # noqa: E402

STATE = os.path.join(os.path.dirname(__file__), "..", "state", "state.json")
MAX_AGE = C.SIGNAL_MAX_ALTER_MIN * 60


class Abgelehnt(RuntimeError):
    """Telegram nimmt genau diese Nachricht nie an (z. B. zu lang)."""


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
        art = Abgelehnt if e.code == 400 else RuntimeError
        raise art(f"Telegram lehnt ab ({e.code}): {e.read().decode()[:200]}") from None


def notify(st, text):
    """Nachricht in den Ausgang legen und senden. Faellt Telegram aus, bleibt sie dort bis zum naechsten Durchlauf."""
    st.setdefault("ausgang", []).append(dict(t=int(time.time()), text=text))
    flush(st)


def flush(st):
    """Ausgang der Reihe nach senden. Beim ersten Fehler aufhoeren, damit die Reihenfolge bleibt."""
    aus = st.setdefault("ausgang", [])
    while aus:
        m = aus[0]
        spaet = time.time() - m["t"] > C.SIGNAL_MAX_ALTER_MIN * 60
        try:
            send((f"⏰ Verspätet (Telegram war nicht erreichbar), Stand {local(m['t'])} Uhr. Kurse sind nicht mehr aktuell.\n\n"
                  if spaet else "") + m["text"])
        except Abgelehnt as e:
            print(f"Nachricht verworfen: {e}")
        except Exception as e:  # noqa: BLE001
            print(f"Telegram nicht erreichbar, {len(aus)} Nachrichten warten: {e}")
            return
        aus.pop(0)


def local(ts):
    return datetime.fromtimestamp(ts, tz=timezone.utc).astimezone(ZH).strftime("%d.%m. %H:%M")


def signal_text(name, kind, s, test=False, of=None):
    pos = position(s)
    long = s["side"] == "LONG"
    pct = lambda x: (x / s["entry"] - 1) * 100  # noqa: E731
    unit = name.split("/")[0] if kind == "crypto" else "Stk."
    qty = f"{pos['qty']:.4f}" if kind == "crypto" else f"{pos['qty']:.0f}"
    lines = []
    if test:
        lines.append("🧪 TEST-SIGNAL (nicht handeln, nur Funktionstest)")
    lines += [
        f"{'🟢 LONG' if long else '🔴 SHORT'}  {name}",
        f"Strategie: {s.get('strat', 'Two Pole')}"
        + ("" if s.get("tf", C.TIMEFRAME_MIN) >= 120 else f" ({s.get('tf', C.TIMEFRAME_MIN)} Min-Kerzen)"),
        f"Kerze bis {local(s['t'] + s.get('tf', C.TIMEFRAME_MIN) * 60)} Uhr",
        "",
        f"Einstieg:     {fmt_price(s['entry'])}",
        f"Stop-Loss:    {fmt_price(s['sl'])}  ({pct(s['sl']):+.2f} %)",
    ]
    if s.get("tp1"):
        half = position(s)["qty"] * C.TP1_SHARE
        hq = f"{half:.4f}" if kind == "crypto" else f"{half:.0f}"
        lines += [
            f"Ziel 1:       {fmt_price(s['tp1'])}  ({pct(s['tp1']):+.2f} %)  → Hälfte ({hq} {unit}) schliessen",
            f"Ziel 2:       {fmt_price(s['tp'])}  ({pct(s['tp']):+.2f} %)  → Rest schliessen",
            "Nach Ziel 1: Stop-Loss für den Rest auf den Einstieg ziehen.",
            f"Chance/Risiko: Ziel 1 = 1:{s['rr1']:g}, Ziel 2 = 1:{s['rr']:g}",
        ]
    else:
        lines += [
            f"Take-Profit:  {fmt_price(s['tp'])}  ({pct(s['tp']):+.2f} %)",
            f"Chance/Risiko: 1:{s.get('rr', C.RR):g}",
        ]
    lines += [
        f"Grösse: {qty} {unit} (≈ {fmt_price(pos['notional'])} USD)",
        f"Risiko: {pos['risk_usd']:.0f} USD"
        + (" (Position auf Kontogrösse begrenzt)" if pos["capped"] else f" ({C.RISK_PCT:g} % von {C.ACCOUNT_USD:,} USD)".replace(",", "'")),
        "",
        "Begründung:",
    ]
    lines += [f"• {r}" for r in s["reasons"]]
    lines.append("")
    if kind == "crypto":
        lines += orderflow.lines(of, s["side"])
        lines.append("")
    if kind == "stock":
        lines.append("Spätestens zum US-Börsenschluss (22:00) schliessen.")
    else:
        lines.append(f"Nach {s.get('max_h', C.CRYPTO_MAX_HOURS)} Std. ohne Ziel/Stop schliessen.")
    lines.append("Keine Anlageberatung.")
    return "\n".join(lines)


def result_text(name, a, res):
    icon = {"TP": "✅ Take-Profit erreicht", "SL": "❌ Stop-Loss erreicht", "ZEIT": "⏱ Zeit abgelaufen, schliessen",
            "SCHLUSS": "🔔 Geschlossen um 21:45", "TP2": "✅✅ Ziel 2 erreicht",
            "BE": "✅ Rest auf Einstieg gestoppt (Ziel 1 war erreicht)"}.get(res["reason"], res["reason"])
    return (f"{icon}: {a['side']} {name.split('|')[0]} ({a.get('strat', 'Two Pole')})\n"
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
        if not bars or time.time() - bars[-1]["t"] - gran() > 45 * 60:
            raise RuntimeError("Kurse veraltet")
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
        send(signal_text("BTC/USD", "crypto", s, test=True, of=orderflow.fetch("BTC-USD")))
        print("Test-Signal gesendet")
        return

    st = load_state()
    try:
        check(st, now)
    finally:
        save_state(st)      # auch nach einem Fehler: sonst kaemen Meldungen beim naechsten Mal doppelt


def outage(st, name, ok, quiet):
    """Warnen, wenn ein Markt laenger keine frischen Kurse liefert, und melden, wenn sie wieder da sind."""
    n = st.setdefault("ausfall", {})
    k = 0 if ok else n.get(name, 0) + 1
    text = None
    if k == C.AUSFALL_NACH:
        text = f"⚠️ {name}: seit etwa einer Stunde keine frischen Kurse. Offene Trades bitte selbst im Auge behalten."
    elif ok and n.get(name, 0) >= C.AUSFALL_NACH:
        text = f"✅ {name}: Kurse sind wieder da."
    n[name] = k
    if text and quiet:
        st["night"].append(text)
    elif text:
        notify(st, text)


def check(st, now):
    errors = 0
    flush(st)
    news.refresh(st)

    # Wochenbericht: Sonntag 18 Uhr (Zuerich)
    z = datetime.fromtimestamp(now, tz=timezone.utc).astimezone(ZH)
    week = z.strftime("%G-W%V")
    if z.weekday() == 6 and z.hour >= 18 and st.get("last_report") != week:
        part = ""
        for line in journal.weekly_report(now).split("\n"):   # Telegram erlaubt max. 4096 Zeichen pro Nachricht
            if len(part) + len(line) > 3500:
                notify(st, part)
                part = ""
            part += line + "\n"
        if part.strip():
            notify(st, part)
        st["last_report"] = week

    brake = journal.losses_today(now) >= C.MAX_LOSSES_PER_DAY
    today = z.strftime("%Y-%m-%d")
    mins = z.hour * 60 + z.minute
    closing = bool(C.CLOSE_ALL) and mins >= C.CLOSE_ALL[0] * 60 + C.CLOSE_ALL[1] and st.get("closed_day") != today
    quiet = is_quiet(now)
    night = st.setdefault("night", [])     # Meldungen aus der Nachtruhe, werden um 07:00 gesammelt geschickt
    if night and not quiet:
        notify(st, "🌙 Über Nacht passiert:\n\n" + "\n\n".join(night))
        night.clear()
    closed_now, not_closed = [], []
    markets = [(n, "crypto", s) for n, s in C.CRYPTO.items()] + [(n, "stock", s) for n, s in C.STOCKS.items()]
    for name, kind, sym in markets:
        if kind == "crypto":
            strats = list(C.CRYPTO_STRATS)
            # alte Strategien nur noch zu Ende verfolgen, keine neuen Signale
            strats += [x for x in ("tpo", "bo") if x not in strats and (name if x == "tpo" else f"{name}|BO") in st["active"]]
        else:
            strats = ["tpo"]
        keys = {"tpo": name, "bo": f"{name}|BO", "bo1": f"{name}|BO1", "bo2": f"{name}|BO2", "bo4": f"{name}|BO4"}
        h1 = None
        if kind == "stock" and name not in st["active"]:
            ny = datetime.now(news.NY)
            if ny.weekday() >= 5 or not (9 * 60 + 30 <= ny.hour * 60 + ny.minute <= 16 * 60 + 15):
                continue   # Boerse zu: Aktien gar nicht erst abfragen
        try:
            bars = fetch(kind, sym)
        except Exception as e:  # noqa: BLE001
            print(f"{name}: {e}")
            errors += 1
            outage(st, name, False, quiet)
            continue
        outage(st, name, True, quiet)
        if len(bars) < 300:
            print(f"{name}: zu wenige Kerzen ({len(bars)})")
            continue
        for strat in strats:
            key = keys[strat]
            # 1) offenen Trade verfolgen
            a = st["active"].get(key)
            if a:
                res = follow(bars, a, kind)
                if not res and closing:
                    last = bars[-1]
                    move = last["c"] - a["entry"] if a["side"] == "LONG" else a["entry"] - last["c"]
                    res = dict(reason="SCHLUSS", price=last["c"], r=move / a["risk"], t=max(last["t"], now - 900))
                    closed_now.append((key, a, res))
                if res:
                    if res["reason"] != "SCHLUSS":
                        if quiet:
                            night.append(result_text(key, a, res))
                        else:
                            notify(st, result_text(key, a, res))
                    print(f"{key}: Trade beendet {res['reason']} {res['r']:+.2f} R")
                    label = {"tpo": "", "bo": " (Ausbruch)", "bo1": " (Ausbruch 1h)", "bo2": " (Ausbruch 2h)", "bo4": " (Ausbruch 4h)"}[strat]
                    journal.add(name + label, kind, a, res)
                    del st["active"][key]
                    if not brake and journal.losses_today(now) >= C.MAX_LOSSES_PER_DAY:
                        brake = True
                        if not quiet:
                            notify(st, f"🛑 Tagesbremse: {C.MAX_LOSSES_PER_DAY} Verluste heute. Bis morgen keine neuen Signale.")
                else:
                    if a.get("tp1") and not a.get("tp1_done") and tp1_time(bars, a) is not None:
                        a["tp1_done"] = True
                        msg = (f"🎯 Ziel 1 erreicht: {a['side']} {name} ({a.get('strat')})\n"
                               f"Jetzt die Hälfte schliessen (falls nicht automatisch) und den Stop-Loss "
                               f"für den Rest auf den Einstieg {fmt_price(a['entry'])} ziehen.\n"
                               f"Ziel 2 für den Rest: {fmt_price(a['tp'])}")
                        if quiet:
                            night.append(msg)
                        else:
                            notify(st, msg)
                    print(f"{key}: Trade läuft noch")
                    continue
                if strat not in C.CRYPTO_STRATS and kind == "crypto":
                    continue   # alte Strategie: keine neuen Signale mehr

            # 2) neues Signal
            if brake:
                print(f"{key}: Tagesbremse aktiv")
                continue
            why = news.blocked(st, kind, sym, now)
            if why:
                print(f"{key}: News-Pause ({why})")
                continue
            if kind == "crypto":
                same = [k for k in st["active"] if k.split("|")[0] in C.CRYPTO and k.endswith("|BO") == (strat == "bo")]
                if strat in ("tpo", "bo") and len(same) >= C.MAX_CRYPTO_OPEN:
                    print(f"{key}: schon ein Krypto-Trade dieser Strategie offen")
                    continue
            if strat in C.BOX:
                if h1 is None:
                    h1 = data.closed_only(data.coinbase(sym, pages=12, gran=3600), gran=3600)
                bx = C.BOX[strat]
                sigs = strategy.breakout_tp(strategy.group_hours(h1, bx["hours"]), bx)[-1:]
            elif strat == "tpo":
                sigs = analyze(bars, kind)[-2:]
            else:
                h1 = data.closed_only(data.coinbase(sym, pages=3, gran=3600), gran=3600)
                sigs = strategy.breakout(h1)[-1:]
            for sg in sigs:
                if not sg:
                    continue
                tf = sg.get("tf", C.TIMEFRAME_MIN)
                close_t = sg["t"] + tf * 60
                dkey = f"{key}|{sg['t']}|{sg['side']}"
                if dkey in st["sent"] or now - close_t > MAX_AGE or is_quiet(now):
                    continue
                if strat == "tpo" and not allowed(sg, kind):
                    continue
                of = orderflow.fetch(sym) if kind == "crypto" else None
                notify(st, signal_text(name, kind, sg, of=of))
                print(f"{key}: Signal {sg['side']} gesendet")
                st["sent"].append(dkey)
                act = {k: sg[k] for k in ("side", "entry", "sl", "tp", "risk", "t", "rr", "strat")}
                if sg.get("tp1"):
                    act["tp1"] = sg["tp1"]
                act["ft"] = close_t - 15 * 60      # Verfolgung ab der naechsten 15-Min-Kerze
                act["max_h"] = sg.get("max_h", C.CRYPTO_MAX_HOURS)
                if kind == "crypto":
                    act["of"] = orderflow.short(of, sg["side"])
                st["active"][key] = act
                break
            else:
                print(f"{key}: kein neues Signal")

    # 21:45: Erinnerung, alles zu schliessen (der Bot schliesst seine Trades ebenfalls)
    if closing:
        if closing and errors:
            not_closed = [k for k in st["active"]]
        lines = ["⏰ 21:45: Bitte jetzt alle offenen Trades schliessen."]
        if closed_now:
            lines += ["", "Vom Bot geschlossen (aktueller Kurs):"]
            for key, a, res in closed_now:
                lines.append(f"• {a['side']} {key.split('|')[0]} ({a.get('strat', 'Two Pole')}): "
                             f"{fmt_price(a['entry'])} → {fmt_price(res['price'])}  ({res['r']:+.1f} R)")
        else:
            lines += ["", "Der Bot hat keine offenen Trades. Falls du selbst noch etwas offen hast: jetzt schliessen."]
        if not_closed:
            lines += ["", "Kurs nicht abrufbar, bitte selbst prüfen: " + ", ".join(k.split("|")[0] for k in not_closed)]
        lines.append("Ab jetzt bis 07:00 keine neuen Signale.")
        notify(st, "\n".join(lines))
        st["closed_day"] = today

    # 22:00: Tageszusammenfassung
    if mins >= C.DAILY_REPORT[0] * 60 + C.DAILY_REPORT[1] and st.get("daily_day") != today \
            and (not C.CLOSE_ALL or st.get("closed_day") == today):
        txt = journal.daily_report(now)
        if st["active"]:
            txt += "\n\nNoch offen (laufen über Nacht weiter, Meldung bei Ziel/Stop):"
            for key, a in st["active"].items():
                txt += (f"\n• {a['side']} {key.split('|')[0]} ({a.get('strat', 'Two Pole')}): Einstieg {fmt_price(a['entry'])}, "
                        f"SL {fmt_price(a['sl'])}, TP {fmt_price(a['tp'])}")
        else:
            txt += "\n\nKeine offenen Trades."
        notify(st, txt)
        st["daily_day"] = today

    if errors == len(markets):
        raise SystemExit("Alle Datenabrufe fehlgeschlagen")


if __name__ == "__main__":
    main()
