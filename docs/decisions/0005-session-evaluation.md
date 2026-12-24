# 0005: Session evaluation, results and the leaderboard

- **Status:** accepted
- **Date:** 2026-12-06

## Context

WBS-3.3 runs the two-stage judge on a closed session and applies its result (FR-09 to FR-13,
UC-05, UC-06). API contract v0.3 already describes the evaluation endpoint, the session statuses
`evaluation_failed` and `evaluated`, and the result kinds `full`, `narrative_only` and `neutral`.
The Requirements Specification left open whether a change beyond a metric's bounds is rejected or
capped, and left the retry limit and AI timeouts to the design phase. Until now the judge rules
(`validate_verdict`, `apply_deltas`) existed but were not called, and they checked both stages
together, accepted a missing metric and let a NaN change through every range check.

## Decision

- **No draws.** The judge always names a winner; a close debate is a `narrow` victory. Every
  verdict therefore adopts a policy (FR-12). `draw` is removed from the contract, and the mock
  judge gives a tie to the opponent. Migration 0007 turns stored v0.2 draws into narrow opponent
  wins; they had changed no metric.
- **Each stage is validated on its own.**
  - Stage 1: every category of the topic is chosen exactly once from its options, `other` needs
    an explanation, the narrative is not empty, and at least one evidence item cites a turn of
    the transcript.
  - Stage 2: exactly one finite change per configured metric, each within the topic's
    `max_delta`. NaN and infinity are refused by the schema and again by the rules.
  - A failed stage 1 makes the session `evaluation_failed`: metrics are unchanged and the
    player can repeat the evaluation. A failed stage 2 gives a `narrative_only` result that keeps
    the last rejected proposal and the reason. The reason is an English diagnostic text for the
    team: players see one fixed Turkish sentence instead (since 2026-12-25).
- **Uncovered outcomes.** Any `other` choice skips stage 2, and the topic's
  `unknown_claim_rule` decides: `narrative_only`, or `neutral` with the topic's
  `neutral_deltas` (0 by default; WBS-3.4 sets real values).
- **Review flag.** `verdicts.needs_review` marks uncovered outcomes and rejected stage 2 reports
  for the team (R-10). It is not part of the API; there is no operator screen yet.
- **Retries with feedback.** Each stage is tried `1 + JUDGE_RETRIES` times (default 1 retry).
  Why a report was rejected is passed to the next try in `JudgeRequest.feedback`, so a real
  adapter can send a more constrained prompt. Timeouts and unavailability are retried without
  feedback. Every failed try is logged with its stage and reason (logger `app.game`).
- **Time budget.** Each try may take `AI_TIMEOUT_SECONDS` (45 s), and one evaluation, both
  stages together, at most `EVALUATION_BUDGET_SECONDS` (100 s), below the frontend's 120 s.
  Without the budget the worst case would be 2 stages × 2 tries × 45 s = 180 s. A try that the
  budget cuts short ends its stage. The values are set again once a real model is measured
  (WBS-4.3, WBS-4.5).
- **Bounds.** A change beyond the topic's `max_delta` is rejected. A valid change that would
  take a metric past its own minimum or maximum stops at that bound and is stored and shown as
  `capped`, never cut silently.
- **Store, then apply.** Like an opponent turn, no lock is held while the judge works: the state
  is checked under the game row lock, the lock is released, the judge runs, and the verdict is
  stored under the lock only if no other request stored one meanwhile (`evaluated`, first
  commit). The request then takes the lock again and applies the verdict: metrics, next session
  or final score, in one transaction (`finished`, second commit). If applying fails, the next
  call applies the stored verdict without judging again (UC-06 E1). One verdict per session is
  guaranteed by its primary key; a repeated call returns the stored verdict.
- **Recorded changes.** The metric changes (before, proposed, applied, after, capped) are
  computed once, when the verdict is stored, so a session's record never depends on later
  catalog or configuration changes.
- **Final score.** It stays the provisional mean of the final metric values
  (`content.final_score`) until the team agrees on a formula.
- **Leaderboard.** A player's score is the best final score of their finished games, computed
  on each request (`MAX` per player, then `RANK`), so a better game raises it and a worse one
  never lowers it, and no separate best score has to be kept in step. Equal scores share a rank
  (1, 1, 3) and are listed by username. The leaderboard is public; with a valid token `me` holds
  the caller's entry even outside the requested `limit`, and an invalid or expired token is
  treated as no token instead of failing the page. Only usernames and scores are shown.
- **Results.** `GET /games/{id}/results` answers only for a finished game (`GAME_NOT_FINISHED`
  otherwise) and summarises every session from its stored verdict.

## Consequences

- An evaluation request commits up to three times, by design: check, verdict, application.
- Concurrency is checked on PostgreSQL only: SQLite in CI ignores `FOR UPDATE`.
- Real judge adapters must raise `JudgeUnavailable` when they fail or time out, return reports
  that match the schemas, and may use `feedback` on a retry.
- The frontend still knows `draw` (types, labels, mock judge); it is never sent any more and can
  be removed on the frontend side.
