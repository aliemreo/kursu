# 0015: Nine game metrics, at stake per topic

- **Status:** proposed
- **Date:** 2026-12-13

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
- **Final score.** It stays the provisional mean of the final metric values (ADR 0005). The
  mean now moves by at most 40/9 ≈ 4.4 per session, against 10 with three metrics, so final
  scores lie closer together.
- **Old games.** Migration 0009 deletes the games of catalog `1.0` and earlier with their
  sessions, turns and verdicts. They store the three old metrics: they cannot be played on or
  shown, and their scores do not compare with the new ones. The leaderboard starts again. Users
  stay. The downgrade does not bring the games back.

## Consequences

- Every topic needs limits for the metrics it affects, at most 10 each and 40 in all, and every
  metric must be at stake in at least one topic; tests check both. Rural satisfaction is at
  stake in six of the fifteen topics.
- Verdicts show all nine metrics. Those outside the topic have no proposed change and stay as
  they were.
- The metric names and the limits need the team's review before merge (NFR-10, WBS-4.4).
- The judge evaluation set (WBS-4.6, FR-18) is tagged with catalog `2.0` and prompt `2-draft`.
