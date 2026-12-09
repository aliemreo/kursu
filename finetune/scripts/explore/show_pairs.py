"""Print N random rebuttal examples from a dataset folder as short excerpts (opponent start, reply start).
Usage: python scripts/explore/show_pairs.py data/processed/v2 [N] [seed]"""
import json
import random
import sys

d = sys.argv[1]
n = int(sys.argv[2]) if len(sys.argv) > 2 else 5
rng = random.Random(int(sys.argv[3]) if len(sys.argv) > 3 else 11)
rows = [json.loads(l) for l in open(f"{d}/train.jsonl", encoding="utf-8")]
reb = [r for r in rows if r["task"] == "rebuttal"]
for r in rng.sample(reb, n):
    user = r["messages"][1]["content"]
    opp = user.split("Rakibin konuşması:\n", 1)[1].split("\n\nGörev:", 1)[0]
    print(f"--- {r['id']} · {r['topic']}")
    print("  A:", " ".join(opp.split()[:35]), "…")
    print("  B:", " ".join(r["messages"][2]["content"].split()[:45]), "…")
