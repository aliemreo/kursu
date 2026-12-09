"""Show non-rating differences between a rated A/B sheet and a freshly generated copy (short excerpts)."""
import difflib
import importlib.util
import re
import sys
from pathlib import Path

tag = sys.argv[1] if len(sys.argv) > 1 else "rep1.1"
spec = importlib.util.spec_from_file_location("ev", "scripts/05_eval.py")
ev = importlib.util.module_from_spec(spec)
sys.modules["ev"] = ev
spec.loader.exec_module(ev)
ev.configure(tag, 1.1)
rated = ev.AB_SHEET.read_text(encoding="utf-8").splitlines()
res = ev.load_results()
test = {r["id"]: r for r in ev.load_jsonl(ev.TEST)}
ids = list(res["rebuttals_base"])
outs = {w: [res[f"rebuttals_{w}"][i]["text"] for i in ids] for w in ("base", "fine-tuned")}
ev.AB_SHEET, ev.AB_KEY = Path("outputs/_fresh.md"), Path("outputs/_fresh.json")
ev.write_ab_sheet(ids, outs, test)
fresh = Path("outputs/_fresh.md").read_text(encoding="utf-8").splitlines()
Path("outputs/_fresh.md").unlink()
Path("outputs/_fresh.json").unlink()
rating = re.compile(r"^- (Fluency|Answers the opponent|Reasoning|Less repetition|Overall):")
for line in difflib.unified_diff(fresh, rated, "fresh", "rated", n=1, lineterm=""):
    if line.startswith(("+", "-")) and not line.startswith(("+++", "---")) and rating.match(line[1:]):
        continue
    print(line[:160])
