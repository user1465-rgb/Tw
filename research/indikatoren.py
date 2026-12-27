"""Indikatoren mit numpy/numba. Jeder Wert an Stelle i benutzt nur Kerzen bis und mit i."""
import numpy as np
from numba import njit


@njit(cache=True)
def ema(x, n):
    a, out = 2 / (n + 1), np.empty(len(x))
    p = x[0]
    for i in range(len(x)):
        p = a * x[i] + (1 - a) * p
        out[i] = p if i >= n else np.nan
    return out


@njit(cache=True)
def rma(x, n):
    out = np.full(len(x), np.nan)
    s, k, p = 0.0, 0, np.nan
    for i in range(len(x)):
        if np.isnan(x[i]):
            continue
        if k < n:
            s += x[i]
            k += 1
            if k == n:
                p = s / n
                out[i] = p
        else:
            p = (p * (n - 1) + x[i]) / n
            out[i] = p
    return out


def tr(b):
    pc = np.r_[b.c[0], b.c[:-1]]
    x = np.maximum(b.h - b.l, np.maximum(abs(b.h - pc), abs(b.l - pc)))
    x[0] = b.h[0] - b.l[0]
    return x


def atr(b, n=14):
    return rma(tr(b), n)


def _adx(b, n=14):
    up, dn = np.r_[0, np.diff(b.h)], np.r_[0, -np.diff(b.l)]
    a = rma(tr(b), n)
    p = 100 * rma(np.where((up > dn) & (up > 0), up, 0.0), n) / a
    m = 100 * rma(np.where((dn > up) & (dn > 0), dn, 0.0), n) / a
    with np.errstate(all="ignore"):
        dx = np.where(p + m > 0, 100 * abs(p - m) / (p + m), 0.0)
    dx[np.isnan(a)] = np.nan
    return rma(dx, n), p, m


def adx(b, n=14):
    return _adx(b, n)[0]


def rsi(c, n=14):
    d = np.r_[np.nan, np.diff(c)]
    g, v = rma(np.where(np.isnan(d), np.nan, np.maximum(d, 0)), n), rma(np.where(np.isnan(d), np.nan, np.maximum(-d, 0)), n)
    with np.errstate(all="ignore"):
        return np.where(v == 0, 100.0, 100 - 100 / (1 + g / v))


@njit(cache=True)
def _roll(x, n, art):
    out = np.full(len(x), np.nan)
    for i in range(n - 1, len(x)):
        w = x[i - n + 1:i + 1]
        out[i] = w.max() if art == 0 else w.min() if art == 1 else w.mean() if art == 2 else w.std()
    return out


hoch = lambda x, n: _roll(x, n, 0)  # noqa: E731
tief = lambda x, n: _roll(x, n, 1)  # noqa: E731
sma = lambda x, n: _roll(x, n, 2)  # noqa: E731
std = lambda x, n: _roll(x, n, 3)  # noqa: E731


def vor(x, k=1):
    """Wert von vor k Kerzen."""
    return np.r_[np.full(k, np.nan), x[:-k]]


def kuerzlich(cond, n):
    """War cond in den letzten n Kerzen (inklusive jetzt) wahr?"""
    s = np.cumsum(np.r_[0, cond.astype(np.int64)])
    i = np.arange(1, len(cond) + 1)
    return s[i] - s[np.maximum(i - n, 0)] > 0


@njit(cache=True)
def rang(x, n):
    """Anteil der letzten n Werte, die kleiner sind (0 bis 1)."""
    out = np.full(len(x), np.nan)
    for i in range(n, len(x)):
        out[i] = (x[i - n:i] < x[i]).mean()
    return out


def vwap(b, n):
    """VWAP der letzten n Kerzen (rollend, passt fuer 24/7-Maerkte)."""
    p = (b.h + b.l + b.c) / 3
    v = sma(b.v, n)
    return np.where(v > 0, sma(p * b.v, n) / np.where(v > 0, v, 1), b.c)


@njit(cache=True)
def swings(h, l, k):
    """Bestaetigte Swing-Punkte: ein Hoch gilt erst k Kerzen spaeter. Liefert je Kerze die letzten zwei Hochs und Tiefs."""
    n = len(h)
    out = np.full((n, 4), np.nan)                 # Hoch, Hoch davor, Tief, Tief davor
    a = np.full(4, np.nan)
    for i in range(2 * k, n):
        m = i - k
        if h[m] == h[m - k:i + 1].max():
            a[1], a[0] = a[0], h[m]
        if l[m] == l[m - k:i + 1].min():
            a[3], a[2] = a[2], l[m]
        out[i] = a
    return out


@njit(cache=True)
def value_area(c, v, n, faecher=24, anteil=0.7):
    """Volume Profile der letzten n Kerzen: unteres und oberes Ende der Zone mit 70 % des Volumens und ihr Schwerpunkt (POC)."""
    out = np.full((len(c), 3), np.nan)
    for i in range(n - 1, len(c)):
        w, x = c[i - n + 1:i + 1], v[i - n + 1:i + 1]
        lo, hi = w.min(), w.max()
        if hi <= lo or x.sum() <= 0:
            continue
        s, p = (hi - lo) / faecher, np.zeros(faecher)
        for j in range(n):
            p[min(int((w[j] - lo) / s), faecher - 1)] += x[j]
        a = b = int(np.argmax(p))
        poc, su, ziel = a, p[a], anteil * p.sum()
        while su < ziel:
            links, rechts = p[a - 1] if a > 0 else -1.0, p[b + 1] if b < faecher - 1 else -1.0
            if rechts > links:
                b += 1
                su += rechts
            else:
                a -= 1
                su += links
        out[i] = lo + a * s, lo + (b + 1) * s, lo + (poc + 0.5) * s
    return out
