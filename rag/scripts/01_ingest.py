"""Step 1: parse ParlaMint-TR, rebuild speeches, clean, attach metadata.

Outputs (data/processed/):
  speeches.parquet  one row per non-chair speech (Regular + Guest), cleaned text, paragraph IDs, metadata
  votes.parquet     vote outcomes detected in the chair's paragraphs ("kabul edilmiştir", ...) with a short context
Report: reports/01_ingest.md, plus the Step 1 section of reports/data_card.md.

Usage (WSL venv):  python scripts/01_ingest.py
Prints counts and short samples only, never whole speeches.
"""
import re
import sys
import time
from collections import Counter, defaultdict
from multiprocessing import Pool
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import (ID_RE, ROOT, apply_party_corrections, clean_paragraph, display_name, load_config,  # noqa: E402
                    n_words, read_tsv, split_sentences, tr_lower)

CFG = load_config()
RAW = ROOT / CFG["corpus"]["raw_dir"]
OUT = ROOT / CFG["paths"]["processed"]
REPORTS = ROOT / CFG["paths"]["reports"]
GOV_DASH = set(CFG["ingest"]["government_parties_when_status_dash"])
# A vote outcome is announced in a short sentence that ends with the marker ("Evet, öneri kabul edilmemiştir.").
# Requiring the end of a short sentence avoids hits inside motions the chair reads out ("kabul edildiğinde").
VOTE_RE = re.compile(r"\b(?:" + "|".join(re.escape(m) for m in CFG["ingest"]["vote_markers"]) + r")\s*[.!]*$")
VOTE_MAX_WORDS = 15
IGNORED_TOPICS = {"Other", "Mix"}
TOPIC_TR_FIX = {"Sosyal refah": "Sosyal Refah"}  # the only inconsistently cased label in -meta.tsv
CONTEXT_CHARS = 300


def side_of(status, party, minister):
    if status == "Coalition" or minister == "Minister":
        return "government"
    if status == "Opposition":
        return "opposition"
    if status == "-" and party in GOV_DASH:
        return "government"
    return "other"


def vote_outcome(marker):
    return "rejected" if ("edilmemiş" in marker or "reddedil" in marker) else "accepted"


def parse_sitting(txt):
    stem = str(txt.with_suffix(""))
    meta_en = read_tsv(stem + "-meta-en.tsv")
    meta_tr = read_tsv(stem + "-meta.tsv")
    with open(txt, encoding="utf-8") as f:
        rows = [ln.rstrip("\n").split("\t", 1) for ln in f if ln.strip()]
    assert len(rows) == len(meta_en) == len(meta_tr), txt.name

    speeches = {}
    votes = []
    stats = Counter()
    for pos, ((pid, text), me, mt) in enumerate(zip(rows, meta_en, meta_tr)):
        assert pid == me["ID"] == mt["ID"], pid
        m = ID_RE.match(pid)
        clean = clean_paragraph(text)
        if me["Speaker_role"] == "Chairperson":
            stats["chair_rows"] += 1
            low = tr_lower(clean)
            if any(mk in low for mk in CFG["ingest"]["vote_markers"]):
                sents = split_sentences(clean)
                for i, s in enumerate(sents):
                    mm = VOTE_RE.search(tr_lower(s))
                    if mm and n_words(s) <= VOTE_MAX_WORDS:
                        ctx = " ".join(sents[max(0, i - 2):i + 1])[-CONTEXT_CHARS:]
                        votes.append({"Text_ID": me["Text_ID"], "date": me["Date"], "para_id": pid, "pos": pos,
                                      "outcome": vote_outcome(mm.group(0)), "context": ctx})
            continue
        key = (m["sit"], m["spe"])
        sp = speeches.get(key)
        if sp is None:
            sp = speeches[key] = {
                "speech_id": f"{m['prefix']}sit{m['sit']}spe{m['spe']}",
                "Text_ID": me["Text_ID"], "pos": pos, "date": me["Date"], "term": int(me["Term"]),
                "role": me["Speaker_role"], "speaker_id": me["Speaker_ID"],
                "speaker_name": display_name(me["Speaker_name"]), "gender": me["Speaker_gender"],
                "minister": me["Speaker_minister"] == "Minister",
                "party": me["Speaker_party"], "party_name_tr": mt["Speaker_party_name"],
                "party_name_en": me["Speaker_party_name"], "party_status": me["Party_status"],
                "side": side_of(me["Party_status"], me["Speaker_party"], me["Speaker_minister"]),
                "_paras": [], "_pids": [], "_topic_w": Counter(), "_topic_any": Counter(), "_topic_tr": {},
                "_meta_keys": set(),
            }
        # A speech must have one speaker, party and status; count any row that disagrees.
        sp["_meta_keys"].add((me["Speaker_ID"], me["Speaker_party"], me["Party_status"], me["Speaker_role"]))
        sp["_topic_tr"][me["Topic"]] = TOPIC_TR_FIX.get(mt["Topic"], mt["Topic"])
        w = n_words(clean)
        sp["_topic_any"][me["Topic"]] += w
        if me["Topic"] not in IGNORED_TOPICS:
            sp["_topic_w"][me["Topic"]] += w
        if clean.strip(" .,;:-"):
            sp["_paras"].append(clean)
            sp["_pids"].append(pid)
        else:
            stats["paras_empty_after_clean"] += 1

    out = []
    for sp in speeches.values():
        if len(sp["_meta_keys"]) > 1:
            stats["speeches_mixed_meta"] += 1
        tw = sp["_topic_w"] or sp["_topic_any"]
        topic = tw.most_common(1)[0][0] if tw else "Other"
        stats["speeches_multi_topic"] += len([t for t in sp["_topic_any"] if t not in IGNORED_TOPICS]) > 1
        rec = {k: v for k, v in sp.items() if not k.startswith("_")}
        rec.update(topic=topic, topic_tr=sp["_topic_tr"].get(topic, topic),
                   text="\n\n".join(sp["_paras"]), para_ids=sp["_pids"], n_paras=len(sp["_pids"]),
                   word_count=sum(n_words(p) for p in sp["_paras"]))
        if not rec["para_ids"]:
            stats["speeches_empty_after_clean"] += 1
            continue
        out.append(rec)
    return out, votes, stats


def pct(s, ps=(10, 25, 50, 75, 90, 95, 99)):
    return " · ".join(f"p{p} {int(s.quantile(p / 100))}" for p in ps) + f" · max {int(s.max())}"


def table(series_counts, header):
    lines = [f"| {header} | n |", "|---|---:|"]
    lines += [f"| {k} | {v:,} |" for k, v in series_counts.items()]
    return "\n".join(lines)


def main():
    t0 = time.time()
    txts = sorted(p for p in RAW.rglob("*.txt") if p.name != "00README.txt")
    speeches, votes, stats = [], [], Counter()
    with Pool(CFG["ingest"]["workers"]) as pool:
        for sp, vt, st in pool.imap(parse_sitting, txts, chunksize=4):
            speeches += sp
            votes += vt
            stats += st
    df = pd.DataFrame(speeches)
    vdf = pd.DataFrame(votes)
    df["year"] = df["date"].str[:4].astype(int)
    df, corrected = apply_party_corrections(df)  # configs/party_corrections.yaml
    print(f"party corrections: {corrected} speeches", flush=True)
    df = df.sort_values(["date", "Text_ID", "pos"]).reset_index(drop=True)
    OUT.mkdir(parents=True, exist_ok=True)
    df.to_parquet(OUT / "speeches.parquet", index=False)
    vdf.to_parquet(OUT / "votes.parquet", index=False)
    elapsed = time.time() - t0

    # ---------------------------------------------------------------- report
    reg = df[df.role == "Regular"]
    wc = df.word_count
    buckets = pd.cut(wc, [0, 10, 30, 80, 300, 1000, 3000, 10**7], right=False,
                     labels=["<10", "10-29", "30-79", "80-299", "300-999", "1000-2999", "3000+"])
    bucket_tbl = buckets.value_counts().sort_index()
    sub = df[df.word_count >= 80]
    per_year = df.groupby("year").agg(speeches=("speech_id", "size"), words=("word_count", "sum"),
                                      speeches_80w=("word_count", lambda s: int((s >= 80).sum())))
    side_by_year = sub.pivot_table(index="year", columns="side", values="speech_id", aggfunc="size", fill_value=0)
    status_side = df.groupby(["party_status", "side"]).size()
    party_side = sub.groupby(["party", "side"]).size().sort_values(ascending=False).head(15)
    topic_tbl = sub.groupby(["topic", "topic_tr"]).size().sort_values(ascending=False)
    rng = df[df.word_count >= 80].sample(3, random_state=1)

    md = [
        "# Step 1: Ingest",
        "",
        f"Data: {CFG['corpus']['name']} ({CFG['corpus']['url']}), {CFG['corpus']['licence']}. "
        f"Script: `scripts/01_ingest.py`, runtime {elapsed:.0f} s on {CFG['ingest']['workers']} CPU workers.",
        "",
        "## Output",
        "",
        f"- `data/processed/speeches.parquet`: **{len(df):,} speeches** that are not by the chair "
        f"({(df.role == 'Regular').sum():,} Regular, {(df.role == 'Guest').sum():,} Guest), "
        f"{int(wc.sum()):,} words after cleaning.",
        f"- `data/processed/votes.parquet`: **{len(vdf):,} vote outcomes** detected in the chair's paragraphs "
        f"({(vdf.outcome == 'accepted').sum():,} accepted, {(vdf.outcome == 'rejected').sum():,} rejected), "
        "each with the paragraph ID, position and up to 300 characters of context.",
        f"- Chair rows left out of the speeches: {stats['chair_rows']:,}.",
        f"- Paragraphs empty after cleaning (only `[[...]]` or stage notes): {stats['paras_empty_after_clean']:,}; "
        f"speeches left with no text: {stats['speeches_empty_after_clean']:,}.",
        f"- Speeches whose rows disagree on speaker, party, status or role: {stats['speeches_mixed_meta']:,}.",
        f"- Speeches with more than one specific CAP topic: {stats['speeches_multi_topic']:,} "
        "(the topic with the most words wins; `Other`/`Mix` only when nothing else is present).",
        "",
        "Columns: `speech_id, Text_ID, pos, date, year, term, role, speaker_id, speaker_name, gender, minister, party, "
        "party_name_tr, party_name_en, party_status, side, topic, topic_tr, text, para_ids, n_paras, word_count`.",
        "",
        "## Word-count distribution (cleaned speeches)",
        "",
        pct(wc),
        "",
        table(bucket_tbl.to_dict(), "words"),
        "",
        "Most speeches are short interjections. The tables below use speeches with **≥ 80 words** "
        f"({len(sub):,}, {len(sub) / len(df):.1%}), which hold {sub.word_count.sum() / wc.sum():.1%} of all words.",
        "",
        "## Per year",
        "",
        per_year.to_markdown(),
        "",
        "## Side (derived) by year, speeches ≥ 80 words",
        "",
        side_by_year.to_markdown(),
        "",
        "## Party_status → side (all speeches)",
        "",
        status_side.to_frame("n").to_markdown(),
        "",
        "## Top parties by side, speeches ≥ 80 words",
        "",
        party_side.to_frame("n").to_markdown(),
        "",
        "## Topic, speeches ≥ 80 words",
        "",
        topic_tbl.to_frame("n").to_markdown(),
        "",
        "## Short samples (first 80 characters)",
        "",
    ]
    for _, r in rng.iterrows():
        md.append(f"- `{r.speech_id}` {r.speaker_name}, {r.party}, {r.date}, {r.topic_tr}, {r.word_count} words: "
                  f"\"{r.text[:80]}…\"")
    md += ["", "Vote samples:", ""]
    for _, r in vdf.sample(3, random_state=1).iterrows():
        md.append(f"- `{r.para_id}` {r.outcome}: \"…{r.context[-120:]}\"")
    REPORTS.mkdir(exist_ok=True)
    (REPORTS / "01_ingest.md").write_text("\n".join(md) + "\n", encoding="utf-8")

    print(f"speeches {len(df):,} (regular {len(reg):,}) | votes {len(vdf):,} | {elapsed:.0f} s")
    print("words:", pct(wc))
    print(bucket_tbl.to_string())
    print(side_by_year.to_string())
    print(status_side.to_string())
    print({k: v for k, v in stats.items()})


if __name__ == "__main__":
    main()
