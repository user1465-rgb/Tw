"""Phase 5 und 6: Marktphase, Bitcoin, relative Staerke und Orderflow zum Zeitpunkt eines Signals.

Alles benutzt nur Werte, die beim Signal bekannt waren: letzte fertige 4-Std.-Kerze, Orderflow mit 5 Min Reserve.
Fehlen Daten oder sind sie aelter als 1 Stunde, ist das Merkmal nan. Es darf dann nicht filtern.
"""
import os

import numpy as np

import engine as E
import indikatoren as I

PHASEN = ("A starker Aufwärtstrend", "B schwacher Aufwärtstrend", "C starker Abwärtstrend", "D schwacher Abwärtstrend",
          "E Seitwärtsmarkt", "H möglicher Trendwechsel")


def regime(b):
    """Marktphase je 4-Std.-Kerze. Rueckgabe: Phase (Index in PHASEN, -1 = unklar), Volatilitaet (1 hoch, -1 niedrig, 0 normal).

    Drei Stimmen fuer die Richtung: EMA-Ordnung (20/50/100/200), Marktstruktur (zwei letzte Swings), MACD ueber/unter 0.
    A/C: alle drei gleich und ADX >= 25.   B/D: Kurs und EMA 50 auf derselben Seite der EMA 200, aber nicht A/C.
    E:   ADX < 20 und EMA 20/50/100 liegen naeher als 1 ATR beieinander.
    H:   Kurs hat in den letzten 10 Kerzen die EMA 200 gekreuzt, und MACD sowie RSI (50) zeigen in die neue Richtung.
    Volumen entscheidet nicht mit, es steckt als eigenes Merkmal in merkmale().
    """
    e = {n: I.ema(b.c, n) for n in (12, 20, 26, 50, 100, 200)}
    a, ax, r, macd = I.atr(b), I.adx(b), I.rsi(b.c), e[12] - e[26]
    sw = I.swings(b.h, b.l, 3)
    ord_ = np.where((e[20] > e[50]) & (e[50] > e[100]) & (e[100] > e[200]), 1, np.where((e[20] < e[50]) & (e[50] < e[100]) & (e[100] < e[200]), -1, 0))
    stru = np.where((sw[:, 0] > sw[:, 1]) & (sw[:, 2] > sw[:, 3]), 1, np.where((sw[:, 0] < sw[:, 1]) & (sw[:, 2] < sw[:, 3]), -1, 0))
    m = np.sign(macd)
    seite = np.where((b.c > e[200]) & (e[50] > e[200]), 1, np.where((b.c < e[200]) & (e[50] < e[200]), -1, 0))
    p = np.where(seite > 0, 1, np.where(seite < 0, 3, -1))
    stark = (ord_ == stru) & (stru == m) & (ord_ != 0) & (ax >= 25)
    p = np.where(stark, np.where(ord_ > 0, 0, 2), p)
    spanne = np.maximum.reduce([e[20], e[50], e[100]]) - np.minimum.reduce([e[20], e[50], e[100]])
    p = np.where((ax < 20) & (spanne < a), 4, p)
    ueber = b.c > e[200]
    gekreuzt = I.kuerzlich(np.r_[False, ueber[1:] != ueber[:-1]], 10)
    p = np.where(gekreuzt & np.where(ueber, (m > 0) & (r > 50) & (e[50] < e[200]), (m < 0) & (r < 50) & (e[50] > e[200])), 5, p)
    p[np.isnan(e[200]) | np.isnan(ax)] = -1
    vol = I.rang(a / b.c, 540)                       # Vergleich mit den letzten 90 Tagen
    bb = I.rang(I.std(b.c, 20) / I.sma(b.c, 20), 540)
    return p, np.where(vol > 0.9, 1, np.where(bb < 0.1, -1, 0))


def _bei(t, x, zeit, alt=3600, reserve=300):
    """Letzter Wert von x mit Zeitstempel <= zeit - reserve; zu alte Werte werden nan."""
    i = np.searchsorted(t, zeit - reserve, side="right") - 1
    out = np.where(i >= 0, x[np.maximum(i, 0)], np.nan)
    return np.where((i >= 0) & (zeit - t[np.maximum(i, 0)] <= alt + reserve), out, np.nan)


def _datei(name):
    p = os.path.join(E.ORDNER, name)
    return np.load(p) if os.path.exists(p) else None


def _summe(t, x, zeit, dauer):
    """Summe von x ueber fertige 15-Min-Kerzen der letzten 'dauer' Sekunden; nan bei Luecken."""
    s = np.r_[0, np.cumsum(x)]
    b, a = np.searchsorted(t, zeit), np.searchsorted(t, zeit - dauer)
    return np.where(b - a == dauer // 900, s[b] - s[a], np.nan)


_cache = {}


def _markt(coin):
    if coin not in _cache:
        b, ft, fr = E.load(coin)
        _cache[coin] = b, ft, fr, E.resample(b, 4), E.resample(b, 24)
    return _cache[coin]


def rendite(coin, zeit, tage):
    b = _markt(coin)[0]
    i, j = np.searchsorted(b.ende, zeit, side="right") - 1, np.searchsorted(b.ende, zeit - tage * 86400, side="right") - 1
    return np.where(j > 0, b.c[i] / b.c[np.maximum(j, 0)] - 1, np.nan)


def merkmale(coin, zeit, side, entry):
    """dict Merkmal -> Array. Vorzeichen immer aus Sicht des Trades: positiv = spricht dafuer."""
    zeit = zeit.astype(np.int64)
    b, ft, fr, h4, d1 = _markt(coin)
    p, v = regime(h4)
    i = E.last_closed(h4, zeit)
    j = E.last_closed(d1, zeit)
    a = I.atr(h4)[i]
    M = {"phase": p[i], "volatilitaet": v[i], "ADX": I.adx(h4)[i]}
    macd = I.ema(h4.c, 12) - I.ema(h4.c, 26)
    M["MACD-Schub"] = (macd - I.ema(np.nan_to_num(macd), 9))[i] / a * side
    M["RSI"] = (I.rsi(h4.c)[i] - 50) * side
    M["Volumen"] = (h4.v / I.vor(I.sma(h4.v, 30)))[i]
    M["nicht gestreckt"] = -(entry - I.ema(h4.c, 20)[i]) / a * side
    M["Tagestrend"] = (d1.c / I.ema(d1.c, 50) - 1)[j] * side
    btc = _markt("BTC")
    q = E.last_closed(btc[3], zeit)
    if coin != "BTC":
        M["BTC-Trend 4 Std."] = (btc[3].c / I.ema(btc[3].c, 200) - 1)[q] * side
        M["BTC-Rendite 24 Std."] = rendite("BTC", zeit, 1) * side
        lr = [np.diff(np.log(x[3].c), prepend=np.nan) for x in (btc, _markt(coin))]
        gem, x1, x2 = np.intersect1d(btc[3].t, h4.t, return_indices=True)
        u, w = lr[0][x1], lr[1][x2]
        n = 180
        k = (I.sma(np.nan_to_num(u * w), n) - I.sma(np.nan_to_num(u), n) * I.sma(np.nan_to_num(w), n)) / (I.std(np.nan_to_num(u), n) * I.std(np.nan_to_num(w), n))
        M["wenig Korrelation zu BTC"] = -k[np.searchsorted(gem + h4.sek, zeit, side="right") - 1]
        dom = _datei("btcdom.npz")
        if dom is not None:                          # faellt die BTC-Dominanz, hilft das Alt-Longs
            t, c = dom["t"].astype(np.int64) + 3600, dom["c"]
            M["BTC-Dominanz 7 Tage"] = -(_bei(t, c, zeit, 7200) / _bei(t, c, zeit - 7 * 86400, 7200) - 1) * side
    alle = np.array([rendite(c, zeit, 30) for c in E.KERN + E.GEGENPROBE])
    M["Relative Stärke 30 Tage"] = (rendite(coin, zeit, 30) - np.nanmedian(alle, 0)) * side
    M["CVD Spot 4 Std."] = (2 * _summe(b.t, b.b, zeit, 14400) / _summe(b.t, b.v, zeit, 14400) - 1) * side
    k = np.searchsorted(ft, zeit, side="right") - 1
    M["Funding günstig"] = np.where((k >= 8) & (zeit - ft[np.maximum(k, 0)] < 9 * 3600),
                                    -np.array([fr[max(x - 8, 0):x + 1].mean() if x >= 8 else np.nan for x in k]), np.nan) * side
    d = _datei(f"deriv_{coin}.npz")
    if d is not None:
        t = d["t"]
        M["Open Interest 24 Std. steigt"] = _bei(t, d["oi"], zeit) / _bei(t, d["oi"], zeit - 86400) - 1
        M["gegen Long/Short-Masse"] = -np.log(np.maximum(_bei(t, d["ls"], zeit), 1e-6)) * side
        z = d["ft"].astype(np.int64)
        fv = _summe(z, d["fv"], zeit, 14400)
        M["CVD Futures 4 Std."] = (2 * _summe(z, d["fb"], zeit, 14400) / fv - 1) * side
        M["Futures- gegen Spot-Volumen"] = np.log(fv / _summe(b.t, b.v, zeit, 14400))
    d = _datei("depth.npz")
    if d is not None and coin + "t" in d:
        t, x, y = d[coin + "t"], d[coin + "b"], d[coin + "a"]
        M["Orderbuch 1 %"] = (_bei(t + 900, x, zeit, 1800, 0) / _bei(t + 900, y, zeit, 1800, 0) - 1) * side
    return M
