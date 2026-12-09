# Step 4: Training log

Data: ParlaMint-TR 5.0 (http://hdl.handle.net/11356/2004), CC BY 4.0, anonymised (see data_card.md).
Base model: Qwen3.5-9B (`unsloth/Qwen3.5-9B`), chosen in Step 3 (bakeoff.md). Config: `configs/train.yaml`.

## Smoke test (2026-10-21, 00:50–01:19)

50 steps on 200 training examples, batch 2 × gradient accumulation 8 (effective 16), evaluation and checkpoint
every 25 steps on 50 validation examples. Interrupted on purpose at step 30 (`--stop-at 30`, no save), then the
same command was run again.

| Check (plan) | Result | |
|---|---|---|
| Loss goes down | train 2.45 → 2.08–2.18 (last 10 steps); eval 2.184 (step 25) → 2.176 (step 50) | pass |
| Peak VRAM under 11 GB | torch max reserved 8,490 MiB, + context ≈ **8.99 GB**; nvidia-smi (0.2 s sampling) 8,986 MiB | pass |
| A checkpoint saves | `checkpoint-25` written (adapter, optimiser, scheduler, RNG state) | pass |
| Training resumes from it | second run printed `resuming from checkpoint-25`, continued at step 26, finished at 50; best checkpoint (step 50) loaded at the end | pass |

Batch 2 × 8 fits with ~2 GB to spare, so the fallback to 1 × 16 is not needed.

The loss falls partly because 50 steps × 16 = 800 sequences cover the 200 examples about 4 times; the smoke
test checks the mechanics, not the learning rate.

### Incident: Modern Standby during the smoke test

The laptop entered Modern Standby at 01:10:30 (event 506, "Reason: Idle Timeout") and woke at 01:12:04, although
the AC sleep and hibernation timeouts had been set to 0. This laptop only supports S0 low-power idle: when the
display turns off after its idle timeout (5 min on AC), the system enters standby. Training paused and continued
on wake; no data was lost.

Fix for the main run: the display stays on its normal timeout (OLED screen), and the run is
wrapped in `scripts/keep_awake_run.ps1`, which holds a Windows "system required" power request while training
runs. Tested: the request is set and released (`outputs/keep_awake.log`). Not yet verified: that the request
blocks Modern Standby on idle (`powercfg /requests` needs an admin terminal). If it does not, the run pauses
during standby and resumes on wake; gaps in `outputs/gpu.log` would show it.

## Main run: how to start

From the project folder in Windows PowerShell, with the laptop on AC power:

```
powershell -ExecutionPolicy Bypass -File scripts\start_training.ps1
```

It checks AC power, disables sleep and hibernation on AC, runs the 30-step throughput test (~10–15 min),
computes `max_steps` for the 7-hour budget (including one full validation evaluation and save every 250 steps,
capped at one epoch), appends the numbers below, and launches the run in a hidden window with a deadline of
start + 7 h. Add `-DryRun` to see the numbers without launching.

## Launch 2026-10-21 08:51

- Throughput test: 26.68 s/step, 659 tokens/s, peak VRAM ≈ 8872 MiB (torch 8372 + context), one full evaluation ≈ 458 s.
- max_steps = **845** of 1500 per epoch (13520 examples seen; batch 2 x accum 8).
- Command (WSL): `bash scripts/run_full.sh 845 2026-10-21T15:51 2 8`
- Deadline (hard stop): **15:51**; expected finish a little before it.

### Incident: thermal throttling, run restarted at 09:02 with max_steps 600

The first 10 steps took 32–82 s each instead of the 26.7 s measured in the throughput test. nvidia-smi showed
`sw_thermal_slowdown: Active`, the SM clock at 1,290 of 3,105 MHz, and power swinging between 50 and 114 W at
86–88 °C. At that speed the run would have hit the 15:51 deadline near step 640 of 845, with two problems: the
cosine learning-rate schedule (planned for 845 steps) would not have finished, and the steps after the last
evaluation (step 500) would have been ignored when loading the best checkpoint.

Changes, made 10 steps (~6 min) into the run:

- `scripts/04_train.py`: the last step and the deadline now always trigger an evaluation and a save, so the final
  steps count when the best checkpoint is chosen.
- **max_steps 845 → 600** (9,600 examples, 40% of one epoch), sized for the throttled speed: ~36 s/step plus one
  full evaluation (~458 s) and save every 250 steps, with a 15-minute margin. Same deadline (15:51, 7 hours after
  the first launch), so the time budget is unchanged.
- The aborted run's logs are kept as `outputs/train_aborted_0851.log` and `outputs/gpu_aborted_0851.log`.
- Command (WSL): `bash scripts/run_full.sh 600 2026-10-21T15:51 2 8`, launched through `scripts/keep_awake_run.ps1`.

The cause of the heat is outside the code (fan profile, airflow, a closed lid or ambient temperature). A cooler
laptop would make each step faster; the run then simply ends before the deadline.

## Result of the main run

Finished normally at **15:20:04** (exit 0, one attempt, no crash, no resume needed), 31 minutes before the deadline.

| | |
|---|---|
| Duration | 09:02:09 → 15:20:04 = **6 h 18 min** (training 6 h 15 min, ~37.5 s/step average incl. evaluations) |
| Steps | **600 / 600** (9,600 training examples seen, 40% of one epoch) |
| Training loss | 2.463 (step 10) → 2.123 (step 600); mean of the last 50 steps 2.133 |
| Validation loss | 2.161 (step 250) → 2.137 (step 500) → **2.137 (step 600)** |
| Best checkpoint | step 600, loaded at the end; adapter saved to `outputs/adapter_best/` |
| Early stopping | not triggered (validation loss never rose) |
| Peak VRAM | torch max reserved 8,470 MiB + context ≈ **8.97 GB**; nvidia-smi 8,636 MiB (limit 11 GB) |
| GPU | mean 86.6 °C, max 89 °C, ≥ 87 °C in 55% of minutes; power mean 77 W, max 118 W (thermally throttled throughout) |
| Standby | none: 378 one-minute GPU samples with no gap > 150 s; the keep-awake request held |

![Training and validation loss](train_loss.png)

Reading: most of the gain comes in the first ~70 steps (adapting to the format and the parliamentary register),
then the loss falls slowly. Validation loss improves 2.161 → 2.137 and is flat between steps 500 and 600, where
the cosine schedule brings the learning rate to zero. No sign of overfitting (validation never rises). Whether
the model rebuts better is for Step 5 (bits per character on the 2022 test set, blind A/B, leak checks).

### Final configuration

As in `configs/train.yaml`: Qwen3.5-9B (`unsloth/Qwen3.5-9B`), 4-bit NF4 base, LoRA r = 16, alpha = 32,
dropout 0, all linear layers (q, k, v, o, gate, up, down); sequence length 2,048; batch 2 × gradient
accumulation 8 (effective 16); adamw_8bit, learning rate 1e-4, cosine schedule, 3% warm-up, weight decay 0.01;
bf16; gradient checkpointing "unsloth"; loss on assistant tokens only; no packing; thinking off; seed 3407;
evaluation and save every 250 steps plus at the last step; **max_steps 600** (time-capped, see the incident above).

### Incidents (summary)

1. Smoke test, 01:10: Modern Standby on display idle; training paused and resumed. Fixed for the main run with a
   system-required power request (`scripts/keep_awake_run.ps1`); no standby during the main run.
2. Main run, 08:51: thermal throttling made steps ~35% slower than measured; restarted after 10 steps with
   max_steps 600 instead of 845 and an evaluation at the last step and at the deadline.
3. During the run, Windows ran low on RAM (2.7 of 31.4 GB free) because the WSL VM held ~14.4 GB, mostly file
   cache. Training was not affected. A monitoring shell was stopped because of the memory pressure.
