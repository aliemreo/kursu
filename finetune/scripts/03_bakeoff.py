"""Step 3: compare candidate base models before training.

Phases (run each in its own process so VRAM peaks are clean; results merge into outputs/bakeoff/<model>.json):
  bpc       bits per character of the assistant text on 300 validation examples, zero-shot, 4-bit base
  generate  10 rebuttals from fixed validation prompts (temperature 0.7, top_p 0.9)
  train     short QLoRA test (r=16, all linear layers, seq 2048) on the longest training examples:
            peak VRAM, steps/s, tokens/s
  cleanup   delete the model's 16-bit download from the Hugging Face cache (disk is tight)
  report    write reports/bakeoff.md from all result files

Usage: python scripts/03_bakeoff.py --model qwen3.5-9b --phase bpc
       python scripts/03_bakeoff.py --phase report
Thinking is off for every model (the data has no reasoning traces).
"""
import argparse
import json
import math
import random
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import CANDIDATES, SEED, ChatFormatter, GpuMonitor, add_lora, load_jsonl, load_model, save_json  # noqa: E402

OUT = Path("outputs/bakeoff")
VAL = "data/processed/val.jsonl"
TRAIN = "data/processed/train.jsonl"
N_BPC, N_GEN, MAX_NEW_TOKENS = 300, 10, 768
LIMIT_MIB = 11 * 1024


def result_path(key):
    return OUT / f"{key}.json"


def update_result(key, **kv):
    p = result_path(key)
    data = json.loads(p.read_text(encoding="utf-8")) if p.exists() else {"model": key, "repo": CANDIDATES[key]}
    data.update(kv)
    save_json(p, data)


def phase_bpc(key):
    import torch
    with GpuMonitor() as mon:
        model, tok, _ = load_model(CANDIDATES[key])
        model.eval()
        fmt = ChatFormatter(tok)
        rows = load_jsonl(VAL)[:N_BPC]
        nll_bits, chars, tokens = 0.0, 0, 0
        t0 = time.time()
        with torch.no_grad():
            for i, r in enumerate(rows):
                e = fmt.encode(r["messages"])
                ids = torch.tensor([e["input_ids"]], device="cuda")
                labels = ids.clone()
                labels[0, torch.tensor(e["score_mask"], device="cuda") == 0] = -100
                n = int((labels[0, 1:] != -100).sum())  # tokens actually scored after the internal shift
                loss = model(input_ids=ids, labels=labels).loss.float().item()
                nll_bits += loss * n / math.log(2)
                chars += e["n_chars"]
                tokens += n
                if (i + 1) % 50 == 0:
                    print(f"  bpc {i + 1}/{len(rows)}: {nll_bits / chars:.4f}", flush=True)
    update_result(key, bpc=nll_bits / chars, bpc_examples=len(rows), bpc_chars_per_token=chars / tokens,
                  bpc_seconds=round(time.time() - t0), bpc_peak_mib=mon.process_peak_mib)
    print(f"{key}: bits/char {nll_bits / chars:.4f} on {len(rows)} examples, {chars / tokens:.2f} chars/token")


def phase_generate(key):
    import torch
    from transformers import set_seed
    with GpuMonitor() as mon:
        model, tok, cls = load_model(CANDIDATES[key])
        cls.for_inference(model)
        fmt = ChatFormatter(tok)
        rows = [r for r in load_jsonl(VAL) if r["task"] == "rebuttal"][:N_GEN]
        gens, new_tokens, t0 = [], 0, time.time()
        for r in rows:
            set_seed(SEED)
            ids = tok(fmt.prompt_text(r["messages"]), add_special_tokens=False, return_tensors="pt").to("cuda")
            with torch.no_grad():
                out = model.generate(**ids, max_new_tokens=MAX_NEW_TOKENS, do_sample=True, temperature=0.7,
                                     top_p=0.9, pad_token_id=tok.pad_token_id or tok.eos_token_id)
            new = out[0, ids["input_ids"].shape[1]:]
            new_tokens += len(new)
            gens.append({"id": r["id"], "topic": r["topic"], "output": tok.decode(new, skip_special_tokens=True),
                         "n_tokens": len(new)})
            print(f"  generated {len(gens)}/{len(rows)} ({len(new)} tokens)", flush=True)
    secs = time.time() - t0
    update_result(key, generations=gens, gen_tokens_per_s=round(new_tokens / secs, 1),
                  gen_peak_mib=mon.process_peak_mib)
    print(f"{key}: {len(gens)} generations, {new_tokens / secs:.1f} new tokens/s")


def phase_train(key, steps, batch):
    import torch
    from datasets import Dataset
    from transformers import TrainerCallback
    from trl import SFTConfig, SFTTrainer

    class StepTimer(TrainerCallback):
        def __init__(self):
            self.times = []

        def on_step_end(self, args, state, control, **kw):
            self.times.append(time.time())

    with GpuMonitor() as mon:
        model, tok, cls = load_model(CANDIDATES[key])
        model = add_lora(model, cls)
        fmt = ChatFormatter(tok)
        rows = load_jsonl(TRAIN)
        # worst case for memory: the longest examples for this tokenizer
        rows.sort(key=lambda r: -r["n_tokens"][key])
        enc = [fmt.encode(r["messages"]) for r in rows[:steps * batch]]
        ds = Dataset.from_list([{"input_ids": e["input_ids"], "completion_mask": e["completion_mask"]} for e in enc])
        n_tok = sum(len(e["input_ids"]) for e in enc)
        cfg = SFTConfig(output_dir=str(OUT / f"{key}_train_test"), per_device_train_batch_size=batch,
                        gradient_accumulation_steps=1, max_steps=steps, learning_rate=1e-4, lr_scheduler_type="cosine",
                        warmup_steps=0.03, weight_decay=0.01,  # float < 1 = ratio of steps (transformers 5) optim="adamw_8bit", bf16=True, logging_steps=1,
                        max_length=2048, packing=False, completion_only_loss=True, save_strategy="no",
                        report_to="none", seed=SEED, dataset_num_proc=1)
        trainer = SFTTrainer(model=model, processing_class=tok, train_dataset=ds, args=cfg)
        batch0 = next(iter(trainer.get_train_dataloader()))
        masked = int((batch0["labels"] == -100).sum())
        timer = StepTimer()
        trainer.add_callback(timer)
        t0 = time.time()
        trainer.train()
        losses = [h["loss"] for h in trainer.state.log_history if "loss" in h]
    warm = 3  # first steps include compilation
    span = timer.times[-1] - timer.times[warm - 1]
    steps_per_s = (len(timer.times) - warm) / span
    tok_per_s = steps_per_s * n_tok / steps
    res = {f"train_b{batch}_peak_mib": mon.process_peak_mib, f"train_b{batch}_steps_per_s": round(steps_per_s, 4),
           f"train_b{batch}_tokens_per_s": round(tok_per_s), f"train_b{batch}_mean_len": round(n_tok / len(enc)),
           f"train_b{batch}_loss_first_last": [round(losses[0], 3), round(losses[-1], 3)],
           f"train_b{batch}_masked_label_tokens_batch0": masked,
           f"train_b{batch}_torch_max_reserved_mib": round(torch.cuda.max_memory_reserved() / 2**20),
           f"train_b{batch}_seconds": round(time.time() - t0)}
    update_result(key, **res)
    print(json.dumps(res, indent=1))


def phase_cleanup(key):
    from huggingface_hub import scan_cache_dir
    info = scan_cache_dir()
    for repo in info.repos:
        if repo.repo_id == CANDIDATES[key]:
            strategy = info.delete_revisions(*[r.commit_hash for r in repo.revisions])
            print(f"deleting {repo.repo_id}: frees {strategy.expected_freed_size / 2**30:.1f} GiB")
            strategy.execute()


def phase_report():
    results = [json.loads(p.read_text(encoding="utf-8")) for p in sorted(OUT.glob("*.json"))]
    L = ["# Step 3: Base model bake-off\n",
         "Data: ParlaMint-TR 5.0 (http://hdl.handle.net/11356/2004), CC BY 4.0, anonymised (see data_card.md).\n",
         f"All models loaded in 4-bit NF4 with Unsloth, thinking off. Bits per character: assistant text of the first "
         f"{N_BPC} validation examples, zero-shot, given the prompt. VRAM: whole-process peak from nvidia-smi "
         f"(minus usage before the run, i.e. the display); limit {LIMIT_MIB} MiB.\n",
         "| Model | Bits/char ↓ | Chars/token | Train peak b=1 (MiB) | Steps/s b=1 | Tokens/s b=1 | "
         "Train peak b=2 (MiB) | Tokens/s b=2 | Gen tokens/s | Fits |",
         "|---|---|---|---|---|---|---|---|---|---|"]
    for r in sorted(results, key=lambda r: r.get("bpc", 9)):
        peak = r.get("train_b1_peak_mib")
        fits = "yes" if peak and peak < LIMIT_MIB else ("no" if peak else "?")
        L.append(f"| {r['model']} | {r.get('bpc', float('nan')):.4f} | {r.get('bpc_chars_per_token', 0):.2f} | "
                 f"{peak or '-'} | {r.get('train_b1_steps_per_s', '-')} | {r.get('train_b1_tokens_per_s', '-')} | "
                 f"{r.get('train_b2_peak_mib', '-')} | {r.get('train_b2_tokens_per_s', '-')} | "
                 f"{r.get('gen_tokens_per_s', '-')} | {fits} |")
    L += ["", "Training test: QLoRA r=16, alpha=32, all linear layers, seq ≤ 2,048, adamw_8bit, bf16, gradient "
          "checkpointing \"unsloth\", on the longest training examples for each tokenizer (worst case for memory). "
          "Steps/s excludes the first 3 steps (compilation).", "",
          "## Decision\n", "_To be filled after review._", ""]
    val = {r["id"]: r for r in load_jsonl(VAL)}
    for r in results:
        L += [f"## Generations: {r['model']}\n"]
        for g in r.get("generations", []):
            prompt = val[g["id"]]["messages"][1]["content"]
            opp = prompt.split("Rakibin konuşması:\n", 1)[1].split("\n\nGörev:", 1)[0]
            L += [f"### {g['id']} ({g['topic']}, {g['n_tokens']} tokens)\n",
                  f"> **Opponent (first 60 words):** {' '.join(opp.split()[:60])} …\n", g["output"].strip(), ""]
    Path("reports/bakeoff.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("wrote reports/bakeoff.md")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", choices=list(CANDIDATES))
    ap.add_argument("--phase", required=True, choices=["bpc", "generate", "train", "cleanup", "report"])
    ap.add_argument("--steps", type=int, default=20)
    ap.add_argument("--batch", type=int, default=1)
    a = ap.parse_args()
    random.seed(SEED)
    if a.phase == "report":
        return phase_report()
    if not a.model:
        ap.error("--model is required for this phase")
    {"bpc": lambda: phase_bpc(a.model), "generate": lambda: phase_generate(a.model),
     "train": lambda: phase_train(a.model, a.steps, a.batch), "cleanup": lambda: phase_cleanup(a.model)}[a.phase]()


if __name__ == "__main__":
    main()
