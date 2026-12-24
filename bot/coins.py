import sys, os, json, gzip
sys.path.insert(0, os.path.dirname(__file__))
import data
os.makedirs("data", exist_ok=True)
info = []
for c in ("XRP", "DOGE", "ADA", "AVAX", "LINK", "LTC", "BCH", "DOT", "SUI", "XLM"):
    p = f"{c}-USD"
    try:
        b = data.coinbase(p, days=740)
        with gzip.open(f"data/c15_{p}.json.gz", "wt") as f:
            json.dump(b, f)
        info.append(f"{p}: {len(b)} Kerzen ab {b[0]['t'] if b else '-'}")
    except Exception as e:
        info.append(f"{p}: FEHLER {e}")
    print(info[-1], flush=True)
open("data/coins.md", "w").write("\n".join(info))
