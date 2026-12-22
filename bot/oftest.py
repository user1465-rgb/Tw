import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import orderflow
os.makedirs("data", exist_ok=True)
out = []
for p in ("BTC-USD", "ETH-USD", "SOL-USD"):
    f = orderflow.fetch(p)
    out.append(f"{p}: {f}")
    out += orderflow.lines(f, "LONG")
    out.append(orderflow.short(f, "SHORT"))
open("data/oftest.md", "w").write("\n".join(out))
print("\n".join(out))
