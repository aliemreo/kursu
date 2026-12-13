"""Serve bundle for the study room's search in bm25 mode (RAG_MODE=bm25, ADR 0012): only the files app/api.py reads.

  python scripts/05_pack_serve.py                # from data/processed and index -> serve/
  python scripts/05_pack_serve.py --out /path    # elsewhere; RAG_DATA_DIR selects another source (build_serve.sh)

Layout (the same as this directory, so RAG_DATA_DIR can point at it):
  <out>/data/processed/chunks.parquet    the columns Retriever reads in bm25 mode (no embed_text), same row order
  <out>/data/processed/speeches.parquet  the columns of the whole-speech view, only speeches that have chunks
  <out>/index/bm25_<stem>/               the BM25 index of the configured stem
  <out>/index/chunk_ids.parquet          the row order shared by chunks.parquet and the index
  <out>/MANIFEST.json                    source, licence, counts, sizes and SHA-256 of every file
The bundle holds ParlaMint-TR text (CC BY 4.0): never commit it (serve/ is gitignored); attribute it where it is used.
"""
import argparse
import datetime as dt
import hashlib
import json
import shutil
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, load_config  # noqa: E402
from retrieval import META, SPEECH_META  # noqa: E402


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, default=ROOT / "serve")
    a = ap.parse_args()
    cfg = load_config()
    stem = cfg["retrieval"]["bm25_stem"]
    processed, index = ROOT / cfg["paths"]["processed"], ROOT / cfg["paths"]["index"]
    out = a.out.resolve()
    if out in (ROOT.resolve(), processed.resolve().parent.parent) or processed.resolve().is_relative_to(out):
        sys.exit(f"--out {out} would overwrite the source data")

    chunk_cols = ["chunk_id"] + [c for c in META if c != "embed_text"]
    chunks = pd.read_parquet(processed / "chunks.parquet", columns=chunk_cols)
    order = pd.read_parquet(index / "chunk_ids.parquet").chunk_id
    assert order.equals(chunks.chunk_id), "chunks.parquet does not match index/chunk_ids.parquet; rebuild the index"
    speeches = pd.read_parquet(processed / "speeches.parquet", columns=SPEECH_META)
    speeches = speeches[speeches.speech_id.isin(set(chunks.speech_id))].reset_index(drop=True)

    for sub in ("data", "index", "MANIFEST.json"):  # only what this script writes, so nothing stale is left
        target = out / sub
        if target.is_dir():
            shutil.rmtree(target)
        elif target.exists():
            target.unlink()
    (out / "data" / "processed").mkdir(parents=True)
    (out / "index").mkdir()
    chunks.to_parquet(out / "data" / "processed" / "chunks.parquet", index=False, compression="zstd")
    speeches.to_parquet(out / "data" / "processed" / "speeches.parquet", index=False, compression="zstd")
    shutil.copytree(index / f"bm25_{stem}", out / "index" / f"bm25_{stem}")
    shutil.copy2(index / "chunk_ids.parquet", out / "index" / "chunk_ids.parquet")

    files = sorted(p for p in out.rglob("*") if p.is_file() and p.name != "MANIFEST.json")
    manifest = {
        "created": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "corpus": cfg["corpus"]["name"], "url": cfg["corpus"]["url"], "licence": cfg["corpus"]["licence"],
        "coverage": {"from": cfg["corpus"]["date_from"], "to": cfg["corpus"]["date_to"]},
        "mode": "bm25", "stem": stem, "passages": len(chunks), "speeches": len(speeches),
        "files": {str(p.relative_to(out)).replace("\\", "/"): {"bytes": p.stat().st_size, "sha256": sha256(p)}
                  for p in files},
    }
    total = sum(f["bytes"] for f in manifest["files"].values())
    manifest["total_mb"] = round(total / 2**20, 1)
    (out / "MANIFEST.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=1), encoding="utf-8")
    for name, f in manifest["files"].items():
        print(f"{f['bytes'] / 2**20:8.1f} MB  {name}")
    print(f"{manifest['total_mb']:8.1f} MB  total: {len(chunks):,} passages, {len(speeches):,} speeches -> {out}")


if __name__ == "__main__":
    main()
