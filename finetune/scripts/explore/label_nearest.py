"""Using the rebuttal labels: is the label better when A is the NEAREST preceding speech of the other side
(instead of any of the 3 previous kept speeches)? Counts only."""
import json
import pickle
import re
from collections import Counter, defaultdict
from pathlib import Path

key = json.loads(Path("outputs/rebuttal_label_key.json").read_text(encoding="utf-8"))
text = Path("reports/rebuttal_labels.md").read_text(encoding="utf-8")
labels = {f"item{k}": v.lower() for k, v in re.findall(r"## Item (\d+)\n.*?\*\*Label:\*\*\s*(yes|other|no)\b", text, re.S | re.I)}
data = pickle.load(open("data/processed/_cache/speeches.pkl", "rb"))
by_uid, groups = {}, defaultdict(list)
for sp in data["speeches"]:
    sp["uid"] = f"{sp['text_id']}|{sp['sit']}|{sp['spe']}"
    by_uid[sp["uid"]] = sp
    groups[(sp["text_id"], sp["sit"])].append(sp)
for g in groups.values():
    g.sort(key=lambda s: s["pos"])


def nearest_other_side(b):
    g = groups[(b["text_id"], b["sit"])]
    i = next(k for k, s in enumerate(g) if s["uid"] == b["uid"])
    for s in reversed(g[max(0, i - 3):i]):
        if {s["status"], b["status"]} == {"Coalition", "Opposition"} and s["speaker"] != b["speaker"]:
            return s["uid"]
    return None


def immediately_before(b):
    g = groups[(b["text_id"], b["sit"])]
    i = next(k for k, s in enumerate(g) if s["uid"] == b["uid"])
    return g[i - 1]["uid"] if i else None


for name, fn in (("A is the nearest other-side speech", nearest_other_side),
                 ("A is the speech directly before B", immediately_before)):
    print(f"\n== {name}")
    print(f"{'group':8s} {'subset':10s} {'n':>3s} {'yes':>4s} {'other':>6s} {'no':>4s}  yes-rate")
    for grp in ("strong", "weak", "shared"):
        for subset, keep in (("matches", True), ("other A", False)):
            c = Counter(labels[k] for k, v in key.items()
                        if v["group"] == grp and (fn(by_uid[v["b"]]) == v["a"]) == keep)
            n = sum(c.values())
            if n:
                print(f"{grp:8s} {subset:10s} {n:3d} {c['yes']:4d} {c['other']:6d} {c['no']:4d}  {c['yes'] / n:.0%}")
