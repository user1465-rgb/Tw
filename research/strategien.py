"""Die fuenf neuen Strategien und die heutige als Vergleich. Jede ist einzeln testbar.

Jede Funktion bekommt fertige Kerzen einer Zeitebene und liefert Signale zum Kerzenschluss.
GRID enthaelt alle getesteten Einstellungen; ihre Anzahl zaehlt bei der Auswertung mit.
"""
from itertools import product

import numpy as np
from numba import njit

import indikatoren as I


def _sig(b, lang, kurz, atr, struktur=None, mitte=None):
    """struktur/mitte: (fuer Long, fuer Short)."""
    lang, kurz = np.nan_to_num(lang).astype(bool), np.nan_to_num(kurz).astype(bool)
    i = np.flatnonzero(lang ^ kurz)
    s = np.where(lang[i], 1, -1)
    out = dict(zeit=b.ende[i], side=s, atr=atr[i], kerze=i)
    for name, x in (("struktur", struktur), ("mitte", mitte)):
        if x is not None:
            out[name] = np.where(s > 0, x[0][i], x[1][i])
    return out


def _boden(b, n=10):
    """Strukturstop: Tief bzw. Hoch der letzten n Kerzen."""
    return I.tief(b.l, n), I.hoch(b.h, n)


def heute(b, n=20):
    """Regeln von BO1/BO2/BO4."""
    e = I.ema(b.c, 200)
    return _sig(b, (b.c > I.vor(I.hoch(b.h, n))) & (b.c > e), (b.c < I.vor(I.tief(b.l, n))) & (b.c < e), I.atr(b), _boden(b))


def pullback(b, adx=0, zone=20, bestaetigung="keine"):
    """Trend Pullback: EMA 20/50/200 geordnet und Struktur steigend, Ruecksetzer an die EMA-Zone, dann Schluss zurueck ueber EMA 20.

    Nicht gehandelt wird, wenn der Kurs schon mehr als 2 ATR von der EMA 50 weg ist.
    """
    a, e20, e50, e200 = I.atr(b), I.ema(b.c, 20), I.ema(b.c, 50), I.ema(b.c, 200)
    sw = I.swings(b.h, b.l, 3)
    r, ax = I.rsi(b.c), I.adx(b)
    z = e20 if zone == 20 else e50
    auf = (e20 > e50) & (e50 > e200) & (sw[:, 2] > sw[:, 3]) & (ax >= adx)
    ab = (e20 < e50) & (e50 < e200) & (sw[:, 0] < sw[:, 1]) & (ax >= adx)
    lang = auf & I.kuerzlich(b.l <= z, 5) & I.kuerzlich(r < 50, 5) & (b.c > e20) & (I.vor(b.c) <= I.vor(e20)) & (b.c - e50 < 2 * a)
    kurz = ab & I.kuerzlich(b.h >= z, 5) & I.kuerzlich(r > 50, 5) & (b.c < e20) & (I.vor(b.c) >= I.vor(e20)) & (e50 - b.c < 2 * a)
    if bestaetigung == "volumen":
        ok = b.v > I.vor(I.sma(b.v, 20))
        lang, kurz = lang & ok, kurz & ok
    elif bestaetigung == "vwap":
        w = I.vwap(b, 86400 // b.sek)
        lang, kurz = lang & (b.c > w), kurz & (b.c < w)
    return _sig(b, lang, kurz, a, _boden(b))


@njit(cache=True)
def _retest(h, l, c, roh, niveau, a, warten):
    """Nach dem Ausbruch auf die Rueckkehr zum Niveau warten. Schliesst der Kurs klar dahinter, war es ein Fakeout."""
    out = np.zeros(len(c), np.int64)
    s, x, bis = 0, 0.0, -1
    for i in range(len(c)):
        if s and i <= bis:
            if (x - c[i]) * s > 0.5 * a[i]:
                s = 0
            elif ((l[i] - x) if s > 0 else (x - h[i])) <= 0.25 * a[i] and (c[i] - x) * s > 0:
                out[i] = s
                s = 0
        elif s:
            s = 0
        if s == 0 and out[i] == 0 and roh[i]:
            s, x, bis = roh[i], niveau[i], i + warten
    return out


def breakout(b, n=20, einstieg="schluss", filter="keiner"):
    """Donchian-Ausbruch mit EMA 200, Einstieg beim Schluss oder nach Retest; Filter Volumen oder Squeeze (Bollinger im Keltner)."""
    a, e = I.atr(b), I.ema(b.c, 200)
    ob, un = I.vor(I.hoch(b.h, n)), I.vor(I.tief(b.l, n))
    lang, kurz = (b.c > ob) & (b.c > e), (b.c < un) & (b.c < e)
    if filter == "volumen":
        ok = b.v > 1.5 * I.vor(I.sma(b.v, 20))
        lang, kurz = lang & ok, kurz & ok
    elif filter == "squeeze":
        ok = I.vor(I.kuerzlich(2 * I.std(b.c, 20) < 1.5 * a, 10).astype(float)) > 0
        lang, kurz = lang & ok, kurz & ok
    if einstieg == "retest":
        x = _retest(b.h, b.l, b.c, np.where(lang, 1, np.where(kurz, -1, 0)), np.where(lang, ob, un), a, 10)
        lang, kurz = x > 0, x < 0
    return _sig(b, lang, kurz, a, _boden(b))


def sweep(b, n=20, bestaetigung="sofort", filter="keiner"):
    """Liquidity Sweep: Docht unter das Tief der letzten n Kerzen, Schluss wieder darueber.

    choch: erst einsteigen, wenn danach (max. 10 Kerzen) ein Schluss ueber dem Hoch der 5 Kerzen vor dem Sweep liegt.
    gleich: nur wenn dort zwei fast gleiche Swing-Tiefs lagen (Equal Lows).
    """
    a = I.atr(b)
    un, ob = I.vor(I.tief(b.l, n)), I.vor(I.hoch(b.h, n))
    lang, kurz = (b.l < un) & (b.c > un), (b.h > ob) & (b.c < ob)
    if filter == "trend":
        e = I.ema(b.c, 200)
        lang, kurz = lang & (b.c > e), kurz & (b.c < e)
    elif filter == "gleich":
        s = I.swings(b.h, b.l, 3)
        s = np.vstack([np.full((1, 4), np.nan), s[:-1]])
        lang = lang & (abs(s[:, 2] - s[:, 3]) < 0.25 * a) & (b.l < s[:, 2])
        kurz = kurz & (abs(s[:, 0] - s[:, 1]) < 0.25 * a) & (b.h > s[:, 0])
    if bestaetigung == "choch":
        x = _choch(b.h, b.l, b.c, np.where(lang & ~kurz, 1, np.where(kurz & ~lang, -1, 0)), I.vor(I.hoch(b.h, 5)), I.vor(I.tief(b.l, 5)))
        lang, kurz = x > 0, x < 0
    return _sig(b, lang, kurz, a, _boden(b))


@njit(cache=True)
def _choch(h, l, c, roh, hoch5, tief5):
    out = np.zeros(len(c), np.int64)
    s, marke, grenze, bis = 0, 0.0, 0.0, -1
    for i in range(len(c)):
        if s and i > bis:
            s = 0
        if s and (c[i] - grenze) * s < 0:           # neues Extrem auf Schlusskurs: Sweep gescheitert
            s = 0
        if s and (c[i] - marke) * s > 0:
            out[i] = s
            s = 0
        if roh[i]:
            s, bis = roh[i], i + 10
            marke, grenze = (hoch5[i], l[i]) if s > 0 else (tief5[i], h[i])
    return out


def range_trading(b, adx=20, niveau="bollinger", rsi=True):
    """Seitwaertsmarkt (ADX tief): am Rand der Spanne kaufen/verkaufen, sobald der Kurs wieder hineinschliesst. Mitte als Ziel moeglich."""
    a = I.atr(b)
    if niveau == "bollinger":
        m, s = I.sma(b.c, 20), I.std(b.c, 20)
        un, ob = m - 2 * s, m + 2 * s
    elif niveau == "spanne":
        un, ob = I.vor(I.tief(b.l, 50)), I.vor(I.hoch(b.h, 50))
        m = I.vwap(b, 50)
    else:
        va = I.value_area(b.c, b.v, 100)
        un, ob, m = va.T
    ruhig = I.adx(b) < adx
    war_u, war_o = (b.l < un) | (I.vor(b.c) < I.vor(un)), (b.h > ob) | (I.vor(b.c) > I.vor(ob))
    lang, kurz = ruhig & war_u & (b.c > un), ruhig & war_o & (b.c < ob)
    if rsi:
        r = I.rsi(b.c)
        lang, kurz = lang & I.kuerzlich(r < 35, 3), kurz & I.kuerzlich(r > 65, 3)
    return _sig(b, lang, kurz, a, _boden(b), (m, m))


def momentum(b, expansion=1.5, volumen=False, cvd=False, enge=0.2):
    """Volatilitaetsausbruch: enge Bollinger-Baender in den letzten 10 Kerzen, dann eine grosse Kerze mit Schluss am Rand."""
    a = I.atr(b)
    w = 4 * I.std(b.c, 20) / I.sma(b.c, 20)
    war_eng = I.vor(I.kuerzlich(I.rang(w, 100) < enge, 10).astype(float)) > 0
    lage = (b.c - b.l) / np.maximum(b.h - b.l, 1e-12)
    gross = war_eng & (I.tr(b) > expansion * I.vor(a))
    lang, kurz = gross & (lage > 0.75) & (b.c > b.o), gross & (lage < 0.25) & (b.c < b.o)
    if volumen:
        ok = b.v > 1.5 * I.vor(I.sma(b.v, 20))
        lang, kurz = lang & ok, kurz & ok
    if cvd:                                          # Ueberschuss aggressiver Kaeufe der letzten 4 Kerzen
        d = I.sma(2 * b.b - b.v, 4)
        lang, kurz = lang & (d > 0), kurz & (d < 0)
    return _sig(b, lang, kurz, a, _boden(b))


def _g(**k):
    return [dict(zip(k, v)) for v in product(*k.values())]


NEU = {
    "Pullback": (pullback, _g(adx=[0, 20], zone=[20, 50], bestaetigung=["keine", "volumen", "vwap"])),
    "Breakout/Retest": (breakout, _g(n=[20, 55], einstieg=["schluss", "retest"], filter=["keiner", "volumen", "squeeze"])),
    "Liquidity Sweep": (sweep, _g(n=[20, 50], bestaetigung=["sofort", "choch"], filter=["keiner", "trend", "gleich"])),
    "Range": (range_trading, _g(adx=[20, 25], niveau=["bollinger", "spanne", "profil"], rsi=[True, False])),
    "Momentum": (momentum, _g(expansion=[1.5, 2.0], volumen=[False, True], cvd=[False, True])),
}
ZEITEBENEN = {1: 72, 4: 288}                         # Stunden je Kerze -> laengste Haltedauer in Stunden (72 Kerzen)
