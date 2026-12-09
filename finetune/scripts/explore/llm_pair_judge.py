"""Score v3 candidate pairs with the base model as a zero-shot judge: P(yes) that B's excerpt argues against a claim
in A's excerpt, from the next-token probabilities of "yes" / "no" (one forward pass per pair, thinking off).

  --labelled   score the 120 blind-labelled items (reports/v3_labels.md) and print precision/recall per threshold
  --all        score every candidate in outputs/v3_candidates.pkl with score >= --min-score (resumable, saved to
               outputs/v3_judge.json every 80 pairs)

Usage (WSL): python scripts/explore/llm_pair_judge.py --labelled | --all [--min-score 1]
"""
import unsloth  # noqa: F401  (before transformers)
import argparse
import json
import pickle
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1]))
from common import load_model, save_json  # noqa: E402

CANDS = Path("outputs/v3_candidates.pkl")
SHEET, KEY = Path("reports/v3_labels.md"), Path("outputs/v3_label_key.json")
OUT = Path("outputs/v3_judge.json")
BATCH = 6  # peak 10.5 GB at 8 on the labelled pairs; 6 leaves margin under the 11 GB limit
PROMPT = """Below are two excerpts from a Turkish parliamentary debate. Speaker B belongs to the opposite political side \
from speaker A and spoke after A in the same sitting.

A: {a}

B: {b}

Question: Does B's excerpt argue against a specific claim or position stated in A's excerpt (dispute it, correct it, \
or give counter-arguments or counter-evidence on that same point)?
Answer "no" if B only talks about the same topic without taking issue with what A says, if B agrees with A or makes \
a joint statement (condolences, commemorations), or if B is about procedure, a personal remark or another issue.
Answer with one word: yes or no."""


def key_of(c):
    return f"{c['source']}>{c['target']}"


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--labelled", action="store_true")
    g.add_argument("--all", action="store_true")
    ap.add_argument("--min-score", type=int, default=1)
    a = ap.parse_args()

    import torch
    with open(CANDS, "rb") as f:
        cands = pickle.load(f)
    if a.labelled:
        key = json.loads(KEY.read_text(encoding="utf-8"))
        labels = dict((f"item{m.group(1)}", m.group(2)) for m in
                      re.finditer(r"## Item (\d+).*?\*\*Label:\*\* (\w+)", SHEET.read_text(encoding="utf-8"), re.S))
        by_pair = {key_of(c): c for c in cands}
        todo = [by_pair[f"{k['source']}>{k['target']}"] for k in key.values()]
        gold = [labels[i] for i in key]
        res = {}
    else:
        todo = [c for c in cands if c["score"] >= a.min_score and c["split"] in ("train", "val", "test")]
        res = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {}
        todo = [c for c in todo if key_of(c) not in res]
        todo.sort(key=lambda c: len(c["a"]) + len(c["b"]))  # similar lengths per batch: less padding and memory
    print(f"{len(todo)} pairs to score", flush=True)

    model, tok, cls = load_model("unsloth/Qwen3.5-9B", max_seq_length=1024)
    cls.for_inference(model)
    tok.padding_side = "left"
    yes_ids = {tok(w, add_special_tokens=False)["input_ids"][0] for w in ("yes", "Yes")}
    no_ids = {tok(w, add_special_tokens=False)["input_ids"][0] for w in ("no", "No")}
    t0 = time.time()
    for i in range(0, len(todo), BATCH):
        batch = todo[i:i + BATCH]
        texts = [tok.apply_chat_template([{"role": "user", "content": PROMPT.format(a=c["a"], b=c["b"])}],
                                         tokenize=False, add_generation_prompt=True, enable_thinking=False)
                 for c in batch]
        enc = tok(texts, add_special_tokens=False, return_tensors="pt", padding=True).to("cuda")
        with torch.no_grad():
            # only the last position: full logits (seq x 248k vocab) per pair pushed reserved VRAM to ~12 GB
            logits = model(**enc, logits_to_keep=1).logits[:, -1, :].float()
        p = torch.softmax(logits, -1)
        for c, row in zip(batch, p):
            y, n = sum(row[t].item() for t in yes_ids), sum(row[t].item() for t in no_ids)
            res[key_of(c)] = round(y / (y + n), 4) if y + n > 0 else 0.0
        if a.all and (i // BATCH) % 10 == 0:
            save_json(OUT, res)
            done = i + len(batch)
            print(f"{done}/{len(todo)} in {time.time() - t0:.0f} s", flush=True)
    if a.all:
        save_json(OUT, res)
        print(f"done: {len(res)} scored in {time.time() - t0:.0f} s")
        return

    probs = [res[key_of(c)] for c in todo]
    n_yes = sum(g == "yes" for g in gold)
    print(f"\nlabelled: {len(gold)} items, {n_yes} yes; scored in {time.time() - t0:.0f} s")
    print(f"{'thresh':>6s} {'kept':>5s} {'yes':>4s} {'topic':>6s} {'no':>4s} {'precision':>9s} {'recall':>7s}")
    for th in (0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9):
        kept = [g for g, p in zip(gold, probs) if p >= th]
        if not kept:
            continue
        ty = sum(g == "yes" for g in kept)
        print(f"{th:6.1f} {len(kept):5d} {ty:4d} {sum(g == 'topic' for g in kept):6d} {sum(g == 'no' for g in kept):4d} "
              f"{ty / len(kept):9.0%} {ty / n_yes:7.0%}")
    save_json(Path("outputs/v3_judge_labelled.json"), dict(zip(key, probs)))


if __name__ == "__main__":
    main()
