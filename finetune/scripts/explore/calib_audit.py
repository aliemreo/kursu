"""Audit the rated calibration sheet: only rating lines changed vs a fresh copy, position bias, completeness."""
import importlib.util
import json
import re
import sys
from collections import Counter
from pathlib import Path

spec = importlib.util.spec_from_file_location("cal", "scripts/calibration_ab.py")
cal = importlib.util.module_from_spec(spec)
sys.modules["cal"] = cal
spec.loader.exec_module(cal)

tag = sys.argv[1] if len(sys.argv) > 1 else "rep1.1"
sheet, key_path = cal.paths(tag)
rated = sheet.read_text(encoding="utf-8")
key = json.loads(key_path.read_text(encoding="utf-8"))

tmp_sheet, tmp_key = Path("outputs/_calib_fresh.md"), Path("outputs/_calib_fresh.json")
cal.paths = lambda t: (tmp_sheet, tmp_key)
cal.make(tag, 1.1)
fresh = tmp_sheet.read_text(encoding="utf-8")
same_key = json.loads(tmp_key.read_text(encoding="utf-8")) == key
tmp_sheet.unlink()
tmp_key.unlink()

rating = re.compile(r"^- (Fluency|Answers the opponent|Reasoning|Less repetition|Overall):")
a = [l for l in rated.splitlines() if not rating.match(l)]
b = [l for l in fresh.splitlines() if not rating.match(l)]
print(f"non-rating lines identical: {a == b} ({len(a)} vs {len(b)}); fresh key identical: {same_key}")
if a != b:
    import difflib
    for l in difflib.unified_diff(b, a, n=0, lineterm=""):
        if l.startswith(("+", "-")) and not l.startswith(("+++", "---")):
            print("   diff:", repr(l[:120]))
vals = Counter(m.group(2) for m in re.finditer(rf"{rating.pattern}\s*(\S*)", rated, re.M))
print(f"rating values: {dict(vals)}")
overall = re.findall(r"^- Overall:\s*(\S)", rated, re.M)
print(f"Overall X/Y/=: {dict(Counter(overall))}; human was X in {sum(v['X'] == 'human' for v in key.values())}/50")
hx = [n for n in range(50) if key[f'pair{n + 1:02d}']['X'] == 'human']
print(f"human won as X: {sum(overall[n] == 'X' for n in hx)}/{len(hx)}; "
      f"as Y: {sum(overall[n] == 'Y' for n in range(50) if n not in hx)}/{50 - len(hx)}")
