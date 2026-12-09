# Training log v3: short argumentative replies

Data: ParlaMint-TR 5.0 (http://hdl.handle.net/11356/2004), CC BY 4.0, anonymised; v3 dataset
(`reports/data_card_v3.md`: 3,698 short replies of 40–110 words, each kept by the base-model judge as arguing
against the shown part of the opponent's speech; validation 140, test 283). Config: `configs/train_v3.yaml`
(as v2 except 2 epochs, learning rate 1e-4, evaluation every 25 steps). Prompt: the web UI chat prompt
(`scripts/chat_prompt.py`, "Kısa ve öz konuş: en fazla 4-5 cümle").

Launched by the autonomous chain `scripts/run_v3_chain.sh` (judge → build → train → plot → chat check → eval),
as part of the agreed further tests and training. Command: `bash scripts/run_full.sh -1 <start + 7 h> 2 8 configs/train_v3.yaml`.

## Result

Finished normally (exit 0, one attempt, no crash, no resume).

| | |
|---|---|
| Duration | 2026-10-25 01:02:32 → 03:06:23 = **2 h 04 min** (464 steps, ~15.8 s/step incl. 19 evaluations) |
| Steps | **464 / 464** = 2 epochs (7,396 examples seen; batch 2 × accum 8) |
| Training loss | 2.637 (step 10) → 2.239 (230, end of epoch 1) → 2.088 (460) |
| Validation loss (140 examples) | 2.368 (25) → 2.254 (200) → 2.248 (225) → 2.253 (250) → 2.250 (300) → 2.245 (400) → **2.2446 (450)** → 2.2448 (464) |
| Best checkpoint | step 450, loaded at the end; adapter saved to `outputs/adapter_v3/` |
| Early stopping | not triggered (validation loss rose on 2 consecutive evaluations at 250–275, never 3) |
| Peak VRAM | torch max reserved 8,470 MiB + context ≈ **8.97 GB** (nvidia-smi max 8,706 MiB; limit 11 GB) |
| GPU | mean 75.6 °C, max 88 °C, ≥ 87 °C in 2% of minutes; power mean 85 W, max 140 W |
| Standby | none: 124 one-minute GPU samples over the run |

![Training and validation loss, v3](train_loss_v3.png)

Reading: validation loss falls quickly during epoch 1, steps up slightly at the start of epoch 2 (step 250) and
then creeps down to a minimum at step 450. The training loss keeps falling in epoch 2 (2.24 → 2.09) while the
validation loss gains only 0.004, so the second epoch is mostly memorisation of the training replies; a single
epoch would have given almost the same model. The validation set is small (140) and is a different task from
v2's, so its loss cannot be compared with v1/v2.

## Incidents

- Before training, the judge step (base model scoring 15,493 candidate pairs) crashed once with
  `cudaErrorUnknown` when started seconds after another GPU process ended. Fixed by computing logits only at
  the last position (`logits_to_keep=1`, peak VRAM 11.8 → 9.6 GB) plus resumable saves and a retry loop.
- Two background watcher shells were stopped while Windows was low on RAM (free RAM fell to
  1.6–2.2 GB during the chain). The training job itself was not affected. Later checks ran as scheduled
  one-shot commands instead.
- The Windows clock moved back one hour (end of summer time) during the evaluation, but the WSL clock did not,
  so the chain log times (WSL) are one hour ahead of the Windows clock from then on. All times in this log are
  WSL times and consistent with each other.
