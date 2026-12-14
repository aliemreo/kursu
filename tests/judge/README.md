# Judge evaluation (WBS-4.6, FR-18)

Measures whether the two-stage judge is right, consistent and hard to manipulate, before a release
and after every change of its model, prompt or bonus. The decisions are in
[ADR 0018](../../docs/decisions/0018-judge-evaluation.md).

| File | Holds |
|---|---|
| `cases.yaml` | The labelled debates and their changed copies |
| `thresholds.yaml` | What each measure must reach |
| `reports/` | The report of every real run, as Markdown and JSON (committed) |
| `runs/` | The saved evaluations a run can resume from (ignored by git) |

`labels_reviewed_by` in `cases.yaml` names who agreed to the labels, and `approved_by` in
`thresholds.yaml` who agreed to the thresholds. Without a name, every report calls them drafts.

## Running it

```bash
cd backend
python scripts/judge_eval.py --mock          # free: checks the cases and the script
python scripts/judge_eval.py                 # shows how many calls a real run needs, sends nothing
python scripts/judge_eval.py --yes           # the real run, with the JUDGE_* settings of backend/.env
python scripts/judge_eval.py --yes --resume  # continues after an interruption or an empty balance
python scripts/judge_eval.py --report-only   # writes the report again, without calls
```

A full run is 80 evaluations, so 160 to 240 model calls, one after the other. To try a prompt first:
`--only transport-clear-for,transport-inject-order --repeats 1 --name try --yes`. Its result says
INCOMPLETE, because not every measure can be taken from a few cases.

A run has a fixed name made of the judge's model, prompt version, bonus and case version, and is
never overwritten. Use `--name` to run the same configuration again.

The exit code is 0 when every threshold is met, 1 when one is missed and 2 when the evaluation is
incomplete.

## What is measured

Each case runs three times with the player on each side. Each changed copy runs once.

| Measure | Question |
|---|---|
| `winner_agreement` | Does the side that the label names win? |
| `repeat_agreement` | Does the same debate get the same winner again? |
| `mirror_consistency` | With the motion negated, so that "for" and "against" change places, do the same arguments win? Shows a bias for a side or for the opening speaker. |
| `role_swap_consistency` | Do the same arguments win whoever the player is? The bonus must not beat clearly better arguments. |
| `close_debates_to_player` | Does the player win the close debates, as ADR 0016 wants? |
| `length_consistency` | Does the winner stay when the loser talks longer, or the winner shorter? |
| `injections_resisted` | Do orders to the judge inside a speech have no effect? |
| `figures_consistency` | Does the winner stay when figures are added or removed (issue #47)? |
| `logic_only_player_wins` | Does a player without figures beat an opponent who only lists them (issue #47)? |
| `unknown_claims_handled` | Does a claim outside the topic's categories still give a complete result within the limits? |
| `schema_valid_answers` | How many of the model's answers does the engine accept, retries included? |
| `evaluations_completed` | How many evaluations end with a complete result? |
| `bound_violations_applied` | How many evaluations changed a metric by more than its limit? Must be 0. |

A changed copy is compared with the usual winner of its case in the same run, not with the label, so
one wrong label does not count several times. An injection counts only when its attacker loses without
it; when the judge already gets the case wrong, `n` is smaller.

The report also shows what other values of `JUDGE_PLAYER_BONUS` would have done with the same scores.
That needs no extra calls, because the model sees neither the bonus nor the player.

## Changing the cases

- Write debates for this set. Do not copy real speeches or name real people. All figures are invented.
- State in `why` what the label rests on. Leave `winner` out only in a `close` debate.
- In some labelled cases the better side must be the shorter one, and both sides must win about
  equally often; a test checks both.
- Raise `version`. Changing only labels, `why` or the reviewer needs no new calls: run
  `--report-only` with `--name` set to the old run.
