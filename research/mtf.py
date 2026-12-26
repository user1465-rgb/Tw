"""Phase 5: der gewuenschte Aufbau 4H (Richtung, Marktphase) -> 1H (Setup) -> 15M (Einstieg), gegen heute und die Trendfolge."""
import concurrent.futures as cf
from itertools import product

import numpy as np
from numba import njit

import engine as E
import indikatoren as I
import merkmale as MM
import strategien as S
from auswertung import ts

T0, T1 = ts(2018), ts(2023)
SETUPS = {"Ausbruch": lambda b: S.breakout(b, 20), "Ausbruch+Volumen": lambda b: S.breakout(b, 20, filter="volumen"), "Pullback": lambda b: S.pullback(b)}
RICHTUNG = ("keine", "EMA 200", "Marktphase")
TRIGGER = ("direkt", "15M", "15M+Volumen")
STOP = ("2 ATR 1H", "Struktur 15M")
AUS = {"C": (0, 1.5, 0, 0, 0, 0, 0), "D/F Trail": (0, 0, 0, 3.0, 1.0, 0, 0), "E Teil": (0, 0, 1.0, 3.0, 1.0, 0, 0)}


@njit(cache=True)
def _trigger(t_ende, c, hoch, tief, vol_ok, zeit, side, warten):
    """Erste 15-Min-Kerze innerhalb 'warten' Sekunden nach dem Setup, die ueber dem Hoch der letzten 8 Kerzen schliesst (Short gespiegelt)."""
    out = np.full(len(zeit), -1, np.int64)
    for j in range(len(zeit)):
        i = np.searchsorted(t_ende, zeit[j] + 1)
        while i < len(c) and t_ende[i] <= zeit[j] + warten:
            if vol_ok[i] and (c[i] > hoch[i] if side[j] > 0 else c[i] < tief[i]):
                out[j] = i
                break
            i += 1
    return out


def job(coin):
    b, *f = E.load(coin)
    h1, h4 = E.resample(b, 1), E.resample(b, 4)
    e4, (ph, _) = I.ema(h4.c, 200), MM.regime(h4)
    a15 = I.atr(b)
    hoch, tief = I.vor(I.hoch(b.h, 8)), I.vor(I.tief(b.l, 8))
    volu = b.v > I.vor(I.sma(b.v, 20))
    alle = np.ones(len(b.t), bool)
    st = I.tief(b.l, 16), I.hoch(b.h, 16)
    out = {}
    for sn, ri, tr in product(SETUPS, RICHTUNG, TRIGGER):
        s = SETUPS[sn](h1)
        k = E.last_closed(h4, s["zeit"])
        ok = k >= 0
        if ri == "EMA 200":
            ok &= (h4.c[k] > e4[k]) == (s["side"] > 0)
        elif ri == "Marktphase":
            ok &= np.where(s["side"] > 0, np.isin(ph[k], (0, 1)), np.isin(ph[k], (2, 3)))
        z, side, a = s["zeit"][ok], s["side"][ok], s["atr"][ok]
        if tr != "direkt":
            i = _trigger(b.ende, b.c, hoch, tief, volu if tr.endswith("Volumen") else alle, z, side.astype(np.int64), 4 * 3600)
            m = i >= 0
            i, side, a = i[m], side[m], a[m]
            i, u = np.unique(i, return_index=True)
            side, a, z = side[u], a[u], b.ende[i]
        i = np.searchsorted(b.ende, z)
        i = np.minimum(i, len(b.t) - 1)
        for so in STOP:
            sig = dict(zeit=z, side=side, atr=a)
            if so == "Struktur 15M":                 # Stop hinter dem 4-Std.-Extrem, mindestens 2 und hoechstens 12 x ATR(15M)
                sig |= dict(atr=a15[i] * 2.7, struktur=np.where(side > 0, st[0][i], st[1][i]))
            for en, ex in AUS.items():
                e = (2.0, *ex[1:5], 1 if so == "Struktur 15M" else 0, 0)
                r = E.trades(b, f, sig, e, 72, takt=3600)
                out[sn, ri, tr, so, en] = r[r[:, 0] >= T0]
    return coin, out


def main():
    with cf.ProcessPoolExecutor(4) as ex:
        R = dict(ex.map(job, E.KERN))
    K = list(R["BTC"])
    P = {}
    for k in K:
        r = np.concatenate([R[c][k] for c in E.KERN])
        P[k] = r, E.netto(r)
    dev = {k: x[r[:, 0] < T1].mean() for k, (r, x) in P.items()}
    test = {k: x[r[:, 0] >= T1].mean() for k, (r, x) in P.items()}
    print(len(K), "Varianten, im Plus dev/test:", sum(v > 0 for v in dev.values()), sum(v > 0 for v in test.values()), "beide", sum(dev[k] > 0 and test[k] > 0 for k in K))
    for i, werte in enumerate((SETUPS, RICHTUNG, TRIGGER, STOP, AUS)):
        print("  ".join(f"{w}: {np.mean([dev[k] for k in K if k[i] == w]):+.3f}|{np.mean([test[k] for k in K if k[i] == w]):+.3f}" for w in werte))
    print("beste nach dev:")
    for k in sorted(K, key=lambda k: -E.t_wert(P[k][0][P[k][0][:, 0] < T1, 0], P[k][1][P[k][0][:, 0] < T1]))[:6]:
        r, x = P[k]
        m = r[:, 0] >= T1
        print(k, f"dev {dev[k]:+.3f} n{(~m).sum()} test {test[k]:+.3f} n{m.sum()}", np.round(E.bootstrap(r[m, 0], x[m]), 3))


if __name__ == "__main__":
    main()
