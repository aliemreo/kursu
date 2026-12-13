"""Step 4 note: Retriever.search_by_side() (5 passages per side, one per speech) next to the evaluated search()
(top 10 passages) on the contested gold questions. The chosen configuration is not changed by this check.

Both run hybrid prefix5 + reranker with the same reranker settings: `--settings gpu` (top 50, 512 tokens, the
evaluated choice) or `--settings cpu` (top 10, 256 tokens, the CPU fallback); search_by_side() splits the reranker's
top_n evenly over the two sides. Metrics as in 04_eval_retrieval.py, at speech level: hit@10, recall@10, and the
share of questions whose top 10 holds both a government and an opposition speech.

`--mode bm25` runs both without the dense model and the reranker (Retriever(dense=False), the staging setup, ADR
0011): search() is then the evaluated bm25_prefix5 configuration.

  python scripts/04_eval_by_side.py --settings cpu      # -> reports/retrieval_by_side.json
  python scripts/04_eval_by_side.py --mode bm25         # -> reports/retrieval_by_side_bm25.json
"""
import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT  # noqa: E402

SETTINGS = {"gpu": dict(rerank_top_n=50, rerank_max_length=512), "cpu": dict(rerank_top_n=10, rerank_max_length=256)}
OUT = {"hybrid": ROOT / "reports" / "retrieval_by_side.json", "bm25": ROOT / "reports" / "retrieval_by_side_bm25.json"}


def score(speeches, sides, gold):
    hits = gold & set(speeches)
    return {"hit10": float(bool(hits)), "recall10": len(hits) / len(gold),
            "both_sides": float("government" in sides and "opposition" in sides)}


def summary(rows, key):
    vals = [r[key] for r in rows]
    return {"hit10": round(float(np.mean([v["hit10"] for v in vals])), 3),
            "recall10": round(float(np.mean([v["recall10"] for v in vals])), 3),
            "both_sides": round(float(np.mean([v["both_sides"] for v in vals])), 3),
            "ms_p50": round(float(np.median([v["ms"] for v in vals]))),
            "ms_p95": round(float(np.percentile([v["ms"] for v in vals], 95)))}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--settings", choices=list(SETTINGS), default="gpu")
    ap.add_argument("--device", default="auto", choices=["auto", "cpu", "gpu"])
    ap.add_argument("--mode", choices=["hybrid", "bm25"], default="hybrid")
    ap.add_argument("--out", type=Path, help="write here instead of reports/ (e.g. to compare two runs)")
    a = ap.parse_args()
    from retrieval import Retriever
    kw = SETTINGS[a.settings]
    questions = [json.loads(line) for line in open(ROOT / "eval/questions.jsonl", encoding="utf-8")]
    contested = [q for q in questions if q["type"] == "contested"]
    ret = Retriever(device=a.device, dense=a.mode == "hybrid")
    ret.search(contested[0]["question"], k=10, **kw)  # warm-up
    ret.search_by_side(contested[0]["question"], k=5, **kw)
    rows, t_start = [], time.time()
    for q in contested:
        gold = set(q["relevant_speech_ids"])
        res, t1 = ret.search(q["question"], k=10, mode="hybrid", stem="prefix5", rerank=True, **kw)
        by_side, t2 = ret.search_by_side(q["question"], k=5, **kw)
        joined = [df for df in by_side.values()]
        bs_speeches = [s for df in joined for s in df.speech_id]
        bs_sides = {s for df in joined for s in df.side}
        rows.append({"id": q["id"],
                     "search": {**score(list(res.speech_id), set(res.side), gold), "ms": t1["total"],
                                "speeches": list(res.speech_id)},
                     "by_side": {**score(bs_speeches, bs_sides, gold), "ms": t2["total"], "speeches": bs_speeches}})
        print(q["id"], {k: v for k, v in rows[-1]["by_side"].items() if k != "speeches"}, flush=True)
    hybrid = a.mode == "hybrid"
    data = {"mode": a.mode, "settings": a.settings if hybrid else None, **(kw if hybrid else {}),
            "questions": len(rows), "placement": ret.placement(),
            "search": summary(rows, "search"), "by_side": summary(rows, "by_side"),
            "runtime_min": round((time.time() - t_start) / 60, 1), "per_question": rows}
    (a.out or OUT[a.mode]).write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: data[k] for k in ("mode", "settings", "search", "by_side", "runtime_min")}, ensure_ascii=False))


if __name__ == "__main__":
    main()
