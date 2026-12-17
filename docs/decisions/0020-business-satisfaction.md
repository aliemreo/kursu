# 0020: Business satisfaction as a tenth country metric, and public welfare

- **Status:** proposed
- **Date:** 2026-12-15
- **Changes:** ADR 0015 (metric set)

## Context

The metric "economic prosperity" (catalog 2.0, ADR 0015) stood for "the wealth of households and
businesses". Several topics put an obligation or a cost on businesses: workplace childcare,
intern pay, the plastics ban, food donation, canteen price caps. Under one metric, a policy that
helps households at the expense of employers could not show both effects, and the judge had to
net them into one number.

## Decision

- **Economic prosperity becomes public welfare** (`public_welfare`, "Halk refahı"): the living
  standard of households, their income, purchasing power and jobs. The id changes too, because
  the judge sees the id next to the description.
- **A new metric, business satisfaction** (`business_satisfaction`, "İş dünyası memnuniyeti"):
  how satisfied businesses, from small shops to large employers, are with their costs,
  obligations and room to run and grow. The name follows "Kentte memnuniyet" and "Kırsalda
  memnuniyet"; a neutral word is used, as the game takes no side (NFR-10).
- **Seven topics put it at stake**, and each still puts 40 points at stake with at most 10 per
  metric (catalog 3.0). Where a topic needed room for it, the metric it affects least left:

  | Topic | Business satisfaction | Public welfare | Left the topic |
  |---|---|---|---|
  | workplace-childcare | 10 | 8 | urban satisfaction |
  | intern-pay | 10 | 8 | (budget and social peace lowered) |
  | single-use-plastics | 10 | 8 | public services |
  | food-donation | 10 | 6 | urban satisfaction |
  | school-canteens | 10 | (none) | economic prosperity was about the canteen businesses |
  | city-restaurants | 8 | (none) | economic prosperity was about the restaurants |
  | renewable-energy | 8 | 8 | urban satisfaction |

  Public-transport, remote-work, urban-green and daylight-saving keep their limits, with public
  welfare in place of economic prosperity. The other topics do not change.
- As before, the metrics follow the adopted policy, whoever wins: when workplace childcare is
  adopted, business satisfaction falls; when it is rejected, it rises. The judge decides the
  direction from the policy; the code needs no rule per topic.
- **Migration 0011** renames the metric in stored games and verdicts (the game's metrics, the
  metric changes, the stage 2 report, and the main benefit and cost of the stage 1 report) and
  gives every game the new metric at 50. Nothing is deleted.

## Consequences

- The final score averages ten country metrics instead of nine. Scores already on the
  leaderboard stay as they were stored.
- The judge evaluation of WBS-4.6 ran on catalog 2.0; it has to run again on catalog 3.0 before
  the test report uses it.
- The contract does not change: the metrics are a configurable list. The client needs only the
  two Turkish labels.
