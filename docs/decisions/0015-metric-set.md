# 0015: Nine country metrics at stake per topic, and debate performance

- **Status:** proposed
- **Date:** 2026-12-13
- **Changed by:** ADR 0020 (economic prosperity became public welfare; business satisfaction
  added), ADR 0023 (directions per side; the final score weighs metrics below 50 more)

## Context

Catalog `1.0` scores every session on three broad metrics: social cohesion, economic stability
and institutional trust. They are too broad to tell topics apart, and every topic had to put a
limit on each of them. The team listed eleven candidate metrics (WBS-4.4). Two were dropped:
party prestige, because the game names no party (NFR-10), and international prestige, because
all fifteen topics are domestic. Two were turned around, so that a higher value is always better
for the country, as the stage 2 prompt says: public tension became social peace, and income
inequality became income equality. Public opinion stays split into cities and the countryside,
measured as satisfaction with living conditions, not as support for one policy: a metric carries
over from session to session, and each session adopts a different policy.

The metrics follow the adopted policy, whoever won (ADR 0007). The team chose to keep this:
the game is about running a country. But then the final score, the mean of the metrics, did
not depend on how well the player debated: a player could lose every session and still gain
points (user story US-06 asks that the player's arguments matter).

## Decision

- **Nine metrics** (catalog `2.0`), each from 0 to 100 and starting at 50: budget, urban
  satisfaction, rural satisfaction, social peace, freedoms, public security, income equality,
  economic prosperity and public services. Each has a Turkish name for the interface and a short
  English description for the judge.
- **Metrics at stake per topic.** A topic names only the four or five metrics it affects in its
  `max_delta`. The judge proposes a change for these, and the others stay unchanged. Both judge
  stages get the descriptions of the topic's metrics (prompt `2-draft`).
- **Benefit and cost.** The choices of `main_benefit` and `main_cost` are the topic's metrics,
  so stage 1 names the metric that stage 2 raises most and the one it lowers most. This replaces
  the three areas of ADR 0010.
- **Limits.** Every topic's limits add up to `TOPIC_STAKE` (40, was 30), and no limit is above
  `MAX_LIMIT` (10). With at most five sessions a metric moves by at most 50 from its start, so
  the 0–100 bounds never cut a change and take nothing from the stake. This replaces the
  relevance weighting of up to 14 in ADR 0010: relevance now shows in which metrics a topic
  names, and in limits from 6 to 10.
- **Debate performance.** A tenth metric, `debate_performance` (0 to 100, starts at 50), is
  the player's own, not the country's. No topic puts it at stake and the judge proposes no
  change for it. The engine changes it after every verdict, also a narrative-only one, by the
  winner and the victory strength: +4, +7 or +10 for a narrow, clear or decisive win, and -5,
  -10 or -15 for a loss. A loss costs more than a win earns. This table is provisional until
  the judge rates the player's arguments itself; only `game.performance_delta` would change.
  The debate stage does not show it among the country's sectors.
- **Final score.** 30% the final debate performance and 70% the mean of the nine country
  metrics (`PERFORMANCE_WEIGHT`), in place of the provisional mean of ADR 0005. The country
  mean moves by at most 40/9 ≈ 4.4 per session, so debate performance decides most of the
  difference between players: with five sessions it moves the score by up to 15 up or down.
- **Old games.** Migration 0009 deletes every game without debate performance with its
  sessions, turns and verdicts. Games of catalog `1.0` and earlier store the three old metrics: they cannot be played on or
  shown, and their scores do not compare with the new ones. The leaderboard starts again. Users
  stay. The downgrade does not bring the games back.

## Consequences

- Every topic needs limits for the metrics it affects, at most 10 each and 40 in all, and every
  metric must be at stake in at least one topic; tests check both. Rural satisfaction is at
  stake in six of the fifteen topics.
- Verdicts show all ten metrics. Country metrics outside the topic have no proposed change and
  stay as they were. Debate performance has no proposed change either and moves with every
  verdict.
- A player can still lose a debate and see the country improve, but their score falls with
  their debate performance. The contract (0.7.1) names `debate_performance` and the weights.
- The metric names and the limits need the team's review before merge (NFR-10, WBS-4.4).
- The judge evaluation set (WBS-4.6, FR-18) is tagged with catalog `2.0` and prompt `2-draft`.
