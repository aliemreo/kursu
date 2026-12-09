"""Step 4: QLoRA training with Unsloth + TRL, resumable.

Modes:
  --mode smoke       50 steps on 200 examples, eval/save every 25 steps. Use --stop-at 30 to interrupt on purpose,
                     then rerun the same command: it must resume from checkpoint-25 and finish at step 50.
  --mode throughput  30 steps on random training examples; reports tokens/s and the max_steps that fit the budget.
  --mode full        the real run; resumes automatically from the last checkpoint in paths.output_dir.

Usage: python scripts/04_train.py --mode smoke [--batch 2 --accum 8] [--stop-at 30]
       python scripts/04_train.py --mode full --max-steps N --deadline 2026-10-21T09:00
Loss is computed on assistant tokens only (system and user masked). Thinking is off.
"""
import argparse
import datetime as dt
import json
import random
import re
import shutil
import sys
import time
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).parent))
from common import SEED, ChatFormatter, GpuMonitor, add_lora, load_jsonl, load_model, save_json  # noqa: E402


def encode_rows(rows, fmt, max_len):
    out, dropped = [], 0
    for r in rows:
        e = fmt.encode(r["messages"])
        if len(e["input_ids"]) > max_len:
            dropped += 1
            continue
        out.append({"input_ids": e["input_ids"], "completion_mask": e["completion_mask"]})
    return out, dropped


def checkpoints(output_dir):
    return sorted(Path(output_dir).glob("checkpoint-*"), key=lambda p: int(p.name.split("-")[1]))


def make_callbacks(cfg, deadline, stop_at, budget_log):
    from transformers import TrainerCallback

    class KeepBest(TrainerCallback):
        """Keep the `keep_best` checkpoints with the lowest eval loss, plus the latest one (for resuming)."""

        def on_save(self, args, state, control, **kw):
            evals = {h["step"]: h["eval_loss"] for h in state.log_history if "eval_loss" in h}
            ckpts = checkpoints(args.output_dir)
            if not ckpts:
                return
            latest = ckpts[-1]
            scored = sorted((evals[int(c.name.split("-")[1])], c) for c in ckpts
                            if int(c.name.split("-")[1]) in evals)
            keep = {c for _, c in scored[:cfg["keep_best"]]} | {latest}
            for c in ckpts:
                if c not in keep:
                    shutil.rmtree(c, ignore_errors=True)

    class RiseStop(TrainerCallback):
        """Stop when validation loss has risen on `early_stop_rises` consecutive evaluations."""

        def on_evaluate(self, args, state, control, metrics=None, **kw):
            losses = [h["eval_loss"] for h in state.log_history if "eval_loss" in h]
            n = cfg["early_stop_rises"]
            if len(losses) > n and all(losses[-i] > losses[-i - 1] for i in range(1, n + 1)):
                print(f"early stop: eval loss rose {n} times in a row: {losses[-n - 1:]}", flush=True)
                control.should_training_stop = True

    class Deadline(TrainerCallback):
        """Evaluate, save and stop at the wall-clock deadline (time budget); also evaluate and save at the last step,
        so the final steps are considered when the best checkpoint is loaded (evaluations otherwise come only every
        `eval_save_every` steps). --stop-at exits without saving (smoke test of resuming)."""

        def on_step_end(self, args, state, control, **kw):
            last = state.max_steps > 0 and state.global_step >= state.max_steps
            if deadline and dt.datetime.now() >= deadline:
                print(f"deadline {deadline:%H:%M} reached at step {state.global_step}: evaluating, saving, stopping",
                      flush=True)
                last = True
                control.should_training_stop = True
            if last and args.eval_strategy != "no":
                control.should_evaluate = True
                control.should_save = True
            if stop_at and state.global_step >= stop_at:
                print(f"--stop-at {stop_at}: simulated interruption (no save at this step)", flush=True)
                raise SystemExit(3)

    class StepLog(TrainerCallback):
        def on_log(self, args, state, control, logs=None, **kw):
            if logs:
                print(json.dumps({"step": state.global_step, "time": f"{dt.datetime.now():%H:%M:%S}", **logs}),
                      flush=True)
                with open(budget_log, "a", encoding="utf-8") as f:
                    f.write(json.dumps({"step": state.global_step, "t": time.time(), **logs}) + "\n")

    return [KeepBest(), RiseStop(), Deadline(), StepLog()]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default="configs/train.yaml")
    ap.add_argument("--mode", required=True, choices=["smoke", "throughput", "full"])
    ap.add_argument("--batch", type=int)
    ap.add_argument("--accum", type=int)
    ap.add_argument("--max-steps", type=int)
    ap.add_argument("--deadline", help="ISO local time, e.g. 2026-10-21T09:00")
    ap.add_argument("--stop-at", type=int, help="smoke test: exit at this step to test resuming")
    a = ap.parse_args()
    cfg = yaml.safe_load(open(a.config, encoding="utf-8"))
    random.seed(SEED)
    batch = a.batch or cfg["batch"]["per_device"]
    accum = a.accum or cfg["batch"]["grad_accum"]
    stem = Path(a.config).stem
    sfx = "" if stem == "train" else "_" + stem.removeprefix("train_")  # configs/train_v2.yaml -> _v2
    out_dir = Path(cfg["paths"]["output_dir"] if a.mode == "full" else f"outputs/{a.mode}_b{batch}x{accum}{sfx}")
    out_dir.mkdir(parents=True, exist_ok=True)
    if a.mode == "throughput":  # timings come from this log; a rerun must not mix in old steps
        (out_dir / "steps.jsonl").unlink(missing_ok=True)
    deadline = dt.datetime.fromisoformat(a.deadline) if a.deadline else None

    import torch
    from datasets import Dataset
    from trl import SFTConfig, SFTTrainer

    with GpuMonitor(interval=0.2) as mon:
        model, tok, cls = load_model(cfg["model"], cfg["max_seq_length"])
        model = add_lora(model, cls, r=cfg["lora"]["r"], alpha=cfg["lora"]["alpha"])
        fmt = ChatFormatter(tok)
        train_rows, val_rows = load_jsonl(cfg["paths"]["train"]), load_jsonl(cfg["paths"]["val"])
        rng = random.Random(SEED)
        if a.mode == "smoke":
            train_rows, val_rows = rng.sample(train_rows, 200), val_rows[:50]
            every, max_steps = 25, 50
        elif a.mode == "throughput":
            n_full_train = len(train_rows)
            train_rows, val_rows = rng.sample(train_rows, 30 * batch * accum), val_rows[:50]
            every, max_steps = 10**9, 30
        else:
            every, max_steps = cfg["eval_save_every"], a.max_steps or cfg["max_steps"] or -1
        train, dropped_t = encode_rows(train_rows, fmt, cfg["max_seq_length"])
        val, dropped_v = encode_rows(val_rows, fmt, cfg["max_seq_length"])
        print(f"train {len(train):,} (dropped {dropped_t} > {cfg['max_seq_length']} tokens), val {len(val):,} "
              f"(dropped {dropped_v}); batch {batch} x accum {accum}; max_steps {max_steps}", flush=True)

        o = cfg["optim"]
        args = SFTConfig(
            output_dir=str(out_dir), per_device_train_batch_size=batch, per_device_eval_batch_size=batch,
            gradient_accumulation_steps=accum, num_train_epochs=cfg["epochs"], max_steps=max_steps,
            learning_rate=o["lr"], lr_scheduler_type=o["scheduler"], warmup_steps=o["warmup"],
            weight_decay=o["weight_decay"], optim=o["name"], bf16=True, logging_steps=1 if a.mode != "full" else 10,
            eval_strategy="steps" if a.mode != "throughput" else "no", eval_steps=every,
            save_strategy="steps" if a.mode != "throughput" else "no", save_steps=every, save_total_limit=None,
            load_best_model_at_end=a.mode != "throughput", metric_for_best_model="eval_loss", greater_is_better=False,
            max_length=cfg["max_seq_length"], packing=cfg["packing"], completion_only_loss=cfg["assistant_only_loss"],
            report_to="none", seed=cfg["seed"], data_seed=cfg["seed"], dataset_num_proc=1)
        trainer = SFTTrainer(model=model, processing_class=tok, train_dataset=Dataset.from_list(train),
                             eval_dataset=Dataset.from_list(val), args=args,
                             callbacks=make_callbacks(cfg, deadline, a.stop_at, out_dir / "steps.jsonl"))
        resume = bool(checkpoints(out_dir)) and a.mode != "throughput"
        if resume:
            print(f"resuming from {checkpoints(out_dir)[-1].name}", flush=True)
        t0 = time.time()
        result = trainer.train(resume_from_checkpoint=resume or None)
        secs = time.time() - t0
        if a.mode == "throughput":  # time one evaluation to budget the evaluations of the full run
            t1 = time.time()
            trainer.evaluate()
            eval_s_per_example = (time.time() - t1) / len(val)

    reserved = torch.cuda.max_memory_reserved() / 2**20
    hist = trainer.state.log_history
    summary = {
        "mode": a.mode, "model": cfg["model"], "batch": batch, "accum": accum, "steps": trainer.state.global_step,
        "seconds": round(secs), "resumed": resume,
        "peak_mib_nvidia_smi": mon.process_peak_mib, "peak_mib_torch_reserved": round(reserved),
        "peak_mib_estimate": round(reserved) + 500,  # + CUDA context, see reports/bakeoff.md
        "train_loss": [round(h["loss"], 4) for h in hist if "loss" in h],
        "eval_loss": [(h["step"], round(h["eval_loss"], 4)) for h in hist if "eval_loss" in h],
        "best_checkpoint": trainer.state.best_model_checkpoint, "train_runtime": result.metrics.get("train_runtime"),
    }
    if a.mode == "throughput":
        steps_log = [json.loads(l) for l in open(out_dir / "steps.jsonl", encoding="utf-8")]
        times = [s["t"] for s in steps_log if "loss" in s]
        warm = 3
        s_per_step = (times[-1] - times[warm - 1]) / (len(times) - warm)
        tokens = sum(len(x["input_ids"]) for x in train) / max_steps
        # Budget: 7 h minus a fixed margin (model load, final best-checkpoint load and save), and every 250 steps one
        # evaluation on the full validation set plus a checkpoint save (~60 s). Capped at one epoch.
        n_val_full = len(load_jsonl(cfg["paths"]["val"]))
        margin_s, save_s = 15 * 60, 60
        eval_s = eval_s_per_example * n_val_full
        per_step = s_per_step + (eval_s + save_s) / cfg["eval_save_every"]
        budget_s = cfg["time_budget_hours"] * 3600 - margin_s
        epoch_steps = -(-n_full_train // (batch * accum))
        summary.update(s_per_step=round(s_per_step, 2), tokens_per_step=round(tokens),
                       tokens_per_s=round(tokens / s_per_step), eval_seconds_full_val=round(eval_s),
                       steps_per_epoch=epoch_steps,
                       max_steps_for_budget=min(epoch_steps, int(budget_s / per_step)))
    if a.mode != "throughput":
        trainer.save_model(str(out_dir / "adapter_best"))
        tok.save_pretrained(str(out_dir / "adapter_best"))
        if a.mode == "full":
            shutil.copytree(out_dir / "adapter_best", cfg["paths"]["adapter_dir"], dirs_exist_ok=True)
    save_json(out_dir / "summary.json", summary)
    print(json.dumps({k: v for k, v in summary.items() if k != "train_loss"}, indent=1))
    print(f"train loss first/last: {summary['train_loss'][:1]} / {summary['train_loss'][-1:]}")


if __name__ == "__main__":
    main()
