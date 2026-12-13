"""Step 3: BM25 + dense index, rebuildable from data/processed/ with one command.

  python scripts/03_index.py bm25                 # CPU: one bm25s index per stemming variant -> index/bm25_<stem>/
  python scripts/03_index.py dense --limit 1000   # GPU test: embed the first 1,000 chunks, report time and VRAM
  python scripts/03_index.py dense                # GPU, resumable: index/dense/shards/NNNN.npy, skips finished shards
  python scripts/03_index.py all                  # bm25, dense

index/chunk_ids.parquet fixes the row order shared by all indexes. Dense vectors are searched in memory
(scripts/retrieval.py); no vector database is needed. Prints counts and timings only.
"""
import argparse
import json
import os
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, bm25_tokens, load_chunks, load_config  # noqa: E402

CFG = load_config()
IX = CFG["index"]
INDEX = ROOT / CFG["paths"]["index"]
SHARDS = INDEX / "dense" / "shards"
LOG = INDEX / "index_log.json"


def log(key, value):
    data = json.loads(LOG.read_text()) if LOG.exists() else {}
    data[key] = value
    LOG.write_text(json.dumps(data, indent=1, ensure_ascii=False))


# ---------------------------------------------------------------- BM25
def build_bm25(stems=None):
    """stems: which BM25 indexes to build (default: all in configs/rag.yaml). The serve bundle needs prefix5 only,
    and then PyStemmer is not needed."""
    import bm25s
    stems = stems or IX["bm25"]["stems"]
    ch = load_chunks(["embed_text"])
    stemmer = None
    if "snowball" in stems:
        import Stemmer
        stemmer = Stemmer.Stemmer("turkish")
    for stem in stems:
        t0 = time.time()
        pool = {}  # intern tokens: one string object per distinct token keeps RAM low next to other jobs
        corpus = [[pool.setdefault(t, t) for t in bm25_tokens(x, stem, stemmer)] for x in ch.embed_text]
        t_tok = time.time() - t0
        retriever = bm25s.BM25(k1=IX["bm25"]["k1"], b=IX["bm25"]["b"])
        retriever.index(corpus, show_progress=False)
        out = INDEX / f"bm25_{stem}"
        retriever.save(str(out))
        n_tok = sum(map(len, corpus))
        vocab = len({t for doc in corpus for t in doc})
        size = sum(f.stat().st_size for f in out.rglob("*") if f.is_file())
        stats = {"docs": len(corpus), "tokens": n_tok, "vocab": vocab, "tokenize_s": round(t_tok, 1),
                 "total_s": round(time.time() - t0, 1), "size_mb": round(size / 2**20, 1)}
        log(f"bm25_{stem}", stats)
        print(f"bm25_{stem}", stats)
        del corpus, retriever


# ---------------------------------------------------------------- dense
def gpu_mib():
    import torch
    return torch.cuda.max_memory_allocated() / 2**20, torch.cuda.max_memory_reserved() / 2**20


def build_dense(limit=None):
    import torch
    from sentence_transformers import SentenceTransformer
    ch = load_chunks(["embed_text"])
    texts = ch.embed_text.tolist()
    n = min(limit, len(texts)) if limit else len(texts)
    model = SentenceTransformer(IX["dense"]["model"], device="cuda",
                                model_kwargs={"torch_dtype": torch.float16 if IX["dense"]["fp16"] else torch.float32})
    model.max_seq_length = IX["dense"]["max_seq_length"]
    torch.cuda.reset_peak_memory_stats()

    if limit:
        rng = np.random.default_rng(0)  # random sample, so lengths and years are representative
        sub = [texts[i] for i in rng.choice(len(texts), n, replace=False)]
        lens = np.array([len(model.tokenizer(t, add_special_tokens=True)["input_ids"]) for t in sub])
        t0 = time.time()
        emb = model.encode(sub, batch_size=IX["dense"]["batch_size"], normalize_embeddings=True,
                           convert_to_numpy=True, show_progress_bar=False)
        torch.cuda.synchronize()
        dt = time.time() - t0
        alloc, reserved = gpu_mib()
        stats = {"chunks": n, "seconds": round(dt, 1), "s_per_1000": round(dt / n * 1000, 1),
                 "est_full_min": round(dt / n * len(texts) / 60, 1), "peak_alloc_mib": round(alloc),
                 "peak_reserved_mib": round(reserved), "dim": int(emb.shape[1]),
                 "tokens_p50_p95_p99_max": [int(np.percentile(lens, p)) for p in (50, 95, 99)] + [int(lens.max())],
                 "truncated": int((lens > IX["dense"]["max_seq_length"]).sum())}
        log("dense_test", stats)
        print("dense_test", stats)
        return

    SHARDS.mkdir(parents=True, exist_ok=True)
    size = IX["dense"]["shard_size"]
    t_start = time.time()
    for s, a in enumerate(range(0, n, size)):
        path = SHARDS / f"{s:04d}.npy"
        if path.exists():
            continue
        t0 = time.time()
        emb = model.encode(texts[a:a + size], batch_size=IX["dense"]["batch_size"], normalize_embeddings=True,
                           convert_to_numpy=True, show_progress_bar=False).astype(np.float16)
        tmp = path.with_name(path.stem + ".tmp.npy")
        np.save(tmp, emb)
        os.replace(tmp, path)
        print(f"shard {s:04d} rows {a}-{a + len(emb) - 1} {time.time() - t0:.0f} s "
              f"(total {(time.time() - t_start) / 60:.1f} min, peak {gpu_mib()[1]:.0f} MiB reserved)", flush=True)
    log("dense_full", {"chunks": n, "minutes": round((time.time() - t_start) / 60, 1),
                       "peak_reserved_mib": round(gpu_mib()[1])})


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("what", choices=["bm25", "dense", "all"])
    ap.add_argument("--limit", type=int, help="dense only: embed the first N chunks as a timing/VRAM test")
    ap.add_argument("--stem", action="append", choices=IX["bm25"]["stems"],
                    help="bm25 only: build this stem (repeatable; default: all configured stems)")
    args = ap.parse_args()
    if args.what in ("bm25", "all"):
        build_bm25(args.stem)
    if args.what in ("dense", "all"):
        build_dense(args.limit)


if __name__ == "__main__":
    main()
