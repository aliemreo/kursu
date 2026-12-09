"""List each output's longest overlap with the training targets that is at or above the memorisation limit, and in
how many training targets it occurs (a phrase found in many targets is a stock formula, not a memorised passage).
Usage (WSL): python scripts/explore/memo_spans.py <eval tag> <train.jsonl>"""
import importlib.util
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1]))
spec = importlib.util.spec_from_file_location("ev", str(Path(__file__).parents[1] / "05_eval.py"))
ev = importlib.util.module_from_spec(spec)
sys.modules["ev"] = ev
spec.loader.exec_module(ev)
from common import load_jsonl  # noqa: E402

tag, train = sys.argv[1], sys.argv[2]
res = json.loads(Path(f"outputs/eval_{tag}/results.json").read_text(encoding="utf-8"))
targets = [r["messages"][-1]["content"] for r in load_jsonl(train)]
norm_targets = [" ".join(ev.norm_words(t)) for t in targets]
for model in ("base", "fine-tuned"):
    texts = [g["text"] for g in res[f"rebuttals_{model}"].values()]
    rows = ev.memorisation(texts, targets)
    print(f"== {model}")
    for n_chars, span in sorted(rows, reverse=True):
        if n_chars >= ev.MEMO_LIMIT_CHARS:
            n = sum(span in t for t in norm_targets)
            print(f"{n_chars:3d} chars, in {n:4d} targets: {span}")
