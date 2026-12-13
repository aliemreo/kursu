"""Step 4 bias check: did the dense hits added to the gold candidates favour the dense retriever?
(Run after 04_eval_retrieval.py; then `04_eval_retrieval.py --report-only` uses its output for the choice.)

Each gold speech is tagged by how it was found in the candidate sheets written by 04_gold_candidates.py:
R = phrase match only, D+R = phrase match and in the question's dense top 5, D = dense top 5 only.
The configurations from reports/retrieval_eval.json are re-scored against the R-only gold speeches (questions left
without any R-only speech are dropped). Writes reports/retrieval_bias_check.json and prints a table.

Usage (WSL venv):  python scripts/04_bias_check.py CANDIDATE_SHEET [CANDIDATE_SHEET ...]
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT  # noqa: E402

LINE = re.compile(r"^- (R|D\+R|D) `([^`]+)`")


def main():
    tags = {}
    for sheet in sys.argv[1:]:
        qid = None
        for line in open(sheet, encoding="utf-8"):
            m = re.match(r"^## (q\d+) ", line)
            if m:
                qid = m.group(1)
                continue
            m = LINE.match(line)
            if m and qid:
                tags[(qid, m.group(2))] = m.group(1)
    questions = [json.loads(x) for x in open(ROOT / "eval/questions.jsonl", encoding="utf-8")]
    gold_tags = Counter(tags.get((q["id"], s), "?") for q in questions for s in q["relevant_speech_ids"])
    r_only = {q["id"]: {s for s in q["relevant_speech_ids"] if tags.get((q["id"], s)) == "R"} for q in questions}
    kept = [qid for qid, g in r_only.items() if g]

    ev = json.loads((ROOT / "reports/retrieval_eval.json").read_text(encoding="utf-8"))
    out = {"gold_provenance": dict(gold_tags), "questions_kept": len(kept),
           "r_only_speeches": sum(len(g) for g in r_only.values()), "configs": {},
           "r_only_gold": {qid: sorted(g) for qid, g in r_only.items()}}
    for name, rows in ev["per_question"].items():
        rec, mrr = [], []
        for r in rows:
            g = r_only[r["id"]]
            if not g:
                continue
            sp = [c.rsplit("-c", 1)[0] for c in r["top10"]]
            rec.append(len(g & set(sp)) / len(g))
            first = next((n + 1 for n, s in enumerate(sp) if s in g), None)
            mrr.append(1 / first if first else 0.0)
        out["configs"][name] = {"recall10_all_gold": ev["summary"][name]["recall10"],
                                "recall10_R_only": round(float(np.mean(rec)), 3),
                                "mrr10_R_only": round(float(np.mean(mrr)), 3)}
    (ROOT / "reports/retrieval_bias_check.json").write_text(json.dumps(out, ensure_ascii=False, indent=1),
                                                             encoding="utf-8")
    print("gold provenance:", out["gold_provenance"], "| questions kept:", len(kept),
          "| R-only speeches:", out["r_only_speeches"])
    for n, c in out["configs"].items():
        print(f"{n:36s} R@10 all {c['recall10_all_gold']:.3f} | R@10 R-only {c['recall10_R_only']:.3f} "
              f"| MRR R-only {c['mrr10_R_only']:.3f}")


if __name__ == "__main__":
    main()
