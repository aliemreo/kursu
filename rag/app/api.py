"""HTTP service around the Retriever, for the backend's study room (Çalışma Salonu, ADR 0011).

Loads the index once, then answers search and speech requests. The backend calls it through RESEARCH_BASE_URL and
decides what players see: it removes names and parties when RESEARCH_SHOW_SPEAKER_NAMES is off.

Settings (environment):
  RAG_MODE      hybrid (default): BM25 + bge-m3 + reranker, needs torch and the dense index; about 1 s per search on
                a GPU, 7 s on a CPU. bm25: BM25 only, no torch or models (requirements-serve.txt), about 1.8 GB of RAM;
                quality next to hybrid in README.md.
  RAG_HOST      127.0.0.1 (default). There is no authentication, so another address is refused unless RAG_IN_CONTAINER
                is set (rag/Dockerfile sets it): inside a container whose port is not published, only the compose
                network reaches it.
  RAG_PORT      8092 (default).
  RAG_DATA_DIR  root of data/processed and index (default: this directory); the serve bundle in containers.

If the data cannot be loaded (for example the bundle is missing), the service still starts: /health and /search
answer 503 with the reason, so the study room shows that the archive is closed instead of the deploy failing.

    python app/api.py                    # WSL venv, from rag/
    RAG_MODE=bm25 python app/api.py      # without torch
    GET  /health                         status, mode, index size, load time, resident memory, model placement
    POST /search                         {query, k, sides, date_from, date_to, topic}: k passages per side
    GET  /speeches/{speech_id}           the whole cleaned speech, paragraph by paragraph

Text is returned as stored in data/processed (cleaned, not anonymised, never shortened), so quotes stay verbatim.
Nothing is logged but timings and counts.
"""
import logging
import os
import sys
import threading
import time
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Literal

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from common import ROOT  # noqa: E402  (also sets HF_HUB_OFFLINE)
from retrieval import SPEECH_META, Retriever  # noqa: E402

import pandas as pd  # noqa: E402
import uvicorn  # noqa: E402
from fastapi import FastAPI, HTTPException  # noqa: E402
from fastapi.responses import JSONResponse  # noqa: E402
from pydantic import BaseModel, Field  # noqa: E402

MODES = ("hybrid", "bm25")
MODE = os.environ.get("RAG_MODE", "hybrid")
HOST = os.environ.get("RAG_HOST", "127.0.0.1")
PORT = int(os.environ.get("RAG_PORT", "8092"))
LOOPBACK = {"127.0.0.1", "localhost", "::1"}
log = logging.getLogger("rag.api")
state: dict = {}
# The Retriever moves models between GPU and CPU under memory pressure; one query at a time keeps that safe.
lock = threading.Lock()

Side = Literal["government", "opposition", "other"]
ISO_DATE = r"^\d{4}-\d{2}-\d{2}$"


class SearchRequest(BaseModel):
    query: str = Field(min_length=1, max_length=300)
    k: int = Field(default=5, ge=1, le=10)
    sides: list[Side] = Field(default=["government", "opposition"], min_length=1, max_length=3)
    date_from: str | None = Field(default=None, pattern=ISO_DATE)
    date_to: str | None = Field(default=None, pattern=ISO_DATE)
    topic: str | None = Field(default=None, description="CAP topic, English as in the index (e.g. Labor)")


def speaker(row) -> dict:
    party = row.party if isinstance(row.party, str) and row.party not in ("", "-") else None
    return {"speaker_name": row.speaker_name or None, "party": party, "minister": bool(row.minister)}


def hit(row) -> dict:
    return {"passage_id": row.chunk_id, "speech_id": row.speech_id, "date": row.date, "side": row.side,
            "topic": row.topic, "topic_tr": row.topic_tr, **speaker(row), "para_ids": list(row.para_ids),
            "text": row.text}


def rss_mib():
    """Resident memory of this process (Linux), for /health."""
    try:
        for line in Path("/proc/self/status").read_text().splitlines():
            if line.startswith("VmRSS:"):
                return round(int(line.split()[1]) / 1024)
    except OSError:
        pass
    return None


def load():
    t0 = time.perf_counter()
    state.update(mode=MODE)
    try:
        if MODE not in MODES:
            raise ValueError(f"RAG_MODE must be one of {MODES}")
        ret = Retriever(dense=MODE == "hybrid")
        chunked = set(ret.meta.speech_id)
        speeches = pd.read_parquet(ROOT / ret.cfg["paths"]["processed"] / "speeches.parquet", columns=SPEECH_META)
        speeches = speeches[speeches.speech_id.isin(chunked)].set_index("speech_id")  # only what search can return
    except Exception as e:  # missing or mismatched data: stay up and answer 503 with the reason
        state["error"] = f"{type(e).__name__}: {e}"[:300]
        log.error("index not loaded in %s mode: %s. /search answers 503 until the service restarts with the data.",
                  MODE, state["error"])
        return
    state.update(ret=ret, speeches=speeches, topics=set(ret.meta.topic.dropna()),
                 coverage={"from": ret.cfg["corpus"]["date_from"], "to": ret.cfg["corpus"]["date_to"]},
                 load_seconds=round(time.perf_counter() - t0, 1))
    log.info("%s mode: loaded %d passages and %d speeches in %.0f s, %s MiB resident; placement %s", MODE,
             len(ret.meta), len(speeches), state["load_seconds"], rss_mib(), ret.placement())


def ready():
    if "ret" not in state:
        raise HTTPException(503, f"Index not loaded: {state.get('error', 'still loading')}")
    return state["ret"]


@asynccontextmanager
async def lifespan(_: FastAPI):
    load()
    yield


app = FastAPI(title="Kürsü research (local)", lifespan=lifespan)


@app.get("/health")
def health():
    if "ret" not in state:
        return JSONResponse({"status": "unavailable", "mode": MODE, "error": state.get("error")}, status_code=503)
    ret = state["ret"]
    return {"status": "ok", "mode": MODE, "passages": len(ret.meta), "speeches": len(state["speeches"]),
            "coverage": state["coverage"], "load_seconds": state["load_seconds"], "rss_mib": rss_mib(),
            "placement": ret.placement()}


@app.post("/search")
def search(req: SearchRequest):
    ret = ready()
    if req.topic and req.topic not in state["topics"]:
        raise HTTPException(422, f"Unknown topic {req.topic!r}")
    filters = {k: v for k, v in (("date_from", req.date_from), ("date_to", req.date_to), ("topic", req.topic)) if v}
    sides = list(dict.fromkeys(req.sides))
    with lock:
        by_side, timings = ret.search_by_side(req.query, k=req.k, sides=sides, **filters)
    log.info("search: %s per side, %.0f ms", {s: len(df) for s, df in by_side.items()}, timings["total"])
    return {"results": [hit(row) for side in sides for row in by_side[side].itertuples()], "timings_ms": timings}


@app.get("/speeches/{speech_id}")
def speech(speech_id: str):
    ready()
    speeches = state["speeches"]
    if speech_id not in speeches.index:
        raise HTTPException(404, "Speech not found")
    row = speeches.loc[speech_id]
    texts = row.text.split("\n\n")
    if len(texts) != len(row.para_ids):  # never guess which text belongs to which paragraph id
        texts, ids = [row.text], [",".join(row.para_ids)]
    else:
        ids = list(row.para_ids)
    row = row.copy()
    row["speech_id"] = speech_id
    return {"speech_id": speech_id, "date": row.date, "side": row.side, "topic": row.topic, "topic_tr": row.topic_tr,
            **speaker(row), "paragraphs": [{"id": i, "text": t} for i, t in zip(ids, texts)]}


if __name__ == "__main__":
    if HOST not in LOOPBACK and not os.environ.get("RAG_IN_CONTAINER"):
        sys.exit(f"RAG_HOST={HOST} refused: this service has no authentication and listens on 127.0.0.1 only, "
                 "except inside a container whose port is not published (RAG_IN_CONTAINER=1, set by rag/Dockerfile).")
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s")
    for name in ("httpx", "huggingface_hub", "sentence_transformers"):
        logging.getLogger(name).setLevel(logging.ERROR)
    uvicorn.run(app, host=HOST, port=PORT, log_level="info")
