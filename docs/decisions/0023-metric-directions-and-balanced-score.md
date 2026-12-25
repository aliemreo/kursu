# 0023: Metric directions per side, and a final score that rewards a balanced country

- **Status:** accepted
- **Date:** 2026-12-17
- **Changes:** ADR 0015 (final score, benefit and cost), ADR 0020 (catalog 3.0), ADR 0007
  (stage 2)

## Context

The game is about running a country: the player should pick, session by session, the side whose
policy the country needs now, and win the debate for it. The final score is 70% the country and
30% debate performance (ADR 0015).

A staging play-test of 45 sessions (2026-12-17, prompt `5-draft`) and the code showed that the
metrics did not support this:

- **Stage 2 chooses both direction and size.** For the same topic and adopted side, the sign of
  a change flipped between sessions (cameras rejected: security -4 and +3).
- **Rejecting a motion was free.** The judge measured the against side from the motion, not from
  the country today: not spending was a saving and not installing cameras a gain in freedom. Of
  100 changes after a rejection, 10 were negative; after an adoption, 36 of 106. A strong player
  gained 14.0 country points per session on the against side and 7.9 on the for side.
- **The main cost did not fall.** After a rejection, the metric named `main_cost` rose in 20 of
  22 sessions; three verdicts named the same metric as benefit and cost.
- **The mean ignores a collapse.** A metric at 40 and one at 60 cancel out, and every session
  raised the country on balance, so the final country mean of all nine games lay between 51.6
  and 56.1.

## Decision

- **Changes are measured from the country as it is today.** A policy that is not adopted saves
  nothing and frees nothing. A side that keeps the present situation moves the metrics little.
- **Each side has its effects in the catalog.** `TopicConfig.effects` gives, for `for` and
  `against`, a typical signed change for metrics of `max_delta`; a metric left out is 0. The
  sign is the only direction stage 2 may move the metric in, and a 0 metric must not move. The
  judge still chooses the size, from 0 to the limit, from the policy as the winner defended it
  (scope, phasing, safeguards). Only concrete commitments count, and a cost that the winner
  offsets moves to another metric (state support for interns costs the budget).
- **The engine checks the direction.** `validate_quantitative` rejects a change against the
  adopted side's direction, or a change of a 0 metric; the judge tries again with the reason
  (FR-11), and after the last try the result is narrative-only. `validate_qualitative` requires
  `main_benefit` to be a metric the winner's side raises and `main_cost` one it lowers, when the
  side has such a metric.
- **The judge gets the directions.** Stage 1 gets every side's directions, to choose the
  benefit and the cost; stage 2 gets the adopted side's direction and typical change per metric,
  and the schema narrows each change to its sign. Prompt `6-draft`.
- **A rejected problem stays.** Where the against side leaves the motion's problem unsolved, its
  effects lower that metric a little (traffic, unpaid internships, import dependence: -1 or -2).
  Doing nothing is not free.
- **Every metric can be raised.** Each metric has at least one side that raises it by 2 or more,
  so that a fallen metric can be repaired. For this, an employer relieved of a burden is more
  satisfied (business satisfaction +1 or +2 where the against side drops a duty), and the
  against side of street cameras now limits the cameras there are today (freedoms +2).
- **Catalog 4.0.** Effects for all 15 topics (table below). Urban green space puts the budget at
  stake instead of social peace (expropriation costs), and food donation instead of public
  services (tax incentives). The against position of street cameras adds "mevcut kameralara
  kayıt ve erişim sınırı getirilmeli". Daylight saving keeps public welfare.
- **Balanced final score.** Each country metric counts `country_value(v)`: `50 + 0.5 (v - 50)`
  at or above the balance point `BALANCE_POINT` (50), and `50 - 3 (50 - v)` below it
  (`ABOVE_WEIGHT` 0.5, `BELOW_WEIGHT` 3). The final score is `0.7 × mean(country_value) + 0.3 ×
  debate performance`, cut to 0–100 and rounded to one decimal. A metric 10 points below 50
  costs as much as six metrics 10 points above it earn.
- **Old games.** Migration 0012 recomputes the final score of every finished game with the new
  formula, so the leaderboard compares like with like; the downgrade restores the old formula.
  Stored verdicts do not change.

Typical changes when a side is adopted (B budget, U urban and R rural satisfaction, P social
peace, F freedoms, S security, E income equality, W public welfare, Bs business satisfaction,
Sv public services):

| Topic | For adopted | Against adopted |
|---|---|---|
| public-transport | E+5 W+3 U+3 Sv+2 B-5 | Sv+5 U+4 E-1 B-5 |
| renewable-energy | R+3 W+3 B-4 Bs-2 Sv-2 | Bs+3 Sv+2 B-1 W-2 |
| remote-work | U+4 W+2 B+2 Sv-2 P-1 | Sv+1 U-2 |
| school-meals | E+5 Sv+4 R+2 U+2 B-8 | E+3 Sv+2 R+1 B-3 |
| urban-green | U+5 Sv+3 W-3 E-2 B-4 | W+2 E+1 U-2 |
| single-use-plastics | U+4 R+4 Bs-6 W-2 F-2 | U+2 R+1 Bs+1 W-1 |
| workplace-childcare | E+5 W+4 Sv+2 Bs-6 | Sv+4 E+3 W+2 Bs+1 B-5 |
| street-cameras | S+6 U+2 F-6 B-5 | S+2 P+2 F+2 U+1 B-4 |
| exam-support | E+5 R+3 Sv+2 P+1 B-5 | Sv+4 E+2 R+2 B-3 |
| food-donation | E+4 W+2 P+2 Bs-4 | Bs+2 E+1 W+1 B-2 |
| intern-pay | E+4 W+3 P+2 Bs-6 B-1 | Bs+2 E-1 |
| school-canteens | Sv+4 E+3 F-3 Bs-6 | Sv+2 Bs+2 E-1 |
| daylight-saving | S+3 R+3 U+1 W-2 | (none) |
| earthquake-insurance | B+5 S+1 R-4 E-2 F-3 | S+5 R+1 E+1 B-5 |
| city-restaurants | E+5 U+3 Sv+2 B-5 Bs-3 | E+4 U+1 Bs+2 B-4 |

## Alternatives

- **Fixed changes without the judge** (not taken): the policy as defended, its scope and its
  safeguards would no longer matter.
- **Setting a wrong-signed change to 0** (not taken): it would apply output the judge did not
  give; FR-11 asks for a retry.
- **A quadratic penalty below 50** (not taken): a single collapsed metric would decide the whole
  score, and a player cannot work it out.
- **A random, unbalanced country at the start, and showing the directions to the player**
  (later): in a simulation they matter most for choosing sides, but they change the contract and
  the interface, which the code freeze (2026-12-25) leaves no time for.

## Consequences

- The mean net change of a session is +1.9 for an adopted motion and +2.3 for a rejected one
  (play-test: +6.2 and +11.0). Tests keep the two within 0.5 of each other, and check that every
  metric has a side that raises it by 2 or more.
- A simulation of 4,000 five-session games on catalog 4.0 (the player wins every session):
  choosing by the country's state beats the better of always for and always against by 0.9
  country points from an even start and by 1.6 from a start of ±15. Debate performance still
  moves the final score far more (up to 7.5 points between a decisive win and a decisive loss),
  so country strategy is a tie-breaker until the start is unbalanced.
- Freedoms has one side that raises it; the budget two. Most policies cost money, so the budget
  tends to fall over a game; topic choice (ADR 0017) lets a player avoid the dearest topics.
- The best final score is now 82.5 (every metric at 100 counts 75). Scores are compared, not
  read as a percentage.
- The judge evaluation (FR-18, ADR 0018) ran again on catalog 4.0 (2026-12-20). On prompt
  `6-draft` only 52% of evaluations completed: the model answered `metric_effects` as a
  category, and stage 2 gave the budget a sign against the side's direction (with `json_object`
  output the model never sees the schema). Prompt `7-draft` explains `metric_effects` apart from
  the categories, gives stage 2 one `metric_rules` entry per metric with its `allowed_change`
  range, and says that a "-" budget is a cost against today; the engine ignores category keys
  that were not asked for, and stage 2 is not called when the adopted side changes nothing. On
  `7-draft` every threshold is met (99% completed, 96% of answers accepted). A side without
  effects, such as keeping today's clock, has no benefit or cost to choose: the judge answers
  "other" there, which gives the same result (no changes).
- The effects are the team's reading of a fictional country, not a forecast (NFR-10). They are
  to be reviewed with the content owner of WBS-3.4.
