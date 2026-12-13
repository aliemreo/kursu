# Step 3: Index

Data: ParlaMint-TR 5.0 (http://hdl.handle.net/11356/2004), CC BY 4.0. Script: `scripts/03_index.py`.
Part 1 (2026-10-25) ran on the CPU while the fine-tune training used the GPU; the dense run and part 2 followed on 2026-10-29.

## Component choices (versions checked 2026-10-25)

| Role | Choice | Version | Why |
|---|---|---|---|
| BM25 | **bm25s** | 0.3.15 | Pure Python + NumPy/SciPy, no server, takes our own token lists, so the Turkish tokenizer is fully under our control. 2–5 ms per query on 200k chunks. SQLite FTS5 was the alternative, but its tokenizers do not handle Turkish `İ/ı` and cannot stem. |
| Stemmer | PyStemmer (Snowball `turkish`) | 3.1.0 | Only for the `snowball` variant |
| Vector store | ~~LanceDB 0.40.0~~ → **exact search in RAM** (NumPy) | n/a | First choice was LanceDB (embedded, `where` filters). Measured at 2.3 s per query (see part 2), so it was replaced by in-memory exact search (about 40 ms, same results), with filters as a metadata mask. |
| Embedding | **BAAI/bge-m3** | HF snapshot `5617a9f` (MIT) | Strong, well-documented multilingual baseline for Turkish retrieval; 8k context; 1024-dim. Alternatives noted for Step 4 if recall is weak: `Qwen/Qwen3-Embedding-0.6B` (Apache 2.0) and `intfloat/multilingual-e5-large-instruct` (MIT). |
| Reranker | **BAAI/bge-reranker-v2-m3** | HF snapshot `953dc6f` (Apache 2.0) | As specified; alternative for Step 4: `Qwen/Qwen3-Reranker-0.6B` (Apache 2.0) |
| Runtime | torch 2.14.1 (CUDA 13.0), sentence-transformers 6.2.0, transformers 5.20.2 | | The torch build is the same one the fine-tune experiment already runs on this GPU |

Weights are in the WSL Hugging Face cache (`~/.cache/huggingface`), not in the repo: bge-m3 `pytorch_model.bin` 2,271,145,830 bytes, reranker `model.safetensors` 2,271,071,852 bytes (both match the Hub listing).

## BM25 tokenizer (`scripts/common.py: bm25_tokens`, used for both index and query)

Checked on the real chunks:
- Turkish lowercasing `İ→i`, `I→ı` (`İŞÇİLERİNE` → `işçilerine`).
- **Circumflex folding**: the corpus writes `Hükûmet` (top variant, about 1.8k per 20k chunks), `millî`, `hâlâ`, `dâhil`, but users type `hükümet`, `milli`, `hala`. `â/î/û` are folded and `hükumet…` is mapped to `hükümet…`.
- **Apostrophe suffixes** are dropped: `Türkiye'nin` → `türkiye`, `AKP'nin` → `akp`.
- A small list of stopwords and salutation words is removed (`başkan` is kept, since it matters for `başkanlık sistemi`).
- Indexed text is `header + text`, so speaker, party and topic words can also match.

Two stemming variants are built. **Step 4 picks one by recall@10.**

| Variant | Vocabulary | Tokens | Build | Size | Known weakness |
|---|---:|---:|---:|---:|---|
| `prefix5` (first 5 characters, the "F5" approach from Turkish IR) | 45,917 | 34.1 M | 63 s | 188 MB | collisions such as `başkanlık` / `başka` |
| `snowball` (Turkish Snowball) | 140,108 | 34.1 M | 122 s | 198 MB | over-stems: `kadınların` → `kadı`, `Aydın` → `a` |

Peak RAM for both builds: 2.9 GB. Query latency on 5 test queries: **median 2 ms (prefix5) and 5 ms (snowball)**, max 12 ms. Both variants return on-topic speeches for the test queries (asgari ücret 2016, terörle mücadele, başkanlık sistemi, İstanbul Sözleşmesi, Suriyeli sığınmacılar).

## Dense: checks done without the GPU

- Token length of `embed_text` under the bge-m3 tokenizer (5,000 random chunks): **p50 430, p95 562, p99 640, max 734**; 1.83 tokens per word. `max_seq_length = 1024` truncates nothing.
- The model loads (`pytorch_model.bin` under transformers 5.20.2) and returns unit-norm 1024-dim vectors. On CPU, 16 chunks take 28.5 s (about 100 h for the corpus), so the GPU is required.
- `dense` is resumable: 10,000-chunk shards are written as `index/dense/shards/NNNN.npy` (float16, atomic rename), and finished shards are skipped on restart. `index/chunk_ids.parquet` fixes the row order shared by BM25 and dense, and the script refuses to continue if `chunks.parquet` has changed.

## Dense: 1,000-chunk GPU test (2026-10-29, GPU otherwise idle)

`python scripts/03_index.py dense --limit 1000` (random sample, bge-m3 fp16, batch size 32):

| Metric | Value |
|---|---|
| Time | **9.3 s per 1,000 chunks** |
| Estimate for 200,609 chunks | **31 min** (under 1 h, so started without a separate approval) |
| Peak VRAM | 1,619 MiB allocated / **2,006 MiB reserved** (limit 11 GB) |
| Tokens p50 / p95 / p99 / max | 431 / 556 / 631 / 740; 0 truncated |

## Dense: full run (2026-10-29)

`python scripts/03_index.py dense && python scripts/03_index.py lance`

| Metric | Value |
|---|---|
| Time | **30.5 min** for 200,609 chunks (estimate was 31 min); 86–98 s per 10k shard, no slowdown from heat |
| Peak VRAM | 2,900 MiB reserved |
| Output | 21 shards, 392 MB float16 (`index/dense/`); LanceDB table 200,609 rows, 791 MB (`index/lance/`) |
| Checks | 0 NaN; all norms 1.000; 5 random chunks re-encoded give cosine 0.9997–1.0008 against stored vectors, so rows are aligned |

## Hybrid smoke test (bm25 prefix5 top 50 + dense top 50, reciprocal rank fusion k=60)

Same 5 test queries as above. Dense and BM25 top 50 overlap by 8–27 chunks, so the two retrievers really do find different things. Top 10 by side: 6/4, 5/5, 5/5, 7/2(+1 other), **0/10** (Suriyeli sığınmacılar: all opposition, so this is a case for balanced selection in Step 5).

## Problem found: LanceDB search latency

| Dense top-50 search (median of 7 queries) | Latency |
|---|---:|
| LanceDB exact, index on `/mnt/c` (Windows drive through WSL) | **2,338 ms** |
| LanceDB exact, same index copied to WSL ext4 | 588 ms |
| NumPy fp32 exact, vectors in RAM (CPU) | **28 ms** |
| PyTorch fp16 exact, vectors on GPU (392 MiB VRAM) | **2 ms** |

The fp16 GPU top 10 equals the fp32 CPU top 10. Query embedding takes 41 ms.
Cause: LanceDB scans the 791 MB table from disk on every query without an ANN index, and the Windows drive makes that about 4× slower.
**Decision (2026-10-29):** LanceDB is dropped (`index/lance/` deleted, package removed). Vectors are loaded from `index/dense/shards` and searched exactly in RAM, with no quality loss. Filters on date, topic and side are a boolean mask on chunk metadata.

# Step 3, part 2: retrieval module and GPU sharing

## Requirement

The fine-tuned Qwen3.5-9B (`finetune/`) may run on the same 12 GB GPU at the same time. **It has priority** (project decision). RAG uses the GPU only if there is room and falls back to the CPU otherwise. The generator for factual answers is chosen in Step 5 by measurement.

## `scripts/retrieval.py` (shared by Steps 4, 5 and `app/`)

BM25 (`prefix5` until Step 4) top 50 + dense top 50 → reciprocal rank fusion (k = 60) → cross-encoder rerank → top k, with optional filters `date_from`, `date_to`, `topic`, `side`. Models load from the pinned HF cache with `HF_HUB_OFFLINE=1` (see the model-file note below).

**Device policy** (`configs/rag.yaml`, `gpu:`):
- Load-time budget = min(free VRAM − 512, 11,264 − 8,700 reserved for the 9B) − 400 for the CUDA context = **2,164 MiB at most**, whether or not the 9B is loaded yet.
- Measured needs (torch reserved): **reranker 1,382 MiB, embedder 1,112 MiB**. Together they do not fit, so the reranker gets the GPU (it is far slower on CPU) and the query embedder runs on the CPU (240–275 ms).
- Dense vectors are always on the CPU (about 40 ms).
- **This machine never raises GPU out-of-memory.** The Windows driver's "sysmem fallback" spills over-use into system RAM: 14,000 MiB allocated on the 12,282 MiB card without an error, and touching 2 GB of it took **15 s**. Over-use therefore slows down every GPU process (including the 9B) instead of failing. So before every query RAG checks free VRAM with NVML (2 ms). Below 512 MiB, its GPU components move to the CPU, which also gives their memory back. A real OOM error is handled the same way.

## Benchmark (`python scripts/retrieval.py --bench`, 5 test queries after a warm-up; raw data in `reports/03_retrieval_bench.json`)

| Scenario | Placement | Embed | Dense | BM25 | Rerank | **Total p50 / p95** | RAG VRAM |
|---|---|---:|---:|---:|---:|---:|---:|
| A: GPU free | reranker GPU, embedder CPU | 239 | 41 | 3 | 623 | **927 / 961 ms** | 1,388 MiB |
| B: 9B simulated (8.7 GB held by another process) | same | 275 | 36 | 1 | 570 | **878 / 997 ms** | 1,388 MiB; holder survived, 1.7 GB still free |
| C: CPU only, rerank top 10 × 256 tokens (new CPU default) | all CPU | 264 | 40 | 6 | 4,222 | **4,779 / 4,911 ms** | 0 |

CPU reranker variants (scenario C, total p50): top 50 × 512 tokens **51.4 s** · top 50 × 256 **28.8 s** · top 20 × 512 **19.7 s** · top 20 × 256 **11.1 s** · top 10 × 256 **4.8 s**.
Only top 10 × 256 stays under 5 s, so it is the CPU default. That means **the CPU path reranks fewer candidates, with shorter passages, than the GPU path (top 50 × 512)**. Step 4 measures what this costs in recall against GPU reranking and against no reranking.

Precision check: GPU fp16 and CPU fp32 with the same rerank settings give an **identical top 10 on 5 of 5 queries**.

## Pressure fallback test (`python scripts/retrieval.py --oom-test`)

Everything was loaded on the GPU and one query was run. Then another process took all free VRAM, leaving 93 MiB.
Result: both components moved to the CPU before the next query (logged as `VRAM pressure: 93 MiB free < safety 512`), the query completed in 5.1 s, the holder process survived, and **2,271 MiB of VRAM was given back**. Reloading each component on the CPU takes about 5 s, a one-time cost on the first query after the GPU fills up. Components do not move back to the GPU until the process restarts.

## Model-file note

bge-m3 on the Hub ships only `pytorch_model.bin`. While online, transformers also downloaded an unmerged `model.safetensors` from pull-request branch `refs/pr/130` (opened by HF's SFconvertbot), and the embeddings were made with it. Check: **all 391 tensors are bit-identical** to the pinned `.bin`, so the index is valid. All scripts now run with `HF_HUB_OFFLINE=1` (set in `scripts/common.py`) and load only from the cache.

## Notes for Step 5

- With the 9B resident, only about 2 GB is left for RAG. **No second 9B generator fits on the GPU**; Step 5 has to measure the options.
- Chrome and the Windows desktop used up to about 3 GB of VRAM during this session (free VRAM varied between 9.2 and 12.0 GB with nothing of ours running). That reduces the room for the 9B itself.
- Recommended machine setting (a manual choice, not changed by the scripts): NVIDIA Control Panel → *CUDA – Sysmem Fallback Policy* → *Prefer No Sysmem Fallback*. Over-use would then fail fast with an error instead of silently slowing every GPU process.
