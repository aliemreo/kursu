"""Exploration for step 2.3: party-name forms used in speeches, speaker name formats, multi-sitting files.
Prints counts and short phrases only."""
import csv
import re
import sys
from collections import Counter
from pathlib import Path

csv.field_size_limit(2**31 - 1)
raw = Path(sys.argv[1] if len(sys.argv) > 1 else "data/raw/ParlaMint-TR.txt")
UP = "A-ZÇĞİÖŞÜÂÎÛ"
party_phrase = re.compile(rf"\b((?:[{UP}][\w]*\s+){{1,4}})(PART[İI]\w*|Parti\w*)")
abbrev = re.compile(rf"\b([{UP}]{{2,6}})['’](?:l[iıuü]|nin|nın|nun|nün|ye|ya|yi|yı|de|da|den|dan)\b")
alliance = re.compile(r"\b(\w+)\s+[İI]ttifak\w*")

phrases, abbrevs, alliances = Counter(), Counter(), Counter()
sits_per_file = Counter()
names = set()
for txt in sorted(p for p in raw.rglob("*.txt") if p.name != "00README.txt"):
    sits = set()
    with open(txt, encoding="utf-8") as f:
        for line in f:
            pid, _, text = line.rstrip("\n").partition("\t")
            sits.add(re.search(r"sit(\d+)", pid).group(1))
            text = re.sub(r"\[\[.*?\]\]", " ", text)
            for m in party_phrase.finditer(text):
                phrases[(m.group(1) + m.group(2)[:5]).strip()] += 1
            for m in abbrev.finditer(text):
                abbrevs[m.group(1)] += 1
            for m in alliance.finditer(text):
                alliances[m.group(1)] += 1
    sits_per_file[len(sits)] += 1
    with open(str(txt.with_suffix("")) + "-meta-en.tsv", encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE):
            names.add(r["Speaker_name"])

print("sittings per file:", dict(sits_per_file))
print("distinct speaker names:", len(names))
odd = [n for n in names if n.count(",") != 1]
print("names without exactly one comma:", len(odd), odd[:10])
multi_sur = [n for n in names if "," in n and " " in n.split(",")[0].strip()]
print("multi-word surnames:", len(multi_sur), multi_sur[:8])
multi_given = sum(1 for n in names if "," in n and " " in n.split(",")[1].strip())
print("multi-word given names:", multi_given)
print("\n== top 'X ... Parti' phrases")
for p, c in phrases.most_common(70):
    print(f"{c:7d}  {p}")
print("\n== top uppercase abbreviations with suffix")
for p, c in abbrevs.most_common(40):
    print(f"{c:7d}  {p}")
print("\n== top '... İttifak' words")
for p, c in alliances.most_common(10):
    print(f"{c:7d}  {p}")
