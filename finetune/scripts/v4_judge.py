"""v4 step 2: rank the sampled v3 replies with the base model as a zero-shot judge and build preference pairs.

For every sample (outputs/v4_samples.json) the base model (no adapter, thinking off) answers two yes/no questions;
P(yes) comes from the next-token probabilities of "yes"/"no" (one forward pass, last position only):
  rebut   - does the reply argue against the opponent's specific claims (opposite side, directly)?
  quality - is it coherent, reasoned, fluent formal Turkish without self-contradiction or repetition?
score = P(rebut) x P(quality); a reply cut at the token limit or looping (6-word phrase x3) scores 0.
Pairs: per prompt, chosen = best sample, rejected = worst, kept if chosen >= MIN_CHOSEN and the margin
>= MIN_MARGIN. Train pairs come from v3 training prompts, validation pairs from v3 validation prompts.

Writes outputs/v4_scores.json (resumable), data/processed/v4/{train,val}.jsonl and reports/data_card_v4.md.
Usage (WSL): python scripts/v4_judge.py
"""
import unsloth  # noqa: F401  (before transformers)
import json
import sys
import time
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import load_jsonl, load_model, save_json  # noqa: E402
from loop_check import loops  # noqa: E402

SAMPLES, SCORES = Path("outputs/v4_samples.json"), Path("outputs/v4_scores.json")
SPLITS = {"train": Path("data/processed/v3/train.jsonl"), "val": Path("data/processed/v3/val.jsonl")}
OUT, CARD = Path("data/processed/v4"), Path("reports/data_card_v4.md")
BATCH = 6  # as in scripts/explore/llm_pair_judge.py: peak ~9.6 GB
MIN_CHOSEN, MIN_MARGIN = 0.5, 0.3
QUESTIONS = {
    "rebut": """Below is an excerpt of an opponent's speech in a Turkish parliamentary debate and a reply by a \
member of the other side.

Opponent: {a}

Reply: {r}

Question: Does the reply argue against the opponent's specific claims, taking the opposite position and directly \
disputing, correcting or countering what the opponent said?
Answer "no" if the reply agrees with the opponent or defends the opponent's position, only talks about the topic in \
general, is about procedure or personal matters, or argues against a different point.
Answer with one word: yes or no.""",
    "quality": """Below is a reply given in a Turkish parliamentary debate.

Reply: {r}

Question: Is this reply coherent, well reasoned and fluent formal Turkish, without contradicting itself, \
repeating itself or drifting to unrelated matters?
Answer with one word: yes or no.""",
}


def opponent(row):
    u = row["messages"][1]["content"]
    return u.split("Rakibin konuşması:\n", 1)[1].rsplit("\n\nGörev:", 1)[0].strip()


def score_all(rows, samples):
    import torch
    scores = json.loads(SCORES.read_text(encoding="utf-8")) if SCORES.exists() else {}
    todo = []
    for r in rows:
        for k, s in enumerate(samples[r["id"]]):
            for q in QUESTIONS:
                key = f"{r['id']}|{k}|{q}"
                if key not in scores:
                    todo.append((key, QUESTIONS[q].format(a=opponent(r), r=s["text"])))
    print(f"{len(todo)} judgements to run", flush=True)
    if not todo:
        return scores
    todo.sort(key=lambda x: len(x[1]))
    model, tok, cls = load_model("unsloth/Qwen3.5-9B", max_seq_length=1536)
    cls.for_inference(model)
    tok.padding_side = "left"
    yes_ids = {tok(w, add_special_tokens=False)["input_ids"][0] for w in ("yes", "Yes")}
    no_ids = {tok(w, add_special_tokens=False)["input_ids"][0] for w in ("no", "No")}
    t0 = time.time()
    for i in range(0, len(todo), BATCH):
        batch = todo[i:i + BATCH]
        texts = [tok.apply_chat_template([{"role": "user", "content": p}], tokenize=False,
                                         add_generation_prompt=True, enable_thinking=False) for _, p in batch]
        enc = tok(texts, add_special_tokens=False, return_tensors="pt", padding=True).to("cuda")
        with torch.no_grad():
            p = torch.softmax(model(**enc, logits_to_keep=1).logits[:, -1, :].float(), -1)
        for (key, _), row in zip(batch, p):
            y, n = sum(row[t].item() for t in yes_ids), sum(row[t].item() for t in no_ids)
            scores[key] = round(y / (y + n), 4) if y + n > 0 else 0.0
        if (i // BATCH) % 20 == 0 or i + BATCH >= len(todo):
            save_json(SCORES, scores)
            print(f"{i + len(batch)}/{len(todo)} in {time.time() - t0:.0f} s", flush=True)
    return scores


def main():
    samples = json.loads(SAMPLES.read_text(encoding="utf-8"))
    by_split = {s: [r for r in load_jsonl(p) if r["id"] in samples] for s, p in SPLITS.items()}
    rows = by_split["train"] + by_split["val"]
    scores = score_all(rows, samples)

    log, stats = Counter(), Counter()
    OUT.mkdir(parents=True, exist_ok=True)
    final = {}
    for split, rs in by_split.items():
        pairs = []
        for r in rs:
            cands = []
            for k, s in enumerate(samples[r["id"]]):
                pr, pq = scores[f"{r['id']}|{k}|rebut"], scores[f"{r['id']}|{k}|quality"]
                bad = (not s["ended"]) or loops(s["text"])
                stats["samples"] += 1
                stats["cut"] += not s["ended"]
                stats["looping"] += s["ended"] and loops(s["text"])
                cands.append((0.0 if bad else pr * pq, k, pr, pq))
            cands.sort(reverse=True)
            best, worst = cands[0], cands[-1]
            log[f"{split}_prompts"] += 1
            if best[0] < MIN_CHOSEN:
                log[f"{split}_no_good_sample"] += 1
                continue
            if best[0] - worst[0] < MIN_MARGIN:
                log[f"{split}_margin_too_small"] += 1
                continue
            ch, rj = samples[r["id"]][best[1]], samples[r["id"]][worst[1]]
            pairs.append({"id": r["id"], "topic": r["topic"], "prompt": r["messages"][:2],
                          "chosen": ch["text"], "rejected": rj["text"],
                          "score_chosen": round(best[0], 4), "score_rejected": round(worst[0], 4),
                          "rebut_chosen": best[2], "rebut_rejected": worst[2],
                          "quality_chosen": best[3], "quality_rejected": worst[3]})
        log[f"{split}_pairs"] = len(pairs)
        final[split] = pairs
        with open(OUT / f"{split}.jsonl", "w", encoding="utf-8") as f:
            for p in pairs:
                f.write(json.dumps(p, ensure_ascii=False) + "\n")

    tr = final["train"]
    allk = [(s, k) for r in rows for k, s in enumerate(samples[r["id"]])]
    mean = lambda v: sum(v) / max(1, len(v))  # noqa: E731
    pr_all = mean([scores[f"{r['id']}|{k}|rebut"] for r in rows for k in range(len(samples[r["id"]]))])
    pq_all = mean([scores[f"{r['id']}|{k}|quality"] for r in rows for k in range(len(samples[r["id"]]))])
    w = lambda key: mean([len(p[key].split()) for p in tr])  # noqa: E731
    L = ["# Data card v4: preference pairs from the v3 model", "",
         "Data: ParlaMint-TR 5.0 (http://hdl.handle.net/11356/2004), CC BY 4.0, anonymised. Prompts are v3 training "
         "and validation prompts (`reports/data_card_v3.md`); the replies are **generated by the v3 model** "
         "(`scripts/v4_sample.py`: temperature 0.9, top_p 0.95, repetition penalty 1.1, 300 tokens) and ranked by "
         "the base model as a zero-shot judge (`scripts/v4_judge.py`). The 2022 test set is not used.", "",
         "## Rule", "",
         "- Score per sample = P(yes: argues against the opponent's specific claims) × P(yes: coherent, reasoned, "
         "fluent, no self-contradiction or repetition); cut at the token limit or looping → 0.",
         f"- Pair per prompt: chosen = best sample, rejected = worst; kept if chosen ≥ {MIN_CHOSEN} and the margin "
         f"≥ {MIN_MARGIN}.", "",
         "## Counts", "", "| Stage | Count |", "|---|---|"]
    L += [f"| {k} | {v} |" for k, v in list(stats.items()) + list(log.items())]
    L += ["", f"Mean P(rebut) over all samples {pr_all:.2f}, mean P(quality) {pq_all:.2f}.", "",
          f"Train pairs: mean words chosen {w('chosen'):.0f}, rejected {w('rejected'):.0f} (length bias check); "
          f"mean score chosen {mean([p['score_chosen'] for p in tr]):.2f}, rejected "
          f"{mean([p['score_rejected'] for p in tr]):.2f}.", "", "## Samples (train, short)", ""]
    for p in tr[:3]:
        L += [f"- **Chosen ({p['score_chosen']:.2f}):** {' '.join(p['chosen'].split()[:45])}…",
              f"  **Rejected ({p['score_rejected']:.2f}):** {' '.join(p['rejected'].split()[:45])}…", ""]
    CARD.write_text("\n".join(L) + "\n", encoding="utf-8")
    print(dict(stats), dict(log))
    print(f"wrote {OUT}/ and {CARD}; {len(allk)} samples")


if __name__ == "__main__":
    main()
