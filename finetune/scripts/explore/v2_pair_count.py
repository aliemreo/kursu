"""Count v2 rebuttal pairs: B has a strong cue in its first 150 words AND A is the kept speech directly before B
(other side, other speaker). Variant: strong cues plus "biraz önce/biraz evvel". Per split, with token-length check
left to the build. Counts only."""
import importlib.util
import pickle
import re
import sys
from collections import Counter, defaultdict

spec = importlib.util.spec_from_file_location("rl", "scripts/rebuttal_labels.py")
rl = importlib.util.module_from_spec(spec)
sys.modules["rl"] = rl
spec.loader.exec_module(rl)
b = rl.b

data = pickle.load(open("data/processed/_cache/speeches.pkl", "rb"))
groups = defaultdict(list)
for sp in data["speeches"]:
    groups[(sp["text_id"], sp["sit"])].append(sp)
BIRAZ = re.compile(r"biraz önce|biraz evvel")
counts = {"strong": Counter(), "strong + biraz önce": Counter()}
topic_same = Counter()
for g in groups.values():
    g.sort(key=lambda s: s["pos"])
    for a, bb in zip(g, g[1:]):
        if {a["status"], bb["status"]} != {"Coalition", "Opposition"} or a["speaker"] == bb["speaker"]:
            continue
        head = b.tr_lower(" ".join(bb["text"].split()[:150]))
        s = rl.STRONG.search(head)
        split = b.split_of(bb["date"])
        if s:
            counts["strong"][split] += 1
            both = a["topic"] != "Genel" and bb["topic"] != "Genel"
            topic_same["same or Genel" if not both or a["topic"] == bb["topic"] else "different"] += split == "train"
        if s or BIRAZ.search(head):
            counts["strong + biraz önce"][split] += 1
for k, c in counts.items():
    print(f"{k:22s} train {c['train']:6,}  val {c['val']:4,}  test {c['test']:4,}  (no split: {c[None]})")
print(f"strong, train: topic {dict(topic_same)}")
print("each B has exactly one A here, so pairs = distinct replies")
