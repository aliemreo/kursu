# 0017: The player chooses the topics, or gets the least played ones

- **Status:** accepted
- **Date:** 2026-12-14
- **Changes:** ADR 0003 (game setup), the first decision

## Context

ADR 0003 let the system pick every session's topic at random from the catalog, with no memory
of earlier games. With 15 topics, a player who had played 15 sessions had on average not seen
four or five topics, and had played another one about three times; seeing every topic took
45-50 sessions (a simulation of 20,000 players). The team also wants players to
be able to debate the topics that interest them.

## Decision

- **The player can choose the topics.** `POST /games` takes an optional `topic_ids`: one
  different catalog topic per session, in session order. A list with an unknown or repeated
  topic, or with a length other than `session_count`, answers 422 `INVALID_TOPICS`. The session
  count is checked first, as before.
- **Without `topic_ids`, the system picks the topics the player has played least**, in random
  order (`content.pick_topics`). A topic counts as played once per session with a chosen side,
  so topics given in a game the player left before debating them do not count. The counts come
  from one query over the player's sessions; there is no new table.
- `session_count` stays required, so clients that send only the count keep working.
  Contract 0.8.0.
- The new game page offers both: "Rastgele" (the count) and "Kendim seçeyim" (the topics, in the
  order they are clicked).

## Consequences

- When games are finished one after the other, every topic comes once before any topic comes
  again. A game keeps the topics it was given, so several unfinished games can still give a
  topic twice.
- A player who chooses topics can play the same topic again and again. This is the player's
  choice; the leaderboard does not separate the two ways.
- FR-04 asks only for a different topic per session; choosing topics is an addition, to be noted
  in the test report.
