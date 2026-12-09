# Training log v5: back-translated rebuttal prompts

Data: ParlaMint-TR 5.0 (http://hdl.handle.net/11356/2004), CC BY 4.0, anonymised. v5 dataset
(`reports/data_card_v5.md`): 2,677 training and 137 validation examples. Targets are real MP passages; prompts (the
opponent text) were written by the base model from each passage, so every target argues against its prompt. Why:
`reports/version_compare.md` (v1–v4 all fell back on generic Assembly speech). Config: `configs/train_v5.yaml`
(same settings as v3: fresh LoRA on the base, 2 epochs, lr 1e-4, evaluation every 25 steps).

Chain: `scripts/run_v5_chain.sh` (passages → back-translation → build → train → plot → chat check → eval), one
background job via `scripts/background_job.ps1`. The display timeout was set to never before the smoke tests
(no Modern Standby during the run: the latest Kernel-Power event stayed 507 at every check).

## Data steps

| Step | Script | Time | Result |
|---|---|---|---|
| Passage pool + judge | `scripts/v5_passages.py` | 00:51 → 01:30 (39 min) | 16,600 passages judged (16,000 train, 600 val); P ≥ 0.8: 5,108 train (32%), 241 val (40%) |
| Back-translation | `scripts/v5_backtranslate.py` | 01:30 → 04:49 (3 h 19 min) | 5,328 opponent texts (60% claims, 40% speech excerpts), batch 10, ~2.2 s per passage |
| Verify + build | `scripts/02_build_v5.py` | 04:49 → 05:04 (15 min) | 4,579 passed the checks, 2,814 passed the judge (P ≥ 0.9); 2,677 train / 137 val after the topic cap |

## Result

Finished normally (exit 0, one attempt, no crash, no resume).

| | |
|---|---|
| Duration | 05:04:55 → 06:28:04 = **1 h 23 min** (336 steps, ~12.5 s/step incl. 14 evaluations) |
| Steps | **336 / 336** = 2 epochs (5,376 examples seen; batch 2 × accum 8) |
| Training loss | 2.493 (step 10) → 2.138 (170, end of epoch 1) → 2.030 (330) |
| Validation loss (137 examples) | 2.186 (25) → 2.115 (100) → 2.092 (200) → 2.090 (250) → **2.086 (336)** |
| Best checkpoint | step 336 (last), loaded at the end; adapter saved to `outputs/adapter_v5/` |
| Early stopping | not triggered |
| Peak VRAM, training | torch max reserved 8,470 MiB + context ≈ **8.97 GB** (nvidia-smi max 8,734 MiB) |
| Peak VRAM, whole chain | 10,628 MiB whole GPU (during back-translation); limit 11 GB |
| GPU | mean 83 °C, max 88 °C; power mean 85 W (full cooling, no standby); 432 one-minute samples |

![Training and validation loss, v5](train_loss_v5.png)

Reading: validation loss falls through both epochs and is still at its minimum at the last step; unlike v3, the
second epoch did not stall (v3: 2.248 → 2.245 in epoch 2; v5: 2.092 → 2.086). The validation set is a different
task from v3's (back-translated prompts), so the absolute values cannot be compared across versions.

## Incidents

- None during the run. In the smoke tests the first back-translation instruction sometimes produced the passage's
  own view instead of the opposing one; fixed before launch by a two-part answer (the passage's view first, then
  the opposing side), see `reports/data_card_v5.md`.
- The dataset is smaller than planned (2,677 instead of ~3,000–3,700): the passage judge kept 32% (smoke test: 38%)
  and the pair judge 61%.
