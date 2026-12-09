"""How many rebuttal pairs (A = opponent, B = reply) show evidence that B actually answers A?

Pairs are built as in Step 2.5 (same sitting, B within the next 3 kept speeches, opposite party status, different
speakers), before the topic rule. Signals, all on the cleaned and anonymised text:
  ref    B addresses a speaker who just spoke, in its first 150 words ("sayın hatip", "biraz önce", "dediniz", ...)
  quote  a quoted passage in B (3+ words between quotation marks) appears verbatim in A
  shared B repeats a 6-word passage of A that is not a stock phrase (stock = occurs in > 20 different speeches)
Counts are per split, with and without the topic rule, and as unique B speeches (each B can be a target once).
Prints short samples per signal for a precision check. Usage: python scripts/explore/rebuttal_signals.py
"""
import importlib.util
import pickle
import random
import re
import sys
from collections import Counter, defaultdict

spec = importlib.util.spec_from_file_location("build", "scripts/02_build_dataset.py")
b = importlib.util.module_from_spec(spec)
sys.modules["build"] = b
spec.loader.exec_module(b)

REF = re.compile(
    r"sayın hatip|değerli hatip|hatibin|hatip arkadaş|sayın konuşmacı|değerli konuşmacı|önceki konuşmacı|"
    r"benden önce (konuşan|söz alan)|biraz önce|az önce|demin|az evvel|biraz evvel|"
    r"\b(dediniz|söylediniz|ifade ettiniz|iddia ettiniz|bahsettiniz|belirttiniz|buyurdunuz|dile getirdiniz)\b|"
    r"\b(dedi ki|söyledi ki|diyor ki)\b|sataş|şahsıma|grubumuza (yönelik|dönük)|"
    r"(arkadaşımız|vekilimiz|hatibimiz) .{0,40}(dedi|söyledi|ifade etti|bahsetti)")
QUOTE = re.compile(r"\"([^\"]{10,300})\"")
N = 6


def words(t):
    return [b.tr_lower(w) for w in b.WORD_RE.findall(t)]


def ngrams(w, n=N):
    return {" ".join(w[i:i + n]) for i in range(len(w) - n + 1)}


def main():
    data = pickle.load(open("data/processed/_cache/speeches.pkl", "rb"))
    speeches = data["speeches"]
    for sp in speeches:
        sp["uid"] = f"{sp['text_id']}|{sp['sit']}|{sp['spe']}"
    by_sitting = defaultdict(list)
    for sp in speeches:
        by_sitting[(sp["text_id"], sp["sit"])].append(sp)
    pairs = []
    for group in by_sitting.values():
        group.sort(key=lambda s: s["pos"])
        for i, a in enumerate(group):
            for bb in group[i + 1:i + 1 + b.PAIR_WINDOW]:
                if {a["status"], bb["status"]} == {"Coalition", "Opposition"} and a["speaker"] != bb["speaker"]:
                    pairs.append((a, bb))
    print(f"pairs before the topic rule: {len(pairs):,}")

    # stock phrases: document frequency of the 6-grams that pairs share (two passes keep memory small)
    shared = {}
    for a, bb in pairs:
        shared[(a["uid"], bb["uid"])] = ngrams(words(a["text"])) & ngrams(words(bb["text"]))
    candidates = set().union(*shared.values()) if shared else set()
    df = Counter()
    for sp in speeches:
        df.update(ngrams(words(sp["text"])) & candidates)
    stock = {g for g, c in df.items() if c > 20}
    print(f"6-grams shared by some pair: {len(candidates):,}; stock phrases (> 20 speeches): {len(stock):,}")

    rows = []
    for a, bb in pairs:
        head = b.tr_lower(" ".join(bb["text"].split()[:150]))
        ref = REF.search(head)
        a_norm = " ".join(words(a["text"]))
        quote = next((q for q in QUOTE.findall(bb["text"])
                      if len(q.split()) >= 3 and " ".join(words(q)) in a_norm), None)
        sh = shared[(a["uid"], bb["uid"])] - stock
        both = a["topic"] != "Genel" and bb["topic"] != "Genel"
        rows.append({"a": a, "b": bb, "ref": ref.group(0) if ref else None, "quote": quote,
                     "shared": next(iter(sh)) if sh else None,
                     "topic_ok": not both or a["topic"] == bb["topic"], "split": b.split_of(bb["date"])})

    def table(sel, label):
        print(f"\n== {label}")
        print(f"{'signal':28s} {'pairs':>8s} {'train':>8s} {'val':>6s} {'test':>6s} {'unique B (train)':>17s}")
        for name, f in [("ref", lambda r: r["ref"]), ("quote", lambda r: r["quote"]),
                        ("shared", lambda r: r["shared"]),
                        ("any of the three", lambda r: r["ref"] or r["quote"] or r["shared"]),
                        ("quote or shared", lambda r: r["quote"] or r["shared"]),
                        ("ref and (quote or shared)", lambda r: r["ref"] and (r["quote"] or r["shared"]))]:
            rs = [r for r in sel if f(r)]
            sp = Counter(r["split"] for r in rs)
            ub = len({r["b"]["uid"] for r in rs if r["split"] == "train"})
            print(f"{name:28s} {len(rs):8,} {sp['train']:8,} {sp['val']:6,} {sp['test']:6,} {ub:17,}")

    table(rows, "all pairs (no topic rule)")
    table([r for r in rows if r["topic_ok"]], "pairs that also pass the current topic rule")
    print(f"\nfor reference: current training set has 16,800 rebuttal examples (70% of 24,000)")

    rng = random.Random(7)
    for sig in ("ref", "quote", "shared"):
        sample = rng.sample([r for r in rows if r[sig]], 6)
        print(f"\n== samples: {sig}")
        for r in sample:
            print(f"  [{sig}: {str(r[sig])[:60]}]")
            print(f"    A: {' '.join(r['a']['text'].split()[:18])} …")
            print(f"    B: {' '.join(r['b']['text'].split()[:30])} …")


if __name__ == "__main__":
    main()
