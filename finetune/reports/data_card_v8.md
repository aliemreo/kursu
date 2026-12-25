# Data card v8: preference pairs for the base model

Data: ParlaMint-TR 5.0 (http://hdl.handle.net/11356/2004), CC BY 4.0, anonymised.

Prompts: real opponent excerpts from v7 and v3 training prompts (2011 – 2021-06) and validation prompts (2021 H2). Replies are **generated**: 3 per prompt by the base Qwen3.5-9B (adapter off) and 1 by v7 (`scripts/v8_sample.py`: temperature 0.9, top_p 0.95, repetition penalty 1.1, 360 tokens). They are ranked by the base model as a pairwise judge (`scripts/v8_judge.py`). The 2022 test set is not used.

## Rule

- Judge: variant **point**, repetition weight 0, chosen by agreement with the blind AI rater on validation pairs (`reports/v8_calibration.md`: 72% on 60 pairs).
- Score = mean probability of being preferred over the other usable candidates − weight × repetition.
- Not usable (score −1): cut at the token limit, under 20 words, looping, minister address, 2+ placeholders, a real name.
- Chosen = best usable candidate of either source (judge score ≥ 0.5); rejected = the lowest-scoring base-model candidate; kept if the margin ≥ 0.3.

## Counts

| Stage | Count |
|---|---|
| samples | 5480 |
| problem_base_name | 94 |
| problem_v7_cut | 2 |
| problem_v7_minister | 22 |
| problem_v7_name | 8 |
| problem_base_cut | 31 |
| problem_base_minister | 108 |
| problem_base_too_short | 1 |
| train_prompts | 1500 |
| train_margin_too_small | 926 |
| train_no_good_sample | 17 |
| train_too_few_usable | 3 |
| train_pairs | 554 |
| train_chosen_from_v7 | 20 |
| val_prompts | 120 |
| val_margin_too_small | 85 |
| val_no_good_sample | 1 |
| val_pairs | 34 |
| val_chosen_from_v7 | 2 |

Train pairs: mean words chosen 102, rejected 102 (length bias check); mean judge score chosen 0.86, rejected 0.41; repetition chosen 0.012, rejected 0.011.
Chosen from v7: 20 of 554; prompts from v7 / v3: 260 / 294.
Rejected with a problem: {'name': 71, 'cut': 22, 'minister': 91, 'too_short': 1}.
