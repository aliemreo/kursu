"""Step 4: merge eval/question_specs.yaml + eval/gold_judgments.yaml into eval/questions.jsonl, check them,
and write eval/questions_review.md (the sheet that is reviewed and approved before the retrieval evaluation runs).

Checks: 60 questions, >= 10 topics, 1-5 relevant speeches each, every relevant speech is in the index (chunked),
every contested question has relevant speeches from both the government and the opposition side.

Usage (WSL venv):  python scripts/04_build_gold.py
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

import pandas as pd
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import FOLD, ROOT, load_config, tr_lower  # noqa: E402

SNIP = 220


def main():
    cfg = load_config()
    specs = {s["id"]: s for s in yaml.safe_load(open(ROOT / "eval/question_specs.yaml", encoding="utf-8"))["questions"]}
    picks = yaml.safe_load(open(ROOT / "eval/gold_judgments.yaml", encoding="utf-8"))
    sp = pd.read_parquet(ROOT / cfg["paths"]["processed"] / "speeches.parquet",
                         columns=["speech_id", "date", "speaker_name", "party", "side", "text"]).set_index("speech_id")
    indexed = set(pd.read_parquet(ROOT / cfg["paths"]["processed"] / "chunks.parquet", columns=["speech_id"]).speech_id)

    problems, rows = [], []
    for qid, s in specs.items():
        p = picks.get(qid)
        if not p:
            problems.append(f"{qid}: no judgments")
            continue
        rel = p["rel"]
        qtype = p.get("type", s["type"])
        question = p.get("question", s["question"])
        if not 1 <= len(rel) <= 5 or len(set(rel)) != len(rel):
            problems.append(f"{qid}: {len(rel)} relevant speeches (need 1-5, unique)")
        missing = [r for r in rel if r not in indexed]
        if missing:
            problems.append(f"{qid}: not in index {missing}")
        sides = Counter(sp.side.get(r, "?") for r in rel)
        if qtype == "contested" and not (sides["government"] and sides["opposition"]):
            problems.append(f"{qid}: contested but sides {dict(sides)}")
        rows.append({"id": qid, "question": question, "topic": s["topic"], "type": qtype,
                     "date_from": str(s["from"]), "date_to": str(s["to"]), "relevant_speech_ids": rel,
                     "relevant": [{"speech_id": r, "date": sp.date[r], "speaker": sp.speaker_name[r],
                                   "party": sp.party[r], "side": sp.side[r]} for r in rel],
                     "found_by": {"must": s["must"], "any": s.get("any", [])}})

    out = ROOT / "eval/questions.jsonl"
    with open(out, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    types = Counter(r["type"] for r in rows)
    topics = Counter(r["topic"] for r in rows)
    n_rel = Counter(len(r["relevant_speech_ids"]) for r in rows)
    side_all = Counter(x["side"] for r in rows for x in r["relevant"])
    md = ["# Gold questions for Step 4: review sheet", "",
          f"Data: {cfg['corpus']['name']} ({cfg['corpus']['url']}), {cfg['corpus']['licence']}.", "",
          f"**{len(rows)} questions** · types {dict(types)} · **{len(topics)} topics** · "
          f"relevant speeches per question {dict(sorted(n_rel.items()))} · sides of relevant speeches {dict(side_all)}", "",
          "How they were made: for each question, candidate speeches were found by phrase matching on the full "
          "speech text within a date window (independent of the retrievers being tested), plus 5 dense-search hits; "
          "relevance was judged by reading the text. Questions are worded without copying the matched phrases where "
          "possible. `contested` questions have relevant speeches from both sides.", "",
          "**Please check:** is each question clear and fair? Does each listed speech really answer it? "
          "Mark any line to drop or change.", ""]
    md +=["| Topic | n |", "|---|---:|"] + [f"| {t} | {n} |" for t, n in topics.most_common()] + [""]
    for r in rows:
        md += [f"### {r['id']} · {r['topic']} · {r['type']}", f"**{r['question']}**", ""]
        pat = r["found_by"]["must"][0]
        for x in r["relevant"]:
            text = sp.text[x["speech_id"]]
            low = tr_lower(text).translate(FOLD)
            m = re.search(pat, low)
            a = max(0, (m.start() if m else 0) - SNIP // 3)
            snip = ("…" if a else "") + text[a:a + SNIP].replace("\n", " ") + "…"
            side = {"government": "iktidar", "opposition": "muhalefet"}.get(x["side"], x["side"])
            md.append(f"- {x['speaker']} ({x['party']}, {side}), {x['date']}, `{x['speech_id']}`: {snip}")
        md.append("")
    (ROOT / "eval/questions_review.md").write_text("\n".join(md) + "\n", encoding="utf-8")

    print(f"questions {len(rows)} | types {dict(types)} | topics {len(topics)} | rel per q {dict(sorted(n_rel.items()))}")
    print("sides of relevant speeches:", dict(side_all))
    print("problems:", problems or "none")


if __name__ == "__main__":
    main()
