"""Welche Merkmale verbessern die Trendfolge? Jedes einzeln, entwickelt auf der ersten, geprueft auf der zweiten Haelfte."""
import concurrent.futures as cf
import sys

import numpy as np

import engine as E
import merkmale as MM
import strategien as S
from auswertung import ts
from bericht import KANDIDAT, trail

T0, T1 = ts(2018), ts(2023)
ORDERFLOW = ("Funding günstig", "Open Interest 24 Std. steigt", "gegen Long/Short-Masse", "CVD Futures 4 Std.", "Futures- gegen Spot-Volumen", "Orderbuch 1 %")


def job(coin):
    b, *f = E.load(coin)
    rs = []
    for h in KANDIDAT["stunden"]:
        r = E.trades(b, f, S.heute(E.resample(b, h), KANDIDAT["n"]), trail(KANDIDAT["sl"], KANDIDAT["trail"]), 72 * h, takt=h * 3600)
        rs.append(np.c_[r[r[:, 0] >= T0], np.full((r[:, 0] >= T0).sum(), h)])
    r = np.concatenate(rs)
    return coin, r, MM.merkmale(coin, r[:, 0], r[:, 2], r[:, 3])


def tabelle(coins=E.KERN):
    with cf.ProcessPoolExecutor(4) as ex:
        teile = list(ex.map(job, coins))
    namen = list(dict.fromkeys(k for _, _, m in teile for k in m))
    r = np.concatenate([t[1] for t in teile])
    M = {k: np.concatenate([np.asarray(m.get(k, np.full(len(q), np.nan)), float) for _, q, m in teile]) for k in namen}
    wer = np.concatenate([np.full(len(q), c) for c, q, _ in teile])
    return r, E.netto(r), M, wer


def diff(t, x, m, runs=2000):
    """Vorteil der behaltenen gegenueber den verworfenen Trades mit 95-%-Bereich (ganze Wochen)."""
    w = (t // (7 * 86400)).astype(int)
    w -= w.min()
    k = w.max() + 1
    z = np.random.default_rng(1).integers(0, k, (runs, k))
    s = [np.bincount(w, y, k)[z].sum(1) for y in (x * m, m * 1.0, x * ~m, ~m * 1.0)]
    with np.errstate(all="ignore"):
        d = s[0] / s[1] - s[2] / s[3]
    return (x[m].mean() - x[~m].mean(), *np.nanpercentile(d, (2.5, 97.5)))


def main():
    coins = E.GEGENPROBE if "--alts" in sys.argv else E.KERN
    r, x, M, wer = tabelle(coins)
    print("Marktphase (Phase am 4-Std.-Chart, Trade-Richtung) | 2018-22 | ab 2023")
    for i, p in enumerate(MM.PHASEN):
        for s, n in ((1, "Long"), (-1, "Short")):
            z = [(m.sum(), x[m].mean() if m.any() else np.nan) for a, b in ((T0, T1), (T1, 9e9)) for m in [(M["phase"] == i) & (r[:, 2] == s) & (r[:, 0] >= a) & (r[:, 0] < b)]]
            print(f"  {p:28s} {n:5s} " + "  ".join(f"n={a:4d} {b:+.3f}" for a, b in z))
    for v, n in ((1, "F hoch"), (0, "normal"), (-1, "G niedrig")):
        print("  Volatilitaet", n, [(int(m.sum()), round(x[m].mean(), 3)) for a, b in ((T0, T1), (T1, 9e9)) for m in [(M["volatilitaet"] == v) & (r[:, 0] >= a) & (r[:, 0] < b)]])
    print("\nMerkmal: obere gegen untere Haelfte (Grenze = Median der ersten Haelfte)")
    for k in M:
        if k in ("phase", "volatilitaet"):
            continue
        ok = np.isfinite(M[k])
        t = r[ok, 0]
        grenze_t = T1 if k not in ORDERFLOW[1:] and k != "BTC-Dominanz 7 Tage" else ts(2024) if k != "Orderbuch 1 %" else ts(2025)
        d = t < grenze_t
        q = np.median(M[k][ok][d])
        z = []
        for m in (d, ~d):
            z.append("%+.3f [%+.2f,%+.2f] n%d" % (*diff(t[m], x[ok][m], M[k][ok][m] > q), m.sum()))
        print(f"  {k:32s} {z[0]:36s} | {z[1]}")


if __name__ == "__main__":
    main()
