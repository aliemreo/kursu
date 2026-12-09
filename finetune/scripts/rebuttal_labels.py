"""Precision check for 'real rebuttal' cues (v2 dataset). Training years only (B dated up to 2021-06-30), so the
filter is not chosen on validation or test data.

  make   writes reports/rebuttal_labels.md (100 shuffled pairs, group hidden) and outputs/rebuttal_label_key.json
         groups: strong (40)  B's first 150 words address the previous speaker or what they said
                 weak (40)    only time words ("az önce", "demin", "diyor ki"), no strong cue
                 shared (20)  B quotes A or repeats a 6-word passage of A that is not a stock phrase
  score  reads the labels (yes / other / no) and prints precision per group and per cue

Usage (WSL): python scripts/rebuttal_labels.py make|score
"""
import argparse
import importlib.util
import json
import pickle
import random
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

spec = importlib.util.spec_from_file_location("build", str(Path(__file__).parent / "02_build_dataset.py"))
b = importlib.util.module_from_spec(spec)
sys.modules["build"] = b
spec.loader.exec_module(b)

SHEET, KEY = Path("reports/rebuttal_labels.md"), Path("outputs/rebuttal_label_key.json")
STRONG = b.STRONG_CUE  # single definition in 02_build_dataset.py (used by the v2 pairing)
WEAK = re.compile(r"az önce|biraz önce|demin|az evvel|biraz evvel|\b(diyor ki|dedi ki|söyledi ki)\b")
QUOTE = re.compile(r"\"([^\"]{10,300})\"")
N_STRONG, N_WEAK, N_SHARED = 40, 40, 20


def words(t):
    return [b.tr_lower(w) for w in b.WORD_RE.findall(t)]


def ngrams(w, n=6):
    return {" ".join(w[i:i + n]) for i in range(len(w) - n + 1)}


def train_pairs():
    data = pickle.load(open("data/processed/_cache/speeches.pkl", "rb"))
    speeches = [s for s in data["speeches"] if b.split_of(s["date"]) == "train"]
    for sp in speeches:
        sp["uid"] = f"{sp['text_id']}|{sp['sit']}|{sp['spe']}"
    groups = defaultdict(list)
    for sp in speeches:
        groups[(sp["text_id"], sp["sit"])].append(sp)
    pairs = []
    for g in groups.values():
        g.sort(key=lambda s: s["pos"])
        for i, a in enumerate(g):
            for bb in g[i + 1:i + 1 + b.PAIR_WINDOW]:
                if {a["status"], bb["status"]} == {"Coalition", "Opposition"} and a["speaker"] != bb["speaker"]:
                    pairs.append((a, bb))
    return speeches, pairs


def classify(speeches, pairs):
    shared = {(a["uid"], bb["uid"]): ngrams(words(a["text"])) & ngrams(words(bb["text"])) for a, bb in pairs}
    cand = set().union(*shared.values())
    df = Counter()
    for sp in speeches:
        df.update(ngrams(words(sp["text"])) & cand)
    stock = {g for g, c in df.items() if c > 20}
    out = defaultdict(list)
    for a, bb in pairs:
        head = b.tr_lower(" ".join(bb["text"].split()[:150]))
        s, w = STRONG.search(head), WEAK.search(head)
        a_norm = " ".join(words(a["text"]))
        quote = next((q for q in QUOTE.findall(bb["text"]) if len(q.split()) >= 3 and " ".join(words(q)) in a_norm), None)
        sh = sorted(shared[(a["uid"], bb["uid"])] - stock)
        if s:
            out["strong"].append((a, bb, s.group(0)))
        elif w:
            out["weak"].append((a, bb, w.group(0)))
        if quote or sh:
            out["shared"].append((a, bb, quote or sh[0]))
    return out


def excerpt(t, n):
    w = t.split()
    return " ".join(w[:n]) + (" …" if len(w) > n else "")


def make():
    speeches, pairs = train_pairs()
    groups = classify(speeches, pairs)
    print({g: len(v) for g, v in groups.items()}, "pairs (training years)")
    rng = random.Random(2024)
    items = []
    for g, n in (("strong", N_STRONG), ("weak", N_WEAK), ("shared", N_SHARED)):
        items += [(g, *x) for x in rng.sample(groups[g], n)]
    rng.shuffle(items)
    key, L = {}, [
        "# Is B a real reply to A?\n",
        "Each item shows the start (and end) of speech **A** and the start of the next speech **B** by a member of the "
        "other side, from the same sitting. A marked phrase `»like this«` shows why the pair was picked; it can be "
        "wrong. Names and parties are anonymised (`[KİŞİ]`, `[PARTİ]`).\n",
        "After **Label:** write one word:\n",
        "- **yes**: B responds to something A said (answers, rejects, corrects or attacks a claim or remark of A).",
        "- **other**: B responds to someone, but not visibly to A (another speaker, the chair, an earlier debate).",
        "- **no**: B is its own speech and does not respond to anyone.\n",
        "Judge only what is shown. Do not open `outputs/rebuttal_label_key.json`.\n"]
    for n, (g, a, bb, cue) in enumerate(items, 1):
        bw = bb["text"].split()
        b_head = " ".join(bw[:150])
        if g != "shared":
            m = re.search(re.escape(cue), b_head, re.I) or re.search(re.escape(cue), b.tr_lower(b_head))
            if m:
                b_head = b_head[:m.start()] + "»" + b_head[m.start():m.end()] + "«" + b_head[m.end():]
        a_words = a["text"].split()
        a_tail = " ".join(a_words[-60:]) if len(a_words) > 180 else ""
        key[f"item{n:03d}"] = {"group": g, "cue": str(cue), "a": a["uid"], "b": bb["uid"]}
        L += [f"---\n\n## Item {n:03d}\n", f"**A (start):** {excerpt(a['text'], 120)}\n"]
        if a_tail:
            L.append(f"**A (end):** … {a_tail}\n")
        L += [f"**B (start):** {b_head}{' …' if len(bw) > 150 else ''}\n",
              f"*Shared with A:* `{cue}`\n" if g == "shared" else "", "**Label:** ", ""]
    SHEET.write_text("\n".join(L) + "\n", encoding="utf-8")
    KEY.parent.mkdir(exist_ok=True)
    KEY.write_text(json.dumps(key, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"wrote {SHEET} ({len(items)} items) and {KEY}")


def score():
    key = json.loads(KEY.read_text(encoding="utf-8"))
    text = SHEET.read_text(encoding="utf-8")
    labels = dict(re.findall(r"## Item (\d+)\n.*?\*\*Label:\*\*\s*(yes|other|no)\b", text, re.S | re.I))
    by_group, by_cue = defaultdict(Counter), defaultdict(Counter)
    for k, v in key.items():
        lab = labels.get(k.replace("item", ""), "unlabelled").lower()
        by_group[v["group"]][lab] += 1
        if v["group"] != "shared":
            by_cue[v["cue"].lower()][lab] += 1
    print(f"labelled {len(labels)} of {len(key)}\n")
    print(f"{'group':8s} {'yes':>4s} {'other':>6s} {'no':>4s} {'unlab':>6s}  precision (yes) / (yes+other)")
    for g in ("strong", "weak", "shared"):
        c = by_group[g]
        n = c["yes"] + c["other"] + c["no"]
        print(f"{g:8s} {c['yes']:4d} {c['other']:6d} {c['no']:4d} {c['unlabelled']:6d}  "
              f"{c['yes'] / n:.0%} / {(c['yes'] + c['other']) / n:.0%}" if n else f"{g:8s} no labels")
    print("\nper cue (strong and weak groups), sorted by count:")
    for cue, c in sorted(by_cue.items(), key=lambda x: -sum(x[1].values())):
        print(f"  {cue[:40]:40s} yes {c['yes']:2d}  other {c['other']:2d}  no {c['no']:2d}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["make", "score"])
    make() if ap.parse_args().cmd == "make" else score()


if __name__ == "__main__":
    main()
