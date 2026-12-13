"""Step 4 helper: candidate speeches for drafting the gold questions (eval/question_specs.yaml).

Main source (independent of the retrievers under test): regex match on full, normalised speech text in a date window.
Extra source: the top dense-search speeches (marked D), so relevant speeches that use other words are not missed.
Writes a Markdown sheet with short snippets for relevance judging; never whole speeches.

Usage (WSL venv):  python scripts/04_gold_candidates.py [--ids q01,q02] [--per-side 5] [--out PATH]
"""
import argparse
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import FOLD, ROOT, load_chunks, load_config, tr_lower  # noqa: E402

SNIP = 260


def norm(s):
    return tr_lower(s).translate(FOLD)


def snippet(text, low, pattern):
    m = re.search(pattern, low)
    a = max(0, (m.start() if m else 0) - SNIP // 3)
    s = text[a:a + SNIP].replace("\n", " ")
    return ("…" if a else "") + s + "…"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ids")
    ap.add_argument("--per-side", type=int, default=5)
    ap.add_argument("--dense", type=int, default=5)
    ap.add_argument("--out", default="eval/candidates.md")
    a = ap.parse_args()
    cfg = load_config()
    specs = yaml.safe_load(open(ROOT / "eval/question_specs.yaml", encoding="utf-8"))["questions"]
    if a.ids:
        keep = set(a.ids.split(","))
        specs = [s for s in specs if s["id"] in keep]

    sp = pd.read_parquet(ROOT / cfg["paths"]["processed"] / "speeches.parquet",
                         columns=["speech_id", "date", "role", "speaker_name", "party", "side", "topic_tr",
                                  "word_count", "text"])
    sp = sp[(sp.role == "Regular") & (sp.word_count >= 80)].reset_index(drop=True)
    sp["low"] = [norm(t) for t in sp.text]
    by_id = sp.set_index("speech_id")

    # dense extra candidates
    import torch
    from sentence_transformers import SentenceTransformer
    torch.set_num_threads(8)
    ch = load_chunks(["speech_id", "date"], cfg)
    shards = sorted((ROOT / cfg["paths"]["index"] / "dense" / "shards").glob("[0-9][0-9][0-9][0-9].npy"))
    vec = np.concatenate([np.load(f) for f in shards]).astype(np.float32)
    emb = SentenceTransformer(cfg["index"]["dense"]["model"], device="cpu")

    out = ["# Gold-question candidates (working sheet)", "",
           "R = regex match (must/any) in the date window; D = dense top hit. hits = regex match count.", ""]
    for s in specs:
        lo, hi = str(s["from"]), str(s["to"])
        win = sp[(sp.date >= lo) & (sp.date <= hi)]
        m = np.ones(len(win), dtype=bool)
        hits = np.zeros(len(win), dtype=int)
        for p in s["must"]:
            c = win.low.str.count(p).to_numpy()
            m &= c > 0
            hits += c
        if s.get("any"):
            anyc = sum(win.low.str.count(p).to_numpy() for p in s["any"])
            m &= anyc > 0
            hits += anyc
        cand = win[m].assign(hits=hits[m]).sort_values(["hits", "word_count"], ascending=False)

        qv = emb.encode([s["question"]], normalize_embeddings=True)[0]
        sims = vec @ qv
        sims[~((ch.date >= lo) & (ch.date <= hi)).to_numpy()] = -np.inf
        dense_ids = []
        for i in np.argsort(-sims)[:60]:
            sid = ch.speech_id.iat[i]
            if sid in by_id.index and sid not in dense_ids:
                dense_ids.append(sid)
            if len(dense_ids) == a.dense:
                break

        counts = cand.side.value_counts().to_dict()
        out += [f"## {s['id']} [{s['type']}] {s['topic']}: {s['question']}",
                f"window {lo}..{hi} · must {s['must']} · any {s.get('any', [])} · "
                f"regex matches: {len(cand)} {counts}", ""]
        shown = set()
        for side, n in (("government", a.per_side), ("opposition", a.per_side), ("other", 2)):
            for r in cand[cand.side == side].head(n).itertuples():
                shown.add(r.speech_id)
                out.append(f"- R `{r.speech_id}` {r.date} {r.speaker_name} ({r.party}, {r.side}) {r.topic_tr}, "
                           f"{r.word_count} w, hits {r.hits}: {snippet(r.text, r.low, s['must'][0])}")
        for sid in dense_ids:
            r = by_id.loc[sid]
            tag = "D+R" if sid in set(cand.speech_id) else "D"
            if sid in shown:
                continue
            out.append(f"- {tag} `{sid}` {r.date} {r.speaker_name} ({r.party}, {r.side}) {r.topic_tr}, "
                       f"{r.word_count} w: {snippet(r.text, r.low, s['must'][0])}")
        out.append("")
        print(s["id"], "regex", len(cand), counts, "| dense", len(dense_ids), flush=True)
    Path(a.out).write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
