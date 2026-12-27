"""Suche nach einer Swing-Strategie mit Ziel = 2 x Stop (Chance-Risiko 1:2). Ergebnis und Lehren: docs/swing.md

20 Strategien mit 145 Einstellungen, 5 Zeitebenen (4 bis 24 Std.), 4 Stopweiten = 2900 Varianten, 26 Coins, ohne Kosten bewertet.
Ausgewaehlt wird nur auf 2018-2022, geprueft ab 2023 und auf 16 Coins, die bei der Auswahl keine Rolle spielten.
Aufruf: python research/swing.py      (Daten vorher mit research/daten.py laden)
"""
from itertools import product
from multiprocessing import Pool

import numpy as np
from numba import njit

import engine as E
import indikatoren as I
from auswertung import ts

V = I.vor
ZEITEBENEN, STOPS, ZIEL_R, MAX_TAGE = (4, 6, 8, 12, 24), (1.0, 1.5, 2.0, 3.0), 2.0, 30


def g(**k):
    return [dict(zip(k, v)) for v in product(*k.values())]


# ---------- Strategien: jede liefert (long, short) zum Kerzenschluss; f = EMA-Filter (0 = keiner) ----------
def _filter(b, f, lang, kurz):
    if not f:
        return lang, kurz
    e = I.ema(b.c, f)
    return lang & (b.c > e), kurz & (b.c < e)


def _dreht(x):
    x = np.nan_to_num(x)
    return (x > 0) & (V(x) <= 0), (x < 0) & (V(x) >= 0)


def _kreuzt(b, oben, unten):
    return (b.c > oben) & (V(b.c) <= V(oben)), (b.c < unten) & (V(b.c) >= V(unten))


def donchian(b, n, f):
    return _filter(b, f, b.c > V(I.hoch(b.h, n)), b.c < V(I.tief(b.l, n)))


def volumen_ausbruch(b, n, x, f):
    lang, kurz = donchian(b, n, f)
    ok = b.v > x * V(I.sma(b.v, 20))
    return lang & ok, kurz & ok


def adx_ausbruch(b, n, x, f):
    a = I.adx(b)
    lang, kurz = donchian(b, n, f)
    ok = (a > x) & (a > V(a, 3))
    return lang & ok, kurz & ok


def squeeze(b, q, n, f):
    w = I.std(b.c, 20) / I.sma(b.c, 20)
    ok = V(I.kuerzlich(np.nan_to_num(I.rang(w, 100), nan=1) < q, 5).astype(float)) > 0
    lang, kurz = donchian(b, n, f)
    return lang & ok, kurz & ok


def ema_kreuz(b, p, f):
    return _filter(b, f, *_dreht(I.ema(b.c, p[0]) - I.ema(b.c, p[1])))


def tripel_ema(b, p, f):
    e = [I.ema(b.c, x) for x in p]
    return _filter(b, f, *_dreht(((e[0] > e[1]) & (e[1] > e[2])).astype(float) - ((e[0] < e[1]) & (e[1] < e[2]))))


def momentum(b, tage, f):
    return _filter(b, f, *_dreht(b.c / V(b.c, max(2, tage * 86400 // b.sek)) - 1))


def macd(b, p, f):
    m = np.nan_to_num(I.ema(b.c, p[0]) - I.ema(b.c, p[1]))
    return _filter(b, f, *_dreht(m - I.ema(m, 9)))


@njit(cache=True)
def _supertrend(h, l, c, a, m):
    d, oben, unten, s = np.zeros(len(c)), np.nan, np.nan, 1
    for i in range(1, len(c)):
        if np.isnan(a[i]):
            continue
        o, u = (h[i] + l[i]) / 2 + m * a[i], (h[i] + l[i]) / 2 - m * a[i]
        oben = o if np.isnan(oben) or o < oben or c[i - 1] > oben else oben
        unten = u if np.isnan(unten) or u > unten or c[i - 1] < unten else unten
        if s < 0 and c[i] > oben:
            s = 1
        elif s > 0 and c[i] < unten:
            s = -1
        d[i] = s
    return d


def supertrend(b, m, f):
    return _filter(b, f, *_dreht(_supertrend(b.h, b.l, b.c, I.atr(b, 10), m)))


def keltner(b, m, f):
    e, a = I.ema(b.c, 20), I.atr(b)
    return _filter(b, f, *_kreuzt(b, e + m * a, e - m * a))


def ichimoku(b, m, f):
    mitte = lambda n: (I.hoch(b.h, n) + I.tief(b.l, n)) / 2  # noqa: E731
    x, y = V((mitte(9 * m) + mitte(26 * m)) / 2, 26 * m), V(mitte(52 * m), 26 * m)
    return _filter(b, f, *_kreuzt(b, np.maximum(x, y), np.minimum(x, y)))


def wochenspanne(b, tage, f):
    """Ausbruch aus der Spanne der letzten ganzen Woche(n)."""
    p = (b.t // 86400 - 4) // tage
    s = np.flatnonzero(np.r_[True, p[1:] != p[:-1]])
    k = np.searchsorted(s, np.arange(len(p)), side="right") - 1
    return _filter(b, f, *_kreuzt(b, V(np.maximum.reduceat(b.h, s))[k], V(np.minimum.reduceat(b.l, s))[k]))


def rsi_ruecksetzer(b, n, s, f):
    r = I.rsi(b.c, n)
    return _filter(b, f, (r > s) & (V(r) <= s), (r < 100 - s) & (V(r) >= 100 - s))


def ema_ruecksetzer(b, z, f):
    e, q = I.ema(b.c, z), I.ema(b.c, f)
    return ((e > q) & (b.l <= e) & (b.c > e) & (b.c > b.o) & (V(b.c) <= V(e) * 1.01),
            (e < q) & (b.h >= e) & (b.c < e) & (b.c < b.o) & (V(b.c) >= V(e) * 0.99))


def engulfing(b, n, f):
    o, c = V(b.o), V(b.c)
    return _filter(b, f, (c < o) & (b.c > o) & (b.o <= c * 1.001) & (I.tief(b.l, n) == I.tief(b.l, 2)),
                   (c > o) & (b.c < o) & (b.o >= c * 0.999) & (I.hoch(b.h, n) == I.hoch(b.h, 2)))


def pinbar(b, n, f):
    r = np.maximum(b.h - b.l, 1e-12)
    return _filter(b, f, ((np.minimum(b.o, b.c) - b.l) / r > 0.6) & (b.l <= V(I.tief(b.l, n))),
                   ((b.h - np.maximum(b.o, b.c)) / r > 0.6) & (b.h >= V(I.hoch(b.h, n))))


def enge_kerze(b, n, f):
    r = b.h - b.l
    eng = V((r <= I.tief(r, n)).astype(float)) > 0
    return _filter(b, f, eng & (b.c > V(b.h)), eng & (b.c < V(b.l)))


def bollinger_umkehr(b, s, f):
    m, d = I.sma(b.c, 20), I.std(b.c, 20)
    return _filter(b, f, (V(b.c) < V(m - s * d)) & (b.c > m - s * d), (V(b.c) > V(m + s * d)) & (b.c < m + s * d))


def sweep(b, n, f):
    u, o = V(I.tief(b.l, n)), V(I.hoch(b.h, n))
    return _filter(b, f, (b.l < u) & (b.c > u), (b.h > o) & (b.c < o))


def divergenz(b, n, f):
    r = I.rsi(b.c)
    x = np.nan_to_num(r, nan=50)
    u, o, ru, ro = V(I.tief(b.l, n)), V(I.hoch(b.h, n)), V(I.tief(x, n)), V(I.hoch(x, n))
    return _filter(b, f, I.kuerzlich((b.l < u) & (r > ru + 5) & (r < 45), 2) & (b.c > V(b.h)),
                   I.kuerzlich((b.h > o) & (r < ro - 5) & (r > 55), 2) & (b.c < V(b.l)))


F3, F2 = [0, 100, 200], [0, 200]
STRATEGIEN = {
    "Volumen-Ausbruch": (volumen_ausbruch, g(n=[20, 40], x=[1.5, 2.5], f=F2)),
    "Donchian": (donchian, g(n=[10, 20, 40, 55], f=F3)),
    "ADX-Ausbruch": (adx_ausbruch, g(n=[20, 40], x=[20, 25], f=F2)),
    "Squeeze": (squeeze, g(q=[0.15, 0.3], n=[10, 20], f=F2)),
    "Keltner": (keltner, g(m=[1.5, 2.5], f=F2)),
    "Wochenspanne": (wochenspanne, g(tage=[7, 14, 28], f=F2)),
    "EMA-Kreuz": (ema_kreuz, g(p=[(10, 30), (12, 26), (20, 50), (50, 200)], f=F2)),
    "Tripel-EMA": (tripel_ema, g(p=[(8, 21, 55), (20, 50, 100)], f=F2)),
    "Momentum": (momentum, g(tage=[7, 14, 28, 60], f=F2)),
    "Supertrend": (supertrend, g(m=[2, 3, 4], f=F2)),
    "Ichimoku": (ichimoku, g(m=[1, 2], f=F2)),
    "MACD": (macd, g(p=[(12, 26), (24, 52)], f=F2)),
    "RSI-Rücksetzer": (rsi_ruecksetzer, g(n=[3, 7, 14], s=[25, 35, 45], f=[100, 200])),
    "EMA-Rücksetzer": (ema_ruecksetzer, g(z=[20, 50], f=[100, 200])),
    "Enge Kerze": (enge_kerze, g(n=[4, 7], f=F3)),
    "Engulfing": (engulfing, g(n=[5, 10, 20], f=F3)),
    "Pinbar": (pinbar, g(n=[5, 10, 20], f=F3)),
    "Bollinger-Umkehr": (bollinger_umkehr, g(s=[2, 2.5], f=F3)),
    "Liquidity Sweep": (sweep, g(n=[10, 20, 50], f=F3)),
    "RSI-Divergenz": (divergenz, g(n=[14, 30], f=F2)),
}


# ---------- Trades ----------
def laden(coin):
    b, ft, fr = E.load(coin)
    if coin == "LUNA":                     # Zusammenbruch Mai 2022; danach ist es ein anderer Coin mit gleichem Namen
        k = b.t < 1652313600
        b = E.Bars(*(getattr(b, x)[k] for x in "tohlcvb"), E.M15)
    return b, (ft, fr)


def erste_wache(b):
    """Je Kerze der Index der ersten Kerze ausserhalb der Ruhezeit (Nachtsignale werden um 07:00 gehandelt)."""
    n = len(b.t)
    return np.minimum.accumulate(np.where(~E.quiet(b.t), np.arange(n), n)[::-1])[::-1]


def handeln(b, fund, x, lang, kurz, sl, rr=ZIEL_R, max_tage=MAX_TAGE, wach=None, atr=None):
    lang, kurz = (np.nan_to_num(z).astype(bool) for z in (lang, kurz))
    i = np.flatnonzero(lang ^ kurz)
    a = (I.atr(x) if atr is None else atr)[i]
    j = np.searchsorted(b.t, x.ende[i])
    ok = (j < len(b.t)) & ~np.isnan(a)
    ok &= b.t[np.minimum(j, len(b.t) - 1)] - x.ende[i] < 3600
    j = wach[j[ok]]
    z = np.zeros(len(j))
    return E._run(b.t, b.o, b.h, b.l, b.c, *fund, j, np.where(lang[i], 1, -1)[ok].astype(np.int64), a[ok], z, z,
                  (float(sl), float(rr), 0., 0., 0., 0., 0.), int(max_tage * 86400), np.ones(1, bool))


def _coin(coin):
    b, fund = laden(coin)
    wach, out = erste_wache(b), {}
    for tf in ZEITEBENEN:
        x = E.resample(b, tf)
        a = I.atr(x)
        for name, (fn, gitter) in STRATEGIEN.items():
            for k, p in enumerate(gitter):
                sig = fn(x, **p)
                for sl in STOPS:
                    out[name, k, tf, sl] = handeln(b, fund, x, *sig, sl, wach=wach, atr=a)[:, [0, 6]]      # Start, R ohne Kosten
    return coin, out


# ---------- Auswertung ----------
def wochen(D, keys, coins, von, bis):
    """Summe R und Anzahl Trades je Variante und Woche."""
    n = int((bis - von) // 604800) + 1
    S, N = np.zeros((len(keys), n)), np.zeros((len(keys), n))
    for i, k in enumerate(keys):
        r = np.concatenate([D[c][k] for c in coins])
        r = r[(r[:, 0] >= von) & (r[:, 0] < bis)]
        w = ((r[:, 0] - von) // 604800).astype(int)
        S[i], N[i] = np.bincount(w, r[:, 1], n), np.bincount(w, minlength=n)
    return S, N


def t_werte(S, N, mindestens=60):
    n = N.sum(1)
    m = S.sum(1) / np.maximum(n, 1)
    rest = S - m[:, None] * N
    se = np.maximum(np.sqrt((rest ** 2).sum(1)) / np.maximum(n, 1), 1e-9)
    return m, np.where(n >= mindestens, m / se, -9), rest, se, n


def zufallsgrenze(S, N, runden=500):
    """Bester t-Wert, den man unter so vielen Varianten allein durch Glueck findet (Verteilung ueber 'runden')."""
    _, _, rest, se, n = t_werte(S, N)
    rnd, q = np.random.default_rng(1), n >= 60
    return np.array([((rest @ rnd.choice([-1, 1], S.shape[1])) / np.maximum(n, 1) / se)[q].max() for _ in range(runden)])


def main():
    with Pool(4) as p:
        D = dict(p.imap_unordered(_coin, E.KERN + E.GEGENPROBE + E.UNGESEHEN))
    keys = list(D["BTC"])
    A, B, C_ = ts(2018), ts(2023), max(r[:, 0].max() for r in D["BTC"].values() if len(r)) + 1
    print(f"{len(keys)} Varianten, Mittel aller Einstellungen in R pro Trade ohne Kosten\n")
    print("| Strategie | BTC/ETH/SOL 2018-22 | ab 2023 | 7 Coins ab 2023 | 16 ungesehene Coins ab 2023 |\n" + "|---" * 5 + "|")
    werte = {}
    for titel, coins, von, bis in (("a", E.KERN, A, B), ("b", E.KERN, B, C_), ("c", E.GEGENPROBE, B, C_), ("d", E.UNGESEHEN, B, C_)):
        werte[titel] = t_werte(*wochen(D, keys, coins, von, bis))[0]
    for s in sorted(STRATEGIEN, key=lambda s: -np.mean([werte["a"][i] for i, k in enumerate(keys) if k[0] == s])):
        q = [i for i, k in enumerate(keys) if k[0] == s]
        print(f"| {s} | " + " | ".join(f"{werte[x][q].mean():+.2f}" for x in "abcd") + " |")
    S, N = wochen(D, keys, E.KERN, A, C_)
    dev = int((B - A) // 604800)
    m, t, *_ = t_werte(S[:, :dev], N[:, :dev])
    glueck = zufallsgrenze(S[:, :dev], N[:, :dev])
    i = int(np.argmax(t))
    print(f"\nBeste Variante 2018-22: {keys[i][0]} {STRATEGIEN[keys[i][0]][1][keys[i][1]]}, {keys[i][2]} Std., Stop {keys[i][3]} ATR: "
          f"{m[i]:+.2f} R, t = {t[i]:.1f}. Durch Glück allein kämen 95 % der Bestwerte nicht über t = {np.percentile(glueck, 95):.1f}.")
    print("\nWalk-Forward (jedes Jahr die beste Variante der Jahre davor):")
    su = an = 0
    for j in range(2021, 2027):
        a, e = int((ts(j) - A) // 604800), int((ts(j + 1) - A) // 604800)
        i = int(np.argmax(t_werte(S[:, :a], N[:, :a])[1]))
        s, n = S[i, a:e].sum(), N[i, a:e].sum()
        su, an = su + s, an + n
        print(f"  {j}: {keys[i][0]}, {keys[i][2]} Std., Stop {keys[i][3]} ATR: {s / max(n, 1):+.2f} R ({n:.0f} Trades)")
    print(f"  zusammen {su / an:+.3f} R")


if __name__ == "__main__":
    main()
