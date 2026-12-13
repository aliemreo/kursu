# 0007: Judge service on a real model

- **Status:** proposed; the final score also weighs debate performance (ADR 0015); the judge
  runs on DeepSeek, the code gives the player an advantage on its scores and stage 2 sees the
  debate (ADR 0016)
- **Date:** 2026-12-07

## Context

WBS-4.5 puts a real model behind the two judge stages that ADR 0005 validates and applies
(FR-09 to FR-11, UC-05). Where the model runs and which model it is are not decided yet, and the
rubric belongs to WBS-4.4.

## Decision

- **Any OpenAI-compatible server.** The judge calls the model through LangChain at
  `LLM_BASE_URL`, so Ollama, vLLM and most hosted services work without code changes.
  `JUDGE_PROVIDER=openai-compatible` turns it on for the judge alone, so it can run with the mock
  opponent until WBS-4.3. The app does not start without `LLM_BASE_URL` and `JUDGE_MODEL`.
- **Metrics follow the adopted policy.** Stage 2 scores the effects of the winning side's
  policy: benefits raise metrics and costs lower them, whoever won. A player can therefore lose
  a debate and still gain points. The mock judges still give plus for a player win and minus for
  a loss.
- **The judge does not know who the player is.** It compares the `for` and `against` sides, and
  the adapter translates the winner.
- **Debate text is only data (NFR-03).** It is sent as JSON strings in the user message, with `<`
  escaped so that it cannot form control tokens; the instructions are fixed text in the system
  message. Stage 2 gets the verdict, its quotes and the limits, not the transcript.
- **Quotes are checked.** Evidence must be copied from the turn it names, apart from case,
  spacing and outer punctuation; otherwise the report is rejected and retried.
- **Nothing is corrected.** A wrong category, metric or range is rejected by the game engine and
  retried with the reason. `JUDGE_OUTPUT=json_schema` also makes the server enforce the
  structure; `json_object` is for servers without that.
- **Versions.** Every verdict stores the model name and `PROMPT_VERSION` (FR-18).

## Consequences

- The rubric in `backend/app/ai/llm_judge.py` is a draft for Ali to review or replace (WBS-4.4).
- Only a fake server has been used so far. Verdict quality, Turkish, timing and how often quotes
  are rejected must be measured with a real model (WBS-4.6).
- The model needs a context of about 16k tokens for six turns of full length.
- `/health` reports `LLM_PROVIDER` only, so it says `mock` when just the judge is real.
