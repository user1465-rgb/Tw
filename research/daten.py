"""Laedt alle Forschungsdaten aus dem freien Binance-Archiv nach engine.ORDNER (ca. 250 MB, 15 Min; Orderbuch wird nur zusammengefasst).

Aufruf: python research/daten.py [--ohne-orderbuch]     Vorhandene Dateien werden uebersprungen.
"""
import concurrent.futures as cf
import datetime as dt
import glob
import io
import os
import sys
import urllib.error
import urllib.request

import numpy as np

import engine as E

ARCHIV = "https://s3-ap-northeast-1.amazonaws.com/data.binance.vision/data/"
HEUTE = dt.date.today()


def holen(pfad):
    """Inhalt oder None, wenn es die Datei nicht gibt."""
    for versuch in range(3):
        try:
            return urllib.request.urlopen(ARCHIV + pfad, timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
        except OSError:
            pass
    raise RuntimeError(f"nicht ladbar: {pfad}")


def speichern(a):
    pfad, ordner = a
    ziel = os.path.join(E.ORDNER, ordner, os.path.basename(pfad))
    if not os.path.exists(ziel):
        b = holen(pfad)
        if b:
            with open(ziel, "wb") as f:
                f.write(b)


def monate(ab):
    return [f"{j}-{m:02d}" for j in range(ab, HEUTE.year + 1) for m in range(1, 13) if (j, m) < (HEUTE.year, HEUTE.month)]


def tage(ab):
    return [ab + dt.timedelta(i) for i in range((HEUTE - ab).days)]


def _tiefe(a):
    """Orderbuch bis 1 % vom Kurs, Mittel je 15 Minuten: Zeit, Kaufseite, Verkaufsseite."""
    coin, tag = a
    b = holen(f"futures/um/daily/bookDepth/{coin}USDT/{coin}USDT-bookDepth-{tag}.zip")
    if not b:
        return None
    t, p, v = [], [], []
    for r in E.zeilen(io.BytesIO(b)):
        if r[1] in ("-1", "1", "-1.00", "1.00"):
            t.append(r[0])
            p.append(float(r[1]))
            v.append(float(r[3]))
    t, p, v = np.array(t, "datetime64[s]").astype(np.int64) // 900 * 900, np.array(p), np.array(v)
    z = np.unique(t)
    k = np.searchsorted(z, t)
    s = [np.bincount(k[m], v[m], len(z)) / np.maximum(np.bincount(k[m], minlength=len(z)), 1) for m in (p < 0, p > 0)]
    return coin, z, *s


def derivate(coin):
    t, w = [], []
    for p in sorted(glob.glob(os.path.join(E.ORDNER, "metr", f"{coin}USDT-*.zip"))):
        for r in E.zeilen(p):
            if r[2]:
                t.append(r[0])
                w.append([float(r[i] or "nan") for i in (2, 6, 7)])
    t, w = np.array(t, "datetime64[s]").astype(np.int64), np.array(w)
    o = np.argsort(t, kind="stable")
    f = np.array(sorted((E.sekunden(r[0]), float(r[5]), float(r[9]))
                        for p in glob.glob(os.path.join(E.ORDNER, "fut", f"{coin}USDT-15m-*.zip")) for r in E.zeilen(p)))
    np.savez(os.path.join(E.ORDNER, f"deriv_{coin}.npz"), t=t[o], oi=w[o, 0], ls=w[o, 1], tk=w[o, 2], ft=f[:, 0], fv=f[:, 1], fb=f[:, 2])


def main():
    for o in ("raw", "fund", "metr", "fut"):
        os.makedirs(os.path.join(E.ORDNER, o), exist_ok=True)
    J = []
    for c in E.KERN + E.GEGENPROBE + E.UNGESEHEN:
        J += [(f"spot/monthly/klines/{c}USDT/15m/{c}USDT-15m-{m}.zip", "raw") for m in monate(2017)]
        J += [(f"spot/daily/klines/{c}USDT/15m/{c}USDT-15m-{d}.zip", "raw") for d in tage(HEUTE.replace(day=1))]
        J += [(f"futures/um/monthly/fundingRate/{c}USDT/{c}USDT-fundingRate-{m}.zip", "fund") for m in monate(2020)]
    for c in E.KERN:
        J += [(f"futures/um/daily/metrics/{c}USDT/{c}USDT-metrics-{d}.zip", "metr") for d in tage(dt.date(2020, 9, 1))]
        J += [(f"futures/um/monthly/klines/{c}USDT/15m/{c}USDT-15m-{m}.zip", "fut") for m in monate(2020)]
    J += [(f"futures/um/monthly/klines/BTCDOMUSDT/1h/BTCDOMUSDT-1h-{m}.zip", "fut") for m in monate(2021)]
    with cf.ThreadPoolExecutor(32) as ex:
        list(ex.map(speichern, J))
    for c in E.KERN + E.GEGENPROBE + E.UNGESEHEN:                  # Zwischenspeicher erneuern
        if os.path.exists(p := os.path.join(E.ORDNER, f"{c}.npz")):
            os.remove(p)
        E.load(c)
    for c in E.KERN:
        derivate(c)
    d = np.array(sorted((E.sekunden(r[0]), float(r[4])) for p in glob.glob(os.path.join(E.ORDNER, "fut", "BTCDOM*.zip")) for r in E.zeilen(p)))
    np.savez(os.path.join(E.ORDNER, "btcdom.npz"), t=d[:, 0], c=d[:, 1])
    if "--ohne-orderbuch" not in sys.argv:
        with cf.ProcessPoolExecutor(8) as ex:
            t = [x for x in ex.map(_tiefe, [(c, d) for d in tage(dt.date(2023, 1, 1)) for c in E.KERN], chunksize=8) if x]
        np.savez(os.path.join(E.ORDNER, "depth.npz"), **{c + n: np.concatenate([x[i] for x in t if x[0] == c]) for c in E.KERN for i, n in ((1, "t"), (2, "b"), (3, "a"))})


if __name__ == "__main__":
    main()
