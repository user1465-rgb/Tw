"""Backtest der aktiven Strategie: dieselben Regeln und derselbe Code wie im Live-Bot.

Aufruf:
  python bot/backtest.py --quelle binance  [--von 2018-01] [--ordner DIR]   langer Test (Archiv, gratis)
  python bot/backtest.py --quelle coinbase [--tage 730]                     Gegenprobe mit den Live-Kursen

Signale kommen aus strategy.breakout_tp, Ausstiege aus trade.follow, Ruhezeit und
Positionsgroesse aus trade. simulate() bildet nur den Ablauf von run.main() nach
(alle 15 Min, BTC/ETH/SOL, je Coin und Zeitebene ein Trade, Tagesbremse).
tests/test_backtest.py laesst den echten run.main() mit gestellter Uhr laufen und
vergleicht die Trades. Nicht nachgebildet: News-Pause (kein historischer Kalender).
"""
import argparse
import bisect
import csv
import io
import math
import os
import random
import sys
import urllib.error
import urllib.request
import zipfile
from collections import defaultdict
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(__file__))
import config as C  # noqa: E402
import data  # noqa: E402
import strategy  # noqa: E402
from trade import ZH, follow, is_quiet, position  # noqa: E402

Q = 900                       # 15 Minuten, Takt des Live-Bots
MAX_AGE = C.SIGNAL_MAX_ALTER_MIN * 60 - 45   # wie run.MAX_AGE; der Live-Bot prueft 45 s nach Kerzenschluss
ARCHIV = "https://s3-ap-northeast-1.amazonaws.com/data.binance.vision/data"
KOSTEN = (0.0, 0.05, 0.10, 0.15, 0.30, 0.50, 1.30)   # Prozent vom Positionswert, hin und zurueck


# ---------- Daten ----------
def _archiv(pfad, ordner):
    """Zeilen einer Archivdatei, lokal zwischengespeichert."""
    lokal = os.path.join(ordner, os.path.basename(pfad))
    if not os.path.exists(lokal):
        with urllib.request.urlopen(f"{ARCHIV}/{pfad}", timeout=60) as r:
            roh = r.read()
        with open(lokal, "wb") as f:
            f.write(roh)
    with zipfile.ZipFile(lokal) as z, z.open(z.namelist()[0]) as f:
        for r in csv.reader(io.TextIOWrapper(f)):
            if r[0].isdigit():
                yield r


def _binance_file(pfad, ordner):
    for r in _archiv(pfad, ordner):
        t = int(r[0])
        t = t // 1_000_000 if t > 10 ** 14 else t // 1000       # seit 2025 Mikrosekunden
        yield dict(t=t, o=float(r[1]), h=float(r[2]), l=float(r[3]), c=float(r[4]), v=float(r[5]))


def funding(coin, ab, ordner):
    """Funding-Saetze der Binance-Futures als [(Zeit, Satz)], ab dem Zeitpunkt ab. Neueste Monate koennen fehlen."""
    os.makedirs(ordner, exist_ok=True)
    d, heute, out = datetime.fromtimestamp(ab, tz=timezone.utc), datetime.now(timezone.utc), []
    jahr, monat = max((d.year, d.month), (2020, 1))
    while (jahr, monat) < (heute.year, heute.month):
        try:
            for r in _archiv(f"futures/um/monthly/fundingRate/{coin}USDT/{coin}USDT-fundingRate-{jahr}-{monat:02d}.zip", ordner):
                out.append((int(r[0]) // 1000, float(r[2])))
        except urllib.error.HTTPError as e:
            if e.code != 404:
                raise
        jahr, monat = (jahr + 1, 1) if monat == 12 else (jahr, monat + 1)
    return sorted(out)


def add_funding(trades, saetze):
    """Funding je Trade in % vom Positionswert (positiv = kostet). Ohne Daten: 0.01 % je 8 Std. fuer beide Seiten (vorsichtig)."""
    zeiten = {m: [t for t, _ in s] for m, s in saetze.items()}
    for t in trades:
        s, z = saetze[t["coin"]], zeiten[t["coin"]]
        a, b = t["gemeldet"], t["ende"]
        if z and z[0] <= a and b <= z[-1] + 28800:
            x = sum(r for _, r in s[bisect.bisect_left(z, a):bisect.bisect_left(z, b)])
            t["funding"] = 100 * x * (1 if t["side"] == "LONG" else -1)
        else:
            t["funding"] = 0.01 * (b // 28800 - a // 28800)
    return trades


def binance(coin, von, ordner):
    """15-Min-Kerzen aus dem Binance-Archiv: ganze Monate, fuer den laufenden Monat einzelne Tage."""
    os.makedirs(ordner, exist_ok=True)
    sym = coin + "USDT"
    jahr, monat = map(int, von.split("-"))
    heute = datetime.now(timezone.utc)
    dateien = []
    while (jahr, monat) < (heute.year, heute.month):
        dateien.append(f"spot/monthly/klines/{sym}/15m/{sym}-15m-{jahr}-{monat:02d}.zip")
        jahr, monat = (jahr + 1, 1) if monat == 12 else (jahr, monat + 1)
    dateien += [f"spot/daily/klines/{sym}/15m/{sym}-15m-{heute:%Y-%m}-{d:02d}.zip" for d in range(1, heute.day)]
    rows, fehlt = {}, []
    for p in dateien:
        try:
            for b in _binance_file(p, ordner):
                rows[b["t"]] = b
        except urllib.error.HTTPError as e:
            if e.code != 404:
                raise
            if rows:                       # vor der ersten Notierung ist 404 normal, danach eine Luecke
                fehlt.append(os.path.basename(p))
    if fehlt:
        print(f"{coin}: im Archiv fehlen {', '.join(fehlt)}")
    return [rows[t] for t in sorted(rows)]


# ---------- Ablauf wie run.main() ----------
def tag(ts):
    return datetime.fromtimestamp(ts, tz=timezone.utc).astimezone(ZH).date()


def signals(bars, strats):
    """{Zeitebene: {Kerzenschluss: Signal}} aus dem Live-Code."""
    h1 = data.resample(bars, "crypto", 60)
    out = {}
    for s in strats:
        bx = C.BOX[s]
        sigs = strategy.breakout_tp(strategy.group_hours(h1, bx["hours"]), bx)
        out[s] = {x["t"] + bx["hours"] * 3600: x for x in sigs if x}
    return out


def outcome(bars, pos, sig, close_t):
    """Ergebnis eines Trades mit trade.follow; None = am Datenende noch offen."""
    i = pos.get(close_t)
    if i is None:                          # Datenluecke direkt nach dem Signal
        i = next((pos[t] for t in range(close_t, close_t + 7 * 86400, Q) if t in pos), None)
        if i is None:
            return None
    return follow(bars[i:i + sig["max_h"] * 4 + 1], dict(sig, ft=close_t - Q), "crypto")


def fill(res, sig, bar):
    """Ausfuehrungskurs. Ein Stop ist eine Marktorder: oeffnet die Kerze schon jenseits, gilt der Eroeffnungskurs."""
    if res["reason"] != "SL":
        return res["price"]
    return min(bar["o"], sig["sl"]) if sig["side"] == "LONG" else max(bar["o"], sig["sl"])


def simulate(markets, strats=None, start=None, end=None, brake=True, quiet=True):
    """markets: {'BTC/USD': 15-Min-Kerzen}. Rueckgabe: abgeschlossene Trades in Signalreihenfolge."""
    strats = list(strats or C.CRYPTO_STRATS)
    sig = {m: signals(b, strats) for m, b in markets.items()}
    pos = {m: {b["t"]: i for i, b in enumerate(bs)} for m, bs in markets.items()}
    keys = [(m, s) for m in markets for s in strats]
    t0 = max(start or 0, min(b[0]["t"] for b in markets.values()) // 3600 * 3600)
    t1 = min(end or math.inf, max(b[-1]["t"] for b in markets.values()) + Q)
    offen, gesendet, verluste, trades = {}, set(), defaultdict(int), []
    for now in range(t0, int(t1) + 1, Q):
        heute = None
        for key in keys:
            m, s = key
            tr = offen.get(key)
            if tr:
                if tr["ende_gesehen"] > now:
                    continue
                del offen[key]
                if round(tr["r"], 2) < 0:
                    verluste[tag(tr["ende"])] += 1
            hrs = C.BOX[s]["hours"] * 3600
            close_t = now // hrs * hrs
            if now - close_t > MAX_AGE:
                continue
            sg = sig[m][s].get(close_t)
            if not sg or (key, close_t) in gesendet or (quiet and is_quiet(now)):
                continue
            heute = heute or tag(now)
            if brake and verluste[heute] >= C.MAX_LOSSES_PER_DAY:
                continue
            gesendet.add((key, close_t))
            res = outcome(markets[m], pos[m], sg, close_t)
            tr = dict(coin=m, strat=s, side=sg["side"], signal=close_t, gemeldet=now, entry=sg["entry"],
                      sl=sg["sl"], tp=sg["tp"], risk=sg["risk"])
            if res is None:                # am Datenende offen: zaehlt nicht
                offen[key] = dict(tr, ende_gesehen=math.inf)
                continue
            tr.update(reason=res["reason"], exit=res["price"], r=res["r"], ende=res["t"] + Q,
                      ende_gesehen=max(res["t"] + Q, now + Q))
            tr["fill"] = fill(res, sg, markets[m][pos[m][res["t"]]])
            offen[key] = tr
            trades.append(tr)
    return trades


def delayed(trades, markets, minuten=15):
    """Einstieg von Hand erst einige Minuten nach der Meldung, Stop und Ziel bleiben gleich.

    Sind Stop oder Ziel bis dahin schon erreicht, wird der Trade ausgelassen.
    """
    pos = {m: {b["t"]: i for i, b in enumerate(bs)} for m, bs in markets.items()}
    out = []
    for t in trades:
        i = pos[t["coin"]].get(t["gemeldet"] + minuten * 60)
        if i is None or t["ende"] <= t["gemeldet"] + minuten * 60:
            continue
        neu = markets[t["coin"]][i]["o"]
        if not min(t["sl"], t["tp"]) < neu < max(t["sl"], t["tp"]):
            continue
        out.append(dict(t, entry=neu, risk=abs(neu - t["sl"])))
    return out


# ---------- Auswertung ----------
def result(t, kosten=0.0):
    """Netto-Ergebnis eines Trades: (R, USD). kosten = Prozent vom Positionswert, hin und zurueck.

    Funding (falls mit add_funding eingetragen) zaehlt nur zusammen mit Kosten."""
    kosten += t.get("funding", 0.0) if kosten else 0.0
    sg = 1 if t["side"] == "LONG" else -1
    move = (t["fill"] - t["entry"]) * sg - kosten / 100 * t["entry"]
    return move / t["risk"], move * position(t)["qty"]


def stats(trades, kosten=0.0):
    if not trades:
        return None
    rs = [result(t, kosten) for t in trades]
    r, usd = [x[0] for x in rs], [x[1] for x in rs]
    win, loss = [x for x in usd if x > 0], [x for x in usd if x <= 0]
    tage = defaultdict(float)
    for t, u in zip(trades, usd):
        tage[t["ende"] // 86400] += u
    a, b = min(t["signal"] for t in trades) // 86400, max(tage)
    reihe = [tage.get(d, 0.0) / C.ACCOUNT_USD for d in range(a, b + 1)]
    eq = peak = 1.0                        # Konto als Vielfaches des Startkapitals
    dd = dd_abs = 0.0
    for x in reihe:
        eq += x
        peak = max(peak, eq)
        dd = max(dd, 1 - eq / peak)
        dd_abs = max(dd_abs, peak - eq)
    n = len(reihe)
    m = sum(reihe) / n
    sd = math.sqrt(sum((x - m) ** 2 for x in reihe) / n)
    down = math.sqrt(sum(min(x, 0) ** 2 for x in reihe) / n)
    gebuehr = sum((kosten + (t.get("funding", 0.0) if kosten else 0)) / 100 * position(t)["notional"] for t in trades)
    brutto = sum(max(result(t)[1], 0) for t in trades)
    return dict(n=len(trades), win=100 * len(win) / len(trades), avg_r=sum(r) / len(r), sum_r=sum(r),
                usd=sum(usd), pf=sum(win) / -sum(loss) if sum(loss) else math.inf, dd=100 * dd,
                avg_win=sum(win) / len(win) if win else 0, avg_loss=sum(loss) / len(loss) if loss else 0,
                sharpe=m / sd * math.sqrt(365) if sd else 0, sortino=m / down * math.sqrt(365) if down else 0,
                calmar=m * 365 / dd_abs if dd_abs else 0, kosten=gebuehr, kosten_anteil=100 * gebuehr / brutto if brutto else 0,
                per_day=len(trades) / n)


def interval(trades, kosten=0.0, runs=2000):
    """95-%-Bereich fuer das Ergebnis pro Trade. Gezogen werden ganze Wochen, weil die
    Trades von BTC, ETH und SOL gleichzeitig laufen und nicht unabhaengig sind."""
    wochen = defaultdict(lambda: [0.0, 0])
    for t in trades:
        w = wochen[t["signal"] // (7 * 86400)]
        w[0] += result(t, kosten)[0]
        w[1] += 1
    w = list(wochen.values())
    rnd = random.Random(1)
    means = []
    for _ in range(runs):
        x = rnd.choices(w, k=len(w))
        means.append(sum(a for a, _ in x) / sum(b for _, b in x))
    means.sort()
    return means[int(0.025 * runs)], means[int(0.975 * runs)]


def random_entries(trades, markets, runde=1):
    """Vergleich: gleiche Coins, Zeitebenen, Richtungen und Abstaende (in ATR), aber zufaelliger Zeitpunkt.

    Der Zeitpunkt liegt hoechstens 30 Tage neben dem echten Signal, damit die Marktphase aehnlich ist.
    """
    rnd = random.Random(runde)
    atr, pos = {}, {m: {b["t"]: i for i, b in enumerate(bs)} for m, bs in markets.items()}
    for m, bs in markets.items():
        h1 = data.resample(bs, "crypto", 60)
        for s in {t["strat"] for t in trades}:
            g = strategy.group_hours(h1, C.BOX[s]["hours"])
            a = strategy.ind.atr([b["h"] for b in g], [b["l"] for b in g], [b["c"] for b in g], C.ATR_LEN)
            atr[m, s] = {b["t"] + C.BOX[s]["hours"] * 3600: (b["c"], x) for b, x in zip(g, a) if x}
    out = []
    for t in trades:
        hrs = C.BOX[t["strat"]]["hours"] * 3600
        z = t["signal"] + rnd.randint(-30 * 86400 // hrs, 30 * 86400 // hrs) * hrs
        if z not in atr[t["coin"], t["strat"]]:
            continue
        c, a = atr[t["coin"], t["strat"]][z]
        bx, sg = C.BOX[t["strat"]], 1 if t["side"] == "LONG" else -1
        s = dict(side=t["side"], entry=c, risk=bx["sl_atr"] * a, sl=c - sg * bx["sl_atr"] * a,
                 tp=c + sg * bx["tp_atr"] * a, max_h=bx["max_h"], t=z - hrs)
        res = outcome(markets[t["coin"]], pos[t["coin"]], s, z)
        if res:
            out.append(dict(t, **{k: s[k] for k in ("entry", "risk", "sl", "tp")}, signal=z, gemeldet=z,
                            exit=res["price"], fill=fill(res, s, markets[t["coin"]][pos[t["coin"]][res["t"]]]),
                            ende=res["t"] + Q, reason=res["reason"]))
    return out


def exposure(trades):
    """Groesste gleichzeitige Anzahl Trades, groesste Gesamtposition und groesstes Gesamtrisiko (Vielfaches/% des Kontos)."""
    ev = []
    for t in trades:
        p = position(t)
        ev += [(t["gemeldet"], 1, p["notional"], p["risk_usd"]), (t["ende_gesehen"], -1, -p["notional"], -p["risk_usd"])]
    n = v = r = 0
    mn = mv = mr = 0
    for _, a, b, c in sorted(ev):
        n, v, r = n + a, v + b, r + c
        mn, mv, mr = max(mn, n), max(mv, v), max(mr, r)
    return mn, mv / C.ACCOUNT_USD, 100 * mr / C.ACCOUNT_USD


# ---------- Bericht ----------
HEAD = ("| {} | Trades | Treffer | Ø R | Summe R | USD | Profit-Faktor | max. Rückgang |\n"
        "|---|---|---|---|---|---|---|---|")


def row(name, s):
    if not s:
        return f"| {name} | 0 | – | – | – | – | – | – |"
    usd = f"{s['usd']:+,.0f}".replace(",", "'")
    rueck = "Konto leer" if s["dd"] >= 100 else f"{s['dd']:.0f} %"
    return (f"| {name} | {s['n']} | {s['win']:.1f} % | {s['avg_r']:+.3f} | {s['sum_r']:+.0f} | {usd} | "
            f"{s['pf']:.2f} | {rueck} |")


def report(markets, quelle, saetze):
    tr = add_funding(simulate(markets), saetze)
    if not tr:
        raise SystemExit("Keine Trades im Zeitraum")
    k = C.KOSTEN_FUTURES
    d = lambda ts: datetime.fromtimestamp(ts, tz=timezone.utc)  # noqa: E731
    L = ["# Backtest der aktiven Strategie", "",
         f"Quelle: {quelle}, Signale {d(tr[0]['signal']):%d.%m.%Y} bis {d(tr[-1]['signal']):%d.%m.%Y}, "
         f"erstellt {datetime.now(timezone.utc):%Y-%m-%d %H:%M} UTC.  ",
         f"Regeln aus `bot/config.py`: {', '.join(x.upper() for x in C.CRYPTO_STRATS)}. "
         "Gerechnet wird mit demselben Code wie im Live-Bot.  ",
         "R = Vielfaches des Risikos. USD = Konto 10'000 ohne Zinseszins, Position höchstens so gross wie das Konto.  ",
         "Zu allen Kosten über 0 % kommt das echte Funding dazu. Nicht enthalten: News-Pause. Rückgang = vom höchsten Kontostand bis zum tiefsten danach.", "",
         "## Kosten (hin und zurück, in % vom Positionswert)", "", HEAD.format("Kosten")]
    for x in KOSTEN:
        L.append(row(f"{x:.2f} %", stats(tr, x)))
    lo0, hi0 = interval(tr)
    lo, hi = interval(tr, k)
    L += ["", f"95-%-Bereich pro Trade: ohne Kosten {lo0:+.3f} bis {hi0:+.3f} R, mit {k:.2f} % Kosten {lo:+.3f} bis {hi:+.3f} R.", ""]
    L += [f"## Einzeln (Kosten {k:.2f} %)", "", HEAD.format("Strategie")]
    for s in C.CRYPTO_STRATS:
        L.append(row(f"{s.upper()} allein", stats(add_funding(simulate(markets, [s]), saetze), k)))
    L.append(row("alle zusammen", stats(tr, k)))
    for titel, f in (("Coin", lambda t: t["coin"]), ("Richtung", lambda t: t["side"]),
                     ("Jahr", lambda t: str(d(t["signal"]).year))):
        L += ["", f"## Je {titel} (Kosten 0 % und {k:.2f} %)", "", HEAD.format(titel)]
        for g in sorted({f(t) for t in tr}):
            teil = [t for t in tr if f(t) == g]
            L += [row(f"{g}, ohne", stats(teil)), row(f"{g}, mit", stats(teil, k))]
    L += ["", "## Ist der Einstieg besser als Zufall? (ohne Kosten)", "",
          "Gleiche Coins, Richtungen und Abstände, aber zufälliger Zeitpunkt (höchstens 30 Tage daneben).", "", HEAD.format("Einstieg")]
    L.append(row("Bot", stats(tr)))
    for i in (1, 2, 3):
        L.append(row(f"Zufall {i}", stats(add_funding(random_entries(tr, markets, i), saetze))))
    L += ["", "## Ausführung (ohne Kosten)", "", HEAD.format("Fall"),
          row("wie der Bot rechnet", stats(tr)),
          row("Einstieg von Hand 15 Min nach Meldung", stats(delayed(tr, markets)))]
    n, v, r = exposure(tr)
    s0, s1 = stats(tr), stats(tr, k)
    L += ["", "## Weitere Kennzahlen", "", f"| Kennzahl | ohne Kosten | mit {k:.2f} % |", "|---|---|---|"]
    for name, key, fmt in (("Sharpe", "sharpe", "{:.2f}"), ("Sortino", "sortino", "{:.2f}"), ("Calmar", "calmar", "{:.2f}"),
                           ("Ø Gewinn USD", "avg_win", "{:+.0f}"), ("Ø Verlust USD", "avg_loss", "{:+.0f}"),
                           ("Kosten USD", "kosten", "{:.0f}"), ("Kosten in % der Brutto-Gewinne", "kosten_anteil", "{:.0f} %"),
                           ("Trades pro Tag", "per_day", "{:.1f}")):
        L.append(f"| {name} | {fmt.format(s0[key])} | {fmt.format(s1[key])} |")
    gek = 100 * sum(position(t)["capped"] for t in tr) / len(tr)
    L += ["", f"Gleichzeitig offen: höchstens {n} Trades, zusammen {v:.1f} × Kontogrösse und {r:.1f} % Risiko.  ",
          f"Bei {gek:.0f} % der Trades ist die Position auf die Kontogrösse begrenzt, das Risiko also kleiner als 100 USD."]
    return "\n".join(L) + "\n"


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--quelle", choices=("binance", "coinbase"), default="binance")
    p.add_argument("--von", default="2018-01")
    p.add_argument("--tage", type=int, default=730)
    p.add_argument("--ordner", default=os.path.join(os.path.expanduser("~"), ".cache", "tw-kurse"))
    p.add_argument("--ausgabe")
    a = p.parse_args()
    markets = {}
    for name, prod in C.CRYPTO.items():
        if a.quelle == "binance":
            markets[name] = binance(name.split("/")[0], a.von, a.ordner)
        else:
            markets[name] = data.closed_only(data.coinbase(prod, days=a.tage))
        print(name, len(markets[name]), "Kerzen")
    saetze = {m: funding(m.split("/")[0], b[0]["t"], a.ordner) for m, b in markets.items()}
    txt = report(markets, a.quelle, saetze)
    ziel = a.ausgabe or ("backtest/ergebnis.md" if a.quelle == "binance" else "backtest/ergebnis_coinbase.md")
    os.makedirs(os.path.dirname(ziel) or ".", exist_ok=True)
    with open(ziel, "w") as f:
        f.write(txt)
    print(txt)


if __name__ == "__main__":
    main()
