"""v5 step 3: verify the back-translated prompts and build the v5 dataset (opponent text -> real MP passage).

Inputs: outputs/v5_pool.json (passages), outputs/v5_passage_scores.json (scripts/v5_passages.py),
outputs/v5_backtranslations.json (scripts/v5_backtranslate.py).
Checks on each generated opponent text (the training prompt):
  - the two-part answer was complete (ended, RAKİP part present); a leading "Sayın Bakan(ım)," is removed, any
    other address to the minister drops the example (v1-v4 overused it, reports/version_compare.md);
  - length: claim 8-60 words, speech 50-140 words;
  - no placeholder and no real name (scripts/v5_passages.py:names_left);
  - no number that also appears in the passage, and at most MAX_SHARED of the passage's 6+-letter words, so the
    prompt does not hand the reply its arguments;
  - the base model as judge (scripts/yes_judge.py, the "rebut" question of scripts/v4_judge.py with the passage as
    the reply): P(the passage argues against the opponent text) >= MIN_P, resumable in outputs/v5_pair_scores.json.
Then: messages = system prompt + chat prompt (scripts/chat_prompt.py:wrap) + passage; topic cap TOPIC_CAP of train
(Genel exempt, kept under 30%). Writes data/processed/v5/{train,val}.jsonl, topics_tr.json, reports/data_card_v5.md.

Usage (WSL): python scripts/02_build_v5.py
"""
import json
import random
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from chat_prompt import SYSTEM_PROMPT, wrap  # noqa: E402
from common import SEED  # noqa: E402

POOL, PSCORES = Path("outputs/v5_pool.json"), Path("outputs/v5_passage_scores.json")
BT, JUDGE = Path("outputs/v5_backtranslations.json"), Path("outputs/v5_pair_scores.json")
TOPICS_TR = Path("data/processed/v2/topics_tr.json")
OUT, CARD = Path("data/processed/v5"), Path("reports/data_card_v5.md")
WORDS = {"claim": (8, 60), "speech": (50, 140)}
MAX_SHARED = 0.5
MIN_P = 0.9
TOPIC_CAP = 0.25
LEAD_MINISTER = re.compile(r"^\s*(?:sayın\s+)?bakan(?:ım|ımız)?\s*[,;:]\s*", re.I)
MINISTER = re.compile(r"sayın bakan|bakanım")
NUMBER = re.compile(r"\d+(?:[.,]\d+)*")


def low(s):
    return s.replace("I", "ı").replace("İ", "i").lower()


def words6(text):
    return {w for w in (low(x) for x in re.findall(r"\w+", text)) if len(w) >= 6 and w.isalpha()}


def clean_prompt(text):
    t = " ".join(text.split()).strip().strip('"').strip()
    t = LEAD_MINISTER.sub("", t, count=1).strip()
    if t[:1] == "i":  # Turkish capital of i is İ
        return "İ" + t[1:]
    return t[:1].upper() + t[1:]


def check(form, prompt, passage, names_left, full_names):
    """-> None if the prompt passes, else the reason."""
    lo, (lo_w, hi_w) = low(prompt), WORDS[form]
    if MINISTER.search(lo):
        return "minister"
    if not lo_w <= len(prompt.split()) <= hi_w:
        return "length"
    if "[" in prompt or names_left(prompt, full_names):
        return "names"
    if set(NUMBER.findall(prompt)) & set(NUMBER.findall(passage)):
        return "shared_number"
    pw = words6(passage)
    if pw and len(words6(prompt) & pw) / len(pw) > MAX_SHARED:
        return "copies_passage"
    return None


def main():
    import importlib.util
    spec = importlib.util.spec_from_file_location("v5p", str(Path(__file__).parent / "v5_passages.py"))
    v5p = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(v5p)
    _, full_names = v5p.speaker_full_names()

    pool = {p["id"]: p for p in json.loads(POOL.read_text(encoding="utf-8"))["passages"]}
    pscores = json.loads(PSCORES.read_text(encoding="utf-8"))
    bt = json.loads(BT.read_text(encoding="utf-8"))
    topics_tr = json.loads(TOPICS_TR.read_text(encoding="utf-8"))
    log, why = Counter(back_translated=len(bt)), Counter()
    cands = []
    for pid, g in bt.items():
        if pid not in pool:  # written for an earlier pool sample
            continue
        p = pool[pid]
        if not g["ended"] or not g["text"]:
            why["incomplete_answer"] += 1
            continue
        if MINISTER.search(low(p["text"])):  # e.g. "Bakanım" in the target (the pool filter only saw "sayın bakan")
            why["target_minister"] += 1
            continue
        prompt = clean_prompt(g["text"])
        reason = check(g["form"], prompt, p["text"], v5p.names_left, full_names)
        if reason:
            why[reason] += 1
            continue
        cands.append({**p, "form": g["form"], "prompt": prompt, "view": g.get("view"),
                      "passage_p": pscores.get(pid)})
    log["passed_checks"] = len(cands)

    from v4_judge import QUESTIONS
    from yes_judge import YesJudge
    scores = json.loads(JUDGE.read_text(encoding="utf-8")) if JUDGE.exists() else {}
    items = [(c["id"], QUESTIONS["rebut"].format(a=c["prompt"], r=c["text"])) for c in cands]
    if any(k not in scores for k, _ in items):
        YesJudge().score(items, scores, JUDGE)
    for c in cands:
        c["pair_p"] = scores[c["id"]]
    kept = [c for c in cands if c["pair_p"] >= MIN_P]
    why["judge_below_min_p"] = len(cands) - len(kept)
    log["judge_kept"] = len(kept)

    rng = random.Random(SEED)
    rng.shuffle(kept)
    train_all = [c for c in kept if c["split"] == "train"]
    cap, by_topic, train = int(TOPIC_CAP * len(train_all)), Counter(), []
    for c in train_all:
        if c["topic"] != "Genel" and by_topic[c["topic"]] >= cap:
            why["topic_cap"] += 1
            continue
        by_topic[c["topic"]] += 1
        train.append(c)
    final = {"train": train, "val": [c for c in kept if c["split"] == "val"]}

    OUT.mkdir(parents=True, exist_ok=True)
    for s, rows in final.items():
        with open(OUT / f"{s}.jsonl", "w", encoding="utf-8") as f:
            for n, c in enumerate(sorted(rows, key=lambda c: c["date"])):
                msgs = [{"role": "system", "content": SYSTEM_PROMPT},
                        {"role": "user", "content": wrap(topics_tr[c["topic"]], c["prompt"])},
                        {"role": "assistant", "content": c["text"]}]
                f.write(json.dumps({"id": f"v5-{s}-{n:05d}", "task": "rebuttal", "form": c["form"],
                                    "topic": c["topic"], "date": c["date"], "source": c["id"],
                                    "passage_p": c["passage_p"], "pair_p": c["pair_p"], "messages": msgs},
                                   ensure_ascii=False) + "\n")
    (OUT / "topics_tr.json").write_text(TOPICS_TR.read_text(encoding="utf-8"), encoding="utf-8")
    write_card(log, why, final, topics_tr)
    print(dict(log), dict(why))
    print({s: len(r) for s, r in final.items()})


def write_card(log, why, final, topics_tr):
    train = final["train"]
    pct = lambda v, q: v[min(len(v) - 1, int(q * len(v)))] if v else 0  # noqa: E731
    tw = sorted(len(c["text"].split()) for c in train)
    pw = {f: sorted(len(c["prompt"].split()) for c in train if c["form"] == f) for f in ("claim", "speech")}
    forms = Counter(c["form"] for c in train)
    status = Counter(c["status"] for c in train)
    minister = sum(bool(MINISTER.search(low(c["text"]))) for c in train)
    q3 = sum(c["text"].count("?") >= 3 for c in train)
    pool_log = json.loads(POOL.read_text(encoding="utf-8"))["log"]
    L = ["# Data card v5: back-translated rebuttal prompts", "",
         "Data: ParlaMint-TR 5.0 (http://hdl.handle.net/11356/2004), CC BY 4.0, anonymised as in Step 2 (v2 speech "
         "cache). Targets are **real MP passages**; prompts (the opponent text) are **written by the base model** "
         "(Qwen3.5-9B, thinking off) from each passage. The 2022 test set is not used.", "",
         "Why: in v1-v4 the prompt (a neighbouring opponent speech) explained little of the real reply, and every "
         "version fell back on generic Assembly speech (`reports/version_compare.md`). Here each target argues "
         "against its prompt by construction.", "",
         "## Pipeline", "",
         "1. `scripts/v5_passages.py`: first passage of each kept speech after the procedural opening (40-110 words); "
         "dropped: minister address, 2+ questions, >1 placeholder, repetition (distinct-2 < 0.97 or a repeated "
         "4-word phrase), ceremony formulas, names left after anonymisation. Base-model judge: coherent, reasoned "
         "argument for or against a policy position, P >= 0.8.",
         "2. `scripts/v5_backtranslate.py`: the base model names the passage's view, then writes the opposing side "
         "(\"RAKİP\"): a 1-2-sentence claim (60%) or a 60-110-word speech excerpt (40%); no arguments, numbers, "
         "place names or names from the passage, no address to a minister.",
         f"3. `scripts/02_build_v5.py`: checks on the prompt (length, names, shared numbers, at most "
         f"{MAX_SHARED:.0%} of the passage's 6+-letter words, minister address) and the judge: P(the passage argues "
         f"against the prompt) >= {MIN_P}. Topic cap {TOPIC_CAP:.0%}.", "",
         "## Counts", "", "| Stage | Count |", "|---|---|"]
    L += [f"| pool: {k} | {v} |" for k, v in pool_log.items()]
    L += [f"| {k} | {v} |" for k, v in log.items()]
    L += [f"| dropped: {k} | {v} |" for k, v in why.items()]
    L += ["", f"Final: train **{len(train)}** ({forms['claim']} claims, {forms['speech']} speech excerpts), "
          f"validation **{len(final['val'])}**.", "",
          f"Targets: words p10/p50/p90 {pct(tw, .1)}/{pct(tw, .5)}/{pct(tw, .9)}; address the minister "
          f"{minister} ({minister / max(1, len(train)):.1%}); 3+ questions {q3}. Speaker side: "
          f"{dict(status)}.",
          f"Prompts: claim words p10/p50/p90 {pct(pw['claim'], .1)}/{pct(pw['claim'], .5)}/{pct(pw['claim'], .9)}; "
          f"speech words {pct(pw['speech'], .1)}/{pct(pw['speech'], .5)}/{pct(pw['speech'], .9)}.", "",
          "## Topics (train)", "", "| Topic | Examples | Share |", "|---|---|---|"]
    L += [f"| {topics_tr[t]} | {n} | {n / len(train):.1%} |" for t, n in Counter(c["topic"] for c in train).most_common()]
    L += ["", "## Samples (train, short)", ""]
    for form in ("claim", "speech"):
        for c in [c for c in train if c["form"] == form][:3]:
            L += [f"- **Prompt ({form}):** {' '.join(c['prompt'].split()[:40])}…",
                  f"  **Target:** {' '.join(c['text'].split()[:40])}… (judge {c['pair_p']:.2f})", ""]
    CARD.write_text("\n".join(L) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
