# v7 S7: data ceiling

Data: ParlaMint-TR 5.0 (http://hdl.handle.net/11356/2004), CC BY 4.0. Derived data: cleaned, structured, de-identified.

Do the training targets beat the base model (Qwen3.5-9B, 4-bit, thinking off) on the same validation prompts?
- Generation as in the v3–v5 evaluations: temperature 0.7, top_p 0.9, repetition penalty 1.1, at most 768 new tokens.
- One blind sheet of 90 pairs, v7 and v3 mixed in random order, rated by a fresh AI agent with the unchanged A/B rubric (`reports/v7_ceiling_sheet.md`).
- Win rate = target wins + ½ ties.

| Criterion | v7 targets (60) | v3 targets (30) | real MPs (calibration) | v4 model (best so far) |
|---|---|---|---|---|
| Fluency | 98% | 93% | 96% | 44% |
| Answers the opponent | 62% | 60% | 22% | 34% |
| Reasoning | 78% | 77% | 48% | 28% |
| Less repetition | 18% | 7% | 57% | 10% |
| Overall | 82% | 73% | 40% | 30% |

**v7 targets win 82% Overall against the base model** (plan bar for training: 65%).

Reference rows come from `reports/version_compare.md`. They used 2022 test prompts, not these validation prompts: compare levels, not pairs.

Position check (Overall, decisive pairs): target won as X 34 / lost as X 9; won as Y 37 / lost as Y 10.

**Audit:**
- All 450 rating lines are filled. A diff against the untouched copy (`outputs/v7_ceiling/sheet_fresh.md`) shows no other change.
- No position bias: the target won 34 of 43 pairs as X and 37 of 47 as Y.

## Reading

- **The data ceiling clears the bar.** Real v7 targets beat the base model in 82% of pairs (Overall).
  - They win on Fluency (98%), Reasoning (78%) and Answers the opponent (62%).
  - They lose on Less repetition (18%): real speech repeats more than the base model's polished text.
- **The ceiling is not the bottleneck.** On these prompts, v3 targets also beat the base (73%), yet the model trained on v3 won only 10% (`reports/version_compare.md`).
  - A clean dataset is necessary but does not guarantee that the trained model reproduces it.
  - Training and decoding (loops, incoherence) were the failure in v1–v5.
- **v7 vs v3:** 82% vs 73% Overall, 62% vs 60% on Answers the opponent. The sample is 60 and 30 pairs, about ±12 points, so the directness gain from v7's pairing does not show clearly under this judge.
  - v7's other gains are not measured here:
    - aligned prompt spans;
    - no placeholders;
    - names de-identified as natural phrases;
    - targets capped at 5 sentences.
- **Comparison with the old calibration (real MPs 40%):** that run used 2022 test prompts, v1's 450-word excerpts and v1's target trimming, so the levels differ.
