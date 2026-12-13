"""Step 2: sentence-aware chunks with metadata.

Input:  data/processed/speeches.parquet
Output: data/processed/chunks.parquet, one row per chunk:
  chunk_id, Text_ID, speech_id, chunk_index, n_chunks, para_ids, date, year, term, speaker_id, speaker_name, party,
  party_name_tr, party_status, side, minister, topic, topic_tr, word_count, text, header, embed_text
`text` is always an exact substring of the speech text (checked here), so quotes can be verified against it.
`embed_text` = `header` + newline + `text` is what gets embedded; BM25 uses it too.
Report: reports/02_chunk.md

Usage (WSL venv):  python scripts/02_chunk.py
Prints counts and short samples only, never whole speeches.
"""
import sys
import time
from collections import Counter
from multiprocessing import Pool
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, load_config, split_sentences  # noqa: E402

CFG = load_config()
C = CFG["chunk"]
PROC = ROOT / CFG["paths"]["processed"]
REPORTS = ROOT / CFG["paths"]["reports"]
META_COLS = ["Text_ID", "speech_id", "date", "year", "term", "speaker_id", "speaker_name", "party", "party_name_tr",
             "party_status", "side", "minister", "topic", "topic_tr"]


def units(text, para_ids):
    """Split a speech into (text, para_id, starts_paragraph, n_words) units: sentences, with over-long sentences
    cut at word boundaries. Cleaned text has single spaces, so joining units reproduces the original."""
    out = []
    for para, pid in zip(text.split("\n\n"), para_ids):
        first = True
        for s in split_sentences(para):
            words = s.split(" ")
            for i in range(0, len(words), C["max_sentence_words"]):
                piece = words[i:i + C["max_sentence_words"]]
                out.append((" ".join(piece), pid, first, len(piece)))
                first = False
    return out


def join_units(us):
    text = ""
    for u, _, new_para, _ in us:
        text = u if not text else text + ("\n\n" if new_para else " ") + u
    return text


def windows(us):
    """Greedy windows of about target_words, stepping back about overlap_words of whole sentences."""
    total = sum(u[3] for u in us)
    if total < C["single_chunk_below"]:
        return [(0, len(us))]
    spans, start = [], 0
    while start < len(us):
        end, words = start, 0
        while end < len(us) and (words == 0 or words + us[end][3] <= C["target_words"]):
            words += us[end][3]
            end += 1
        rest = sum(u[3] for u in us[end:])
        if 0 < rest < C["min_tail_words"]:
            end = len(us)
        spans.append((start, end))
        if end == len(us):
            break
        back, ov = end, 0
        while back - 1 > start and ov + us[back - 1][3] <= C["overlap_words"]:
            back -= 1
            ov += us[back][3]
        start = back
    return spans


def chunk_speech(rec):
    us = units(rec["text"], rec["para_ids"])
    spans = windows(us)
    out = []
    for i, (a, b) in enumerate(spans):
        part = us[a:b]
        text = join_units(part)
        pids = list(dict.fromkeys(u[1] for u in part))
        row = {k: rec[k] for k in META_COLS}
        row.update(chunk_id=f"{rec['speech_id']}-c{i:02d}", chunk_index=i, n_chunks=len(spans), para_ids=pids,
                   word_count=sum(u[3] for u in part), text=text, substring_ok=text in rec["text"])
        out.append(row)
    return out


def header(r):
    return f"{r.date} · {r.speaker_name} ({r.party}) · {r.topic_tr}"


def pct(s, ps=(1, 5, 25, 50, 75, 95, 99)):
    return " · ".join(f"p{p} {int(s.quantile(p / 100))}" for p in ps) + f" · max {int(s.max())}"


def main():
    t0 = time.time()
    sp = pd.read_parquet(PROC / "speeches.parquet")
    n_all = len(sp)
    sp = sp[sp.role.isin(C["roles"])]
    n_role = len(sp)
    dropped = sp[sp.word_count < C["min_speech_words"]]
    sp = sp[sp.word_count >= C["min_speech_words"]]
    recs = sp[META_COLS + ["text", "para_ids"]].to_dict("records")
    for r in recs:
        r["para_ids"] = list(r["para_ids"])
    rows = []
    with Pool(C["workers"]) as pool:
        for out in pool.imap(chunk_speech, recs, chunksize=500):
            rows += out
    ch = pd.DataFrame(rows)
    bad = int((~ch.substring_ok).sum())
    assert bad == 0, f"{bad} chunks are not substrings of their speech"
    ch = ch.drop(columns="substring_ok")
    ch["header"] = [header(r) for r in ch.itertuples()]
    ch["embed_text"] = ch["header"] + "\n" + ch["text"]
    assert ch.chunk_id.is_unique
    ch.to_parquet(PROC / "chunks.parquet", index=False)
    elapsed = time.time() - t0

    # ---------------------------------------------------------------- report
    wc = ch.word_count
    multi = ch[ch.n_chunks > 1]
    per_speech = ch.groupby("speech_id").size()
    words_in_chunks = wc.sum()
    words_in_speeches = sp.word_count.sum()
    side_tbl = ch.groupby("side").agg(chunks=("chunk_id", "size"), words=("word_count", "sum"))
    year_tbl = ch.pivot_table(index="year", columns="side", values="chunk_id", aggfunc="size", fill_value=0)
    near_cut = dropped[dropped.word_count >= 20].sample(5, random_state=2)
    just_in = sp[sp.word_count.between(30, 40)].sample(5, random_state=2)
    sample = ch[ch.n_chunks > 2].sample(1, random_state=3).iloc[0]
    nxt = ch[(ch.speech_id == sample.speech_id) & (ch.chunk_index == sample.chunk_index + 1)]

    md = [
        "# Step 2: Chunk",
        "",
        f"Data: {CFG['corpus']['name']} ({CFG['corpus']['url']}), {CFG['corpus']['licence']}. "
        f"Script: `scripts/02_chunk.py`, runtime {elapsed:.0f} s.",
        "",
        "## Input selection",
        "",
        f"- Speeches in `speeches.parquet`: {n_all:,}; role {C['roles']}: {n_role:,}.",
        f"- Dropped as interjections (< {C['min_speech_words']} words, Step 1 decision a): **{len(dropped):,}** "
        f"({dropped.word_count.sum():,} words, {dropped.word_count.sum() / (words_in_speeches + dropped.word_count.sum()):.1%} "
        "of regular-speech words).",
        f"- Chunked: **{len(sp):,} speeches**, {words_in_speeches:,} words.",
        "",
        "## Chunks",
        "",
        f"- **{len(ch):,} chunks** in `data/processed/chunks.parquet`; {words_in_chunks:,} words including overlap "
        f"({words_in_chunks / words_in_speeches - 1:+.1%} vs. speech words).",
        f"- Speeches that are one chunk (< {C['single_chunk_below']} words): {(per_speech == 1).sum():,}; "
        f"split speeches: {(per_speech > 1).sum():,} (max {per_speech.max()} chunks).",
        f"- Rules: sentence boundaries, about {C['target_words']} words with about {C['overlap_words']} words of "
        f"whole-sentence overlap; a remainder under {C['min_tail_words']} words joins the previous chunk; a sentence "
        f"over {C['max_sentence_words']} words (tables, lists) is cut at word boundaries.",
        "- Every chunk's `text` is an exact substring of its speech (asserted, 0 failures).",
        "",
        "Word-count percentiles:",
        "",
        f"- all chunks: {pct(wc)}",
        f"- chunks of split speeches: {pct(multi.word_count)}",
        "",
        "## By side",
        "",
        side_tbl.to_markdown(),
        "",
        "## By year and side",
        "",
        year_tbl.to_markdown(),
        "",
        "## Embedding header",
        "",
        f"Each chunk is embedded as `header + newline + text`, header example: `{ch.header.iloc[0]}`",
        "",
        "## Samples near the 30-word cut (first 70 characters)",
        "",
        "Dropped (20–29 words):",
        "",
    ]
    md += [f"- {r.word_count} w, {r.party}: \"{r.text[:70]}…\"" for r in near_cut.itertuples()]
    md += ["", "Kept (30–40 words):", ""]
    md += [f"- {r.word_count} w, {r.party}: \"{r.text[:70]}…\"" for r in just_in.itertuples()]
    md += ["", "## Overlap check (one split speech)", "",
           f"- `{sample.chunk_id}` ends: \"…{sample.text[-90:]}\""]
    if len(nxt):
        md.append(f"- `{nxt.iloc[0].chunk_id}` starts: \"{nxt.iloc[0].text[:90]}…\"")
    (REPORTS / "02_chunk.md").write_text("\n".join(md) + "\n", encoding="utf-8")

    print(f"chunks {len(ch):,} from {len(sp):,} speeches (dropped {len(dropped):,} < {C['min_speech_words']} w) "
          f"| {elapsed:.0f} s")
    print("words:", pct(wc))
    print("split speeches:", pct(multi.word_count))
    print(side_tbl.to_string())
    print(Counter(per_speech.clip(upper=6)).most_common())


if __name__ == "__main__":
    main()
