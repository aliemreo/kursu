"""v8 step 1: prompts and candidate replies for preference tuning of the BASE model (decided 2026-11-15).

Prompts (written once to data/processed/v8/prompts_{train,val}.jsonl, fixed seed):
  train: N_TRAIN_EACH rebuttal prompts from v7 train + N_TRAIN_EACH from v3 train (both up to 2021-06-30);
  val:   N_VAL_EACH from v7 val + N_VAL_EACH from v3 val (2021 H2).
v7 prompts are the aligned, de-identified excerpts; v3 prompts have the format of the v3 test set used in Step 5
(longer excerpts, some [KİŞİ]/[PARTİ] placeholders). The 2022 test set is never read.

Candidates per prompt (sampling as v4/v6: temperature 0.9, top_p 0.95, repetition penalty 1.1):
  --source base : K_BASE replies from the base model (adapter off) = the policy's own replies (on-policy)
  --source v7   : K_V7 replies from base + outputs/adapter_v7 (real-MP style alternatives for the chosen side)
MAX_NEW is 360 tokens (v4/v6 used 300): 12% of the base model's Step 5 rebuttals were longer than 300 tokens
(median 258, max 328), and a reply cut at the limit cannot be used.

Results: outputs/v8_samples_<source>.json = {prompt id: [{"text", "n_tokens", "ended"}, ...]}, resumable per batch.
Usage (WSL): python scripts/v8_sample.py --source base|v7 --split train|val [--limit N] [--out JSON]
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

BASE, V7_ADAPTER = "unsloth/Qwen3.5-9B", "outputs/adapter_v7"
DATA = Path("data/processed/v8")
N_TRAIN_EACH, N_VAL_EACH = 250, 60
K = {"base": 3, "v7": 1}
BATCH_SEQS = 8  # v4: 2 prompts x 4 replies at 300 tokens peaked at 10,262 MiB
MAX_NEW = 360
SAMPLING = dict(do_sample=True, temperature=0.9, top_p=0.95, repetition_penalty=1.1)


def prompts(split):
    path = DATA / f"prompts_{split}.jsonl"
    if path.exists():
        return load_jsonl(path)
    rng = random.Random(SEED)
    n = N_TRAIN_EACH if split == "train" else N_VAL_EACH
    rows = []
    for ver in ("v7", "v3"):
        src = [r for r in load_jsonl(Path(f"data/processed/{ver}/{split}.jsonl")) if r.get("task") == "rebuttal"]
        for r in rng.sample(src, n):
            assert not str(r.get("date", ""))[:4] == "2022", "2022 is the test set"
            rows.append({"id": r["id"], "src": ver, "topic": r.get("topic", ""), "messages": r["messages"][:2]})
    DATA.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", required=True, choices=list(K))
    ap.add_argument("--split", required=True, choices=["train", "val"])
    ap.add_argument("--limit", type=int, default=0, help="smoke test: stop after this many prompts")
    ap.add_argument("--out", type=Path)
    ap.add_argument("--batch-seqs", type=int, default=BATCH_SEQS,
                    help="replies per generate call (v7 on val peaked at 10,974 MiB with 8; use 6 for v7 train)")
    a = ap.parse_args()
    out = a.out or Path(f"outputs/v8_samples_{a.source}.json")
    k = K[a.source]
    per_batch = max(1, a.batch_seqs // k)

    import torch
    from peft import PeftModel
    from transformers import set_seed

    rows = prompts(a.split)
    res = json.loads(out.read_text(encoding="utf-8")) if out.exists() else {}
    todo = [r for r in rows if len(res.get(r["id"], [])) < k]
    if a.limit:
        todo = todo[:a.limit]
    print(f"{a.split}: {len(rows)} prompts, {len(todo)} to sample, source {a.source}, k={k}, "
          f"{per_batch} prompts per batch", flush=True)
    if not todo:
        return
    model, tok, cls = load_model(BASE)
    if a.source == "v7":
        model = PeftModel.from_pretrained(model, V7_ADAPTER)
    cls.for_inference(model)
    tok.padding_side = "left"
    end_ids = {tok.eos_token_id, tok.pad_token_id}
    t0, done = time.time(), 0
    for i in range(0, len(todo), per_batch):
        batch = todo[i:i + per_batch]
        texts = [tok.apply_chat_template(r["messages"][:2], tokenize=False, add_generation_prompt=True,
                                         enable_thinking=False) for r in batch]
        enc = tok(texts, add_special_tokens=False, return_tensors="pt", padding=True).to("cuda")
        set_seed(SEED + 7919 * (a.source == "v7") + i + 100000 * (a.split == "val"))
        with torch.no_grad():
            gen = model.generate(**enc, max_new_tokens=MAX_NEW, num_return_sequences=k,
                                 pad_token_id=tok.pad_token_id or tok.eos_token_id, **SAMPLING)
        new = gen[:, enc["input_ids"].shape[1]:]
        for j, r in enumerate(batch):
            samples = []
            for seq in new[j * k:(j + 1) * k]:
                ids = seq.tolist()
                n = next((p for p, t in enumerate(ids) if t in end_ids), len(ids))
                samples.append({"text": tok.decode(ids[:n], skip_special_tokens=True).strip(), "n_tokens": n,
                                "ended": n < len(ids)})
            res[r["id"]] = samples
        done += len(batch)
        save_json(out, res)
        el = time.time() - t0
        print(f"{done}/{len(todo)} prompts in {el:.0f} s ({el / done:.1f} s/prompt), "
              f"peak {torch.cuda.max_memory_reserved() / 2**20:.0f} MiB", flush=True)
    print(f"done: {len(res)} prompts sampled ({a.source})", flush=True)


if __name__ == "__main__":
    main()
