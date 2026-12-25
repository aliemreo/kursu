# 0008: Opponent fine-tuning experiment

- **Status:** accepted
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

## Amendment (2026-12-25): v8 is the game's opponent model

The text above is unchanged. This section records, after the fact, a decision that no ADR recorded
when it was made.

- **What.** The game's opponent model is v8: Qwen3.5-9B with a LoRA trained by preference tuning
  (DPO) from the base model. The mock opponent still works without it.
- **When.** v8 was trained and evaluated on 2026-11-16. The opponent adapter for it (#30) and its
  Modal deployment (#34) were merged on 2026-12-12. Staging was running v8 by the play-test of
  2026-12-16 (ADR 0021); the exact day it was switched on is not recorded.
- **Result against the bar.** v8 does not meet the bar set above. It won 64% of 50 blind A/B pairs
  against the base model (bar: 65%; about ±13 points at this sample size), and its bits per
  character are worse than the base model's (1.168 against 1.135). It passed the Turkish share
  (100%) and memorisation checks. The anonymiser found no name leaks, but 3 of the 50 replies
  repeat a real name it had missed in the prompt. The pairs were rated by a blind AI agent.
- **Why it was used anyway.** No reason was written down at the time. What the records show: v8 was
  the best version by a wide margin (next best: v4, 30%), and in the game it answered the player
  better than the plain base model with the same prompt (3.32 against 2.93 of 5, ADR 0021). That
  second measurement came after the adoption and is why ADR 0021 keeps the fine-tune.
- **Who.** Ali Emre Özcan started the integration and wrote the adapter (#30), approved by Furkan Kalay and
  merged by Ömer Faruk Ekmekçi. Ömer Faruk Ekmekçi wrote the deployment (#34), approved by Ali Emre
  Özcan. ADR 0021 (#57) was approved by Furkan Kalay. These were reviews of the code changes. The
  separate review of the model itself that this ADR asks for is not recorded.
- **What changed since the evaluation.** The game no longer sends the training prompt (ADR 0021), so
  the evaluation above describes v8 as trained, not v8 in play.

Reports: `finetune/reports/{data_card,train_log,eval_report,model_card}_v8.md`,
`finetune/reports/version_compare.md`; deployment: `finetune/deploy/modal_v8.py`. v6 was prepared
but not run, so it has no reports. v8 has no file in `configs/`: its settings are the arguments in
`finetune/scripts/run_v8_chain.sh`.
