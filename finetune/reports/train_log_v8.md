# v8 training log: preference tuning (DPO) of the base model

Data: ParlaMint-TR 5.0 (http://hdl.handle.net/11356/2004), CC BY 4.0, anonymised. The 2022 test set was not used before Step 5.

**Why v8.** v7's supervised model lost the blind A/B test 12% to 88%: it copied the style of real replies, not the answering (`reports/eval_report_v7.md`). On 2026-11-15 we chose one final attempt: DPO that starts from the **base model** and is trained toward the replies a calibrated judge rates best.

## Data (`reports/data_card_v8.md`, `reports/v8_calibration.md`)

- **Prompts:** 1,500 training prompts (750 from v7, 750 from v3, up to 2021-06) and 120 validation prompts (2021 H2).
- **Candidates per prompt:**
  - 3 from the base model (temperature 0.9, top_p 0.95, repetition penalty 1.1, 360 tokens);
  - plus 1 from v7, for the first 500 training prompts and all validation prompts.
- **Where it ran:**
  - Locally: the validation answers and all of v7's answers.
  - On UHeM h200q, the base model's answers for the training prompts plus every judge question:
    - job 563688: 16 min, ~102 core-h;
    - job 563773: failed in 2 s (Windows line endings in the job script), ~0.2 core-h;
    - job 563776: 13 min, ~84 core-h.
- **Judge:** the base model asking "does the reply take up a specific claim the opponent made and argue against it?" (variant `point`).
  - It was chosen by the rule fixed before the run: the highest agreement with a fresh blind AI rater on 60 validation pairs.
  - Agreement: **72%** (bar 60%); 90% where the judge was confident.
- **Pairs:**
  - Chosen = the best usable candidate; rejected = the worst base-model candidate; kept only if the margin was ≥ 0.3.
  - Result: **554 training and 34 validation pairs.**
  - Lengths are equal (102 vs 102 words).
  - 20 chosen replies are v7's.
  - 185 rejected replies have a hard problem: a name (71), minister address (91), cut off (22) or too short (1).
  - I read 22 pairs before training: the chosen reply usually takes up the opponent's point more directly. Both sides contain some garbled words from the high sampling temperature.

## Training (`scripts/v4_dpo.py --init base`)

| | |
|---|---|
| Start and reference | the base model (a fresh LoRA, r 16 / alpha 32, B = 0) |
| Loss | DPO, beta 0.1, + 0.2 × NLL of the chosen reply |
| Optimiser | adamw_8bit, **lr 5e-5** (v4: 2e-5, which continued a trained adapter; the fresh LoRA starts at zero), warm-up 10%, cosine |
| Batch | 1 pair × gradient accumulation 16 |
| Run | 70 steps = 2 epochs, 2026-11-16 01:15–02:02 (47 min incl. reference pass), no early stop |
| Validation DPO loss | 0.693 → 0.637 (step 10) → 0.494 (40) → 0.469 (50) → 0.459 (60) → **0.447 (70)**; improved at every evaluation |
| Validation preference accuracy | 0% → 65% → 71% → 74% → 74% → **76.5%** |
| Training pairs (end) | DPO loss 0.010, accuracy 100%: the second epoch fits the training pairs fully |
| Peak VRAM | 8,862 MiB (limit 11 GB); GPU mean 70.5 °C, max 77 °C over the run and the evaluation |
| Adapter | `outputs/adapter_v8` (best = last step) |

**Smoke test before the run** (32 pairs, 4 steps): validation loss started at exactly ln 2 = 0.693, as expected when the policy and the reference are both the base; the training loss fell; peak 8.5 GB.

**Incidents:**
- **The failed second UHeM job:** cost 2 s. Fixed and resubmitted once, as approved.
- **Low memory, twice:**
  - WSL held 15 GB, mostly file cache from reading the 19 GB model.
  - I dropped the WSL file cache; the jobs themselves were not affected.
  - The waiting loops were stopped twice and restarted.
