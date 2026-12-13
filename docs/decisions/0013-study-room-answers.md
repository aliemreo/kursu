# 0013: Written answers in the study room

- **Status:** proposed
- **Date:** 2026-12-13

## Context

The study room (ADR 0012) returns passages: a player who asks "Kim asgari ücretin artırılmasını
destekledi?" gets ten speeches and has to read them to find the answer. The product owner wants
natural-language questions answered with a short summary next to the passages. This is step 5
of `rag/README.md` (answer generation with checked citations), planned there with a local
model; step 6 sets the bar the answers must meet. Risk R-04 warns that citations may not support
the claims attached to them, and a summary about real politicians, with names, raises R-01.
Staging has no GPU (ADR 0012: the index runs in BM25 mode), so a local model there would need a
GPU host.

## Decision

- **A hosted model writes, the code decides.** Answers are written by a model behind an
  OpenAI-compatible API (`RESEARCH_ANSWER_PROVIDER=openai-compatible`, `RESEARCH_ANSWER_*`),
  the same way the judge reaches a hosted server, so the provider is a configuration choice.
  Gemini was tried first; its free tier allowed 20 requests a day per model, too few even for
  the evaluation. The answers now run on DeepSeek (`deepseek-flash`, paid per use, the team's
  existing account, chosen for its price), with JSON mode and its thinking step switched off
  (`RESEARCH_ANSWER_EXTRA_BODY`). This replaces "a local model" in step 5 and the "no paid
  APIs, everything local" constraint of `rag/README.md` for this step; a self-hosted server
  (Ollama, vLLM) can take its place by configuration. `mock` stays for CI and the frontend's
  mock mode; `off` switches answers off.
- **Only the retrieved passages.** `POST /research/answer` (contract 0.6.0) retrieves 8
  passages per side, gives them to the model numbered, as JSON data next to the question (NFR-03),
  and asks for at most six Turkish sentences, each with the numbers of its sources, reporting in
  the third person who said what. The model must refuse ("Kaynaklarda bu konuda yeterli bilgi
  bulunamadı.") when the passages do not answer the question, must not claim completeness, and
  must start answers about who said something with "Bulunan konuşmalara göre".
- **Checked before it is shown.** The backend checks every answer: every source number exists,
  every sentence has one, and every direct quote appears word for word in a passage its sentence
  cites; it also notes when both sides were found but only one is cited. An answer that fails is
  written once more with the problems as feedback; what still fails is returned marked and shown
  marked, never dropped or rewritten by the code.
- **Where it runs.** The pipeline lives in the backend (`app/research/answer.py`), which already
  holds the model adapters and the secrets; the retrieval service stays without secrets and
  without outside connections.
- **Quota protection.** Answers are cached by question and filters for six hours, and a player
  may ask `RESEARCH_ANSWER_PER_MINUTE` (6) new questions a minute (429 `ANSWER_RATE_LIMITED`).
  When the model is down, rate-limited or switched off, the answer endpoint answers 503
  `ANSWER_UNAVAILABLE` and the page still shows the passages.
- **Speakers.** The model sees speakers exactly as the page shows them: name and party with
  `RESEARCH_SHOW_SPEAKER_NAMES=true`, the role otherwise. ADR 0012's boundary holds: nothing of
  this reaches the opponent or the judge.

## Alternatives

- **A local model, as step 5 planned** (not taken). Free and private, but staging has no GPU;
  it stays possible by configuration (Ollama's OpenAI-compatible endpoint).
- **The fine-tuned opponent** (not taken). It was trained for rebuttal style, and `rag/README.md`
  rules it out for factual answers.
- **Search only** (ADR 0012, not enough). Kept underneath the answer.

## Consequences

- ADR 0012 says the study room never shows model-written text attributed to a real person. The
  answer is model-written text *about* real people. It never speaks in their voice, its quotes
  are checked against the record, and the page says that a language model wrote it from the
  passages shown, that it may contain errors and that the passages are not the whole record.
- Players' questions and the retrieved passages (public record) are sent to the model's
  provider. With DeepSeek that is a company in China, whose privacy policy (at least as of 2025)
  stores data on servers there. Players' questions may contain anything they type, and sending
  them abroad falls under KVKK's rules on transfers. **Open decision:** before real users, the
  team and the course instructor must accept this provider, or choose another (Gemini paid tier,
  a self-hosted model), and the privacy notice must name it.
- Step 6 of `rag/README.md` measured the answers on the 60 gold questions and 10 questions the
  corpus cannot answer (`rag/eval/refusal_questions.jsonl`, drafts to be reviewed): with
  `deepseek-flash` every source number, quote and sentence passed the checks, both sides were
  cited in 97.8% of contested answers, and 9 of 10 unanswerable questions were refused (p50 3.5
  s). A first sentence-by-sentence review of 20 answers found no invented claim or wrong speaker,
  but only 7 of 20 answers without a weak sentence (merged speakers, dropped conditions,
  generalisations); prompt 3 adds rules against these and for questions about events after the
  record, and raised that to 11 of 20 on the same questions, still short of the 90% target. The
  ratings must be confirmed by a team member (`rag/eval/faithfulness_ratings.yaml`). The page's
  note that the summary may contain errors and that its sources should be opened stays
  necessary.
- A new prompt or answer format changes `PROMPT_VERSION`, which is part of the answer's `model`
  field and of the cache key.
- Answers cost money per use; the cache and the per-player limit keep the cost bounded, and
  without answers (provider down, balance empty, `off`) the page still shows the passages (503
  `ANSWER_UNAVAILABLE`). Gemini's free tier (20 requests a day per model on 2026-12-13) is enough
  only for a demo.
