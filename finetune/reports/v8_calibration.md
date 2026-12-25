# v8 judge calibration

Data: ParlaMint-TR 5.0 (http://hdl.handle.net/11356/2004), CC BY 4.0, anonymised. Validation prompts (2021 H2) only; the 2022 test set is not used.

A fresh blind AI rater (the A/B test's rubric) rated 60 pairs of candidate replies (base model and v7 samples, `outputs/v8_calib/sheet.md`). Each judge variant (`scripts/v6_judge.py` prompts; base model, thinking off; pairwise variants in both orders) and repetition weight predicts the rater's choice; agreement counts the pairs the rater did not tie.

Rule fixed before the run: the highest agreement with the rater's Overall wins; it must reach 60% on at least 20 pairs.

Rater's Overall: {'X': 30, 'Y': 30}. In base-vs-v7 pairs the rater preferred: {'base': 24, 'v7': 4}.

| Variant | Repetition weight | Agrees with Overall | Pairs | Same, judge margin ≥ 0.3 | Pairs | Agrees with Answers the opponent | Pairs |
|---|---|---|---|---|---|---|---|
| overall | 0 | 69% | 60 | 75% | 40 | 81% | 56 |
| overall | 1 | 70% | 60 | 76% | 41 | 82% | 56 |
| overall | 2 | 70% | 60 | 75% | 44 | 82% | 56 |
| overall | 4 | 70% | 60 | 74% | 43 | 79% | 56 |
| answers | 0 | 69% | 60 | 75% | 36 | 76% | 56 |
| answers | 1 | 70% | 60 | 76% | 37 | 77% | 56 |
| answers | 2 | 68% | 60 | 77% | 39 | 75% | 56 |
| answers | 4 | 70% | 60 | 72% | 40 | 75% | 56 |
| point | 0 | 72% | 60 | 90% | 21 | 75% | 56 |
| point | 1 | 68% | 60 | 95% | 21 | 68% | 56 |
| point | 2 | 67% | 60 | 95% | 21 | 66% | 56 |
| point | 4 | 65% | 60 | 88% | 25 | 66% | 56 |

**Chosen: point, weight 0: 72% on 60 pairs → used for v8.**

Repetition measure alone vs the rater's "Less repetition": 90% of 21 pairs. Position bias: mean P(first reply) 0.41 (0.50 = none; both orders are averaged, so it cancels).
