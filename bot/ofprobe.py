import json, os, sys, time, gzip
sys.path.insert(0, os.path.dirname(__file__))
import data
os.makedirs("data", exist_ok=True)
B = "https://futures.kraken.com/api/charts/v1/analytics"
now = int(time.time()) // 900 * 900
info = []
for sym in ("PF_XBTUSD", "PF_ETHUSD", "PF_SOLUSD"):
    for typ in ("cvd", "aggressor-differential", "open-interest", "funding", "long-short-ratio", "liquidation-volume", "trade-volume"):
        merged = {}
        start = now - 740 * 86400
        while start < now:
            end = min(start + 20 * 86400, now)
            try:
                d = data._get(f"{B}/{sym}/{typ}", {"since": start, "to": end, "interval": 900}, tries=2)
                r = d.get("result", {})
                if not merged:
                    info.append(f"{sym} {typ}: keys={list(r.keys())} sample=" + json.dumps({k: (v[:2] if isinstance(v, list) else v) for k, v in r.items()})[:400])
                ts = r.get("timestamp", [])
                for k, v in r.items():
                    if k == "timestamp" or not isinstance(v, list):
                        continue
                    for i, t in enumerate(ts):
                        if i < len(v):
                            merged.setdefault(int(t if t < 1e11 else t / 1000), {})[k] = v[i]
            except Exception as e:
                info.append(f"{sym} {typ} {start}: FEHLER {e}")
            start = end
            time.sleep(0.2)
        with gzip.open(f"data/of_{sym}_{typ}.json.gz", "wt") as f:
            json.dump(merged, f)
        info.append(f"{sym} {typ}: {len(merged)} Punkte")
open("data/probe.md", "w").write("\n".join(info))
print("\n".join(info))
