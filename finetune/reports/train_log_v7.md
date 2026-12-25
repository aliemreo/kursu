# Step 4: training log (v7)

Data: ParlaMint-TR 5.0 (http://hdl.handle.net/11356/2004), CC BY 4.0. Config `configs/train_v7.yaml` (same settings as v3/v5: fresh LoRA r 16 / alpha 32 on the 4-bit base, 2 epochs, lr 1e-4 cosine, warm-up 3%, batch 2 x accum 8, eval/save every 25 steps, best 3 kept by validation loss). Data: `data/processed/v7/train.jsonl` (4,342: 3,333 rebuttal + 1,009 position), `val.jsonl` (134).

## Launch 2026-11-15 16:50 (configs/train_v7.yaml)

- **Smoke test** (`outputs/smoke_b2x8_v7`; 50 steps on 200 examples):
  - training loss 2.76 -> 2.20;
  - peak VRAM 8,750 MiB;
  - checkpoint-25 saved, and the run resumed from it after a simulated interruption at step 30.
- **Throughput test:** 14.29 s/step, 610 tokens/s, peak VRAM about 8,866 MiB; one full evaluation 51 s.
- **Steps:** 544 = 2 epochs of 272 (as v3/v5: max_steps -1, epochs decide; the 7-hour deadline still stops the run).
- **Command** (WSL, through `scripts/background_job.ps1`): `bash scripts/run_full.sh -1 2026-11-15T23:50 2 8 configs/train_v7.yaml`
- **Expected finish** about **19:55**; deadline (hard stop) **23:50**.
- **Approval:** launch approved 2026-11-15 16:50.

## Result (run ended 2026-11-15 18:24, exit 0)

![Loss curve](train_loss_v7.png)

| | |
|---|---|
| Steps | 350 of 544 (1.29 epochs); **early stop**: validation loss rose 3 evaluations in a row (rule from plan Step 4) |
| Best checkpoint | **step 275** (epoch 1.01), validation loss **2.2595** → `outputs/adapter_v7` (weights identical to `run_v7/checkpoint-275`, max abs diff 0.0) |
| Validation loss | 2.3795 (step 25) → 2.2595 (step 275) → 2.2635 / 2.2639 / 2.2650 (steps 300–350) |
| Training loss | 2.545 (step 10) → 2.031 (step 350); mean of the last 5 logs 2.067 |
| Duration | 92 min (16:50:20 – 18:24:12); 14.0 s/step in steps; one evaluation 38 s |
| Peak VRAM | 8,632 MiB (nvidia-smi); torch reserved 8,470 MiB; limit 11 GB |
| GPU | mean 75.2 °C, max 77.2 °C (never ≥ 87 °C); mean 87 W, max 107 W |
| Incidents | none: 1 attempt, no resume, no gaps over 150 s in `outputs/gpu_v7.log` (no standby); keep-awake request released and the display timeout restored to 5 min at the end |

**Reading.**
- The best point is the end of the first epoch.
- At the start of epoch 2 (step 272), the training loss falls by about 0.13 at once, from about 2.2 to about 2.08. Validation loss rises slightly from the next evaluation onward. This is the usual sign of memorising repeated examples, so the second epoch added nothing.
- The rise is small (+0.005), and the early-stop rule ended the run as designed.
- Validation losses are not comparable with v3/v5: those runs used a different validation set and different targets.

Next: Step 5 evaluation on the v3 2022 test set (same 50 prompts as v3–v5).
