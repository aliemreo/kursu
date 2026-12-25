# 0011: ParlaMint-TR retrieval index

- **Status:** accepted
- **Date:** 2026-12-12

## Context

WBS-4.2 loads a curated ParlaMint-TR subset and may also "index it to retrieve attributable
speeches by topic and relevant position". FR-19 (Could) builds citations on such retrieval, and
risk R-04 warns that citations may not support the claims they are attached to. ADR 0006 settled
the curated excerpts; the retrieval part was left open. The corpus is large (about 45 M words),
Turkish needs its own lowercasing and stemming, and the debate record leans to the opposition,
so retrieval quality has to be measured before anything is built on it.

## Decision

- **Separate folder.** The index is built and evaluated in `rag/` with its own pinned
  `requirements.txt`, like `finetune/` (ADR 0008). Its stack (torch, sentence-transformers,
  bm25s) never enters `backend/`, and CI does not install or run it.
- **Whole corpus, names kept.** All of ParlaMint-TR 5.0 (2011 to November 2022) is indexed,
  cleaned but not anonymised, so results can be checked word for word against the record. How
  speakers are shown to players is a separate decision (ADR 0006 shows roles only).
- **Hybrid retrieval.** BM25 with Turkish lowercasing and prefix stemming, plus bge-m3 vectors
  searched exactly in memory, fused and reranked by bge-reranker-v2-m3. Filters for date, topic
  and side. The fine-tuned opponent has priority on the GPU; retrieval falls back to the CPU.
- **Measured on a gold set.** 60 Turkish questions over 18 topics with judged relevant speeches,
  reviewed before the run. The configuration is chosen on worst-case recall@10 within a 2 s
  retrieval budget.
- **Nothing committed but code, gold set and reports.** Corpus, processed data, indexes and model
  weights stay out of the repository (`.gitignore`).

## Outcome

Steps 0–4 of `rag/README.md` are done. On the gold set the chosen hybrid configuration with the
reranker finds at least one relevant speech in the top 10 for 85% of the questions (hit@10 0.85;
recall@10 0.32 on all judged speeches, a lower bound because each question lists only 1–5
relevant speeches). Retrieval takes about 1 s with the reranker on the GPU and about 4.8 s on the
CPU; BM25 alone takes a few milliseconds (hit@10 0.70) and needs no model. The top 10 leans to the
opposition (about 70%, as the corpus does), so balanced output has to select evidence per side.
Answer generation with checked citations (steps 5–6) is not started.

## Consequences

- The game does not depend on the index; the curated excerpts of ADR 0006 stay the content source.
- A possible use is a search page where players read what was said on a topic before a debate. It
  would need a requirement, a contract change and its own decisions on how speakers are shown and
  which configuration runs in staging (BM25 alone fits a small server; the dense model needs about
  3.5 GB of RAM or a GPU). ADR 0012 (proposed) builds that page, the study room, and records
  its open points: speakers are shown by name and party there (switchable), staging runs the
  index in BM25-only mode without a GPU (hybrid needs a GPU host), and the page still has no
  requirement.
- Citations in opponent turns (FR-19) would need steps 5–6 first, so that every citation is
  checked against the retrieved text.
