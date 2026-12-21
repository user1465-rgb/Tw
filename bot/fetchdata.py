"""Lange Kursdaten fuer die Forschung holen und als data/*.json.gz speichern."""
import gzip
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(__file__))
import data  # noqa: E402

os.makedirs("data", exist_ok=True)


def save(name, bars):
    with gzip.open(f"data/{name}.json.gz", "wt") as f:
        json.dump(bars, f, separators=(",", ":"))
    print(name, len(bars))


def yahoo(sym, interval, rng):
    d = data._get(f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}",
                  {"interval": interval, "range": rng, "includePrePost": "false"})
    res = d["chart"]["result"][0]
    q = res["indicators"]["quote"][0]
    out = []
    for i, t in enumerate(res.get("timestamp") or []):
        if None in (q["open"][i], q["high"][i], q["low"][i], q["close"][i]):
            continue
        out.append(dict(t=int(t), o=q["open"][i], h=q["high"][i], l=q["low"][i], c=q["close"][i], v=q["volume"][i] or 0))
    return out


for prod in ("BTC-USD", "ETH-USD", "SOL-USD"):
    save(f"c15_{prod}", data.closed_only(data.coinbase(prod, days=730)))

STOCKS = ["QQQ", "SPY", "DIA", "IWM", "NVDA", "AMD", "META", "GOOGL", "AMZN", "TSLA", "MSFT", "AAPL"]
for s in STOCKS:
    for iv, rng, tag in (("60m", "730d", "h1"), ("15m", "60d", "m15"), ("5m", "60d", "m5"), ("1d", "10y", "d1")):
        try:
            save(f"{tag}_{s}", yahoo(s, iv, rng))
        except Exception as e:  # noqa: BLE001
            print(s, iv, e)
        time.sleep(0.5)
for s in ("^VIX",):
    save("d1_VIX", yahoo(s, "1d", "10y"))
