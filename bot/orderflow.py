"""Orderflow fuer Krypto (Kraken Futures, gratis, ohne Key) - nur zur Info.

Im Backtest (2 Jahre, nach Gebuehren) hat kein Orderflow-Filter die Signale
in beiden Testzeitraeumen verbessert. Darum filtert der Bot damit NICHT,
sondern zeigt die Werte nur an und speichert sie pro Trade in der Trefferliste.
Faellt die Quelle aus, kommen die Signale trotzdem (Rueckgabe None).
"""
import time

import data

BASE = "https://futures.kraken.com/api/charts/v1/analytics"
SYMBOL = {"BTC-USD": "PF_XBTUSD", "ETH-USD": "PF_ETHUSD", "SOL-USD": "PF_SOLUSD",
          "LTC-USD": "PF_LTCUSD", "ADA-USD": "PF_ADAUSD"}


def _series(sym, typ, now):
    d = data._get(f"{BASE}/{sym}/{typ}", {"since": now - 6 * 3600, "to": now, "interval": 900}, tries=2)
    r = d["result"]
    out = []
    for t, v in zip(r["timestamp"], r["data"]):
        t = int(t if t < 1e11 else t / 1000)
        if t + 900 <= now:  # nur fertige 15-Min-Abschnitte
            out.append((t, float(v[3] if isinstance(v, list) else v)))
    return out


def fetch(product, now=None):
    """Kennzahlen der letzten Stunden oder None, wenn nicht abrufbar."""
    sym = SYMBOL.get(product)
    if not sym:
        return None
    now = int(now or time.time())
    try:
        ad = _series(sym, "aggressor-differential", now)
        tv = dict(_series(sym, "trade-volume", now))
        oi = _series(sym, "open-interest", now)
        ls = _series(sym, "long-short-ratio", now)
        if len(ad) < 16 or len(oi) < 17 or not ls:
            return None
        f = {}
        for n, k in ((4, "d1h"), (16, "d4h")):
            last = ad[-n:]
            vol = sum(tv.get(t, 0) for t, _ in last)
            f[k] = sum(v for _, v in last) / vol * 100 if vol else 0.0
        f["oi4h"] = (oi[-1][1] / oi[-17][1] - 1) * 100 if oi[-17][1] else 0.0
        f["ls"] = ls[-1][1]
        return f
    except Exception as e:  # noqa: BLE001
        print(f"Orderflow {product}: {e}")
        return None


def verdict(f, side):
    want = 1 if side == "LONG" else -1
    pro = sum(1 for k in ("d1h", "d4h") if f[k] * want >= 3)
    contra = sum(1 for k in ("d1h", "d4h") if f[k] * want <= -3)
    if pro and not contra:
        return "passt"
    if contra and not pro:
        return "dagegen"
    return "gemischt" if pro else "neutral"


def _druck(x):
    if abs(x) < 3:
        return f"ausgeglichen ({x:+.0f} %)"
    return f"{'Käufer' if x > 0 else 'Verkäufer'} überwiegen ({x:+.0f} %)"


def lines(f, side):
    if not f:
        return ["📊 Orderflow: gerade nicht abrufbar (Signal gilt trotzdem)."]
    v = verdict(f, side)
    fazit = {"passt": "passt zum Signal", "gemischt": "gemischt", "dagegen": "spricht eher gegen das Signal",
             "neutral": "neutral"}[v]
    oi = "neues Geld kommt rein" if f["oi4h"] > 0.3 else ("Positionen werden geschlossen" if f["oi4h"] < -0.3 else "kaum Veränderung")
    lsw = "mehr Long-Konten" if f["ls"] > 1.05 else ("mehr Short-Konten" if f["ls"] < 0.95 else "ausgeglichen")
    return [
        "📊 Orderflow (Kraken Futures, nur zur Info):",
        f"• Kaufdruck letzte 1 Std.: {_druck(f['d1h'])}",
        f"• Kaufdruck letzte 4 Std.: {_druck(f['d4h'])}",
        f"• Offene Positionen 4 Std.: {f['oi4h']:+.1f} % ({oi})",
        f"• Long/Short-Verhältnis: {f['ls']:.2f} ({lsw})",
        f"→ Orderflow {fazit}. Der Bot filtert damit nicht (im Test kein Vorteil).",
    ]


def short(f, side):
    """Kurzform fuer die Trefferliste."""
    if not f:
        return ""
    return (f"{verdict(f, side)}; Druck1h {f['d1h']:+.0f}%; Druck4h {f['d4h']:+.0f}%; "
            f"OI4h {f['oi4h']:+.1f}%; LS {f['ls']:.2f}")
