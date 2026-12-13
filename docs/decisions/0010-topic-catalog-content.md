# 0010: Topic catalog content

- **Status:** proposed; the categories `main_benefit` and `main_cost` and the limits are
  replaced by ADR 0015
- **Date:** 2026-12-12

## Context

WBS-3.4 replaces the placeholder catalog (`0.1-placeholder`) with real content: at least five
topics with two positions, outcome categories, metric-delta limits and a safe rule for outcomes the
categories do not cover (FR-17, NFR-10, R-01, R-10). A game has at most `SESSION_LIMIT` (5)
sessions and never repeats a topic, so with five topics every five-session game debates the same
set. Every topic needs at least two verbatim ParlaMint-TR excerpts per side (ADR 0006), and the
frontend shows category and choice ids through its own Turkish label table.

## Decision

- **Fifteen topics** (catalog `1.0`): the five placeholder topics, kept with their ids and texts,
  and ten new ones: single-use plastics, workplace childcare, street security cameras, central
  exam support, food donation, intern pay, school canteens (healthy products only, with a price
  cap), daylight saving time, earthquake insurance and municipal city restaurants. Fifteen gives
  three five-session games without a repeated topic; more topics would add excerpts to find and
  verify and topics to review faster than they add variety.
- **Selection.** A topic is a concrete policy that the Grand National Assembly has debated, with
  arguments for both positions in ParlaMint-TR 5.0, and that students can argue without personal
  stakes. Candidates without a counter-position in the corpus (bicycle lanes, rainwater
  harvesting), whose debate there is mostly partisan (local seeds), that are too sensitive for a
  scored game (disability employment quotas, presumed organ donation) or whose motion was too
  weak to debate (compulsory coding lessons) were dropped. No position names a party or a
  politician. Security cameras and city restaurants are debated in the corpus mostly along party
  lines; their motions are general, and only excerpts without party statements are used.
- **Excerpts.** Two per side of every topic, 60 in all, found with `scripts/parlamint.py`,
  checked with `verify` against the corpus, and free of party and person names.
- **Categories.** Every topic offers the global `main_benefit` and `main_cost`, whose choices are
  the areas of the three metrics, so stage 2 can map them onto metrics. Each topic adds its own
  `most_affected` category: the group the adopted policy affects most, from a shared vocabulary
  (students, employers, public budget …). `general_public` is always one of its choices, so the
  judge rarely needs `other`, which would cost the session its metric changes.
- **Limits.** Every topic's `max_delta` adds up to the same total, `TOPIC_STAKE` (30), so every
  topic puts the same total at stake in a session; a topic only spreads it over the metrics by
  relevance (for example school meals: social cohesion 14, economic stability 10, institutional
  trust 6). Every metric starts at 50 and stays within 0–100, so it can move by at most 50 in a
  game. In games of up to three sessions no limit can reach a bound, and the best possible score
  is the same for every draw. In games of four or five sessions the bounds can cut part of the
  stake: with every change at its limit, the best score is 89.3–90 for four sessions and
  93.3–100 for five, depending on the draw. Limits of at most 10 per metric would remove this
  but flatten every topic to about 10/10/10; the relevance weighting is kept instead.
- **Uncovered outcomes.** Every topic uses `unknown_claim_rule: narrative_only` with zero
  `neutral_deltas`: when the judge chooses `other`, the session gets its narrative and no metric
  changes, and the verdict is marked for review (ADR 0005). The `neutral` rule is not used: its
  deltas would apply whichever side won, although the metrics follow the adopted policy (ADR 0007).
- **Labels.** Category and choice ids stay in English, because the judge model sees only the ids.
  Their Turkish names are in `frontend/src/lib/labels.ts`; a backend test fails if a catalog id
  has no label there.

## Consequences

- Running and finished games keep their topic snapshots (ADR 0003); a session of an unfinished
  game started on `0.1-placeholder` is judged with the new categories and limits.
- Every new topic needs two verified excerpts per side, labels for any new choice, and limits
  that add up to `TOPIC_STAKE`; tests check all three.
- The topic texts and the selection need the team's review before merge (NFR-10).
- Retrieval and citations (FR-19) can use the excerpts of all fifteen topics.
