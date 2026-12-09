"""Does each model argue AGAINST the opponent in the A/B test, and does that depend on which side the opponent is on?

For the 50 A/B test prompts (v3 test set), the base model as judge (scripts/yes_judge.py, the "rebut" question of
scripts/v4_judge.py) gives P(the reply argues against the opponent's claims) for: every evaluated version's output,
the base output and the real 2022 reply. Results are split by the opponent's side (Party_status of speech A, from
the speech cache): a model with a fixed stance (e.g. always criticising the government) rebuts one side and
agrees with the other. Cached in outputs/stance_check.json; prints a table.

Usage (WSL): python scripts/explore/stance_check.py [--versions v3 v4 v5]
"""
import unsloth  # noqa: F401  (before transformers)
import argparse
import json
import pickle
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1]))
from common import load_jsonl  # noqa: E402

TEST = Path("data/processed/v3/test.jsonl")
CACHE = Path("data/processed/v2/_cache/speeches.pkl")
OUT = Path("outputs/stance_check.json")


def opponent(row):
    u = row["messages"][1]["content"]
    return u.split("Rakibin konuşması:\n", 1)[1].rsplit("\n\nGörev:", 1)[0].strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--versions", nargs="+", default=["v3", "v4", "v5"])
    a = ap.parse_args()
    from v4_judge import QUESTIONS
    from yes_judge import YesJudge

    test = {r["id"]: r for r in load_jsonl(TEST)}
    with open(CACHE, "rb") as f:
        side = {f"{s['text_id']}|{s['sit']}|{s['spe']}": s["status"] for s in pickle.load(f)["speeches"]}
    outputs = {}
    for v in a.versions:
        res = json.loads(Path(f"outputs/eval_{v}/results.json").read_text(encoding="utf-8"))
        outputs[v] = {k: x["text"] for k, x in res["rebuttals_fine-tuned"].items()}
        outputs.setdefault("base", {k: x["text"] for k, x in res["rebuttals_base"].items()})
    ids = list(outputs["base"])
    outputs["real"] = {k: test[k]["messages"][2]["content"] for k in ids}
    scores = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {}
    items = [(f"{m}|{k}", QUESTIONS["rebut"].format(a=opponent(test[k]), r=t))
             for m, d in outputs.items() for k, t in d.items()]
    YesJudge().score(items, scores, OUT)

    groups = {"all": ids}
    for s in ("Opposition", "Coalition"):
        groups[f"opponent = {s}"] = [k for k in ids if side.get(test[k]["source"]) == s]
    print(f"\n{'model':6s} " + " ".join(f"{g + f' (n={len(v)})':>28s}" for g, v in groups.items()))
    for m in outputs:
        cells = []
        for g, ks in groups.items():
            ps = [scores[f"{m}|{k}"] for k in ks]
            cells.append(f"{sum(ps) / len(ps):.2f} mean, {sum(p >= 0.5 for p in ps):2d} rebut")
        print(f"{m:6s} " + " ".join(f"{c:>28s}" for c in cells))


if __name__ == "__main__":
    main()
