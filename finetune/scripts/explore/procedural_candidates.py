"""Exploration for step 2.1: how many kept speeches would extra procedural patterns remove? Short samples only."""
import pickle
import random
import re
import sys

sys.path.insert(0, "scripts")
tr_lower = lambda s: s.replace("I", "ı").replace("İ", "i").lower()  # noqa: E731

CANDIDATES = [
    r"arz ve teklif eder", r"türkiye büyük millet meclisi başkanlığına", r"kalan süre", r"süre başladı mı",
    r"gerekçe:", r"tutanaklara geç", r"sataşma", r"usul tartışması", r"önergemizin kabulünü",
    r"grup önerisinin", r"iç tüzük'ün 60", r"60'ıncı madde", r"söz istiyorum",
]
data = pickle.load(open("data/processed/_cache/speeches.pkl", "rb"))
sp = data["speeches"]
rng = random.Random(2)
for pat in CANDIDATES:
    rx = re.compile(pat)
    hits = [s["text"] for s in sp if rx.search(tr_lower(s["text"]))]
    words = [len(t.split()) for t in hits]
    med = sorted(words)[len(words) // 2] if words else 0
    print(f"\n== {pat!r}: {len(hits):,} speeches, median {med} words")
    for t in rng.sample(hits, min(2, len(hits))):
        low = tr_lower(t)
        i = rx.search(low).start()
        print("   …" + " ".join(t[max(0, i - 120):i + 120].split()) + "…")
