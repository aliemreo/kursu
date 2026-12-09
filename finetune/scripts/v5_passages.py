"""v5 step 1: a pool of argumentative MP passages, the targets for back-translated prompts.

Why v5 (reports/version_compare.md): v1-v4 all paired a real reply with an opponent excerpt it was not written to
answer, so the prompt explained little of the target and the models fell back on generic Assembly speech
(e.g. addressing "Sayın Bakan" in 24-42% of outputs; 0-6% of the real replies). v5 starts from the reply and writes
the prompt it answers (scripts/v5_backtranslate.py).

CPU stage: the first passage of every kept speech (scripts/explore/v3_candidates.py:b_excerpt: after the salutation
and procedural/personal opening, 40-110 words at sentence boundaries). Dropped if it addresses the minister, has 2+
question marks, more than 1 placeholder, distinct-2 < 0.97 or a repeated 4-word phrase, a condolence or
commemoration formula, or a real name left after anonymisation (names_left: the lists of
scripts/explore/leak_scan.py, which finds names the Step 2 anonymiser misses). Split by date (Step 2 rule; 2022 is
never used). A seeded random sample of N_TRAIN / N_VAL passages -> outputs/v5_pool.json.
GPU stage: the base model as judge (scripts/yes_judge.py): P(yes) that the passage is a coherent, reasoned argument
for or against a specific position on a policy issue -> outputs/v5_passage_scores.json (resumable). Passages with
P >= MIN_P are used by the next step. The judge's scores are compressed (smoke test on 30: 10% >= 0.9, 43% >= 0.8,
local requests and minister questions lowest), so MIN_P = 0.8; step 4 adds a second, stricter check per pair.

Usage (WSL): python scripts/v5_passages.py [--limit N]   (--limit: smoke test, judge only the first N passages)
"""
import argparse
import importlib.util
import json
import random
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import SEED, save_json  # noqa: E402

spec = importlib.util.spec_from_file_location("vc", str(Path(__file__).parent / "explore" / "v3_candidates.py"))
vc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(vc)
b = vc.b  # scripts/02_build_dataset.py

POOL, SCORES = Path("outputs/v5_pool.json"), Path("outputs/v5_passage_scores.json")
N_TRAIN, N_VAL = 16000, 600  # the judge keeps ~38% (P >= 0.8, smoke test on 120)
MIN_P = 0.8
MINISTER = re.compile(r"sayın bakan|bakanım")
CEREMONY = re.compile(r"rahmet|başsağlığı|baş sağlığı|anıyorum|anıyoruz|kutluyorum|kutluyoruz|şehitlerimiz")
# names the anonymiser misses (lists from scripts/explore/leak_scan.py)
PARTY_LEFT = ["AKP", "CHP", "MHP", "HDP", "İYİ Parti", "İYİ PARTİ", "AK PARTİ", "AK Parti", "Cumhuriyet Halk",
              "Milliyetçi Hareket", "Adalet ve Kalkınma", "Halkların Demokratik", "Cumhur İttifakı", "Millet İttifakı"]
LEADERS = ["Erdoğan", "Kılıçdaroğlu", "Bahçeli", "Demirtaş", "Akşener", "Babacan", "Davutoğlu", "Yıldırım", "Soylu",
           "Akar", "Nebati", "Özel", "Elvan"]
NAMED = re.compile(r"(?<!\w)(?:" + "|".join(map(re.escape, PARTY_LEFT + LEADERS)) + r")(?!\w)"
                   r"|(?<!\w)[A-ZÇĞİÖŞÜ][a-zçğıöşü]+ (?:Bey|Hanım)(?!\w)")
QUESTION = """Below is a passage from a speech in the Turkish parliament.

Passage: {p}

Question: Is this passage a coherent, reasoned argument for or against a specific position on a policy issue, \
a position that an opponent could disagree with?
Answer "no" if the passage is mainly about procedure, condolences or commemoration, questions to a minister, a list \
of local requests or complaints, a personal remark, or if it is incoherent.
Answer with one word: yes or no."""


def distinct2(t):
    w = t.split()
    bg = list(zip(w, w[1:]))
    return len(set(bg)) / max(1, len(bg))


def repeated4(t):
    w = vc.low(t).split()
    return any(v > 1 for v in Counter(" ".join(w[i:i + 4]) for i in range(len(w) - 3)).values())


def names_left(text, full_names):
    """True if a party, a leader surname, "<Name> Bey/Hanım" or a speaker's full name survived anonymisation."""
    return bool(NAMED.search(text)) or any(n in text for n in full_names)


def speaker_full_names():
    import pickle
    with open(vc.CACHE, "rb") as f:
        data = pickle.load(f)
    names = []
    for name in data["speakers"]:
        sur, _, given = name.partition(",")
        if given.strip() and sur.strip():
            names.append(f"{given.strip()} {sur.strip()}")
    return data["speeches"], names


def build_pool():
    speeches, full_names = speaker_full_names()
    log, cands = Counter(speeches=len(speeches)), {"train": [], "val": []}
    for sp in speeches:
        split = b.split_of(sp["date"])
        if split not in cands:  # 2022 (test) and undated: never used
            continue
        ex, skipped = vc.b_excerpt(sp["text"])
        if not ex:
            log["no_passage"] += 1
            continue
        lo = vc.low(ex)
        reason = ("minister" if MINISTER.search(lo) else "questions" if ex.count("?") >= 2 else
                  "placeholders" if len(vc.PLACEHOLDER.findall(ex)) > 1 else
                  "repetition" if distinct2(ex) < 0.97 or repeated4(ex) else
                  "ceremony" if CEREMONY.search(lo) else None)
        if reason:
            log[f"drop_{reason}"] += 1
            continue
        cands[split].append({"id": f"{sp['text_id']}|{sp['sit']}|{sp['spe']}", "split": split, "date": sp["date"],
                             "topic": sp["topic"], "status": sp["status"], "text": ex})
    rng = random.Random(SEED)
    pool = []
    for split, n in (("train", N_TRAIN), ("val", N_VAL)):
        log[f"{split}_candidates"] = len(cands[split])
        rng.shuffle(cands[split])
        taken = 0
        for c in cands[split]:
            if taken >= n:
                break
            if names_left(c["text"], full_names):
                log["drop_name_left"] += 1
                continue
            pool.append(c)
            taken += 1
        log[f"{split}_sampled"] = taken
    save_json(POOL, {"log": dict(log), "passages": pool})
    print(dict(log), flush=True)
    return pool


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=0)
    a = ap.parse_args()
    pool = json.loads(POOL.read_text(encoding="utf-8"))["passages"] if POOL.exists() else build_pool()
    from yes_judge import YesJudge
    items = [(p["id"], QUESTION.format(p=p["text"])) for p in pool]
    if a.limit:
        items = items[:a.limit]
    scores = json.loads(SCORES.read_text(encoding="utf-8")) if SCORES.exists() else {}
    YesJudge().score(items, scores, SCORES)
    for split in ("train", "val"):
        ps = [scores[p["id"]] for p in pool if p["split"] == split and p["id"] in scores]
        if ps:
            print(f"{split}: {len(ps)} judged, P>={MIN_P}: {sum(x >= MIN_P for x in ps)} "
                  f"({sum(x >= MIN_P for x in ps) / len(ps):.0%}); P>=0.9: {sum(x >= 0.9 for x in ps)}", flush=True)


if __name__ == "__main__":
    main()
