"""Live-Bot: sucht neue Signale und meldet sie per Telegram.

Aufruf:
  python bot/run.py          normaler Lauf (wird von GitHub Actions alle 15 Min gestartet)
  python bot/run.py --test   schickt ein Test-Signal an Telegram
"""
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid
from datetime import datetime, timedelta, timezone

sys.path.insert(0, os.path.dirname(__file__))
import config as C  # noqa: E402
import data  # noqa: E402
import journal  # noqa: E402
import kalender  # noqa: E402
import news  # noqa: E402
import orderflow  # noqa: E402
import risiko  # noqa: E402
import strategy  # noqa: E402
from strategy import analyze, fmt_price  # noqa: E402
from trade import ZH, allowed, follow, position, is_quiet, tp1_time  # noqa: E402

STATE = os.path.join(os.path.dirname(__file__), "..", "state", "state.json")
MAX_AGE = C.SIGNAL_MAX_ALTER_MIN * 60
KEYS = {"tpo": "", "bo": "|BO", "bo1": "|BO1", "bo2": "|BO2", "bo4": "|BO4", "swing": "|SWING",
        "tag": "|TAG"}      # Schluessel in state.json; alle ausser tag nur noch fuer alte offene Trades
LABEL = {"tpo": "", "bo": " (Ausbruch)", "bo1": " (Ausbruch 1h)", "bo2": " (Ausbruch 2h)", "bo4": " (Ausbruch 4h)", "swing": " (Swing)", "tag": ""}


class Abgelehnt(RuntimeError):
    """Telegram nimmt genau diese Nachricht nie an (z. B. zu lang)."""


def send(text):
    telegram(text)


def send_foto(text, png):
    telegram(text, png)


def telegram(text, png=None):
    """Text an Telegram schicken, mit png als Bild mit Bildunterschrift."""
    token = os.environ.get("TELEGRAM_TOKEN", "").strip().strip("\"'<> ")
    if token.lower().startswith("bot") and ":" in token:
        token = token[3:]
    token = "".join(token.split())
    chat = os.environ.get("TELEGRAM_CHAT_ID", "").strip() or C.TELEGRAM_CHAT_ID
    if not token or not chat:
        print("--- (kein TELEGRAM_TOKEN/TELEGRAM_CHAT_ID, nur Ausgabe) ---\n" + ("[Bild]\n" if png else "") + text)
        return
    if png:
        req = foto(f"https://api.telegram.org/bot{token}/sendPhoto", {"chat_id": chat, "caption": text}, png)
    else:
        body = urllib.parse.urlencode({"chat_id": chat, "text": text, "disable_web_page_preview": "true"}).encode()
        req = urllib.request.Request(f"https://api.telegram.org/bot{token}/sendMessage", data=body)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            r.read()
    except urllib.error.HTTPError as e:
        art = Abgelehnt if e.code == 400 else RuntimeError
        raise art(f"Telegram lehnt ab ({e.code}): {e.read().decode()[:200]}") from None


def foto(url, felder, png):
    """Anfrage mit Bild (multipart/form-data)."""
    grenze = uuid.uuid4().hex
    teile = [f'--{grenze}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode() for k, v in felder.items()]
    teile += [f'--{grenze}\r\nContent-Disposition: form-data; name="photo"; filename="kalender.png"\r\n'
              "Content-Type: image/png\r\n\r\n".encode(), png, f"\r\n--{grenze}--\r\n".encode()]
    return urllib.request.Request(url, data=b"".join(teile), headers={"Content-Type": f"multipart/form-data; boundary={grenze}"})


def notify(st, text, tag=None):
    """Nachricht in den Ausgang legen und senden. Faellt Telegram aus, bleibt sie dort bis zum naechsten Durchlauf.

    tag ('JJJJ-MM-TT'): Tradekalender dieses Tages als Bild dazu. Das Bild entsteht erst beim Senden.
    """
    st.setdefault("ausgang", []).append(dict(t=int(time.time()), text=text) | (dict(kalender=tag) if tag else {}))
    flush(st)


def liefern(st, m, text):
    """Eine Nachricht aus dem Ausgang senden. Klappt der Kalender nicht, kommt wenigstens der Text."""
    if m.get("kalender"):
        try:
            png = kalender.bild(m["kalender"], st["regeln"]["seit"])
        except Exception as e:  # noqa: BLE001
            print(f"Tradekalender nicht moeglich: {e!r}")
        else:
            lang = len(text.encode("utf-16-le")) // 2 > 1024        # mehr erlaubt Telegram unter einem Bild nicht
            try:
                send_foto("📅 Tradekalender" if lang else text, png)
                if not lang:
                    return
            except Abgelehnt as e:
                print(f"Bild abgelehnt: {e}")
            m.pop("kalender")            # Bild ist erledigt: faellt jetzt der Text aus, kommt spaeter nur noch er
    send(text)


def flush(st):
    """Ausgang der Reihe nach senden. Beim ersten Fehler aufhoeren, damit die Reihenfolge bleibt."""
    aus = st.setdefault("ausgang", [])
    while aus:
        m = aus[0]
        spaet = time.time() - m["t"] > C.SIGNAL_MAX_ALTER_MIN * 60
        try:
            liefern(st, m, (f"⏰ Verspätet (Telegram war nicht erreichbar), Stand {local(m['t'])} Uhr. Kurse sind nicht mehr aktuell.\n\n"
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
        if kind == "crypto":
            mitte = (s["sl"] + s["tp"]) / 2       # ab hier waere der Stop weiter weg als das Ziel
            lines.append(f"Einsteigen nur, solange der Kurs {'unter' if long else 'über'} {fmt_price(mitte)} ist")
    if kind == "crypto":
        h = risiko.hebel(s, risiko.FUTURES)
        lines += [f"Grösse: {C.RISK_PCT * s['entry'] / s['risk']:.0f} % deines Kontos, dann riskierst du {C.RISK_PCT:g} %",
                  f"Hebel: höchstens {h}× (isoliert)"]
    else:
        lines += [f"Grösse: {qty} {unit} (≈ {fmt_price(pos['notional'])} USD)", f"Risiko: {pos['risk_usd']:.0f} USD"]
    lines += [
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
            f"Einstieg {fmt_price(a['entry'])} → {fmt_price(res['price'])}  ({(res['price'] / a['entry'] - 1) * 100 * (1 if a['side'] == 'LONG' else -1):+.2f} %, {res['r']:+.1f} R)")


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


def fetch(kind, sym, seit=None):
    """Kerzen (Krypto 5 Min, Aktien 15 Min), mindestens zurueck bis 'seit' (Beginn des aeltesten offenen Trades)."""
    if kind == "crypto":
        seiten = 0 if seit is None else int((time.time() - seit) / (300 * strategy.G)) + 2
        bars = data.closed_only(data.coinbase(sym, pages=max(3, seiten), gran=strategy.G), gran=strategy.G)
        if not bars or time.time() - bars[-1]["t"] - strategy.G > 45 * 60:
            raise RuntimeError("Kurse veraltet")
        return bars
    else:
        bars = data.closed_only(data.stock(sym, "60d"))
    return data.resample(bars, kind, C.TIMEFRAME_MIN)


class Umfelder:
    """Trend und Schwankung je Coin; die 1-Std.-Kerzen werden nur bei Bedarf und je Durchlauf einmal geholt."""

    def __init__(self):
        self.da = {}

    def __call__(self, sym):
        if sym not in self.da:
            self.da[sym] = strategy.Umfeld(data.closed_only(data.coinbase(sym, pages=5, gran=3600), gran=3600))
        return self.da[sym]


def tag_signal(sym, bars, kurse, umfeld, now):
    """Neuestes Signal der letzten beiden fertigen 5-Min-Kerzen oder None. kurse: 5-Min-Kerzen aller Coins.

    Die vorletzte Kerze zaehlt mit, falls sie beim letzten Durchlauf noch nicht geliefert war (Doppelte faengt st["sent"] ab).
    """
    for i in (len(bars) - 1, len(bars) - 2):
        t = bars[i]["t"]
        if i < 0 or now - t - strategy.G > MAX_AGE or not strategy.schub(bars, i):
            continue
        leit = {}
        for m in ("BTC/USD", "ETH/USD"):
            b = kurse.get(m) or []
            k = next((k for k in range(len(b) - 1, max(len(b) - 5, -1), -1) if b[k]["t"] == t), None)
            if k is not None:
                leit[m] = (b, k, umfeld(C.CRYPTO[m]))
        if "BTC/USD" not in leit:
            print(f"{sym}: Bitcoin-Kurse fehlen noch für die Kerze {local(t)}")
            continue
        s = strategy.tag(bars, i, umfeld(sym), leit["BTC/USD"], leit.get("ETH/USD"))
        if s:
            return s
    return None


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


def neues_signal(st, name, bars, kurse, umfeld, brake, now):
    """Daytrading-Signal suchen und melden, falls ein Platz frei ist."""
    key, sym = name + KEYS["tag"], C.CRYPTO[name]
    try:
        sg = tag_signal(sym, bars, kurse, umfeld, now)
    except Exception as e:  # noqa: BLE001
        print(f"{key}: {e}")
        return
    if not sg:
        print(f"{key}: kein neues Signal")
        return
    dkey = f"{key}|{sg['t']}"
    if dkey in st["sent"]:
        return
    st["sent"].append(dkey)
    if any(k.split("|")[0] == name for k in st["active"]) or len(st["active"]) >= C.MAX_OFFEN or brake:
        print(f"{key}: Signal ausgelassen ({'Tagesbremse' if brake else 'schon genug Trades offen'})")
        return
    of = orderflow.fetch(sym)
    notify(st, signal_text(name, "crypto", sg, of=of))
    print(f"{key}: Signal {sg['side']} gesendet")
    st["active"][key] = {k: sg[k] for k in ("side", "entry", "sl", "tp", "risk", "t", "rr", "strat", "ft", "max_h", "tf")} \
        | dict(of=orderflow.short(of, sg["side"]))


def check(st, now):
    errors = 0
    flush(st)
    news.refresh(st)

    kalender.regeln_merken(st, now)
    z = datetime.fromtimestamp(now, tz=timezone.utc).astimezone(ZH)
    brake = journal.losses_today(now) >= C.MAX_LOSSES_PER_DAY
    today = z.strftime("%Y-%m-%d")
    mins = z.hour * 60 + z.minute
    closing = bool(C.CLOSE_ALL) and mins >= C.CLOSE_ALL[0] * 60 + C.CLOSE_ALL[1] and st.get("closed_day") != today
    quiet = is_quiet(now)
    night = st.setdefault("night", [])     # Meldungen aus der Nachtruhe, werden um 07:00 gesammelt geschickt
    if night and not quiet:
        notify(st, "🌙 Über Nacht passiert:\n\n" + "\n\n".join(night))
        night.clear()
    closed_now, not_closed, kurse = [], [], {}
    markets = [(n, "crypto", s) for n, s in C.CRYPTO.items()] + [(n, "stock", s) for n, s in C.STOCKS.items()]
    for name, kind, sym in markets:
        if kind == "crypto":
            strats = list(C.CRYPTO_STRATS)
            # alte Strategien nur noch zu Ende verfolgen, keine neuen Signale
            strats += [x for x in KEYS if x not in strats and name + KEYS[x] in st["active"]]
        else:
            strats = ["tpo"]
        if kind == "stock" and name not in st["active"]:
            ny = datetime.now(news.NY)
            if ny.weekday() >= 5 or not (9 * 60 + 30 <= ny.hour * 60 + ny.minute <= 16 * 60 + 15):
                continue   # Boerse zu: Aktien gar nicht erst abfragen
        try:
            offen = [st["active"][name + KEYS[x]] for x in strats if name + KEYS[x] in st["active"]]
            bars = fetch(kind, sym, min((a.get("ft", a["t"]) for a in offen), default=None))
        except Exception as e:  # noqa: BLE001
            print(f"{name}: {e}")
            errors += 1
            outage(st, name, False, quiet)
            continue
        outage(st, name, True, quiet)
        if len(bars) < 300:
            print(f"{name}: zu wenige Kerzen ({len(bars)})")
            continue
        if kind == "crypto":
            kurse[name] = bars
        for strat in strats:
            key = name + KEYS[strat]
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
                    journal.add(name + LABEL[strat], kind, a, res)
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
                    a["kurs"] = bars[-1]["c"]

            # 2) neues Signal
            if key in st["active"] or kind == "crypto":
                continue           # Krypto: neue Signale erst, wenn alle offenen Trades geprueft sind (siehe unten)
            if brake:
                print(f"{key}: Tagesbremse aktiv")
                continue
            why = news.blocked(st, kind, sym, now)
            if why:
                print(f"{key}: News-Pause ({why})")
                continue
            sigs = analyze(bars, kind)[-2:]
            for sg in sigs:
                if not sg:
                    continue
                tf = sg.get("tf", C.TIMEFRAME_MIN)
                close_t = sg["t"] + tf * 60
                dkey = f"{key}|{sg['t']}|{sg['side']}"
                if dkey in st["sent"] or now - close_t > MAX_AGE or is_quiet(now):
                    continue
                if not allowed(sg, kind):
                    continue
                notify(st, signal_text(name, kind, sg))
                print(f"{key}: Signal {sg['side']} gesendet")
                st["sent"].append(dkey)
                act = {k: sg[k] for k in ("side", "entry", "sl", "tp", "risk", "t", "rr", "strat")}
                act["ft"] = close_t - 15 * 60      # Verfolgung ab der naechsten 15-Min-Kerze
                st["active"][key] = act
                break
            else:
                print(f"{key}: kein neues Signal")

    if "tag" in C.CRYPTO_STRATS and not quiet:
        umfeld = Umfelder()
        for name, bars in kurse.items():
            neues_signal(st, name, bars, kurse, umfeld, brake, now)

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

    # 22:00: Tageszusammenfassung mit Tradekalender, sonntags dazu der Wochenbericht.
    # War der Bot am Abend ausgefallen, wird sie beim naechsten Durchlauf fuer den Vortag nachgeholt.
    abend = z.replace(hour=C.DAILY_REPORT[0], minute=C.DAILY_REPORT[1], second=0, microsecond=0)
    berichtstag = z if z >= abend else (z - timedelta(days=1)).replace(hour=23, minute=59)
    tag = berichtstag.strftime("%Y-%m-%d")
    if st.get("daily_day", "" if z >= abend else tag) < tag and (not C.CLOSE_ALL or st.get("closed_day") == tag):
        txt = journal.daily_report(berichtstag.timestamp())
        if st["active"]:
            txt += "\n\nNoch offen (laufen über Nacht weiter, Meldung bei Ziel/Stop):"
            for key, a in st["active"].items():
                txt += (f"\n• {a['side']} {key.split('|')[0]} ({a.get('strat', 'Two Pole')}): Einstieg {fmt_price(a['entry'])}, "
                        f"SL {fmt_price(a['sl'])}, TP {fmt_price(a['tp'])}")
                if a.get("kurs"):
                    r = (a["kurs"] - a["entry"]) * (1 if a["side"] == "LONG" else -1) / a["risk"]
                    txt += f", jetzt {fmt_price(a['kurs'])} ({r:+.1f} R)"
        else:
            txt += "\n\nKeine offenen Trades."
        notify(st, txt, tag)
        st["daily_day"] = tag

        week = berichtstag.strftime("%G-W%V")
        if berichtstag.weekday() == 6 and st.get("last_report") != week:
            part = ""
            for line in journal.weekly_report(berichtstag.timestamp()).split("\n"):   # Telegram erlaubt max. 4096 Zeichen
                if len(part) + len(line) > 3500:
                    notify(st, part)
                    part = ""
                part += line + "\n"
            if part.strip():
                notify(st, part)
            st["last_report"] = week

    if errors == len(markets):
        raise SystemExit("Alle Datenabrufe fehlgeschlagen")


if __name__ == "__main__":
    main()
