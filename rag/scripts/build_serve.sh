#!/usr/bin/env bash
# Build the serve bundle for bm25 mode from the raw corpus, on any Linux machine with a CPU (ADR 0012), so a deploy
# never depends on a copy of data/ and index/ made elsewhere.
#
#   scripts/build_serve.sh WORKDIR [OUT]          # from rag/ or anywhere; OUT defaults to rag/serve
#
# WORKDIR   scratch space, about 2.5 GB: data/raw (corpus), data/processed, index, reports. Delete it afterwards.
# OUT       the bundle (about 420 MB): data/processed, index, MANIFEST.json; mount it read-only into the service.
# Needs Python 3.12 with requirements-build.txt (PYTHON=/path/to/python to choose one), curl, md5sum and tar.
# PARLAMINT_TGZ=/path/ParlaMint-TR.tgz uses a copy that is already downloaded; it is checked like a download.
# About 15-30 minutes on 4-8 cores and 6 GB of RAM (step 1 uses 6 worker processes, configs/rag.yaml `ingest`).
set -euo pipefail

RAG_DIR=$(cd "$(dirname "$0")/.." && pwd)
WORK=$(realpath -m "${1:?usage: scripts/build_serve.sh WORKDIR [OUT]}")
OUT=$(realpath -m "${2:-$RAG_DIR/serve}")
PY=${PYTHON:-python3}
URL="https://www.clarin.si/repository/xmlui/bitstream/handle/11356/2004/ParlaMint-TR.tgz?sequence=28&isAllowed=y"
MD5=9b0f2d5588c689e648555957f2668ff1   # ParlaMint-TR 5.0, the archive rag/ and finetune/ were built from

case "$WORK" in "$RAG_DIR" | "$RAG_DIR/data"* | "$RAG_DIR/index"*)
  echo "WORKDIR must be outside rag/ (it would overwrite data/ and index/)" >&2; exit 1 ;;
esac

mkdir -p "$WORK/data/raw"
TGZ=${PARLAMINT_TGZ:-$WORK/data/raw/ParlaMint-TR.tgz}
if [ ! -f "$TGZ" ]; then
  echo "== downloading ParlaMint-TR 5.0 (CC BY 4.0, about 290 MB)"
  curl -fL --retry 3 -o "$TGZ.part" "$URL"
  mv "$TGZ.part" "$TGZ"
fi
echo "== checking the archive"
echo "$MD5  $TGZ" | md5sum -c -
rm -rf "$WORK/data/raw/ParlaMint-TR.txt"
tar -xzf "$TGZ" -C "$WORK/data/raw" ParlaMint-TR.txt   # the plain-text edition only

export RAG_DATA_DIR=$WORK   # every step reads and writes under WORKDIR (scripts/common.py load_config)
echo "== step 0: format check"
(cd "$WORK" && "$PY" "$RAG_DIR/scripts/00_check_data.py")
echo "== step 1: ingest"
"$PY" "$RAG_DIR/scripts/01_ingest.py"
echo "== step 2: chunk"
"$PY" "$RAG_DIR/scripts/02_chunk.py"
echo "== step 3: BM25 index (prefix5, the stem the service uses)"
"$PY" "$RAG_DIR/scripts/03_index.py" bm25 --stem prefix5
echo "== pack"
"$PY" "$RAG_DIR/scripts/05_pack_serve.py" --out "$OUT"
echo "Done. Bundle: $OUT. WORKDIR $WORK is no longer needed."
