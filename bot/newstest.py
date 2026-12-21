import sys, json, os
sys.path.insert(0, "bot")
import news
st = {}
n = news.refresh(st)
os.makedirs("backtest", exist_ok=True)
out = json.dumps({k: v for k, v in n.items()}, indent=1, default=str)
open("backtest/newstest.md", "w").write(out)
print(out)
