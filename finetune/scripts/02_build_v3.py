"""v3 dataset: short argumentative replies for turn-based debate.

Source: the v3 candidates (scripts/explore/v3_candidates.py: A then B within the next 3 kept speeches, other side,
other speaker; B excerpt = 40-110 words after its procedural/personal opening; A excerpt = the part of A that shares
the most distinctive words with it), scored by the base model as a zero-shot judge
(scripts/explore/llm_pair_judge.py, outputs/v3_judge.json). Kept: shared distinctive words >= MIN_SCORE and
P(yes) >= MIN_P. On 120 blind-labelled pairs this rule kept 24, 19 of them real counter-arguments (79%).

Each example uses the web UI's chat prompt (scripts/chat_prompt.py: "Kısa ve öz konuş"), so training matches use.
One example per B speech (highest P(yes)), exact duplicate B excerpts dropped, topics capped at TOPIC_CAP of train.
Splits by date as in Step 2 (train to 2021-06-30, validation 2021 H2, test 2022).

Usage (WSL): python scripts/02_build_v3.py   -> data/processed/v3/{train,val,test}.jsonl, reports/data_card_v3.md
"""
import json
import pickle
import random
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from chat_prompt import SYSTEM_PROMPT, wrap  # noqa: E402

CANDS, JUDGE = Path("outputs/v3_candidates.pkl"), Path("outputs/v3_judge.json")
TOPICS_TR = Path("data/processed/v2/topics_tr.json")
OUT, CARD = Path("data/processed/v3"), Path("reports/data_card_v3.md")
MIN_SCORE, MIN_P = 1, 0.95
TOPIC_CAP = 0.25
MAX_VAL, MAX_TEST = 300, 300
SEED = 3407


def main():
    with open(CANDS, "rb") as f:
        cands = pickle.load(f)
    judge = json.loads(JUDGE.read_text(encoding="utf-8"))
    topics_tr = json.loads(TOPICS_TR.read_text(encoding="utf-8"))
    log = Counter(candidates=len(cands))
    scored = [c for c in cands if c["score"] >= MIN_SCORE and f"{c['source']}>{c['target']}" in judge]
    log["judged"] = len(scored)
    for c in scored:
        c["p"] = judge[f"{c['source']}>{c['target']}"]
    kept = [c for c in scored if c["p"] >= MIN_P]
    log["judge_yes"] = len(kept)
    best = {}
    for c in sorted(kept, key=lambda c: -c["p"]):
        best.setdefault(c["target"], c)
    kept = list(best.values())
    log["one_per_reply"] = len(kept)
    seen, uniq = set(), []
    for c in kept:
        k = " ".join(c["b"].split()).lower()
        if k not in seen:
            seen.add(k)
            uniq.append(c)
    kept = uniq
    log["unique_replies"] = len(kept)

    rng = random.Random(SEED)
    rng.shuffle(kept)
    splits = {s: [c for c in kept if c["split"] == s] for s in ("train", "val", "test")}
    train, by_topic = [], Counter()
    cap = int(TOPIC_CAP * len(splits["train"]))
    for c in splits["train"]:
        if c["topic"] != "Genel" and by_topic[c["topic"]] >= cap:
            log["dropped_topic_cap"] += 1
            continue
        by_topic[c["topic"]] += 1
        train.append(c)
    final = {"train": train, "val": splits["val"][:MAX_VAL], "test": splits["test"][:MAX_TEST]}

    OUT.mkdir(parents=True, exist_ok=True)
    for s, rows in final.items():
        with open(OUT / f"{s}.jsonl", "w", encoding="utf-8") as f:
            for n, c in enumerate(sorted(rows, key=lambda c: c["date"])):
                msgs = [{"role": "system", "content": SYSTEM_PROMPT},
                        {"role": "user", "content": wrap(topics_tr[c["topic"]], c["a"])},
                        {"role": "assistant", "content": c["b"]}]
                f.write(json.dumps({"id": f"v3-{s}-{n:05d}", "task": "rebuttal", "topic": c["topic"],
                                    "date": c["date"], "source": c["source"], "target": c["target"],
                                    "judge_p": c["p"], "messages": msgs}, ensure_ascii=False) + "\n")
    (OUT / "topics_tr.json").write_text(TOPICS_TR.read_text(encoding="utf-8"), encoding="utf-8")

    words = sorted(len(c["b"].split()) for c in train)
    awords = sorted(len(c["a"].split()) for c in train)
    pct = lambda v, q: v[min(len(v) - 1, int(q * len(v)))]  # noqa: E731
    tc = Counter(c["topic"] for c in train)
    L = ["# Data card v3: short argumentative replies", "",
         "Data: ParlaMint-TR 5.0 (http://hdl.handle.net/11356/2004), CC BY 4.0, anonymised as in Step 2 "
         "(built from the v2 speech cache, `data/processed/v2/_cache/speeches.pkl`).", "",
         "## Rule", "",
         "- Pairs: A, then B within the next 3 kept speeches of the sitting, other side (Coalition/Opposition), other "
         "speaker.",
         "- B excerpt: B's sentences after the salutation and any opening procedural or personal sentences "
         "(sataşma, söz istiyorum, 69'a göre, teşekkür, the chair...), up to 110 words at sentence boundaries, at least "
         "40; stops at the next procedural sentence; at most 1 placeholder.",
         "- A excerpt: the window of up to 5 sentences (130 words) of A sharing the most distinctive words (6+ letters, "
         "in at most 2% of speeches) with the B excerpt.",
         f"- Kept: at least {MIN_SCORE} shared distinctive word and base-model judge P(yes) ≥ {MIN_P} "
         "(`scripts/explore/llm_pair_judge.py`).",
         "- Validation of the rule on 120 blind-labelled training pairs (`reports/v3_labels.md`, labels by an AI "
         "agent): kept 24, of which 19 argue against A's excerpt (**precision 79%**), recall 56% of all 'yes' pairs. "
         "Word overlap alone peaked at 50%, reply cues at 59%.",
         "- Prompt: the web UI chat prompt (`scripts/chat_prompt.py`), so training matches use.", "",
         "## Counts", "", "| Stage | Count |", "|---|---|"]
    L += [f"| {k} | {v} |" for k, v in log.items()]
    L += ["", f"Final: train **{len(final['train'])}**, validation **{len(final['val'])}**, test **{len(final['test'])}** "
          "(test = 2022 only, used only in Step 5).", "",
          f"Reply length (words) p10/p50/p90: {pct(words, .1)}/{pct(words, .5)}/{pct(words, .9)}; opponent excerpt: "
          f"{pct(awords, .1)}/{pct(awords, .5)}/{pct(awords, .9)}.", "",
          "## Topics (train)", "", "| Topic | Examples | Share |", "|---|---|---|"]
    L += [f"| {topics_tr[t]} | {n} | {n / len(train):.1%} |" for t, n in tc.most_common()]
    L += ["", "## Samples (train, short)", ""]
    for c in train[:3]:
        L += [f"- **A:** {' '.join(c['a'].split()[:45])}…", f"  **B:** {' '.join(c['b'].split()[:45])}…", ""]
    CARD.write_text("\n".join(L) + "\n", encoding="utf-8")
    print(dict(log))
    print({s: len(r) for s, r in final.items()})
    print(f"wrote {OUT}/ and {CARD}")


if __name__ == "__main__":
    main()
