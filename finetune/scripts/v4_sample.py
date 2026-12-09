"""Preference tuning step 1 (v4, v6): sample K replies per prompt from a fine-tuned model (on-policy candidates).

Prompts: a fixed random subset of the v3 training prompts (and of the v3 validation prompts for the DPO
validation pairs); the 2022 test set is never touched. Sampling is looser than at evaluation
(temperature 0.9, top_p 0.95, repetition penalty 1.1) so the K replies differ enough to be ranked.
Results: {example id: [{"text", "n_tokens", "ended"}, ...]}, resumable, saved per batch. The defaults are v4's
(the v3 adapter, outputs/v4_samples.json); v6 passes --adapter outputs/adapter_v5 --out outputs/v6_samples.json.

Usage (WSL): python scripts/v4_sample.py [--n-train 1200] [--n-val 100] [--k 4] [--prompts-per-batch 4]
             [--adapter DIR] [--out JSON]
"""
import unsloth  # noqa: F401  (before transformers/peft)
import argparse
import json
import random
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import SEED, load_jsonl, load_model, save_json  # noqa: E402

BASE, ADAPTER = "unsloth/Qwen3.5-9B", "outputs/adapter_v3"
TRAIN, VAL = Path("data/processed/v3/train.jsonl"), Path("data/processed/v3/val.jsonl")
OUT = Path("outputs/v4_samples.json")
MAX_NEW = 300  # the web UI chat limit (scripts/chat_prompt.CHAT_MAX_NEW)
SAMPLING = dict(do_sample=True, temperature=0.9, top_p=0.95, repetition_penalty=1.1)


def pick(n_train, n_val):
    rng = random.Random(SEED)
    train, val = load_jsonl(TRAIN), load_jsonl(VAL)
    return rng.sample(train, min(n_train, len(train))) + rng.sample(val, min(n_val, len(val)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n-train", type=int, default=1200)
    ap.add_argument("--n-val", type=int, default=100)
    ap.add_argument("--k", type=int, default=4)
    ap.add_argument("--prompts-per-batch", type=int, default=4)
    ap.add_argument("--limit", type=int, default=0, help="smoke test: stop after this many prompts")
    ap.add_argument("--adapter", default=ADAPTER)
    ap.add_argument("--out", type=Path, default=OUT)
    a = ap.parse_args()

    import torch
    from peft import PeftModel
    from transformers import set_seed

    rows = pick(a.n_train, a.n_val)
    res = json.loads(a.out.read_text(encoding="utf-8")) if a.out.exists() else {}
    todo = [r for r in rows if len(res.get(r["id"], [])) < a.k]
    if a.limit:
        todo = todo[:a.limit]
    print(f"{len(rows)} prompts, {len(todo)} to sample, k={a.k}, adapter {a.adapter}", flush=True)

    model, tok, cls = load_model(BASE)
    model = PeftModel.from_pretrained(model, a.adapter)
    cls.for_inference(model)
    tok.padding_side = "left"
    end_ids = {tok.eos_token_id, tok.pad_token_id}
    t0, done = time.time(), 0
    for i in range(0, len(todo), a.prompts_per_batch):
        batch = todo[i:i + a.prompts_per_batch]
        texts = [tok.apply_chat_template(r["messages"][:2], tokenize=False, add_generation_prompt=True,
                                         enable_thinking=False) for r in batch]
        enc = tok(texts, add_special_tokens=False, return_tensors="pt", padding=True).to("cuda")
        set_seed(SEED + i)
        with torch.no_grad():
            out = model.generate(**enc, max_new_tokens=MAX_NEW, num_return_sequences=a.k,
                                 pad_token_id=tok.pad_token_id or tok.eos_token_id, **SAMPLING)
        new = out[:, enc["input_ids"].shape[1]:]
        for j, r in enumerate(batch):
            samples = []
            for seq in new[j * a.k:(j + 1) * a.k]:
                ids = seq.tolist()
                n = next((p for p, t in enumerate(ids) if t in end_ids), len(ids))
                samples.append({"text": tok.decode(ids[:n], skip_special_tokens=True).strip(), "n_tokens": n,
                                "ended": n < len(ids)})
            res[r["id"]] = samples
        done += len(batch)
        save_json(a.out, res)
        el = time.time() - t0
        print(f"{done}/{len(todo)} prompts in {el:.0f} s ({el / done:.1f} s/prompt), "
              f"peak {torch.cuda.max_memory_reserved() / 2**20:.0f} MiB", flush=True)
    print(f"done: {len(res)} prompts sampled")


if __name__ == "__main__":
    main()
