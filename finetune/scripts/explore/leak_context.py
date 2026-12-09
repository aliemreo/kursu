"""Short contexts for leftover party phrases and speaker full names (word-boundary matches, one combined regex)."""
import importlib.util
import json
import pickle
import re
from collections import Counter

spec = importlib.util.spec_from_file_location("b", "scripts/02_build_dataset.py")
b = importlib.util.module_from_spec(spec)
spec.loader.exec_module(b)

import sys  # noqa: E402

DIR = sys.argv[1] if len(sys.argv) > 1 else "data/processed"  # e.g. data/processed/v2
data = pickle.load(open(f"{DIR}/_cache/speeches.pkl", "rb"))
blob = "\n".join(" ".join(m["content"] for m in json.loads(l)["messages"][1:])
                 for s in ("train", "val", "test") for l in open(f"{DIR}/{s}.jsonl", encoding="utf-8"))


def ctx(m):
    return "…" + " ".join(blob[max(0, m.start() - 50):m.end() + 40].split()) + "…"


for p in ["Cumhuriyet Halk", "Milliyetçi Hareket", "Adalet ve Kalkınma", "Halkların Demokratik"]:
    hits = list(re.finditer(rf"(?<!\w){p}\w*\s+\w+", blob))
    print(f"== {p}: {len(hits)}")
    for m in hits[:3]:
        print("  ", ctx(m))

names = {f"{n.partition(',')[2].strip()} {n.partition(',')[0].strip()}" for n in data["speakers"]}
rx = re.compile(rf"(?<!\w)(?:{b.trie_regex(sorted(names))})(?!\w)")
hits = list(rx.finditer(blob))
c = Counter(m.group(0) for m in hits)
print(f"\n== speaker full names with word boundaries: {len(hits)} hits, {len(c)} names: {c.most_common(10)}")
seen = set()
for m in hits:
    if m.group(0) not in seen:
        seen.add(m.group(0))
        print("  ", ctx(m))
    if len(seen) >= 8:
        break
