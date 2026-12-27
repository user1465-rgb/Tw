"""Trefferliste (state/trades.csv), Tagesbremse und Wochenbericht."""
import csv
import os
from collections import defaultdict
from datetime import datetime, timezone

import config as C
from trade import ZH, position

PATH = os.path.join(os.path.dirname(__file__), "..", "state", "trades.csv")
FIELDS = ["signal_zeit", "ende_zeit", "wert", "art", "richtung", "einstieg", "ausstieg", "grund", "r", "orderflow",
          "usd", "kosten_usd"]          # USD mit der wirklichen Positionsgroesse; Kosten geschaetzt (config.KOSTEN_FUTURES)


WAS = {"TP": "Ziel erreicht", "SL": "Stop-Loss", "ZEIT": "Zeit abgelaufen", "SCHLUSS": "geschlossen um 21:45",
       "TP2": "Ziel 2 erreicht", "BE": "Ziel 1, Rest auf Einstieg"}


def daily_report(now):
    day = _z(now).strftime("%Y-%m-%d")
    tr = sorted([t for t in load() if t["ende_zeit"].startswith(day)], key=lambda x: x["signal_zeit"])
    if not tr:
        return "📅 Tageszusammenfassung: Heute wurde kein Trade abgeschlossen."
    tot = sum(t["r"] for t in tr)
    vor = usd(tr)[0]
    wins = sum(1 for t in tr if t["r"] > 0)
    lines = [f"📅 Tageszusammenfassung {_z(now):%d.%m.%Y}",
             f"Trades: {len(tr)}, aufgegangen: {wins}, nicht aufgegangen: {len(tr) - wins}",
             f"Ergebnis: {tot:+.1f} R (≈ {vor / C.ACCOUNT_USD * 100:+.1f} % vom Konto, wenn du pro Trade {C.RISK_PCT:g} % riskierst)", ""]
    for t in tr:
        icon = "✅" if t["r"] > 0 else ("❌" if t["r"] < 0 else "➖")
        lines.append(f"{icon} {t['signal_zeit'][11:]} {t['richtung']} {t['wert']}: {WAS.get(t['grund'], t['grund'])}, {t['r']:+.1f} R")
    return "\n".join(lines)


def _z(ts):
    return datetime.fromtimestamp(ts, tz=timezone.utc).astimezone(ZH)


def _migrate():
    """Alte Trefferliste ohne Spalte 'orderflow' auf das neue Format bringen."""
    if not os.path.exists(PATH):
        return
    with open(PATH, newline="") as f:
        rows = list(csv.reader(f))
    if not rows or rows[0] == FIELDS:
        return
    with open(PATH, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(FIELDS)
        for r in rows[1:]:
            w.writerow(r + [""] * (len(FIELDS) - len(r)))


def add(name, kind, a, res):
    _migrate()
    new = not os.path.exists(PATH)
    pos = position(a)
    with open(PATH, "a", newline="") as f:
        w = csv.writer(f)
        if new:
            w.writerow(FIELDS)
        w.writerow([_z(a.get("ft", a["t"]) + a.get("tf", C.TIMEFRAME_MIN) * 60).strftime("%Y-%m-%d %H:%M"),
                    _z(res["t"] + (C.KRYPTO_MIN if kind == "crypto" else C.TIMEFRAME_MIN) * 60).strftime("%Y-%m-%d %H:%M"),
                    name, kind, a["side"], f"{a['entry']:.6g}", f"{res['price']:.6g}", res["reason"], f"{res['r']:.2f}", a.get("of", ""),
                    f"{res['r'] * pos['risk_usd']:.2f}", f"{pos['notional'] * C.KOSTEN_FUTURES / 100:.2f}"])


def usd(trades):
    """Summe in USD (vor Kosten, nach Kosten). Alte Eintraege ohne USD zaehlen mit 100 USD pro R und ohne Kosten."""
    vor = sum(float(t.get("usd") or t["r"] * C.ACCOUNT_USD * C.RISK_PCT / 100) for t in trades)
    return vor, vor - sum(float(t.get("kosten_usd") or 0) for t in trades)


def load():
    if not os.path.exists(PATH):
        return []
    with open(PATH, newline="") as f:
        return [dict(r, r=float(r["r"])) for r in csv.DictReader(f)]


def losses_today(now):
    day = _z(now).strftime("%Y-%m-%d")
    return sum(1 for t in load() if t["ende_zeit"].startswith(day) and t["r"] < 0)


def weekly_report(now, days=7):
    cut = _z(now - (days - 1) * 86400).strftime("%Y-%m-%d")      # ganze Tage: am Sonntag also ab Montag, wie im Tradekalender
    tr = [t for t in load() if t["ende_zeit"] >= cut]
    alltime = load()
    if not tr:
        return "📊 Wochenbericht: Diese Woche wurde kein Trade abgeschlossen."
    per = defaultdict(list)
    for t in tr:
        per[t["wert"]].append(t["r"])
    tot = sum(t["r"] for t in tr)
    vor = usd(tr)[0]
    wins = sum(1 for t in tr if t["r"] > 0)
    lines = [f"📊 Wochenbericht (letzte {days} Tage)",
             f"Trades: {len(tr)}, Treffer: {wins} ({100 * wins / len(tr):.0f} %)",
             f"Ergebnis: {tot:+.1f} R (≈ {vor / C.ACCOUNT_USD * 100:+.1f} % vom Konto, wenn du pro Trade {C.RISK_PCT:g} % riskierst)", "",
             "Je Wert:"]
    for k, v in sorted(per.items(), key=lambda x: -sum(x[1])):
        lines.append(f"• {k}: {len(v)} Trades, {sum(v):+.1f} R")
    try:
        import data
        d = data._get("https://query1.finance.yahoo.com/v8/finance/chart/SPY", {"interval": "1d", "range": "1mo"}, tries=2)
        res = d["chart"]["result"][0]
        ts, cl = res["timestamp"], res["indicators"]["quote"][0]["close"]
        start = max(i for i, t in enumerate(ts) if t <= now - days * 86400)
        spy = cl[-1] / cl[start] - 1
        lines.append("")
        lines.append(f"Zum Vergleich: S&P-500-ETF (SPY) einfach gehalten: {spy * 100:+.1f} %. Bot: {vor / C.ACCOUNT_USD * 100:+.1f} % vom Konto.")
    except Exception as e:  # noqa: BLE001
        print("SPY-Vergleich nicht moeglich:", e)
    lines.append("")
    lines.append(f"Seit Start: {len(alltime)} Trades, {sum(t['r'] for t in alltime):+.1f} R")
    lines.append("")
    lines.append("Alle Trades der Woche:")
    tage = ["Mo", "Di", "Mi", "Do", "Fr", "Sa", "So"]
    for t in sorted(tr, key=lambda x: x["signal_zeit"]):
        d = datetime.strptime(t["signal_zeit"], "%Y-%m-%d %H:%M")
        icon = "✅" if t["r"] > 0 else ("❌" if t["r"] < 0 else "➖")
        was = WAS.get(t["grund"], t["grund"])
        lines.append(f"{icon} {tage[d.weekday()]} {d:%d.%m. %H:%M} {t['richtung']} {t['wert']}: {was}, {t['r']:+.1f} R")
    return "\n".join(lines)
