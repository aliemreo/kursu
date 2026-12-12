# 0009: Streamed opponent reply

- **Status:** proposed
- **Date:** 2026-12-12

## Context

`POST …/turns` stores the player's turn and answers only when the opponent's reply is complete.
With the local v8 fine-tune a reply takes 4–6 seconds; on a hosted or larger model it takes
longer. The player watches a "Rakip yanıt hazırlıyor" indicator for that whole time, although
the model writes the reply word by word and the servers we use (llama.cpp, Ollama, vLLM, Gemini)
can send it that way.

## Decision

- **A separate streaming endpoint.** `POST …/opponent-turn/stream` does what
  `…/opponent-turn` does and answers with server-sent events (`text/event-stream`): `delta`
  (the next piece), `reset` (a failed try was dropped), `done` (the stored turn, an
  `OpponentTurnResult`) and `error` (an `Error`). The existing endpoints keep their behaviour,
  so older clients and tests are unaffected (contract 0.4.0).
- **Turns can defer the reply.** `TurnRequest.opponent_reply: deferred` makes `…/turns` return
  at once with `opponent_turn: null`; the client then opens the stream. The default, `inline`,
  is the old behaviour.
- **Checks before the stream.** Ownership and turn order are checked before the response
  starts, so those errors stay ordinary JSON errors with their status codes. Only failures of
  the model arrive as an `error` event, after the 200 status is sent.
- **The final text counts.** The turn is stored once, when the reply is complete, with the
  same post-processing as before (reasoning removed, a trailing half sentence cut). `done`
  carries that text and the client shows it in place of the pieces.
- **Same tries and limits.** Each try gets `AI_TIMEOUT_SECONDS` and is tried
  `OPPONENT_RETRIES` more times, as in ADR 0004; a dropped try sends `reset`. Concurrent calls
  still store one turn.
- **Every adapter can stream.** Adapters may add `stream()`, yielding text pieces and then the
  final reply. The mock opponent streams its reply word by word, so the game behaves the same
  without a model. An adapter without `stream()` still works: the client gets only `done`.
- **POST with `fetch`.** `EventSource` cannot send the `Authorization` header, so the frontend
  reads the stream with `fetch`.

## Consequences

- Time to the first word drops from the whole reply to about a second with v8.
- If the client disconnects before `done`, the reply may not be stored; the session stays
  `awaiting_opponent` and the client asks again, as after `OPPONENT_UNAVAILABLE`.
- Proxies must not buffer the response. The backend sends `Cache-Control: no-cache` and
  `X-Accel-Buffering: no`; a staging proxy other than nginx may need its own setting.
- The reply shown while streaming can lose its last half sentence when `done` arrives.
- The judge is not streamed: its answer is JSON that is validated as a whole.
