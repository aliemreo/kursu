# 0016: The judge on DeepSeek, with a player advantage added by the code

- **Status:** proposed (the rubric owner, WBS-4.4, has not confirmed it yet)
- **Date:** 2026-12-13
- **Builds on:** ADR 0007 (judge service), ADR 0015 (nine metrics, debate performance)

## Context

ADR 0007 put the two judge stages behind any OpenAI-compatible server, but no model was chosen;
the development setting used Gemini's free tier, which allows 20 requests a day per model, too
few for play-testing or WBS-4.6. The team already pays for DeepSeek for the study room answers
(ADR 0013), where `deepseek-flash` with JSON mode and without its thinking step passed every
check.

Kürsü is a practice game for students against a model that argues well, so the product owner
wants a close debate to go to the player, without making the judge itself partial.

## Decision

- **DeepSeek runs the judge.** `JUDGE_PROVIDER=openai-compatible`,
  `LLM_BASE_URL=https://api.deepseek.com`, `JUDGE_MODEL=deepseek-flash`,
  `JUDGE_OUTPUT=json_object` (DeepSeek has no JSON schemas) and
  `JUDGE_EXTRA_BODY={"thinking": {"type": "disabled"}}` (new setting). The key is
  `LLM_API_KEY`, from the team's DeepSeek account. Nothing in the code is specific to DeepSeek:
  another server is a configuration change.
- **The judge still does not know who the player is** (ADR 0007). It sees only the "for" and
  "against" sides, in every call; neither the word "player" nor the bonus reaches the model.
- **Stage 1 scores both sides, the code adds the advantage.** The model scores each side from 1
  to 10 on reasoning, support, rebuttal and clarity, names the side with the higher total (on
  equal totals, the side it judges better) and writes the verdict for it; a winner with the
  lower total is rejected and retried with the reason. The code then adds
  `JUDGE_PLAYER_BONUS` points (default 4 of 40; 2 until 2026-12-14, see ADR 0018) to the player's total, and the player wins when
  `player + bonus >= opponent`, so also every tie. The victory strength is computed from that
  lead: narrow up to 4 points, clear up to 10, decisive above. The stage's output schema
  (`JudgeQualitative`) does not change.
- **A changed winner gets its own verdict.** When the bonus makes the player the winner although
  the model named the opponent, the model's narrative and categories describe the wrong side.
  One more call then gives the model the debate, the winner and the strength, still without the
  player, and asks for the narrative, categories and quotes for that winner. Only close debates
  need it: an evaluation takes two calls, or three when the bonus decides.
- **Stage 2 reads the debate, and the size follows from the policy** (requested in the brief
  for ADR 0015). Stage 2 still scores the adopted policy's effects on the topic's metrics, but
  it now gets every turn of the debate (with its side, never the player), the adopted side and
  its position, and stage 1's narrative and categories; no longer the victory strength or the
  1-2 quotes. It first writes, in a `policy` field, what the winner committed to as defended
  across its turns (scope, safeguards, concessions, what it gives up), then the changes. The
  prompt ties their size to that content: a sweeping policy "at any cost" moves its metrics by
  a lot in both directions, a targeted or safeguarded one a little, near a limit only for the
  most far-reaching version. How well or how clearly the winner won no longer sets the size;
  it counts in debate performance. The `policy` text is logged, not stored, and
  `JudgeQuantitative` does not change.
- **Versions.** Every verdict stores the model name, `PROMPT_VERSION` (now `4-draft`) and the
  bonus, e.g. `deepseek-flash (prompt 4-draft, bonus 4)` (FR-18).

## Alternatives

- **The model is told the player's side and the bonus rule** (tried first, replaced). One call
  less in close debates, but the judge was no longer impartial, and a model's bias for or
  against "the player" would add to the bonus without being visible.
- **The bonus only in the prompt** ("favour the player slightly", not taken). How much it
  favours could not be measured or tuned; with scores and a number it can.
- **One call for the scores, a second for the verdict, always** (not taken). Simpler, but a
  third call on every evaluation instead of only on close ones.

## Consequences

- The model judges impartially, but the result favours the player by design: WBS-4.6 must
  measure how often the bonus decides the winner (the log line "the bonus changed the winner"),
  and the side-swap test must expect the player to keep close debates.
- Stage 2 sees the debate again, so it is exposed to prompt injection as stage 1 is; the data
  rule and the engine's limits bound what an injection can win. Its input is longer, about the
  size of stage 1's.
- Because the bonus decides whose policy is adopted, it also affects the country metrics, and
  through the victory strength the debate performance metric (ADR 0015).
- The mock judges keep their rules (the opponent wins a tie), shared with the frontend's mock
  API (ADR 0005).
- Debate transcripts go to DeepSeek, a company in China: the same open privacy decision as ADR
  0013 (KVKK transfer rules, privacy notice) now covers the game too.
- Every evaluation costs two or three DeepSeek calls (more on a retry). An empty balance makes
  the judge unavailable: if stage 1 fails the session can be evaluated again later, if only
  stage 2 fails the session gets a narrative-only result (ADR 0005).
