"""v3 exploration: short argumentative replies. For pairs of kept speeches (A, then B within the next 3, other side,
other speaker) build:
  - B excerpt: B's sentences after dropping the opening salutation / procedural / sataşma sentences, then up to
    MAX_WORDS words at sentence boundaries (at least MIN_WORDS);
  - A excerpt: the window of up to A_SENTS sentences of A that shares the most distinctive words with the B excerpt;
  - score: distinctive words shared by the two excerpts (6+ letters, in at most DF_MAX of all speeches).
Prints counts per score bin and split, and with --sheet writes a blind labelling sheet (reports/v3_labels.md,
key in outputs/v3_label_key.json) stratified over the score bins.

Usage (WSL): python scripts/explore/v3_candidates.py [--sheet 120]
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

spec = importlib.util.spec_from_file_location("build", "scripts/02_build_dataset.py")
b = importlib.util.module_from_spec(spec)
sys.modules["build"] = b
spec.loader.exec_module(b)

CACHE = Path("data/processed/v2/_cache/speeches.pkl")
OUT = Path("outputs/v3_candidates.pkl")
SHEET, KEY = Path("reports/v3_labels.md"), Path("outputs/v3_label_key.json")
WINDOW = 3
MIN_WORDS, MAX_WORDS = 40, 110
A_SENTS, A_MAX_WORDS = 5, 130
DF_MAX = 0.02
MAX_PLACEHOLDERS = 1
BINS = [(0, 1), (1, 3), (3, 5), (5, 8), (8, 999)]

# sentences that are about procedure, the chair, thanks or a personal-remark (sataşma) reply rather than the issue
PROC_SENT = re.compile(
    r"sataş|söz (istiyorum|istedim|aldım|almış|alıyorum|verdiğiniz|talep)|69'?(u|a|uncu)|iç ?tüzü|"
    r"teşekkür|sağ ?olun|saygılar|selamlıyorum|kayıtlara geç|tutanaklara geç|açıklama (yap|yapmak|yapacağım|"
    r"getirmek)|yerinizden|mikrofon|efendim[.,!]?$|^sayın başkan(ım)?[,;:.!]?$|sayın başkan(ım)?, (sayın|değerli)|"
    r"buyurun|bir dakika|müsaade (eder|ed)|grup başkan ?vekil|şahsım|beni (kastet|itham|suçla)|bana (yönelik|atfen|"
    r"hitaben)|ismimi|adımı|cevap (vermek|vereceğim|veriyorum)|yanıt (vermek|vereceğim)|düzeltme")
PLACEHOLDER = re.compile(r"\[(KİŞİ|PARTİ|İTTİFAK)\]")


def low(s):
    return b.tr_lower(s)


def words6(text):
    return {w for w in (low(x) for x in b.WORD_RE.findall(text)) if len(w) >= 6 and w.isalpha()}


def b_excerpt(text):
    sents = [s for s, _ in b.sentences(b.strip_salutation(text))]
    i = 0
    while i < len(sents) and (PROC_SENT.search(low(sents[i])) or b.n_words(sents[i]) < 4):
        i += 1
    out, n = [], 0
    for s in sents[i:]:
        if PROC_SENT.search(low(s)):  # stop at the next procedural sentence instead of skipping inside the text
            break
        k = b.n_words(s)
        if n + k > MAX_WORDS:
            break
        out.append(s)
        n += k
    return (" ".join(out), i) if n >= MIN_WORDS else (None, i)


def a_excerpt(text, target_words, df_ok):
    sents = [s for s, _ in b.sentences(text)]
    best, best_score = None, -1
    for i in range(len(sents)):
        win, n = [], 0
        for s in sents[i:i + A_SENTS]:
            if n + b.n_words(s) > A_MAX_WORDS and win:
                break
            win.append(s)
            n += b.n_words(s)
        shared = (words6(" ".join(win)) & target_words) & df_ok
        if len(shared) > best_score:
            best, best_score = " ".join(win), len(shared)
    return best, best_score


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sheet", type=int, default=0, help="write a labelling sheet with this many items")
    a = ap.parse_args()
    with open(CACHE, "rb") as f:
        speeches = pickle.load(f)["speeches"]
    print(f"{len(speeches)} kept speeches")
    df = Counter()
    for sp in speeches:
        df.update(words6(sp["text"]))
    df_ok = {w for w, c in df.items() if c <= DF_MAX * len(speeches)}
    by_sitting = defaultdict(list)
    for sp in speeches:
        by_sitting[(sp["text_id"], sp["sit"])].append(sp)
    stats, cands = Counter(), []
    for group in by_sitting.values():
        group.sort(key=lambda s: s["pos"])
        for i, sa in enumerate(group):
            for dist, sb in enumerate(group[i + 1:i + 1 + WINDOW], 1):
                if {sa["status"], sb["status"]} != {"Coalition", "Opposition"} or sa["speaker"] == sb["speaker"]:
                    continue
                stats["pairs"] += 1
                ex, skipped = b_excerpt(sb["text"])
                if not ex:
                    stats["no_b_excerpt"] += 1
                    continue
                if len(PLACEHOLDER.findall(ex)) > MAX_PLACEHOLDERS:
                    stats["too_many_placeholders"] += 1
                    continue
                aex, score = a_excerpt(sa["text"], words6(ex) & df_ok, df_ok)
                split = b.split_of(sb["date"])
                cands.append({"a": aex, "b": ex, "score": score, "dist": dist, "skipped": skipped, "split": split,
                              "topic": sa["topic"] if sa["topic"] != "Genel" else sb["topic"], "date": sb["date"],
                              "source": f"{sa['text_id']}|{sa['sit']}|{sa['spe']}",
                              "target": f"{sb['text_id']}|{sb['sit']}|{sb['spe']}"})
    stats["candidates"] = len(cands)
    print(dict(stats))
    print(f"{'score':>8s} " + " ".join(f"{s:>7s}" for s in ("train", "val", "test")) + "   dist=1 share")
    for lo, hi in BINS:
        c = [x for x in cands if lo <= x["score"] < hi]
        sp = Counter(x["split"] for x in c)
        d1 = sum(x["dist"] == 1 for x in c) / max(1, len(c))
        print(f"{lo:>3d}-{hi - 1:<4d} " + " ".join(f"{sp[s]:7d}" for s in ("train", "val", "test")) + f"   {d1:.2f}")
    with open(OUT, "wb") as f:
        pickle.dump(cands, f)
    if a.sheet:
        rng = random.Random(b.SEED)
        pool = [x for x in cands if x["split"] == "train"]
        per = a.sheet // len(BINS)
        items = []
        for lo, hi in BINS:
            c = [x for x in pool if lo <= x["score"] < hi]
            items += rng.sample(c, min(per, len(c)))
        rng.shuffle(items)
        lines = ["# Does B argue against A?", "",
                 "Each item shows an excerpt of speech **A** and an excerpt of a later speech **B** by a member of the "
                 "other side, from the same sitting. Names and parties are anonymised (`[KİŞİ]`, `[PARTİ]`).", "",
                 "After **Label:** write one word:", "",
                 "- **yes**: B's excerpt argues against a substantive claim or position in A's excerpt (disputes, "
                 "corrects, or gives counter-arguments or counter-evidence on the same issue).",
                 "- **topic**: same issue as A, but B does not respond to what A says (its own speech on the topic).",
                 "- **no**: B is about something else (procedure, a personal remark, another issue).", "",
                 "Judge only what is shown. Do not open `outputs/v3_label_key.json`.", ""]
        key = {}
        for n, x in enumerate(items, 1):
            iid = f"item{n:03d}"
            key[iid] = {k: x[k] for k in ("score", "dist", "source", "target", "topic")}
            lines += ["---", "", f"## Item {n:03d}", "", f"**A:** {' '.join(x['a'].split())}", "",
                      f"**B:** {' '.join(x['b'].split())}", "", "**Label:** ", ""]
        SHEET.write_text("\n".join(lines), encoding="utf-8")
        KEY.write_text(json.dumps(key, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"wrote {SHEET} ({len(items)} items) and {KEY}")


if __name__ == "__main__":
    main()
