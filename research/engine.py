"""Schnelles Testsystem fuer neue Strategien (nur Forschung, der Live-Bot benutzt es nicht).

Grundregeln gegen Selbstbetrug:
- Ein Signal kennt nur fertige Kerzen. Eingestiegen wird zum Eroeffnungskurs der naechsten 15-Min-Kerze.
- Beruehrt eine 15-Min-Kerze Stop und Ziel, zaehlt der Stop. Oeffnet sie jenseits des Stops, gilt der Eroeffnungskurs.
- Nachgezogene Stops benutzen nur Hochs und Tiefs frueherer Kerzen.
- Kosten: config.KOSTEN_FUTURES bzw. KOSTEN_SPOT in % (hin und zurueck) plus echtes Funding.
"""
import csv
import glob
import io
import os
import sys
import zipfile
from dataclasses import dataclass
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

import numpy as np
from numba import njit

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "bot"))
import config as C  # noqa: E402

M15 = 900
ORDNER = os.environ.get("TW_KURSE", os.path.join(os.path.expanduser("~"), ".cache", "tw-kurse"))
KERN = ("BTC", "ETH", "SOL")
GEGENPROBE = ("XRP", "BNB", "DOGE", "LINK", "AVAX", "ADA", "LTC")
UNGESEHEN = ("BCH", "DOT", "ATOM", "TRX", "ETC", "XLM", "UNI", "NEAR", "AAVE", "FIL", "NEO",      # nur zur Pruefung der Swing-Suche
             "EOS", "WAVES", "MATIC", "LUNA", "FTT")                                               # auch gescheiterte und umbenannte Coins


@dataclass
class Bars:
    t: np.ndarray                          # Beginn der Kerze, Unix-Sekunden
    o: np.ndarray
    h: np.ndarray
    l: np.ndarray
    c: np.ndarray
    v: np.ndarray
    b: np.ndarray                          # davon aggressive Kaeufe
    sek: int

    @property
    def ende(self):
        return self.t + self.sek


def zeilen(datei):
    """Zeilen einer gezippten Archiv-CSV ohne Kopfzeile."""
    with zipfile.ZipFile(datei) as z, z.open(z.namelist()[0]) as f:
        for r in csv.reader(io.TextIOWrapper(f)):
            if r and r[0][:1].isdigit():
                yield r


def sekunden(x):
    """Zeitstempel in Milli- oder (seit 2025) Mikrosekunden -> Sekunden."""
    x = int(x)
    return x // 1_000_000 if x > 10 ** 14 else x // 1000


def load(coin):
    """15-Min-Kerzen und Funding. Zwischenspeicher als .npz neben den Rohdaten."""
    npz = os.path.join(ORDNER, f"{coin}.npz")
    if os.path.exists(npz):
        d = np.load(npz)
        return Bars(*(d[k] for k in "tohlcvb"), M15), d["ft"], d["fr"]
    rows = {}
    for p in glob.glob(os.path.join(ORDNER, "raw", f"{coin}USDT-15m-*.zip")):
        for r in zeilen(p):
            rows[sekunden(r[0])] = [float(x) for x in r[1:6]] + [float(r[9])]
    t = np.array(sorted(rows))
    a = np.array([rows[x] for x in t])
    f = sorted((sekunden(r[0]), float(r[2])) for p in glob.glob(os.path.join(ORDNER, "fund", f"{coin}USDT-*.zip")) for r in zeilen(p))
    ft, fr = np.array([x[0] for x in f]), np.array([x[1] for x in f])
    np.savez(npz, t=t, o=a[:, 0], h=a[:, 1], l=a[:, 2], c=a[:, 3], v=a[:, 4], b=a[:, 5], ft=ft, fr=fr)
    return load(coin)


def resample(b, stunden):
    """Fertige Kerzen im UTC-Raster; unvollstaendige werden verworfen."""
    sek = int(stunden * 3600)
    g = b.t // sek
    start = np.flatnonzero(np.r_[True, g[1:] != g[:-1]])
    n = np.diff(np.r_[start, len(g)])
    ende = start + n - 1
    voll = n == sek // b.sek
    return Bars(g[start][voll] * sek, b.o[start][voll], np.maximum.reduceat(b.h, start)[voll], np.minimum.reduceat(b.l, start)[voll],
                b.c[ende][voll], np.add.reduceat(b.v, start)[voll], np.add.reduceat(b.b, start)[voll], sek)


def last_closed(high, zeit):
    """Index der letzten Kerze in 'high', die zum Zeitpunkt 'zeit' schon fertig war (-1 = keine)."""
    return np.searchsorted(high.ende, zeit, side="right") - 1


def quiet(ts):
    """Ruhezeit des Live-Bots (Zuerich) fuer viele Zeitpunkte. Umrechnung je Stunde, darum schnell."""
    zone, cache, out = ZoneInfo(C.TIMEZONE), {}, np.empty(len(ts), bool)
    for i, x in enumerate(ts):
        k = int(x) // 86400
        if k not in cache:                 # Zeitumstellung liegt nachts um 1 UTC, also in der Ruhezeit
            cache[k] = int(datetime.fromtimestamp(k * 86400 + 43200, timezone.utc).astimezone(zone).utcoffset().total_seconds())
        m = (int(x) + cache[k]) % 86400 // 60
        out[i] = m >= C.QUIET_START_HOUR * 60 + C.QUIET_START_MIN or m < C.QUIET_END_HOUR * 60
    return out


# ---------- Trades ----------
@njit(cache=True)
def _walk(o, h, l, c, i0, side, entry, sl, tp, teil, trail, trail_ab, be, nmax, zieh):
    """Ein Trade ab Kerze i0. Rueckgabe: letzte Kerze, Erloes je Einheit (gewichtet), Grund.

    teil: Kursziel fuer die halbe Position (0 = keins). trail: Abstand des nachgezogenen Stops (0 = keiner),
    aktiv ab Kurs trail_ab. be: Stop nach dem Teilgewinn auf den Einstieg.
    zieh: je Kerze, ob der Stop an ihrem Ende nachgezogen werden darf (siehe trades).
    """
    stop, best, rest, erl, aktiv = sl, entry, 1.0, 0.0, trail_ab == 0
    n = len(o)
    for i in range(i0, min(i0 + nmax, n)):
        if (l[i] <= stop) if side > 0 else (h[i] >= stop):
            f = min(o[i], stop) if side > 0 else max(o[i], stop)
            return i, erl + rest * f, 1
        if teil > 0 and rest == 1.0 and ((h[i] >= teil) if side > 0 else (l[i] <= teil)):
            erl, rest = 0.5 * teil, 0.5
            if be:
                stop = max(stop, entry) if side > 0 else min(stop, entry)
        if tp > 0 and ((h[i] >= tp) if side > 0 else (l[i] <= tp)):
            return i, erl + rest * tp, 2
        best = max(best, h[i]) if side > 0 else min(best, l[i])
        if not aktiv and ((best >= trail_ab) if side > 0 else (best <= trail_ab)):
            aktiv = True
        if trail > 0 and aktiv and zieh[i]:
            stop = max(stop, best - trail) if side > 0 else min(stop, best + trail)
    i = min(i0 + nmax, n) - 1
    return i, erl + rest * c[i], 3 if i0 + nmax <= n else 0


@njit(cache=True)
def _run(t, o, h, l, c, ft, fr, start, side, atr, struktur, mitte, ex, max_sek, zieh):
    """Signale nacheinander abarbeiten, hoechstens ein offener Trade. ex = Ausstiegsmodell (siehe EXITS)."""
    sl_atr, tp_r, teil_r, trail_atr, trail_r, mit_struktur, mit_mitte = ex
    n = len(start)
    out = np.empty((n, 10))
    k, frei = 0, 0
    nmax = max_sek // 900
    for j in range(n):
        i0 = start[j]
        if i0 < frei or i0 >= len(o) or not atr[j] > 0:
            continue
        s, e, a = side[j], o[i0], atr[j]
        d = sl_atr * a
        if mit_struktur > 0 and struktur[j] > 0:
            d = min(max((e - struktur[j]) * s + 0.25 * a, 0.75 * a), 4 * a)
        sl = e - s * d
        tp = e + s * tp_r * d if tp_r > 0 else 0.0
        if mit_mitte > 0:
            tp = mitte[j]
            if not (tp - e) * s >= 0.5 * d:                 # zu wenig Platz bis zum Ziel
                continue
        i, x, grund = _walk(o, h, l, c, i0, s, e, sl, tp, e + s * teil_r * d if teil_r > 0 else 0.0,
                            trail_atr * a, e + s * trail_r * d if trail_r > 0 else 0.0, True, nmax, zieh)
        if grund == 0:
            break
        a0, a1 = np.searchsorted(ft, t[i0]), np.searchsorted(ft, t[i] + 1)
        fund = 0.0
        if a1 > a0:
            fund = s * fr[a0:a1].sum()
        elif len(ft) == 0 or t[i0] < ft[0]:                 # vor Beginn der Funding-Daten: vorsichtig 0.01 % je 8 Std.
            fund = 0.0001 * ((t[i] + 900) // 28800 - t[i0] // 28800)
        out[k] = np.array([float(t[i0]), float(t[i] + 900), float(s), e, x, d, (x - e) * s / d, fund * e / d, float(grund), float(j)])
        k += 1
        frei = i + 1
    return out[:k]


#            Stop ATR, Ziel R, Teil R, Trail ATR, Trail ab R, Struktur-Stop, Ziel Mitte
EXITS = {
    "heute 2:1": (2.0, 0.5, 0, 0, 0, 0, 0),
    "A 1:1.5": (1.0, 1.5, 0, 0, 0, 0, 0),
    "B 1.5:2": (1.5, 2 / 1.5, 0, 0, 0, 0, 0),
    "C 2:3": (2.0, 1.5, 0, 0, 0, 0, 0),
    "D Struktur, dynamisch": (2.0, 0, 0, 3.0, 1.0, 1, 0),
    "E Teil 1R, Rest Trail": (2.0, 0, 1.0, 3.0, 1.0, 0, 0),
    "F Trail 3 ATR": (2.0, 0, 0, 3.0, 0, 0, 0),
}
EXIT_MITTE = {"G Struktur, Ziel Mitte": (1.5, 0, 0, 0, 0, 1, 1)}


def trades(b, fund, sig, ex, max_h, ruhe=True, takt=0, warten=0, von_hand=False):
    """sig: dict mit zeit (Kerzenschluss), side, atr, struktur, mitte (Arrays gleicher Laenge, nach Zeit sortiert).

    takt: Stop nur alle so viele Sekunden nachziehen (Kerzenschluss der Zeitebene), 0 = alle 15 Minuten.
    warten: Sekunden zwischen Meldung und Einstieg (Handel von Hand).
    von_hand: Stop in der Ruhezeit nicht nachziehen, sondern erst um 07:00."""
    zieh = (b.ende % takt == 0) if takt else np.ones(len(b.t), bool)
    if von_hand:
        q = quiet(b.ende)
        zieh = (zieh & ~q) | (~q & np.r_[False, q[:-1]])
    ok = ~quiet(sig["zeit"]) if ruhe else np.ones(len(sig["zeit"]), bool)
    ok &= np.isfinite(sig["atr"])
    z = sig["zeit"][ok] + warten
    i0 = np.searchsorted(b.t, z)
    da = (i0 < len(b.t)) & (b.t[np.minimum(i0, len(b.t) - 1)] - z < 3600)       # nach einer Datenluecke kein Einstieg
    idx = np.flatnonzero(ok)[da]
    leer = np.zeros(len(idx))
    r = _run(b.t, b.o, b.h, b.l, b.c, *fund, i0[da], sig["side"][idx].astype(np.int64), sig["atr"][idx],
             np.nan_to_num(sig["struktur"][idx]) if "struktur" in sig else leer,
             np.nan_to_num(sig["mitte"][idx]) if "mitte" in sig else leer,
             tuple(float(x) for x in ex), int(max_h * 3600), zieh)
    r[:, 9] = idx[r[:, 9].astype(int)] if len(r) else r[:, 9]                    # Zeiger auf das Signal
    return r


SP = dict(start=0, ende=1, side=2, entry=3, exit=4, risk=5, brutto=6, funding=7, grund=8, sig=9)


def netto(r, kosten=None, spot=False):
    """Ergebnis je Trade in R nach Kosten. kosten in % vom Positionswert, hin und zurueck."""
    if kosten is None:
        kosten = C.KOSTEN_SPOT if spot else C.KOSTEN_FUTURES
    return r[:, 6] - kosten / 100 * r[:, 3] / r[:, 5] - (0 if spot else r[:, 7])


# ---------- Statistik ----------
def bootstrap(start, x, runs=2000, seed=1, stufen=(2.5, 97.5)):
    """Unsicherheit des Mittelwerts, gezogen werden ganze Wochen (Coins laufen gleichzeitig)."""
    if len(x) < 2:
        return tuple(np.nan for _ in stufen)
    w = (start // (7 * 86400)).astype(np.int64)
    w -= w.min()
    s, n = np.bincount(w, x), np.bincount(w)
    s, n = s[n > 0], n[n > 0]
    z = np.random.default_rng(seed).integers(0, len(s), (runs, len(s)))
    m = s[z].sum(1) / n[z].sum(1)
    return tuple(np.percentile(m, stufen))


def jahr(ts):
    return ts.astype("datetime64[s]").astype("datetime64[Y]").astype(int) + 1970


def kennzahlen(r, x, konto_risiko=0.01):
    """r: Trades (sortiert egal), x: netto in R. Rueckgang auf ein Konto ohne Zinseszins mit 1 % Risiko je Trade."""
    if not len(x):
        return dict(n=0)
    o = np.argsort(r[:, 1])
    tag = (r[o, 1] // 86400).astype(np.int64)
    p = np.bincount(tag - tag[0], x[o]) * konto_risiko
    eq = 1 + np.cumsum(p)
    hoch = np.maximum.accumulate(np.r_[1, eq])[1:]
    sd, down = p.std(), np.sqrt((np.minimum(p, 0) ** 2).mean())
    g, v = x[x > 0], x[x <= 0]
    dd_abs = (hoch - eq).max()
    return dict(n=len(x), treffer=100 * (x > 0).mean(), r=x.mean(), summe=x.sum(), pf=g.sum() / -v.sum() if v.sum() else np.inf,
                dd=100 * (1 - eq / hoch).max(), gewinn=g.mean() if len(g) else 0, verlust=v.mean() if len(v) else 0,
                sharpe=p.mean() / sd * 365 ** 0.5 if sd else 0, sortino=p.mean() / down * 365 ** 0.5 if down else 0,
                calmar=p.mean() * 365 / dd_abs if dd_abs else 0, brutto=r[:, 6].mean())


def t_wert(start, x):
    """Mittelwert durch Standardfehler, auf Wochensummen gerechnet."""
    if len(x) < 30:
        return -9.0
    w = (start // (7 * 86400)).astype(np.int64)
    w -= w.min()
    s, n = np.bincount(w, x), np.bincount(w)
    s, n = s[n > 0], n[n > 0]
    m = s.sum() / n.sum()
    e = np.sqrt(((s - m * n) ** 2).sum()) / n.sum()
    return m / e if e else 0.0
