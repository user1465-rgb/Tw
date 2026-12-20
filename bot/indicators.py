"""Indikatoren in reinem Python (keine Zusatzpakete noetig)."""
import math


def sma(x, n):
    out = [None] * len(x)
    s = 0.0
    cnt = 0
    q = []
    for i, v in enumerate(x):
        if v is None:
            q, s, cnt = [], 0.0, 0
            continue
        q.append(v)
        s += v
        if len(q) > n:
            s -= q.pop(0)
        if len(q) == n:
            out[i] = s / n
    return out


def stdev(x, n):
    out = [None] * len(x)
    for i in range(len(x)):
        if i + 1 < n:
            continue
        w = x[i + 1 - n:i + 1]
        if any(v is None for v in w):
            continue
        m = sum(w) / n
        out[i] = math.sqrt(sum((v - m) ** 2 for v in w) / n)
    return out


def ema(x, n):
    a = 2.0 / (n + 1)
    out = [None] * len(x)
    prev = None
    for i, v in enumerate(x):
        if v is None:
            continue
        prev = v if prev is None else a * v + (1 - a) * prev
        out[i] = prev
    return out


def rma(x, n):
    """Wilder-Glaettung wie ta.rma in TradingView."""
    out = [None] * len(x)
    prev = None
    buf = []
    for i, v in enumerate(x):
        if v is None:
            continue
        if prev is None:
            buf.append(v)
            if len(buf) == n:
                prev = sum(buf) / n
                out[i] = prev
        else:
            prev = (prev * (n - 1) + v) / n
            out[i] = prev
    return out


def true_range(h, l, c):
    tr = []
    for i in range(len(c)):
        if i == 0:
            tr.append(h[i] - l[i])
        else:
            tr.append(max(h[i] - l[i], abs(h[i] - c[i - 1]), abs(l[i] - c[i - 1])))
    return tr


def atr(h, l, c, n=14):
    return rma(true_range(h, l, c), n)


def adx(h, l, c, n=14):
    plus, minus = [0.0], [0.0]
    for i in range(1, len(c)):
        up = h[i] - h[i - 1]
        dn = l[i - 1] - l[i]
        plus.append(up if up > dn and up > 0 else 0.0)
        minus.append(dn if dn > up and dn > 0 else 0.0)
    tr = rma(true_range(h, l, c), n)
    p = rma(plus, n)
    m = rma(minus, n)
    dx = []
    for i in range(len(c)):
        if tr[i] is None or p[i] is None or tr[i] == 0:
            dx.append(None)
            continue
        pdi = 100 * p[i] / tr[i]
        mdi = 100 * m[i] / tr[i]
        dx.append(0.0 if pdi + mdi == 0 else 100 * abs(pdi - mdi) / (pdi + mdi))
    return rma(dx, n)


def vwap(h, l, c, v, session_keys):
    """VWAP, der bei jedem neuen Handelstag (session_key) neu startet."""
    out = []
    pv = vol = 0.0
    last = None
    for i in range(len(c)):
        if session_keys[i] != last:
            pv = vol = 0.0
            last = session_keys[i]
        tp = (h[i] + l[i] + c[i]) / 3
        pv += tp * (v[i] or 0)
        vol += v[i] or 0
        out.append(pv / vol if vol > 0 else c[i])
    return out


def two_pole_oscillator(c, length=20):
    """Nachbau des 'Two Pole Oscillator' von BigBeluga (TradingView).

    1) Abstand des Kurses zum SMA 25 wird normalisiert (Z-Score).
    2) Zwei hintereinander geschaltete Glaettungsfilter ("Two Pole").
    3) Signal: Oszillator kreuzt seinen eigenen Wert von vor 4 Kerzen.
       Kauf nur unter 0, Verkauf nur ueber 0.
    """
    s1 = sma(c, 25)
    d = [None if s1[i] is None else c[i] - s1[i] for i in range(len(c))]
    dm = sma(d, 25)
    ds = stdev(d, 25)
    norm = []
    for i in range(len(c)):
        if dm[i] is None or ds[i] is None or ds[i] == 0:
            norm.append(None)
        else:
            norm.append((d[i] - dm[i]) / ds[i])
    a = 2.0 / (length + 1)
    sm1 = sm2 = None
    two_p = []
    for v in norm:
        if v is None:
            two_p.append(None)
            continue
        sm1 = v if sm1 is None else (1 - a) * sm1 + a * v
        sm2 = sm1 if sm2 is None else (1 - a) * sm2 + a * sm1
        two_p.append(sm2)
    return two_p
