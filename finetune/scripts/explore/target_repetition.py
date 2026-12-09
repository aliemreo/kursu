"""Distinct-2 of the human reference speeches (training targets, test targets) vs the model outputs, and whether
training targets contain loops (a 6-word window repeated). Counts only."""
import importlib.util
import json
import sys
from collections import Counter

spec = importlib.util.spec_from_file_location("ev", "scripts/05_eval.py")
ev = importlib.util.module_from_spec(spec)
sys.modules["ev"] = ev
spec.loader.exec_module(ev)


def loops(t, n=6, min_repeats=3):
    w = t.split()
    c = Counter(" ".join(w[j:j + n]) for j in range(len(w) - n + 1))
    return any(v >= min_repeats for v in c.values())


def summary(name, texts):
    d = sorted(ev.distinct2(t) for t in texts)
    print(f"{name:32s} n={len(d):6d} distinct-2 mean {sum(d) / len(d):.3f} p5 {d[len(d) // 20]:.3f} "
          f"| share < 0.6: {sum(x < .6 for x in d) / len(d):.1%} | 6-gram repeated 3+ times: "
          f"{sum(loops(t) for t in texts) / len(texts):.1%}")


train = [json.loads(l) for l in open("data/processed/train.jsonl", encoding="utf-8")]
test = [json.loads(l) for l in open("data/processed/test.jsonl", encoding="utf-8")]
res = json.load(open("outputs/eval/results.json", encoding="utf-8"))
summary("train targets (all)", [r["messages"][2]["content"] for r in train])
summary("train targets (rebuttal)", [r["messages"][2]["content"] for r in train if r["task"] == "rebuttal"])
summary("test targets (rebuttal)", [r["messages"][2]["content"] for r in test if r["task"] == "rebuttal"])
for w in ("base", "fine-tuned"):
    summary(f"{w} outputs", [v["text"] for v in res[f"rebuttals_{w}"].values()])
