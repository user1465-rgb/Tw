import json, os, sys, time, gzip
sys.path.insert(0, os.path.dirname(__file__))
import data
os.makedirs("data", exist_ok=True)
B = "https://futures.kraken.com/api/charts/v1/analytics"
out = []
now = int(time.time())
for sym in ("PF_XBTUSD",):
    for typ in ("cvd", "aggressor-differential", "open-interest", "funding", "liquidation-volume", "long-short-ratio", "trade-volume", "orderbook"):
        for iv in (900, 3600):
            try:
                d = data._get(f"{B}/{sym}/{typ}", {"since": now - 3 * 86400, "to": now, "interval": iv}, tries=1)
                out.append(f"## {sym} {typ} {iv}\n" + json.dumps(d)[:700])
            except Exception as e:
                out.append(f"## {sym} {typ} {iv} FEHLER {e}")
# Historie: wie weit zurueck?
for back in (30, 180, 400, 800):
    try:
        d = data._get(f"{B}/PF_XBTUSD/cvd", {"since": now - back * 86400, "to": now - back * 86400 + 86400, "interval": 3600}, tries=1)
        out.append(f"## Historie cvd vor {back} Tagen: " + json.dumps(d)[:300])
    except Exception as e:
        out.append(f"## Historie vor {back} Tagen FEHLER {e}")
open("data/probe.md", "w").write("\n\n".join(out))
print("\n\n".join(out))
