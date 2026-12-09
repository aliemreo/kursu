"""Exploration for step 2.3: which speaker surnames are also titles after "Sayın" (e.g. "Sayın Başkan")?
Counts "Sayın <surname>" in raw text vs. mentions of that speaker's full name. Prints counts only."""
import json
import pickle
import re
from collections import Counter
from pathlib import Path

data = pickle.load(open("data/processed/_cache/speeches.pkl", "rb"))
log = data["log"]
print("replacements:", log["anonymisation_replacements"])
print("bare surnames replaced:", log["bare_surnames_replaced"], "| skipped:", len(log["skipped_surnames"]))
print("top skipped:", log["skipped_surnames"][:25])
print("residual party phrases:", log["residual_party_phrases"][:15])

surnames = Counter()
for n in data["speakers"]:
    sur = n.split(",")[0].strip()
    surnames[sur.split()[-1]] += 1
sayin = Counter()
full = Counter()
rx = re.compile(r"Sayın ([A-ZÇĞİÖŞÜ]\w+)(?!\w)")
for txt in sorted(Path("data/raw/ParlaMint-TR.txt").rglob("*.txt"))[::5]:  # every 5th file is enough to rank
    s = txt.read_text(encoding="utf-8")
    for m in rx.finditer(s):
        if m.group(1) in surnames:
            sayin[m.group(1)] += 1
print("\nmost frequent 'Sayın <surname>' (sample of 1/5 of files):")
for w, c in sayin.most_common(25):
    print(f"  {w:15s} {c:6d}  speakers with this surname: {surnames[w]}")
