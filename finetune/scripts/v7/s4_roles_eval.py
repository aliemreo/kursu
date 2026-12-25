"""v7 S4b gate: sentence roles (index-anchored form) of each annotator on the 100 gold speeches -> choose one.

  python s4_roles_eval.py --root out/roles --gold data/gold.json --json out/roles/roles_eval.json \
      --report out/roles/v7_s4_roles.md

Reads <root>/roles_*/gold/roles_*.jsonl (model name in <root>/roles_*/model.txt) and the benchmark speed in
<root>/roles_*/gold/roles_bench.json. Eligible: exact role agreement >= MIN_EXACT (what qwen3:8b reached locally with
the same form, so the H200 must beat the free option) and at most MAX_UNUSABLE gold speeches without a full answer.
Choice: the faster model (lower s/request on the pilot benchmark of the full pass) unless another eligible model has
exact agreement or argument-vs-not kappa at least MARGIN higher; then the best of those.
Writes chosen / chosen_dir / threshold (None) / partial (False) for s4_annotate.gate. Exit 0: chosen; 3: none."""
import argparse
import json
import os
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from prompts import ROLE_CODES, merge_roles  # noqa: E402

MIN_EXACT, MAX_UNUSABLE, MARGIN = 0.715, 2, 0.05
if os.environ.get("V7_GATE_RELAX"):  # local plumbing test with a tiny model only
    print("WARNING: V7_GATE_RELAX is set: quality thresholds disabled (local test only)", flush=True)
    MIN_EXACT, MAX_UNUSABLE = 0.0, 10**6
# s/request of each annotator in the full pass's pilot benchmark (job 562863, speech requests): the relative speed
# of the two models; the gold run here is too small (100 requests) to measure throughput.
SPEED = {"Qwen/Qwen3.6-35B-A3B-FP8": 0.0863, "Qwen/Qwen3.6-27B-FP8": 0.2578}
ATTRIBUTION = ("Data: ParlaMint-TR 5.0 (http://hdl.handle.net/11356/2004), CC BY 4.0. "
               "Derived data: cleaned, structured and annotated.")


def kappa(x, y):
    n = len(x)
    if not n:
        return None
    po = sum(a == b for a, b in zip(x, y)) / n
    cx, cy = Counter(x), Counter(y)
    pe = sum(cx[k] * cy[k] for k in set(cx) | set(cy)) / n / n
    return round((po - pe) / (1 - pe), 3) if pe < 1 else 1.0


def evaluate(gold, d):
    recs = {}
    for p in sorted((d / "gold").glob("roles_0*.jsonl")):
        for line in open(p, encoding="utf-8"):
            r = json.loads(line)
            recs[r["id"]] = r
    ann = merge_roles(recs)
    conf, pos, ok, x, y, bad = Counter(), Counter(), Counter(), [], [], 0
    for g in gold.values():
        a = ann.get(g["sid"], {})
        if set(a) != set(range(len(g["roles"]))):
            bad += 1
            continue
        for i, gr in enumerate(g["roles"]):
            conf[(gr, a[i])] += 1
            x.append(gr == "A")
            y.append(a[i] == "A")
            b = min(i // 5, 4)
            pos[b] += 1
            ok[b] += gr == a[i]
    tot = sum(conf.values())
    pred_c = sum(conf[(g, "C")] for g in ROLE_CODES)
    gold_c = sum(conf[("C", a)] for a in ROLE_CODES)
    return {"items": len(gold), "unusable": bad, "sentences": tot,
            "exact": round(sum(conf[(c, c)] for c in ROLE_CODES) / max(1, tot), 3),
            "argument_kappa": kappa(x, y),
            "crosstalk_precision": round(conf[("C", "C")] / max(1, pred_c), 3),
            "crosstalk_recall": round(conf[("C", "C")] / max(1, gold_c), 3),
            "argument_as_crosstalk": conf[("A", "C")], "argument_as_procedural": conf[("A", "P")],
            "exact_by_position": [round(ok[b] / pos[b], 3) for b in sorted(pos)]}


def choose(res):
    elig = {m: r for m, r in res.items() if r["exact"] >= MIN_EXACT and r["unusable"] <= MAX_UNUSABLE}
    for m, r in res.items():
        r["eligible"] = m in elig
    if not elig:
        return None
    fast = min(elig, key=lambda m: SPEED.get(res[m]["model"], 1.0))
    c = elig[fast]
    better = [m for m in elig if m != fast and (elig[m]["exact"] >= c["exact"] + MARGIN
                                                or (elig[m]["argument_kappa"] or 0) >= (c["argument_kappa"] or 0) + MARGIN)]
    return max(better, key=lambda m: (elig[m]["exact"], elig[m]["argument_kappa"] or 0)) if better else fast


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True)
    ap.add_argument("--gold", required=True)
    ap.add_argument("--json", required=True)
    ap.add_argument("--report", required=True)
    args = ap.parse_args()
    gold = json.loads(Path(args.gold).read_text(encoding="utf-8"))["speech"]
    res = {}
    for d in sorted(Path(args.root).glob("roles_*")):
        if not (d / "gold").is_dir() or not list((d / "gold").glob("roles_0*.jsonl")):
            continue
        model = (d / "model.txt").read_text().strip() if (d / "model.txt").exists() else d.name
        res[f"{d.name}: {model}"] = {"dir": d.name, "model": model, **evaluate(gold, d)}
    chosen = choose(res)
    out = {"models": res, "chosen": chosen, "chosen_dir": res[chosen]["dir"] if chosen else None,
           "threshold": None, "partial": False,
           "rule": {"min_exact": MIN_EXACT, "max_unusable": MAX_UNUSABLE, "margin": MARGIN, "speed": SPEED}}
    Path(args.json).write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
    rows = [("Exact role agreement with gold", "exact"), ("Argument vs not, κ", "argument_kappa"),
            ("Crosstalk precision / recall", None), ("Gold argument labelled crosstalk / procedural", None),
            ("Exact agreement by sentence index (0-4, 5-9, 10-14, 15-19, 20+)", "exact_by_position"),
            ("Gold speeches unusable", "unusable"), ("Eligible", "eligible")]
    lines = ["# v7 S4b: sentence roles, index-anchored (gate)", "", ATTRIBUTION, "",
             f"Eligible: exact agreement ≥ {MIN_EXACT} (local qwen3:8b with the same form), ≤ {MAX_UNUSABLE} gold "
             f"speeches unusable. Faster model unless another is ≥ {MARGIN} better on exact agreement or κ.", "",
             "|  | " + " | ".join(res) + " |", "|---|" + "---|" * len(res)]
    for label, key in rows:
        cells = []
        for r in res.values():
            if key:
                cells.append(str(r[key]))
            elif label.startswith("Crosstalk"):
                cells.append(f"{r['crosstalk_precision']} / {r['crosstalk_recall']}")
            else:
                cells.append(f"{r['argument_as_crosstalk']} / {r['argument_as_procedural']}")
        lines.append(f"| {label} | " + " | ".join(cells) + " |")
    lines += ["", f"**Chosen: {chosen}.**" if chosen else "**No eligible annotator: no roles pass.**"]
    Path(args.report).write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    print(f"chosen: {chosen}")
    sys.exit(0 if chosen else 3)


if __name__ == "__main__":
    main()
