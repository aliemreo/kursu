"""Inspect Step 5 failures: repetition, non-Turkish output, training overlaps. Short excerpts only.
Usage: python scripts/explore/eval_failures.py [results.json]   (default outputs/eval/results.json)"""
import importlib.util
import json
import re
import sys
from collections import Counter

spec = importlib.util.spec_from_file_location("ev", "scripts/05_eval.py")
ev = importlib.util.module_from_spec(spec)
sys.modules["ev"] = ev
spec.loader.exec_module(ev)

res = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "outputs/eval/results.json", encoding="utf-8"))
ids = list(res["rebuttals_base"])
for w in ("base", "fine-tuned"):
    outs = [res[f"rebuttals_{w}"][i]["text"] for i in ids]
    d2 = [ev.distinct2(t) for t in outs]
    print(f"\n===== {w}")
    print("distinct-2 buckets:", Counter("<0.3" if d < .3 else "<0.6" if d < .6 else "<0.9" if d < .9 else ">=0.9"
                                       for d in d2))
    # where repetition starts: first word position after which a 6-word window repeats
    starts = []
    for t in outs:
        wds = t.split()
        seen, first = {}, None
        for j in range(len(wds) - 5):
            g = " ".join(wds[j:j + 6])
            if g in seen:
                first = seen[g]
                break
            seen[g] = j
        starts.append(first)
    looped = [s for s in starts if s is not None]
    print(f"outputs with a repeated 6-word window: {len(looped)}/{len(outs)}; median first repeat at word "
          f"{sorted(looped)[len(looped) // 2] if looped else '-'}")
    worst = sorted(range(len(outs)), key=lambda k: d2[k])[:3]
    for k in worst:
        wds = outs[k].split()
        print(f"  d2={d2[k]:.2f} words={len(wds)} start: {' '.join(wds[:25])} … tail: {' '.join(wds[-20:])}")
    ph = Counter(m for t in outs for m in re.findall(r"\[(KİŞİ|PARTİ|İTTİFAK)\]", t))
    print("placeholders:", dict(ph), "| outputs with ≥10 placeholders:",
          sum(len(re.findall(r'\[(?:KİŞİ|PARTİ|İTTİFAK)\]', t)) >= 10 for t in outs))

from lingua import LanguageDetectorBuilder  # noqa: E402
det = LanguageDetectorBuilder.from_all_languages().build()
outs = [res["rebuttals_fine-tuned"][i]["text"] for i in ids]
print("\n===== non-Turkish sentences, fine-tuned (first 8)")
n = 0
for t in outs:
    for s in ev.SENT_RE.split(t):
        if len(s.split()) >= 3:
            lang = det.detect_language_of(s)
            if lang is not None and lang.name != "TURKISH":
                print(f"  {lang.name}: {' '.join(s.split()[:20])[:160]}")
                n += 1
                if n >= 8:
                    break
    if n >= 8:
        break

targets = [json.loads(l)["messages"][2]["content"] for l in open("data/processed/train.jsonl", encoding="utf-8")]
for w in ("base", "fine-tuned"):
    outs = [res[f"rebuttals_{w}"][i]["text"] for i in ids]
    memo = ev.memorisation(outs, targets)
    top = sorted(memo, reverse=True)[:6]
    print(f"\n===== longest training overlaps, {w}")
    for size, text in top:
        print(f"  {size:3d} chars: {text[:150]}")
