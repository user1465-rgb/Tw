"""Backtest: wie haette der Bot in den letzten Monaten abgeschnitten?

Aufruf: python bot/backtest.py [Tage Krypto]
Schreibt das Ergebnis nach backtest/ergebnis.md
"""
import os
import sys
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(__file__))
import config as C  # noqa: E402
import data  # noqa: E402
from strategy import analyze  # noqa: E402
from trade import allowed, follow, cost_r  # noqa: E402

BASE = {
    "A: nur Two Pole Oscillator": dict(use_ema=False, use_adx=False, use_vwap=False),
    "B: + EMA 200 Trend": dict(use_ema=True, use_adx=False, use_vwap=False),
    "C: + EMA 200 + ADX>20": dict(use_ema=True, use_adx=True, use_vwap=False),
    "D: + EMA 200 + ADX>20 + VWAP": dict(use_ema=True, use_adx=True, use_vwap=True),
    "E: wie C, SL 2 x ATR": dict(use_ema=True, use_adx=True, use_vwap=False, sl_atr=2.0),
    "G: wie E, nur starke Signale (Osz. weiter als 0.5 von 0)": dict(use_ema=True, use_adx=True, use_vwap=False, sl_atr=2.0, tpo_min=0.5),
}
VARIANTS = {f"{tf} Min {k}": (tf, v) for tf in (15, 60) for k, v in BASE.items()}


def run(bars15, kind, spec):
    tf, params = spec
    C.TIMEFRAME_MIN = tf
    bars = data.resample(bars15, kind, tf)
    sigs = analyze(bars, kind, params)
    trades = []
    busy_until = -1
    for s in sigs:
        if s is None or s["t"] <= busy_until or not allowed(s, kind):
            continue
        res = follow(bars, s, kind)
        if res is None:
            break
        net = res["r"] - cost_r(s, kind)
        trades.append(dict(t=s["t"], side=s["side"], reason=res["reason"], r=net, gross=res["r"]))
        busy_until = res["t"]
    return trades


def stats(trades, days):
    n = len(trades)
    if n == 0:
        return dict(n=0, per_day=0, win=0, tp=0, sl=0, total=0, avg=0, dd=0, gross=0)
    wins = sum(1 for t in trades if t["r"] > 0)
    total = sum(t["r"] for t in trades)
    eq = peak = dd = 0.0
    for t in sorted(trades, key=lambda x: x["t"]):
        eq += t["r"]
        peak = max(peak, eq)
        dd = min(dd, eq - peak)
    return dict(n=n, per_day=n / days, win=100 * wins / n,
                tp=sum(t["reason"] == "TP" for t in trades), sl=sum(t["reason"] == "SL" for t in trades),
                total=total, avg=total / n, dd=dd, gross=sum(t["gross"] for t in trades))


def row(name, s):
    return (f"| {name} | {s['n']} | {s['per_day']:.1f} | {s['win']:.0f} % | {s['tp']}/{s['sl']} | "
            f"{s['gross']:+.1f} R | {s['total']:+.1f} R | {s['avg']:+.2f} R | {s['dd']:.1f} R |")


def main():
    cdays = int(sys.argv[1]) if len(sys.argv) > 1 else 180
    markets = {}
    for name, prod in C.CRYPTO.items():
        b = data.closed_only(data.coinbase(prod, days=cdays))
        markets[name] = ("crypto", b)
        print(name, len(b), "Kerzen")
    for name, sym in C.STOCKS.items():
        b = data.closed_only(data.yahoo(sym, "60d"))
        markets[name] = ("stock", b)
        print(name, len(b), "Kerzen")

    def span_days(b):
        return (b[-1]["t"] - b[0]["t"]) / 86400

    head = "| Variante | Trades | pro Tag | Treffer | TP/SL | ohne Kosten | mit Kosten | Ø pro Trade | max. Rückgang |\n|---|---|---|---|---|---|---|---|---|"
    lines = [f"# Backtest Signal-Bot\n\nErstellt: {datetime.now(timezone.utc):%Y-%m-%d %H:%M} UTC  ",
             "15-Minuten-Kerzen. Krypto: Coinbase, "
             f"{cdays} Tage. QQQ/SPY: Yahoo, 60 Tage (mehr gibt es gratis nicht in 15 Min).  ",
             "Ruhezeit 23–07 Uhr berücksichtigt, nur ein offener Trade pro Wert, "
             "Kosten abgezogen. R = Vielfaches des Risikos (1 R = 1 % Konto = 100 USD).\n",
             "## Alle Werte zusammen\n", head]
    all_tr = {}
    for vname, params in VARIANTS.items():
        tot = []
        for name, (kind, b) in markets.items():
            tr = run(b, kind, params)
            for t in tr:
                t["m"] = name
            tot += tr
        all_tr[vname] = tot
        # Tage: Krypto-Zeitraum (laengster)
        days = max(span_days(b) for _, b in markets.values())
        lines.append(row(vname, stats(tot, days)))

    for vname in [k for k in all_tr if k.endswith(("C: + EMA 200 + ADX>20", "E: wie C, SL 2 x ATR"))]:
        lines.append(f"\n## Je Wert ({vname})\n")
        lines.append(head.replace("Variante", "Wert"))
        for name, (kind, b) in markets.items():
            tr = [t for t in all_tr[vname] if t["m"] == name]
            lines.append(row(name, stats(tr, span_days(b))))

    lines.append("\n## Stabilität: erste vs. zweite Hälfte (Krypto)\n")
    lines.append(head)
    for vname, tot in all_tr.items():
        cr = [t for t in tot if markets[t["m"]][0] == "crypto"]
        if not cr:
            continue
        b0 = markets[next(iter(C.CRYPTO))][1]
        mid = (b0[0]["t"] + b0[-1]["t"]) / 2
        d = span_days(b0) / 2
        lines.append(row(vname + " (1. Hälfte)", stats([t for t in cr if t["t"] < mid], d)))
        lines.append(row(vname + " (2. Hälfte)", stats([t for t in cr if t["t"] >= mid], d)))

    lines.append("\n## Letzte 60 Tage (alle Werte, gleicher Zeitraum)\n")
    lines.append(head)
    last = max(b[-1]["t"] for _, b in markets.values())
    for vname, tot in all_tr.items():
        lines.append(row(vname, stats([t for t in tot if t["t"] >= last - 60 * 86400], 60)))

    os.makedirs("backtest", exist_ok=True)
    with open("backtest/ergebnis.md", "w") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
