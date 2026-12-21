"""Forschung 2: nachgezogener Stop-Loss und Test auf aelteren Daten (Out-of-Sample)."""
import os
import sys
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(__file__))
import config as C  # noqa: E402
import data  # noqa: E402
import indicators as ind  # noqa: E402
from strategy import analyze, session_key, NY  # noqa: E402
from trade import allowed, cost_r  # noqa: E402

GRAN = 900


def exit_sim(bars, s, kind, trail=None, trail_after=0.0, tp_rr=2.0, max_h=8, be=None):
    """Allgemeine Ausstiegs-Simulation.

    trail: Stop folgt im Abstand trail x ATR dem besten Kurs (None = fester Stop)
    trail_after: Nachziehen erst ab +x R
    tp_rr: festes Ziel in R (None = kein Ziel)
    be: Stop auf Einstand ab +x R
    Konservativ: Stop wird mit dem Stand der Vorkerze geprueft, dann erst aktualisiert.
    """
    long = s["side"] == "LONG"
    sgn = 1 if long else -1
    e, risk, atr = s["entry"], s["risk"], s["atr"]
    stop = s["sl"]
    tp = e + sgn * tp_rr * risk if tp_rr else None
    best = e
    key = session_key(s["t"], kind)
    n = 0
    prev = None
    for b in bars:
        if b["t"] <= s["t"]:
            prev = b
            continue
        n += 1
        if kind == "stock" and session_key(b["t"], kind) != key:
            return (prev["c"] - e) * sgn / risk, prev["t"], "ZEIT"
        lo, hi = b["l"], b["h"]
        if (lo <= stop) if long else (hi >= stop):
            return (stop - e) * sgn / risk, b["t"], "SL"
        if tp and ((hi >= tp) if long else (lo <= tp)):
            return tp_rr, b["t"], "TP"
        best = max(best, hi) if long else min(best, lo)
        gain = (best - e) * sgn / risk
        if be is not None and gain >= be:
            stop = max(stop, e) if long else min(stop, e)
        if trail and gain >= trail_after:
            cand = best - sgn * trail * atr
            stop = max(stop, cand) if long else min(stop, cand)
        end = False
        if kind == "crypto" and n * 15 >= max_h * 60:
            end = True
        if kind == "stock":
            ny = datetime.fromtimestamp(b["t"] + GRAN, tz=timezone.utc).astimezone(NY)
            end = ny.hour >= 16
        if end:
            return (b["c"] - e) * sgn / risk, b["t"], "ZEIT"
        prev = b
    return None


def signals(markets, params, slow_ema=None):
    out = []
    for name, (kind, bars) in markets.items():
        sig = analyze(bars, kind, params)
        se = ind.ema([b["c"] for b in bars], slow_ema) if slow_ema else None
        for s in sig:
            if not s or not allowed(s, kind):
                continue
            if se and (bars[s["idx"]]["c"] > se[s["idx"]]) != (s["side"] == "LONG"):
                continue
            out.append((s["t"], name, kind, s))
    return sorted(out, key=lambda x: x[0])


def simulate(markets, sigs, max_crypto=99, ex=None):
    busy, trades = {}, []
    for t, name, kind, s in sigs:
        if busy.get(name, -1) >= t:
            continue
        if kind == "crypto" and sum(1 for n, e in busy.items() if e >= t and markets[n][0] == "crypto") >= max_crypto:
            continue
        bars = markets[name][1][s["idx"]:s["idx"] + 400]
        res = exit_sim(bars, s, kind, **(ex or {}))
        if not res:
            continue
        r, te, why = res
        busy[name] = te
        trades.append(dict(t=t, m=name, kind=kind, r=r - cost_r(s, kind), g=r, why=why))
    return trades


def stats(tr, days):
    n = len(tr)
    if not n:
        return "| 0 | | | | | |"
    w = sum(t["r"] > 0 for t in tr)
    tot = sum(t["r"] for t in tr)
    g = sum(t["g"] for t in tr)
    eq = pk = dd = 0
    for t in tr:
        eq += t["r"]; pk = max(pk, eq); dd = min(dd, eq - pk)  # noqa: E702
    return f"| {n} | {n/days:.1f} | {100*w/n:.0f} % | {g:+.1f} R | {tot:+.1f} R | {dd:.1f} R |"


SIG = {
    "Live": (dict(use_ema=True, use_adx=False, use_vwap=False, ema_slow=0, sl_atr=1.5), None, 99),
    "Umbau": (dict(use_ema=True, use_adx=False, use_vwap=False, ema_slow=0, sl_atr=2.0), 800, 1),
}
EXITS = {
    "a fest 1:2": dict(tp_rr=2.0),
    "b fest 1:3": dict(tp_rr=3.0, max_h=24),
    "c Einstand ab 1 R, Ziel 1:2": dict(tp_rr=2.0, be=1.0),
    "d Trailing 2 ATR, kein Ziel, max 8 Std.": dict(tp_rr=None, trail=2.0),
    "e Trailing 2 ATR ab 1 R, kein Ziel, max 24 Std.": dict(tp_rr=None, trail=2.0, trail_after=1.0, max_h=24),
    "f Trailing 3 ATR, kein Ziel, max 24 Std.": dict(tp_rr=None, trail=3.0, max_h=24),
    "g Trailing 1.5 ATR ab 1 R, Ziel 1:3": dict(tp_rr=3.0, trail=1.5, trail_after=1.0, max_h=24),
}


def main():
    head = "| Variante | Trades | pro Tag | Treffer | ohne Kosten | mit Kosten | max. Rückgang |\n|---|---|---|---|---|---|---|"
    full = {n: ("crypto", data.closed_only(data.coinbase(p, days=365))) for n, p in C.CRYPTO.items()}
    stocks = {}
    for n, sym in C.STOCKS.items():
        try:
            stocks[n] = ("stock", data.closed_only(data.yahoo(sym, "60d")))
        except Exception as e:  # noqa: BLE001
            print(n, e)
    b0 = full["BTC/USD"][1]
    cut = b0[-1]["t"] - 180 * 86400
    lines = [f"# Forschung 2 ({datetime.now(timezone.utc):%Y-%m-%d})\n",
             "Krypto: 365 Tage. **Alt** = Tage 365–180 zurück (wurden für die Auswahl NICHT benutzt), "
             "**Neu** = letzte 180 Tage (damit wurde ausgewählt). Aktien: 12 Werte, 60 Tage.\n"]
    for sname, (p, slow, mc) in SIG.items():
        sig_c = signals(full, p, slow)
        sig_s = signals(stocks, p, slow)
        for part, sel, d in (("Krypto ALT (unbenutzt)", lambda t: t < cut, (cut - b0[0]["t"]) / 86400),
                             ("Krypto NEU", lambda t: t >= cut, 180)):
            lines += [f"\n## {sname}: {part}\n", head]
            for en, ex in EXITS.items():
                tr = simulate(full, [x for x in sig_c if sel(x[0])], mc, ex)
                lines.append(f"| {en} " + stats(tr, d))
        lines += [f"\n## {sname}: 12 US-Werte (60 Tage)\n", head]
        for en, ex in EXITS.items():
            lines.append(f"| {en} " + stats(simulate(stocks, sig_s, 99, ex), 60))

    # die drei Trades vom 21.12. (Live-Einstellung)
    lines.append("\n## Die Krypto-Signale vom 21.12. (Live-Einstellung)\n")
    p = SIG["Live"][0]
    for n, (kind, bars) in full.items():
        for s in analyze(bars, kind, p):
            if s and s["t"] >= b0[-1]["t"] - 36 * 3600 and allowed(s, kind):
                t = datetime.fromtimestamp(s["t"] + 900, tz=timezone.utc).strftime("%d.%m. %H:%M UTC")
                row = [f"{n} {s['side']} {t}:"]
                for en, ex in EXITS.items():
                    r = exit_sim(bars[s["idx"]:s["idx"] + 400], s, kind, **ex)
                    row.append(f"{en[0]}={'offen' if r is None else f'{r[0]:+.1f}R'}")
                lines.append("- " + " ".join(row))
    os.makedirs("backtest", exist_ok=True)
    open("backtest/forschung2.md", "w").write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
