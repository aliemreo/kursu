"""Scan train/val/test.jsonl for real party names and speaker full names that survived anonymisation.
Prints counts and at most 2 short contexts per hit type."""
import json
import pickle
import re
from collections import Counter

import sys  # noqa: E402

DIR = sys.argv[1] if len(sys.argv) > 1 else "data/processed"  # e.g. data/processed/v2
data = pickle.load(open(f"{DIR}/_cache/speeches.pkl", "rb"))
print("replacements:", data["log"]["anonymisation_replacements"])
texts = []
for split in ("train", "val", "test"):
    for line in open(f"{DIR}/{split}.jsonl", encoding="utf-8"):
        r = json.loads(line)
        texts.append(" ".join(m["content"] for m in r["messages"][1:]))
blob = "\n".join(texts)

party = ["AKP", "CHP", "MHP", "HDP", "İYİ Parti", "İYİ PARTİ", "AK PARTİ", "AK Parti", "Cumhuriyet Halk",
         "Milliyetçi Hareket", "Adalet ve Kalkınma", "Halkların Demokratik", "Cumhur İttifakı", "Millet İttifakı"]
print("\n== party names left")
for p in party:
    n = len(re.findall(rf"(?<!\w){re.escape(p)}(?!\w)", blob))
    print(f"  {p:22s} {n}")

full = Counter()
for name in data["speakers"]:
    sur, _, given = name.partition(",")
    fn = f"{given.strip()} {sur.strip()}"
    n = blob.count(fn)
    if n:
        full[fn] = n
print(f"\n== speaker full names left: {sum(full.values())} occurrences of {len(full)} names; top: {full.most_common(8)}")

leaders = ["Erdoğan", "Kılıçdaroğlu", "Bahçeli", "Demirtaş", "Akşener", "Babacan", "Davutoğlu", "Yıldırım",
           "Soylu", "Akar", "Nebati", "Özel", "Elvan"]
print("\n== leader surnames left (bare, capitalised)")
for s in leaders:
    hits = [m.start() for m in re.finditer(rf"(?<!\w){s}(?!\w)", blob)]
    ctx = [" ".join(blob[max(0, i - 40):i + 40].split()) for i in hits[:2]]
    print(f"  {s:13s} {len(hits):5d}  {ctx}")

print("\n== ordinary words that must survive:",
      {w: len(re.findall(rf"(?<!\w){w}(?!\w)", blob)) for w in ("Memleket", "Zafer", "Saadet", "Sayın Başkan")})
given = Counter(m.group(1) for m in re.finditer(r"(?<!\w)([A-ZÇĞİÖŞÜ][a-zçğıöşü]+) (?:Bey|Hanım)(?!\w)", blob))
print("\n== capitalised word + Bey/Hanım still present (top 15):", given.most_common(15))
