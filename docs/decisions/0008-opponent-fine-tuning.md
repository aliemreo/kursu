# 0008: Opponent fine-tuning experiment

- **Status:** proposed
- **Date:** 2026-12-10

## Context

The Project Plan lists fine-tuning the opponent model as optional scope ("if GPU, data and time
allow"), with PEFT/QLoRA as optional tooling. Risks R-06 (GPU, model access or quality limits the
opponent) and R-08 (open-weight models write poor Turkish) are about the opponent's model. A
prompted base model is the baseline, so the game must not depend on a fine-tune.

## Decision

- **Separate folder.** The experiment lives in `finetune/` with its own pinned
  `requirements.txt`. Its training stack (Unsloth, torch, TRL) never enters `backend/`, and CI does
  not install or run it.
- **A fixed plan before any training run.** `finetune/README.md` fixes the data rules, the base-model
  bake-off, the training settings and the success bar before the first run; deviations are
  recorded in the reports where they were made.
- **Data.** ParlaMint-TR 5.0 (CC BY 4.0), anonymised before training: party and person names
  never reach prompts or targets (NFR-10). 2022 is held out as the test set and never used for
  training or model selection.
- **Measured against the base model.** Bits per character on the test set, a blind A/B
  comparison of rebuttals, name leaks, Turkish share and memorisation. The fine-tune counts as good
  only if it beats the base on bits per character and wins at least 65% of the blind A/B pairs.
- **Nothing committed but code and reports.** Corpus, processed data, checkpoints and weights stay
  out of the repository (`.gitignore`).

## Consequences

- The game keeps working with the mock and prompted opponents whatever the experiment finds.
- Using a fine-tuned model in the game is a separate decision: it would go through the opponent
  adapter (WBS-4.1, WBS-4.3) and its own review.
- Each training version adds its configuration, data card, training log and evaluation report, so
  results stay comparable across versions.
