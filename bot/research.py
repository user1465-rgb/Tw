"""Forschung: Verbesserungen testen (Korrelation, hoeherer Trend, Tageszeit, Break-even)."""
import os
import sys
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(__file__))
import config as C  # noqa: E402
import data  # noqa: E402
import indicators as ind  # noqa: E402
from strategy import analyze  # noqa: E402
from trade import allowed, follow, cost_r, ZH  # noqa: E402

DAYS = int(sys.argv[1]) if len(sys.argv) > 1 else 180


def follow_be(bars, s, kind, be_at):
    """Wie follow, aber Stop auf Einstieg ziehen, sobald +be_at R erreicht (ab der naechsten Kerze)."""
    long = s["side"] == "LONG"
    trig = s["entry"] + be_at * s["risk"] * (1 if long else -1)
    for i, b in enumerate(bars):
        if b["t"] <= s["t"]:
            continue
        res = follow(bars[:i + 1], s, kind)
        if res:
            return res
        if (b["h"] >= trig) if long else (b["l"] <= trig):
            s2 = dict(s, sl=s["entry"], t=b["t"])
            res = follow(bars, s2, kind)
            if res and res["reason"] == "SL":
                res = dict(res, r=0.0)
            return res
    return None


def signals(markets, params, slow_ema=None, hours=None):
    out = []
    for name, (kind, bars) in markets.items():
        sig = analyze(bars, kind, params)
        se = ind.ema([b["c"] for b in bars], slow_ema) if slow_ema else None
        for i, s in enumerate(sig):
            if not s or not allowed(s, kind):
                continue
            if se and se[i] is not None and (bars[i]["c"] > se[i]) != (s["side"] == "LONG"):
                continue
            if hours and kind == "crypto":
                h = datetime.fromtimestamp(s["t"] + 900, tz=timezone.utc).astimezone(ZH).hour
                if not (hours[0] <= h < hours[1]):
                    continue
            out.append((s["t"], name, kind, s))
    return sorted(out, key=lambda x: x[0])


def simulate(markets, sigs, max_crypto=99, be=None):
    busy = {}      # name -> Ende
    trades = []
    for t, name, kind, s in sigs:
        if busy.get(name, -1) >= t:
            continue
        if kind == "crypto" and sum(1 for n, e in busy.items() if e >= t and markets[n][0] == "crypto") >= max_crypto:
            continue
        bars = markets[name][1][s["idx"]:s["idx"] + 200]
        res = follow_be(bars, s, kind, be) if be else follow(bars, s, kind)
        if not res:
            continue
        busy[name] = res["t"]
        trades.append(dict(t=t, m=name, kind=kind, r=res["r"] - cost_r(s, kind), g=res["r"], reason=res["reason"]))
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


def main():
    markets = {}
    for name, prod in C.CRYPTO.items():
        markets[name] = ("crypto", data.closed_only(data.coinbase(prod, days=DAYS)))
    for name, sym in C.STOCKS.items():
        markets[name] = ("stock", data.closed_only(data.yahoo(sym, "60d")))
    b0 = markets["BTC/USD"][1]
    days = (b0[-1]["t"] - b0[0]["t"]) / 86400
    mid = (b0[0]["t"] + b0[-1]["t"]) / 2

    # Korrelation der 15-Min-Renditen
    lines = [f"# Verbesserungs-Test ({datetime.now(timezone.utc):%Y-%m-%d})\n", "## Wie stark laufen die Kryptos gemeinsam?\n"]
    rets = {}
    for n in C.CRYPTO:
        b = markets[n][1]
        rets[n] = {b[i]["t"]: b[i]["c"] / b[i - 1]["c"] - 1 for i in range(1, len(b))}
    names = list(C.CRYPTO)
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            a, b = rets[names[i]], rets[names[j]]
            ks = sorted(set(a) & set(b))
            x = [a[k] for k in ks]; y = [b[k] for k in ks]  # noqa: E702
            mx, my = sum(x) / len(x), sum(y) / len(y)
            cov = sum((p - mx) * (q - my) for p, q in zip(x, y))
            vx = sum((p - mx) ** 2 for p in x) ** .5; vy = sum((q - my) ** 2 for q in y) ** .5  # noqa: E702
            lines.append(f"- {names[i]} / {names[j]}: Korrelation {cov / vx / vy:.2f}")

    base = dict(use_ema=True, use_adx=False, use_vwap=False)
    V = {
        "1 Live (EMA 200)": (base, {}, {}),
        "2 + max. 1 Krypto-Trade gleichzeitig": (base, {}, dict(max_crypto=1)),
        "3 + 4-Std-Trend (EMA 800) muss passen": (base, dict(slow_ema=800), {}),
        "4 + nur 14–22 Uhr (US-Handelszeit)": (base, dict(hours=(14, 22)), {}),
        "5 + Break-even ab +1 R": (base, {}, dict(be=1.0)),
        "6 + SL 2 x ATR": (base | dict(sl_atr=2.0), {}, {}),
        "7 = 2 + 3": (base, dict(slow_ema=800), dict(max_crypto=1)),
        "8 = 2 + 3 + 6": (base | dict(sl_atr=2.0), dict(slow_ema=800), dict(max_crypto=1)),
        "9 = 2 + 3 + 4": (base, dict(slow_ema=800, hours=(14, 22)), dict(max_crypto=1)),
    }
    head = "| Variante | Trades | pro Tag | Treffer | ohne Kosten | mit Kosten | max. Rückgang |\n|---|---|---|---|---|---|---|"
    res = {}
    for k, (p, sk, mk) in V.items():
        res[k] = simulate(markets, signals(markets, p, **sk), **mk)
    lines += [f"\n## Alle Werte, {DAYS} Tage Krypto / 60 Tage QQQ+SPY\n", head]
    lines += [f"| {k} " + stats(tr, days) for k, tr in res.items()]
    lines += ["\n## Krypto, 1. Hälfte\n", head]
    lines += [f"| {k} " + stats([t for t in tr if t["kind"] == "crypto" and t["t"] < mid], days / 2) for k, tr in res.items()]
    lines += ["\n## Krypto, 2. Hälfte\n", head]
    lines += [f"| {k} " + stats([t for t in tr if t["kind"] == "crypto" and t["t"] >= mid], days / 2) for k, tr in res.items()]
    lines += ["\n## Nur QQQ + SPY\n", head]
    lines += [f"| {k} " + stats([t for t in tr if t["kind"] == "stock"], 60) for k, tr in res.items()]
    extra = {}
    for sym in ["DIA", "IWM", "NVDA", "TSLA", "AAPL", "MSFT", "AMZN", "META", "AMD", "GOOGL"]:
        try:
            extra[sym] = ("stock", data.closed_only(data.yahoo(sym, "60d")))
        except Exception as e:  # noqa: BLE001
            print(sym, e)
    lines += ["\n## Weitere US-Werte (60 Tage), je Wert\n", head]
    for sym, mk in extra.items():
        one = {sym: mk}
        for k in ("1 Live (EMA 200)", "8 = 2 + 3 + 6"):
            p, sk, mkw = V[k]
            sk = {kk: vv for kk, vv in sk.items() if kk != "hours"}
            tr = simulate(one, signals(one, p, **sk), **mkw)
            lines.append(f"| {sym} {k[:1]} " + stats(tr, 60))
    os.makedirs("backtest", exist_ok=True)
    open("backtest/verbesserung.md", "w").write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
