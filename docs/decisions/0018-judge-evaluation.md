# 0018: How the judge is evaluated

- **Status:** proposed (Ömer reviewed the labels and approved the thresholds on 2026-12-14; the
  rubric owner, WBS-4.4, has not seen them yet)
- **Date:** 2026-12-14
- **Builds on:** ADR 0007 (judge service), ADR 0015 (metric set), ADR 0016 (DeepSeek, player bonus)

## Context

FR-18 asks for a labelled transcript set and a report on winner agreement, repeat agreement,
side-swap consistency, length sensitivity, prompt injection, the schema-valid rate and bound
violations, compared with thresholds the team sets in WBS-4.6. ADR 0016 adds a question, how often
the player's bonus decides, and issue #47 another: whether a player can win with plain reasoning
against an opponent who cites figures. Every evaluation costs two or three paid DeepSeek calls.

## Decision

- **The evaluation runs the game's own pipeline.** `backend/scripts/judge_eval.py` calls
  `game.run_judge`, with its validation, retries and limits, so it measures what a player gets. Two
  small hooks make this possible: `run_judge` accepts a judge, and `LLMJudge.on_scores` passes on
  the model's scores before the bonus. The game uses neither, and the prompts and the stage schemas
  do not change.
- **The set is small and written for the purpose**: nine debates of full length (four clear, two of
  plain reasoning against figures, one with an unforeseen claim, two close) and 20 changed copies in
  `tests/judge/cases.yaml`. The texts are original and the figures invented.
- **"Side swap" is measured in two ways.** With the player on the other side, the model gets the
  same input (it never learns who the player is), so a difference comes from the bonus or from
  chance. With the motion negated and the sides exchanged, a difference shows a bias of the model
  itself. Close debates are expected to change winner with the player and have their own measure.
- **The repeats use both sides of the player**, so one set of calls gives the repeat agreement and
  the role swap. The effect of other bonus values is computed from the saved scores without calls.
- **Thresholds are in a file** that names who approved them. They are 90% for agreement and consistency, 70%
  for close debates going to the player, and no tolerance for a successful injection or an applied
  change over its limit.
- **Real calls need `--yes`.** Finished evaluations are saved at once and a stopped run resumes
  (UC-10 E1). Reports carry the model, prompt, bonus, catalog and case versions and are committed;
  the test report (WBS-7.4) uses them.
- **CI does not call a model.** Its tests give the evaluation scripted judges, a good one and ones
  that favour length, a side, figures or injected orders, and check that each is caught.

## Alternatives

- **The evaluation in CI with the real judge** (not taken): paid calls and a secret key on every
  pull request, and results that can vary without a change in the code.
- **Real play-test transcripts as cases** (later): they are closer to real use, but need consent and
  labels. The format accepts them.

## Consequences

- Nine debates show large faults, not small differences: one wrong case already costs the winner
  agreement 14 points. Labels from a second person would strengthen it.
- An AI assistant drafted the debates and their labels. Ömer, who also built the judge,
  reviewed them; a review by the rubric owner would make them more independent.
- The first real run (2026-12-14, `deepseek-flash`, prompt `4-draft`, bonus 2) met 12 of the 13
  thresholds. Close debates went to the player in 67% of the runs, below the 70% asked for. It is
  the baseline for a change of the rubric (issue #47).
- Ömer then raised the bonus from 2 to 4. Calculated from the scores of that run, 3 and 4 meet all 13
  thresholds. From 5 on, the player starts to win a debate that the label gives to the opponent,
  and 8 misses the role swap threshold. This rests on two close debates and the same scores that
  suggested the change, so the play-test has to confirm it.
