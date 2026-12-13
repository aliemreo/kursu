# ParlaMint-TR retrieval experiment

Given a debate topic or question, find what was actually said in the Turkish parliament (TBMM) and
return the speeches that answer it, from both the government and the opposition side. This folder
builds a hybrid search index over all of ParlaMint-TR and measures how well it retrieves. It is the
optional retrieval part of WBS-4.2 (see [ADR 0011](../docs/decisions/0011-parlamint-retrieval.md)).
The game does not depend on it.

It does not write speeches and does not take sides. Rebuttal style is the subject of the separate
fine-tune experiment ([`finetune/`](../finetune/README.md)); this folder is only about **facts and
evidence**.

Data: ParlaMint-TR, ParlaMint 5.0 (http://hdl.handle.net/11356/2004), CC BY 4.0. Attribute it in
every report and in every answer or result page. The corpus, the processed data and the indexes are
never committed (`data/`, `index/`), and neither are model weights.

## Status

| Step | State | Key numbers | Report |
|---|---|---|---|
| 0 Data | done | 1,335 sittings, 681,052 paragraph rows, 2011-06-28 to 2022-11-17 | [00_data.md](reports/00_data.md) |
| 1 Ingest | done | 256,320 speeches (not by the chair), 37.6 M words; 44,950 vote outcomes | [01_ingest.md](reports/01_ingest.md) |
| 2 Chunk | done | 200,609 chunks from 103,629 speeches, median 234 words | [02_chunk.md](reports/02_chunk.md) |
| 3 Index | done | BM25 (two stemmers) + bge-m3 vectors in RAM; query p50 ~0.9 s with the reranker on the GPU, ~4.8 s all on the CPU | [03_index.md](reports/03_index.md) |
| 4 Retrieval evaluation | done | Chosen: hybrid `prefix5` + reranker. hit@10 0.85, recall@10 0.32 (all gold) / 0.23 (phrase-matched gold) | [retrieval_eval.md](reports/retrieval_eval.md) |
| 5 Answer generation | done, in the backend (ADR 0013) | Gemini writes up to 6 sentences from 8 passages per side; source numbers and quotes checked in code, one retry | `backend/app/research/answer.py` |
| 6 Answer evaluation | done except the human faithfulness rating | deepseek-flash (no thinking), bm25: citations, quotes, sources per sentence 100%; both sides 97.8%; refusals 9/10; p50 3.5 s | [06_answer_eval_deepseek-flash.md](reports/06_answer_eval_deepseek-flash.md) |
| 7 Interface | search UI (`app/search_ui.py`); HTTP service for the study room (`app/api.py`, ADR 0012), hybrid or bm25 mode, Docker image for bm25 | 5 passages per side, one per speech: hybrid ~0.9 s with the reranker on the GPU, 7 s on the CPU; bm25 ~10 ms | [Serving](#serving-the-study-room) |

Recall is a lower bound: each of the 60 gold questions lists only 1–5 relevant speeches, and most
topics have many more. The retrieved top 10 leans to the opposition (about 70%), as the corpus does
(71% of chunks), so balanced output has to pick evidence per side. Format and cleaning facts are in
[data_card.md](reports/data_card.md).

## Decisions made during the work

- **Step 0 decision a: `side`.** `Party_status` alone leaves post-2018 MHP speeches on neither side
  (MHP has status `-` from 2018). Balance uses a derived `side` instead: `government` = Coalition
  (AKP), MHP with status `-` (2018+) and ministers; `opposition` = status Opposition (MHP up to
  2017 included); `other` = everything else. `party_status` is kept unchanged next to it.
- **Step 1 decision b: corrected party labels.** Where a speaker's own words contradict the corpus metadata, the
  party and side are corrected from `configs/party_corrections.yaml` (with evidence, `review: pending` until a team
  member confirms it); `party_status` stays as the record has it. A scan for "<Parti> Grubu adına söz…" and
  "<Parti> olarak biz" against the labels (2026-12-13) found one side error: Mehmet Metanet Çulhaoğlu, labelled
  MHP · government for the whole 27th term, who speaks as İYİ Parti and against the government (158 speeches,
  now IYI · opposition). The other hits were party names of the time (BDP vs HDP in 2011-2014, side unchanged) or
  false positives; Cemal Enginyurt (MHP 2018-2020, DP later) could not be settled from his speeches. The serve
  bundle was rebuilt with the correction; `data/` and the hybrid indexes here still carry the old label until
  steps 1-3 are run again (the party is part of every passage's header).
- **Step 1 decision a: interjections.** Speeches under 30 words are not chunked (152,515 speeches,
  3.0% of regular-speech words).
- **Step 3: no vector database.** LanceDB took 2.3 s per query; exact search over the vectors in RAM
  gives the same results in about 40 ms, with filters as a metadata mask.
- **Step 3: GPU sharing.** The fine-tuned 9B has priority on the 12 GB GPU. Retrieval puts the
  reranker, then the query embedder, on the GPU only if they fit in about 2 GB, and moves to the
  CPU when free VRAM runs low (`configs/rag.yaml`, `gpu:`).
- **Step 4: configuration.** Highest worst-case recall@10 over the two gold views within a 2 s
  retrieval budget. The reranker's gain over plain hybrid retrieval is not statistically reliable;
  plain hybrid is the GPU-free near-equal.
- **Step 4 note: selection per side (study room).** `Retriever.search_by_side()` embeds and
  scores the query once, gives each side its own BM25 and dense candidates, keeps one passage per
  speech and reranks the best `top_n / 2` of each side in one batch. It shows other passages than
  the evaluated `search()`, so both ran on the 45 contested gold questions with the same reranker
  settings (`scripts/04_eval_by_side.py`, [retrieval_by_side.json](reports/retrieval_by_side.json)).
  The GPU was off (laptop on battery), so the comparison uses the CPU-fallback settings (top 10,
  256 tokens), not the chosen GPU settings:

  | Contested questions (45), CPU settings | hit@10 | recall@10 | both sides in top 10 | p50 / p95 |
  |---|---|---|---|---|
  | `search()`, top 10 passages (evaluated) | 0.756 | 0.271 | 0.80 | 6.9 / 7.5 s |
  | `search_by_side()`, 5 per side | 0.867 | 0.298 | 1.00 | 6.9 / 8.1 s |
  | bm25 mode: `search()`, top 10 (evaluated `bm25_prefix5`) | 0.711 | 0.196 | 0.71 | 1 / 1 ms |
  | bm25 mode: `search_by_side()`, 5 per side | 0.756 | 0.240 | 1.00 | 6 / 9 ms |

  Part of the gain comes from one passage per speech (more distinct speeches in the top 10). The
  chosen configuration is unchanged; the run with the GPU settings is still to do
  (`python scripts/04_eval_by_side.py --settings gpu`). The bm25 rows
  ([retrieval_by_side_bm25.json](reports/retrieval_by_side_bm25.json)) come from the serve bundle
  in a venv without torch; latency is retrieval only. A rerun of the hybrid rows after adding
  bm25 mode (with the reranker on the GPU this time) gave the same hit, recall and side result
  for every question, so the hybrid path is unchanged.

## Plan

### Constraints

- GPU: RTX 4080 Laptop, 12 GB VRAM. Keep peak VRAM under 11 GB.
- No budget: no paid APIs. Retrieval runs locally. Generation (step 5) was planned on a local model; it runs on
  Gemini's free tier instead, because staging has no GPU (ADR 0013); any OpenAI-compatible server can replace it.
- Linux or WSL2 with CUDA.
- An answer should take **under 15 s** from question to cited result on the laptop.

### Working rules

1. Work in the numbered steps, one at a time, with a short report in `reports/` after each.
2. Inspect real files before writing parsers; note format differences in `reports/data_card.md`.
3. Run small tests before anything long (for example, embed 1,000 chunks first and report time
   and VRAM). Agree on any job expected to take more than 1 hour before starting it.
4. Pin all package versions in `requirements.txt`.
5. Never commit `data/`, `index/` or model weights. Never print whole speeches to the terminal;
   print counts and short samples.
6. If something fails, fix the cause, not the symptom. Do not silently lower quality settings.
7. Parsing code may be copied from `finetune/scripts/` (speech rebuilding, `[[...]]` cleaning), but
   not its anonymised data.

### Grounding rules

- Every factual sentence in an answer cites at least one source chunk. A citation shows speaker,
  party, date and speech ID, for example `[Ad Soyad, Parti, 2019-03-12, tbmm-2019-03-12sit01spe0042]`.
- Direct quotes must appear **word for word** in the cited chunk, checked in code.
- If retrieval finds nothing relevant, say so ("Kaynaklarda bu konuda yeterli bilgi bulunamadı.")
  instead of answering from the model's memory.
- **Balance:** for contested topics, present both government and opposition positions with
  roughly equal space (`side`).
- Report what people said; never generate new statements in a real person's voice.
- Always state the coverage window: the corpus ends in **November 2022**.
- Real names are kept here: they are public parliamentary record and needed for citations. Whether
  the game shows them is decided separately (ADR 0006 shows speakers by role only).

### Steps

0. **Data.** ParlaMint-TR 5.0, plain-text + TSV version (md5 `9b0f2d5588c689e648555957f2668ff1`,
   same archive as `finetune/`). All years 2011–2022 are allowed here. Other sources (laws,
   statistics) are out of scope until step 6 passes, and each needs a licence check.
1. **Ingest.** Join each `.txt` row to its `-meta-en.tsv` row on `ID`, keeping row order; keep the
   Turkish names from `-meta.tsv` for display. Rebuild speeches by (`Text_ID`, `spe`) and keep
   paragraph IDs for citations. Keep the chair's speeches out of the index, but keep vote outcomes
   ("kabul edilmiştir") as metadata. Clean `[[...]]` comments, NFC, whitespace and quotes. **Do not
   anonymise.**
2. **Chunk.** Sentence-aware chunks of about 250 words with 50 words of overlap; a speech under
   300 words is one chunk. Metadata per chunk: IDs, date, term, speaker, party, party status,
   side, topic, word count. Prefix each chunk with a short header (date, speaker, party, topic) for
   embedding.
3. **Index.** Hybrid retrieval: BM25 with Turkish-aware lowercasing (`İ→i`, `I→ı`) and light
   stemming, plus a dense multilingual embedding (bge-m3). Embedding is resumable in batches and
   the whole index rebuilds from `data/processed/` with one command.
4. **Retrieval evaluation.** 60 Turkish gold questions over at least 10 topics, fact lookups and
   contested topics, each with 1–5 relevant speech IDs, reviewed before the run. Compare BM25,
   dense, and hybrid with and without a reranker on recall@10, MRR@10, latency and side balance.
5. **Answer generation.** Query → hybrid top 50 → rerank → 8–12 chunks selected per side → local
   instruct model → citation check (every `[n]` exists, quotes are verbatim, uncited sentences are
   flagged; retry once, then mark the problems). Output: Markdown answer plus JSON sources. The
   fine-tuned rebuttal model is **not** used for factual answers. Done in the backend
   (`app/research/answer.py`, `POST /research/answer`, ADR 0013): 8 passages per side from the
   service in either mode, Gemini through its OpenAI-compatible endpoint, answer as JSON sentences
   with source numbers; the checks and the retry as planned, plus a note when only one side is
   cited.
6. **Answer evaluation.** On the gold questions: citation validity and quote accuracy 100%,
   sentences with a citation ≥ 90%, faithfulness ≥ 90% on 20 human-rated answers, both sides in
   ≥ 90% of contested answers, correct refusal on 10 questions with no answer in the corpus (for
   example events after 2022), latency p50 and p95. Script:
   `backend/scripts/research_answers_eval.py`; the 10 questions without an answer are in
   `eval/refusal_questions.jsonl` (drafts, to be reviewed); the 20 answers to rate are written to
   `review/faithfulness_sheet.md` (not committed: corpus text), the ratings go into
   `eval/faithfulness_ratings.yaml`.
7. **Interface.** A CLI, then a small HTTP API, `POST /research {question, k, date_from, date_to,
   topic}`, returning the answer and sources. No authentication or public hosting until the team
   decides; bind to localhost. Done for search without answers: `app/api.py` (`POST /search`,
   `GET /speeches/{speech_id}`, `GET /health`) serves the study room (ADR 0012).

### Relation to the fine-tune experiment

- `finetune/` keeps **2022 as its final test set**. Its evaluation must never call this system or
  read this index.
- The two meet only in the application: this folder supplies facts and citations, the fine-tuned
  model supplies rebuttal style.

## Setup

WSL2 Ubuntu (or Linux) with CUDA. Python 3.12 venv:

```bash
uv venv --managed-python --python 3.12 ~/venvs/kursu-rag
~/venvs/kursu-rag/bin/python -m pip install -r requirements.txt
hf download BAAI/bge-m3 --revision 5617a9f61b028005a4858fdac845db406aefb181
hf download BAAI/bge-reranker-v2-m3 --revision 953dc6f6f85a1b2dbfca4c34a2796e7dde08d41e
```

The scripts set `HF_HUB_OFFLINE=1` and load the models only from the local Hugging Face cache (see
the model-file note in `reports/03_index.md`). Put the corpus in `data/raw/` as described in
step 0 (download and md5 check as in `finetune/README.md`). Run everything from this folder.
`data/` and `index/` may also be symbolic links to a copy outside the repository (they are
ignored either way).

| Step | Command |
|---|---|
| 0 Data check | `python scripts/00_check_data.py` |
| 1 Ingest | `python scripts/01_ingest.py` |
| 2 Chunk | `python scripts/02_chunk.py` |
| 3 Index | `python scripts/03_index.py dense --limit 1000` (timing test), then `python scripts/03_index.py all` (~30 min on the GPU) |
| Search | `python scripts/retrieval.py "soru"`, or `-i` for an interactive loop; `--bench` and `--oom-test` for the GPU-sharing checks |
| 4 Gold set | `python scripts/04_gold_candidates.py --ids q01,q02 --out eval/candidates.md` (snippets for judging), then `python scripts/04_build_gold.py` |
| 4 Evaluation | `python scripts/04_eval_retrieval.py`, `python scripts/04_bias_check.py <candidate sheets>`, then `python scripts/04_eval_retrieval.py --report-only` |
| Search UI | `python app/search_ui.py`, then http://127.0.0.1:7860 (Gradio, localhost only) |
| Study room service | `python app/api.py` (127.0.0.1:8092, about 40 s to load); the backend uses it with `RESEARCH_PROVIDER=http` |
| Study room service, bm25 | `RAG_MODE=bm25 RAG_DATA_DIR=serve python app/api.py` in a venv from `requirements-serve.txt` (3 s to load) |
| Serve bundle | `python scripts/05_pack_serve.py` (from `data/` and `index/`), or `bash scripts/build_serve.sh WORKDIR` (from the corpus) |
| Step 4 note | `python scripts/04_eval_by_side.py --settings gpu` (or `cpu`, or `--mode bm25`): `search_by_side()` next to `search()` |
| 6 Answer evaluation | service running, then from `backend/`: `python scripts/research_answers_eval.py` with `RESEARCH_PROVIDER=http` and the `RESEARCH_ANSWER_*` settings; `--report-only` after the ratings |

`scripts/keep_awake.ps1` keeps the laptop awake during long unattended runs on Windows.

## Serving the study room

`app/api.py` serves `Retriever.search_by_side()` to the backend (ADR 0012). Both modes answer with
the same shape, so the backend and the contract do not change between them.

| `RAG_MODE` | What runs | Needs | Search | Contested gold (5 per side): hit@10 / recall@10 |
|---|---|---|---|---|
| `hybrid` (default) | BM25 + bge-m3 + reranker | `requirements.txt` (torch), the dense index, ~4.5 GB of models; a GPU for speed | ~0.9 s with the reranker on the GPU (0.2 s with the CPU settings), ~7 s on the CPU | 0.867 / 0.298 (CPU reranker settings) |
| `bm25` | BM25 (`prefix5`) only | `requirements-serve.txt`, the serve bundle (418 MB); no GPU | ~10 ms retrieval, ~0.1-0.2 s through HTTP | 0.756 / 0.240 |

bm25 mode in the service (slim venv, WSL, bundle on the Windows disk): loads in 3 s and holds
1.7-1.8 GB resident; the three demo searches took 93-192 ms end to end and the speech view 14 ms.
Staging runs bm25 mode; hybrid needs a GPU host (for example Modal, where the opponent runs).

Settings (environment): `RAG_MODE` (`hybrid` | `bm25`), `RAG_HOST` (default 127.0.0.1),
`RAG_PORT` (default 8092), `RAG_DATA_DIR` (root of `data/processed` and `index/`; default this
folder). The service has no authentication: any host other than a loopback address is refused
unless `RAG_IN_CONTAINER` is set, which only the Dockerfile does, for a container whose port is
not published. If the data cannot be loaded, the service still starts and `/health`, `/search`
and `/speeches` answer 503 with the reason; the study room then shows that the archive is closed.

**Serve bundle.** Only what bm25 mode reads: `data/processed/chunks.parquet` (the Retriever's
columns without `embed_text`, same row order), `data/processed/speeches.parquet` (the
whole-speech columns, only speeches that have passages), `index/bm25_prefix5/`,
`index/chunk_ids.parquet` and `MANIFEST.json` (source, licence, counts, sizes, SHA-256). It
holds ParlaMint-TR text (CC BY 4.0) and is never committed (`serve/` is ignored).

| Bundle file | Size |
|---|---|
| `data/processed/chunks.parquet` | 116.6 MB |
| `data/processed/speeches.parquet` | 112.8 MB |
| `index/bm25_prefix5/` | 187.7 MB |
| `index/chunk_ids.parquet` | 1.1 MB |
| total | 418.0 MB |

- From this machine's data: `python scripts/05_pack_serve.py` (16 s), writes `serve/`.
- From the corpus, on any Linux machine with Python 3.12 and `requirements-build.txt`:
  `bash scripts/build_serve.sh /tmp/rag-build [OUT]` downloads ParlaMint-TR 5.0, checks its md5,
  runs steps 0-3 (BM25 `prefix5` only, no torch) and packs the bundle into `OUT` (default
  `serve/`). Checked on 2026-12-13 with the archive already downloaded: 2 min on 16 cores, peak
  about 5 GB of RAM, 1.5 GB of scratch space. The parquet files came out byte-identical to the
  bundle packed here; the BM25 files differ only in token numbering, and searches on the 45
  contested questions returned the same speeches in the same order.

**Docker.** `Dockerfile` builds the bm25 image (python:3.12-slim, non-root user,
`requirements-serve.txt`, `scripts/`, `app/`, `configs/`; 641 MB, of which pyarrow 167 MB, pandas 81 MB and
numpy 70 MB; the code is under 0.2 MB). The bundle is mounted
read-only at `/bundle`. In `docker-compose.yml` it is the `kursu-research` service: no published port,
`restart: unless-stopped`, a health check on `/health`; the backend reaches it at
`http://kursu-research:8092` with `RESEARCH_PROVIDER=http` in `backend/.env` (see
`backend/.env.example`), and `RESEARCH_BUNDLE` in the root `.env` points at the bundle if it is not
in `rag/serve`.
The service name has a hyphen on purpose: `research` alone is a public top-level domain, and while
the container was stopped Docker's DNS resolved it on the internet (a Cloudflare address), so the
backend tried to send searches there. `kursu-research` cannot be a top-level domain.

Checked with `docker compose` on 2026-12-13 (Docker Desktop, WSL2): the container is healthy 6 s
after start (load 3 s, 1.72 GiB). Through the backend, 20 searches took p50 100 ms and p95 142 ms,
the speech view about 20 ms. With the service stopped the backend answers 503
`RESEARCH_UNAVAILABLE` after about 4 s (the name no longer resolves); with an empty bundle the
service stays up, its health check fails, and search answers 503 in 39 ms; the game is not
affected in either case.

## Written answers (steps 5-6)

The backend writes a short answer from the passages the service returns (`POST /research/answer`,
ADR 0013): 8 passages per side, at most six Turkish sentences, each with the numbers of its
sources; the code checks the numbers and every direct quote against the cited passages, retries
once, and returns what still fails marked. The model runs behind an OpenAI-compatible endpoint
(`RESEARCH_ANSWER_*` in `backend/.env.example`); `gemini-3.5-flash` with `RESEARCH_ANSWER_REASONING_EFFORT=low`
took 4-10 s an answer (13-20 s at the default effort; `gemini-3.8-flash` and `3.7-flash` were too
slow on the free tier on 2026-12-13, and `gemini-2.5-flash` is closed to new keys).

Step 6 ([06_answer_eval_deepseek-flash.md](reports/06_answer_eval_deepseek-flash.md)), run on
2026-12-13 with `deepseek-flash` (thinking off, JSON mode, prompt 2) and bm25 retrieval, 70
questions:

| Measure (target) | Result |
|---|---|
| Citation validity (100%) | 100% |
| Quote accuracy (100%) | 100% of 41 quotes |
| Sentences with a source (≥ 90%) | 100% of 365 |
| Both sides cited, contested (≥ 90%) | 97.8% (q15 cites only the opposition) |
| Correct refusals (all 10) | 9 of 10 |
| Faithfulness, 20 answers rated by people (≥ 90%) | not rated yet: `review/faithfulness_sheet_deepseek-flash.md` |
| Gold questions answered / citing a judged relevant speech | 100% / 71.7% |
| Latency p50 / p95 | 3.5 / 5.0 s |

The missed refusal, r04 (the approval of Sweden's NATO protocol in January 2024), was answered
from the June 2022 debates on the Madrid memorandum: faithful to its sources, but it does not
say that the approval itself is outside the record.

Checks after that run (2026-12-13):
- Numbers: all 335 numbers in the 70 answers occur in a speech their sentence cites (three that
  did not at first are speech dates or the record's own spacing, "21. 00").
- Faithfulness, first review of the 20 answers in the rating sheet, sentence by sentence against
  the cited passages, not yet confirmed by a team member: no invented claim, contradiction or
  wrong speaker; 102 of 119 sentences fully supported; 7 of 20 answers fully supported (target
  90%). The partly supported sentences merged two speakers into one claim, dropped a condition or
  a scope limit, generalised one speaker to a side ("muhalefet adına") or added a detail.
- Prompt 3 (rules against these four kinds, and for questions about events after the record),
  checked on the same 20 questions plus r04 (21 calls) with the corrected bundle: every automatic
  check passes, r04 is refused and no gold question is; first review: 106 of 120 sentences and 11
  of 20 answers fully supported, still no invented claim. Prompt 3 is in the code; the full
  70-question run with it is not done yet ([06_answer_eval_deepseek-flash-p3.md](reports/06_answer_eval_deepseek-flash-p3.md)). The variant with DeepSeek's thinking step was stopped after a quarter of the questions to
save cost: 6-37 s an answer, no quality result. Gemini (`gemini-3.5-flash`, low effort) passed
spot checks at 4-10 s, but its free tier allowed 20 requests a day per model.

## Layout

```
rag/
  README.md
  requirements.txt
  configs/rag.yaml       # corpus, chunking, index, GPU sharing and retrieval settings
  scripts/
    00_check_data.py     # format check of the raw corpus
    01_ingest.py         # rebuild speeches, clean, attach metadata
    02_chunk.py          # sentence-aware chunks with metadata
    03_index.py          # BM25 + dense index, resumable
    04_*.py              # gold set and retrieval evaluation
    common.py            # config, cleaning, Turkish lowercasing and BM25 tokens
    04_eval_by_side.py   # search_by_side() next to search() on the contested gold questions
    retrieval.py         # hybrid retrieval with GPU sharing, shared by the evaluation and app/
  app/search_ui.py       # local search UI (no generated answer)
    05_pack_serve.py     # serve bundle for bm25 mode (only what the service reads)
    build_serve.sh       # serve bundle from the raw corpus on a CPU (download, steps 0-3, pack)
  app/api.py             # HTTP service for the study room (ADR 0012): RAG_MODE hybrid | bm25
  Dockerfile             # bm25 mode image (requirements-serve.txt); the bundle is mounted, not baked in
  requirements-serve.txt # bm25 mode only: no torch, no sentence-transformers, no Gradio
  requirements-build.txt # build_serve.sh: the serving set plus SciPy and tabulate
  eval/                  # gold questions and judgments (committed, small)
  reports/               # data card and step reports
  data/                  # raw corpus and processed parquet files (not committed)
  index/                 # BM25 and vector indexes (not committed)
  serve/                 # serve bundle for bm25 mode (not committed)
```
