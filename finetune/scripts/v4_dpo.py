"""Preference tuning step 3 (v4, v6): DPO of a fine-tuned adapter on judge-ranked pairs of its own replies.
Defaults are v4's (start from outputs/adapter_v3, pairs in data/processed/v4); v6 passes --init outputs/adapter_v5
--data data/processed/v6 --run outputs/dpo_v6 --adapter-out outputs/adapter_v6; v8 passes --init base (a fresh LoRA:
start and reference = the base model) --data data/processed/v8 --run outputs/dpo_v8 --adapter-out outputs/adapter_v8.

Plain PyTorch loop instead of TRL's DPOTrainer, for control on this 4-bit hybrid model:
  - the LoRA is created as in Step 4 (common.add_lora, Unsloth gradient checkpointing) and loaded with the start
    adapter's weights; the reference model is that same adapter before training (its log-probabilities are computed
    once at the start and cached), so the KL anchor is the start model, not the base;
  - each sequence is its own forward pass (batch 1, no padding), log-probabilities only over the reply and its
    end-of-turn token (logits_to_keep = reply length + 1);
  - loss = -log sigmoid(beta * ((pi_c - ref_c) - (pi_r - ref_r))) + alpha * NLL(chosen) per token (the NLL term
    keeps the chosen replies likely, so the model does not drift away from fluent text);
  - adamw_8bit, linear warm-up then cosine decay, gradient accumulation over GRAD_ACCUM pairs;
  - validation on the validation pairs every EVAL_EVERY steps (DPO loss, preference accuracy, margin); the best
    adapter by validation DPO loss is saved to --adapter-out; stops early after 3 rising evaluations or at
    the deadline.
Logs: <run>/log.jsonl, summary <run>/summary.json (v4: outputs/dpo_v4).

Usage (WSL): python scripts/v4_dpo.py [--epochs 2] [--lr 2e-5] [--beta 0.1] [--alpha 0.2] [--deadline ISO]
             [--init DIR] [--data DIR] [--run DIR] [--adapter-out DIR]
             [--limit N]  (smoke test: N training pairs, no save)
"""
import os

os.environ["UNSLOTH_RETURN_LOGITS"] = "1"  # Unsloth otherwise skips logits in training mode
import unsloth  # noqa: F401,E402  (before transformers/peft)
import argparse  # noqa: E402
import datetime as dt  # noqa: E402
import json  # noqa: E402
import math  # noqa: E402
import random  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
from pathlib import Path  # noqa: E402

sys.path.insert(0, str(Path(__file__).parent))
from common import SEED, ChatFormatter, GpuMonitor, add_lora, load_jsonl, load_model, save_json  # noqa: E402

BASE, INIT, DATA = "unsloth/Qwen3.5-9B", "outputs/adapter_v3", "data/processed/v4"
RUN, ADAPTER = "outputs/dpo_v4", "outputs/adapter_v4"
GRAD_ACCUM, EVAL_EVERY, WARMUP = 16, 10, 0.1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--epochs", type=int, default=2)
    ap.add_argument("--lr", type=float, default=2e-5)
    ap.add_argument("--beta", type=float, default=0.1)
    ap.add_argument("--alpha", type=float, default=0.2)
    ap.add_argument("--deadline", help="ISO local time")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--init", type=Path, default=Path(INIT), help="start and reference adapter, or 'base' for a fresh LoRA (v8)")
    ap.add_argument("--data", type=Path, default=Path(DATA), help="folder with train.jsonl and val.jsonl pairs")
    ap.add_argument("--run", type=Path, default=Path(RUN), help="logs and cached reference log-probabilities")
    ap.add_argument("--adapter-out", type=Path, default=Path(ADAPTER))
    a = ap.parse_args()
    deadline = dt.datetime.fromisoformat(a.deadline) if a.deadline else None
    RUN_DIR, OUT = a.run, a.adapter_out

    import bitsandbytes as bnb
    import torch
    import torch.nn.functional as F
    from peft import set_peft_model_state_dict
    from safetensors.torch import load_file

    torch.manual_seed(SEED)
    train, val = load_jsonl(a.data / "train.jsonl"), load_jsonl(a.data / "val.jsonl")
    if a.limit:
        train, val = train[:a.limit], val[:max(4, a.limit // 4)]
    RUN_DIR.mkdir(parents=True, exist_ok=True)
    log_f = open(RUN_DIR / ("smoke.jsonl" if a.limit else "log.jsonl"), "a", encoding="utf-8")

    def log(rec):
        rec["time"] = dt.datetime.now().isoformat(timespec="seconds")
        log_f.write(json.dumps(rec) + "\n")
        log_f.flush()
        print(rec, flush=True)

    with GpuMonitor(interval=0.5) as mon:
        model, tok, cls = load_model(BASE, 2048)
        model = add_lora(model, cls)
        if str(a.init) == "base":
            # v8: a fresh LoRA (B = 0), so the start and the reference model are the base model itself
            src = "a fresh LoRA on the base model"
        else:
            res = set_peft_model_state_dict(model, load_file(str(a.init / "adapter_model.safetensors")))
            unexpected = [k for k in res.unexpected_keys if "lora" in k]
            missing = [k for k in res.missing_keys if "lora_" in k]
            assert not unexpected and not missing, f"{a.init} did not load: {unexpected[:3]} {missing[:3]}"
            src = f"LoRA weights from {a.init}"
        fmt = ChatFormatter(tok)
        params = [p for p in model.parameters() if p.requires_grad]
        print(f"start: {src}; {sum(p.numel() for p in params) / 1e6:.1f} M trainable", flush=True)

        def encode(pair, which):
            e = fmt.encode(pair["prompt"] + [{"role": "assistant", "content": pair[which]}])
            return torch.tensor([e["input_ids"]], device="cuda"), sum(e["completion_mask"])

        def logp(ids, c):
            logits = model(input_ids=ids, use_cache=False, logits_to_keep=c + 1).logits[:, :-1, :].float()
            lp = torch.log_softmax(logits, -1).gather(-1, ids[:, -c:].unsqueeze(-1)).squeeze(-1)
            return lp.sum(), c

        # reference = the start adapter before any update
        ref_path = RUN_DIR / ("ref_smoke.json" if a.limit else "ref_logps.json")
        ref = json.loads(ref_path.read_text()) if ref_path.exists() else {}
        model.eval()
        t0 = time.time()
        with torch.no_grad():
            for n, p in enumerate(train + val):
                if p["id"] in ref:
                    continue
                ref[p["id"]] = [logp(*encode(p, "chosen"))[0].item(), logp(*encode(p, "rejected"))[0].item()]
                if n % 50 == 0:
                    save_json(ref_path, ref)
                    print(f"reference log-probs {n}/{len(train) + len(val)} in {time.time() - t0:.0f} s", flush=True)
        save_json(ref_path, ref)

        def pair_loss(p):
            (lc, cc), (lr_, _) = logp(*encode(p, "chosen")), logp(*encode(p, "rejected"))
            rc, rr = ref[p["id"]]
            margin = a.beta * ((lc - rc) - (lr_ - rr))
            dpo = -F.logsigmoid(margin)
            return dpo + a.alpha * (-lc / cc), dpo.item(), margin.item()

        def evaluate():
            model.eval()
            d, m, acc = [], [], 0
            with torch.no_grad():
                for p in val:
                    _, dl, mg = pair_loss(p)
                    d.append(dl)
                    m.append(mg)
                    acc += mg > 0
            model.train()
            return sum(d) / len(d), sum(m) / len(m), acc / len(val)

        opt = bnb.optim.AdamW8bit(params, lr=a.lr, weight_decay=0.0)
        total = max(1, math.ceil(len(train) * a.epochs / GRAD_ACCUM))
        warm = max(1, int(WARMUP * total))
        sched = torch.optim.lr_scheduler.LambdaLR(
            opt, lambda s: (s + 1) / warm if s < warm else 0.5 * (1 + math.cos(math.pi * (s - warm) / max(1, total - warm))))
        vl, vm, va = evaluate()
        log({"step": 0, "val_dpo": round(vl, 4), "val_margin": round(vm, 4), "val_acc": round(va, 3)})
        best, rises, prev, step, vl0 = vl, 0, vl, 0, vl
        rng = random.Random(SEED)
        order = []
        for _ in range(a.epochs):
            ep = list(train)
            rng.shuffle(ep)
            order += ep
        model.train()
        t0, run_d, run_m, run_acc, k = time.time(), 0.0, 0.0, 0, 0
        stop = None
        for i, p in enumerate(order, 1):
            loss, dl, mg = pair_loss(p)
            (loss / GRAD_ACCUM).backward()
            run_d, run_m, run_acc, k = run_d + dl, run_m + mg, run_acc + (mg > 0), k + 1
            if i % GRAD_ACCUM and i != len(order):
                continue
            torch.nn.utils.clip_grad_norm_(params, 1.0)
            opt.step()
            sched.step()
            opt.zero_grad(set_to_none=True)
            step += 1
            rec = {"step": step, "of": total, "train_dpo": round(run_d / k, 4), "train_margin": round(run_m / k, 4),
                   "train_acc": round(run_acc / k, 3), "lr": sched.get_last_lr()[0],
                   "s_per_step": round((time.time() - t0) / step, 1),
                   "peak_mib": round(torch.cuda.max_memory_reserved() / 2**20)}
            run_d, run_m, run_acc, k = 0.0, 0.0, 0, 0
            if step % EVAL_EVERY == 0 or step == total:
                vl, vm, va = evaluate()
                rec.update(val_dpo=round(vl, 4), val_margin=round(vm, 4), val_acc=round(va, 3))
                if vl < best:
                    best, rec["best"] = vl, True
                    if not a.limit:
                        model.save_pretrained(str(OUT))
                        tok.save_pretrained(str(OUT))
                rises = rises + 1 if vl > prev else 0
                prev = vl
                if rises >= 3:
                    stop = "validation DPO loss rose on 3 consecutive evaluations"
            log(rec)
            if deadline and dt.datetime.now() >= deadline:
                stop = "deadline"
            if stop:
                break
        summary = {"steps": step, "of": total, "stopped": stop or "completed", "best_val_dpo": best,
                   "initial_val_dpo": vl0,
                   "train_pairs": len(train), "val_pairs": len(val), "epochs": a.epochs, "lr": a.lr, "beta": a.beta,
                   "alpha": a.alpha, "grad_accum": GRAD_ACCUM, "peak_mib_torch_reserved":
                   round(torch.cuda.max_memory_reserved() / 2**20), "adapter_saved": OUT.exists(),
                   "init": str(a.init), "data": str(a.data)}
    summary["peak_mib_nvidia_smi_process"] = mon.process_peak_mib
    if not OUT.exists() and not a.limit:
        # validation never improved on the start: save the last state so later steps still run, and say so
        summary["note"] = f"validation DPO loss never improved on the start; {OUT} = last state"
        model.save_pretrained(str(OUT))
        tok.save_pretrained(str(OUT))
    save_json(RUN_DIR / ("smoke_summary.json" if a.limit else "summary.json"), summary)
    print(summary)


if __name__ == "__main__":
    main()
