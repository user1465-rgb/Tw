"""Kursdaten holen: Coinbase (Krypto), Twelve Data oder Yahoo (QQQ/SPY)."""
import json
import os
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

NY = ZoneInfo("America/New_York")

UA = {"User-Agent": "Mozilla/5.0 (signal-bot)", "Accept": "application/json"}


def _get(url, params=None, tries=4):
    if params:
        url += "?" + urllib.parse.urlencode(params)
    last = None
    for k in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.loads(r.read().decode())
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(2 * (k + 1))
    raise RuntimeError(f"Abruf fehlgeschlagen: {url.split('?')[0]}: {last}")


def coinbase(product, days=None, pages=3, gran=900):
    """Kerzen von Coinbase Exchange (oeffentlich, ohne Key)."""
    end = int(time.time()) // gran * gran
    span = 300 * gran
    n = pages if days is None else int(days * 86400 / span) + 1
    rows = {}
    for _ in range(n):
        start = end - span
        data = _get(f"https://api.exchange.coinbase.com/products/{product}/candles", {
            "granularity": gran,
            "start": datetime.fromtimestamp(start, tz=timezone.utc).isoformat(),
            "end": datetime.fromtimestamp(end, tz=timezone.utc).isoformat(),
        })
        for t, lo, hi, op, cl, vol in data:
            rows[int(t)] = dict(t=int(t), o=float(op), h=float(hi), l=float(lo), c=float(cl), v=float(vol))
        end = start
        time.sleep(0.25)
    return [rows[k] for k in sorted(rows)]


_last_td = [0.0]


def twelvedata(symbol, key, size=2000):
    wait = 8.5 - (time.time() - _last_td[0])   # Gratis-Plan: max. 8 Abrufe pro Minute
    if wait > 0:
        time.sleep(wait)
    _last_td[0] = time.time()
    data = _get("https://api.twelvedata.com/time_series", {
        "symbol": symbol, "interval": "15min", "outputsize": size, "timezone": "UTC", "apikey": key,
    })
    if data.get("status") != "ok":
        raise RuntimeError(f"Twelve Data Fehler fuer {symbol}: {data.get('message')}")
    out = []
    for r in reversed(data["values"]):
        t = int(datetime.strptime(r["datetime"], "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone.utc).timestamp())
        out.append(dict(t=t, o=float(r["open"]), h=float(r["high"]), l=float(r["low"]),
                        c=float(r["close"]), v=float(r.get("volume") or 0)))
    return out


def yahoo(symbol, rng="60d"):
    data = _get(f"https://query1.finance.yahoo.com/v8/finance/chart/{symbol}",
                {"interval": "15m", "range": rng, "includePrePost": "false"})
    res = data["chart"]["result"][0]
    q = res["indicators"]["quote"][0]
    out = []
    for i, t in enumerate(res["timestamp"]):
        if None in (q["open"][i], q["high"][i], q["low"][i], q["close"][i]):
            continue
        out.append(dict(t=int(t), o=q["open"][i], h=q["high"][i], l=q["low"][i], c=q["close"][i],
                        v=q["volume"][i] or 0))
    return out


def stock(symbol, rng="60d"):
    key = os.environ.get("TWELVEDATA_API_KEY", "").strip()
    if key:
        try:
            return twelvedata(symbol, key)
        except Exception as e:  # noqa: BLE001
            print(f"Twelve Data nicht verfuegbar ({e}), nehme Yahoo")
    return yahoo(symbol, rng)


def closed_only(bars, gran=900, now=None):
    now = now or time.time()
    return [b for b in bars if b["t"] + gran <= now]


def resample(bars, kind, minutes, von=15):
    """Kerzen von je "von" Minuten zu groesseren Kerzen zusammenfassen (z. B. 60 Min).

    Aktien: Stunden beginnen um :30 (US-Boerse oeffnet 9:30). Unvollstaendige letzte Gruppe wird verworfen.
    """
    if minutes == von:
        return bars
    size = minutes * 60
    off = 1800 if kind == "stock" else 0
    groups = {}
    for b in bars:
        groups.setdefault((b["t"] - off) // size, []).append(b)
    out = []
    keys = sorted(groups)
    for k in keys:
        g = groups[k]
        last_of_day = kind == "stock" and datetime.fromtimestamp(g[-1]["t"] + 900, tz=timezone.utc).astimezone(NY).hour >= 16
        if len(g) < minutes // von and not (last_of_day and len(g) >= 2) and k == keys[-1]:
            continue
        out.append(dict(t=g[0]["t"], o=g[0]["o"], h=max(x["h"] for x in g), l=min(x["l"] for x in g),
                        c=g[-1]["c"], v=sum(x["v"] for x in g)))
    return out
