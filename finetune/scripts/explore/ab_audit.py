"""Audit a rated A/B sheet: (1) only rating lines changed vs a fresh copy of the sheet, (2) position bias
(X vs Y), (3) form differences between the two models' texts (length, markdown, explicit 'opponent' address).
Usage: python scripts/explore/ab_audit.py [tag] [test.jsonl]   (default rep1.1; v2: v2 data/processed/v2/test.jsonl)"""
import importlib.util
import json
import re
import sys
from collections import Counter
from pathlib import Path

tag = sys.argv[1] if len(sys.argv) > 1 else "rep1.1"
spec = importlib.util.spec_from_file_location("ev", "scripts/05_eval.py")
ev = importlib.util.module_from_spec(spec)
sys.modules["ev"] = ev
spec.loader.exec_module(ev)
ev.configure(tag, 1.1 if tag else 1.0, test=sys.argv[2] if len(sys.argv) > 2 else None)

rated = ev.AB_SHEET.read_text(encoding="utf-8")
key = json.loads(ev.AB_KEY.read_text(encoding="utf-8"))
res = ev.load_results()
test = {r["id"]: r for r in ev.load_jsonl(ev.TEST)}
ids = list(res["rebuttals_base"])
outs = {w: [res[f"rebuttals_{w}"][i]["text"] for i in ids] for w in ("base", "fine-tuned")}

# 1. regenerate the pristine sheet into a temp path and diff, ignoring rating lines
fresh_path = Path("outputs") / f"ab_sheet_fresh_{tag}.md"
real_sheet, real_key = ev.AB_SHEET, ev.AB_KEY
ev.AB_SHEET, ev.AB_KEY = fresh_path, Path("outputs") / f"ab_key_fresh_{tag}.json"
ev.write_ab_sheet(ids, outs, test)
fresh = fresh_path.read_text(encoding="utf-8")
rating = re.compile(r"^- (Fluency|Answers the opponent|Reasoning|Less repetition|Overall):")
a = [l for l in rated.splitlines() if not rating.match(l)]
b = [l for l in fresh.splitlines() if not rating.match(l)]
print(f"1. non-rating lines identical to a fresh sheet: {a == b} ({len(a)} vs {len(b)} lines)")
print(f"   fresh key identical to the real key: "
      f"{json.loads(ev.AB_KEY.read_text(encoding='utf-8')) == key}")
fresh_path.unlink()
ev.AB_KEY.unlink()

# 2. position bias and completeness
vals = Counter()
per_crit = {}
for m in re.finditer(r"^- (Fluency|Answers the opponent|Reasoning|Less repetition|Overall):\s*(\S*)", rated, re.M):
    vals[m.group(2)] += 1
    per_crit.setdefault(m.group(1), Counter())[m.group(2)] += 1
print(f"2. rating values: {dict(vals)}; Overall: {dict(per_crit.get('Overall', {}))}")
fine_is_x = sum(v["X"] == "fine-tuned" for v in key.values())
print(f"   fine-tuned was X in {fine_is_x}/50 pairs, Y in {50 - fine_is_x}/50")
overall = re.findall(r"^- Overall:\s*(\S)", rated, re.M)
lost_as_x = sum(1 for n, v in enumerate(overall) if key[f"pair{n + 1:02d}"]["X"] == "fine-tuned" and v == "Y")
lost_as_y = sum(1 for n, v in enumerate(overall) if key[f"pair{n + 1:02d}"]["Y"] == "fine-tuned" and v == "X")
print(f"   fine-tuned lost as X: {lost_as_x}/{fine_is_x}; lost as Y: {lost_as_y}/{50 - fine_is_x}")

# 3. form of the texts
def form(texts):
    n = len(texts)
    return {"avg words": round(sum(len(t.split()) for t in texts) / n),
            "markdown (** or ###)": sum(("**" in t or "###" in t) for t in texts),
            "numbered/bulleted lists": sum(bool(re.search(r"^\s*(\d+[.)]|[-*•])\s", t, re.M)) for t in texts),
            "mentions the opponent explicitly": sum(bool(re.search(
                r"rakib|karşı taraf|sayın hatip|değerli hatip|konuşmacı", ev.tr_lower(t))) for t in texts),
            "cut at token limit": None}


for w in ("base", "fine-tuned"):
    f = form(outs[w])
    f["cut at token limit"] = sum(res[f"rebuttals_{w}"][i]["n_tokens"] >= ev.MAX_NEW for i in ids)
    print(f"3. {w:10s} {f}")
won = [n for n, v in enumerate(overall) if (key[f"pair{n + 1:02d}"]["X"] if v == "X" else
                                            key[f"pair{n + 1:02d}"]["Y"] if v == "Y" else None) == "fine-tuned"]
print(f"   pair(s) the fine-tuned model won: {[f'pair{n + 1:02d}' for n in won]}")
