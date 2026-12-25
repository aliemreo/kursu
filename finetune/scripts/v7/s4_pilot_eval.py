"""v7 S4: score the pilot annotators against the gold set, project the full-pass cost and choose the annotator.
Runs on the GPU node between the pilot and the full pass (the gate), or locally on downloaded pilot folders.

  python s4_pilot_eval.py --pilot-root out --gold gold.json --counts counts.json --cap 2300 \
      --json out/pilot_eval.json --report out/v7_s4_pilot.md
Each <pilot-root>/pilot_*/ holds model.txt, gold/{speech,pair}_*.jsonl and bench/{speech,pair}_bench.json.
counts.json: {"speech_requests": N, "pairs": N} of the full pass. Cost unit: core-hours (UHeM h200q bills 384 per
GPU hour: 192 CPUs x 2); --per-hour and --unit change it (e.g. a rented pod in $).

Choice rule (fixed before the run):
  1. Eligible: precision >= MIN_PRECISION on "direct" at some P(direct) threshold (with >= 5 pairs kept), parse
     errors <= MAX_PARSE_ERR in both benchmarks, <= MAX_UNUSABLE gold speeches unusable, projected cost <= --cap.
  2. Take the cheapest eligible model, unless another eligible model has recall >= +RECALL_MARGIN at its threshold or
     sentence-role kappa >= +KAPPA_MARGIN: then the best of those (recall, then kappa).
  3. If models pass every check except the cap, the cheapest of them runs anyway, in priority order (most likely
     rebuttals first) until the job's deadline ("partial").
Exit code 0 when a model is chosen, 3 when none is eligible (the job then stops before the full pass).
"""
import argparse
import json
import os
import sys
import time
from collections import Counter
from pathlib import Path

MIN_PRECISION = 0.80
MAX_PARSE_ERR = 0.02
MAX_UNUSABLE = 5
if os.environ.get("V7_GATE_RELAX"):  # local plumbing test with a tiny model only: every quality check passes
    print("WARNING: V7_GATE_RELAX is set: quality thresholds disabled (local test only)", flush=True)
    MIN_PRECISION, MAX_PARSE_ERR, MAX_UNUSABLE = 0.0, 1.0, 10**6
RECALL_MARGIN, KAPPA_MARGIN = 0.10, 0.05
ATTRIBUTION = ("Data: ParlaMint-TR 5.0 (http://hdl.handle.net/11356/2004), CC BY 4.0. "
               "Derived data: cleaned, structured and annotated.")


def md_table(header, rows):
    out = ["| " + " | ".join(map(str, header)) + " |", "|" + "---|" * len(header)]
    out += ["| " + " | ".join(map(str, r)) + " |" for r in rows]
    return "\n".join(out)


def read_shards(d, task):
    out = {}
    for p in sorted(Path(d).glob(f"{task}_0*.jsonl")):
        for line in open(p, encoding="utf-8"):
            r = json.loads(line)
            out[r["id"]] = r
    return out


def merged_speech(d):
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from prompts import merge_speech
    return merge_speech(read_shards(d, "speech"))


def kappa(x, y):
    n = len(x)
    if not n:
        return None
    po = sum(a == b for a, b in zip(x, y)) / n
    cx, cy = Counter(x), Counter(y)
    pe = sum(cx[k] * cy[k] for k in set(cx) | set(cy)) / n / n
    return round((po - pe) / (1 - pe), 3) if pe < 1 else 1.0


def norm(s):
    return " ".join(s.lower().replace("’", "'").split())


def eval_speech(gold, ann):
    by_sid = {v["sid"]: v for v in gold.values()}
    x, y, qd, found, total, bad = [], [], [], 0, 0, 0
    for sid, g in by_sid.items():
        r = ann.get(sid)
        if not r or not r.get("ann") or len(r["ann"].get("roles", "")) != len(g["roles"]):
            bad += 1
            continue
        a = r["ann"]
        x += [c == "A" for c in g["roles"]]
        y += [c == "A" for c in a["roles"]]
        if g["quality"]:
            qd.append(abs(g["quality"] - a["quality"]))
        texts = [norm(m["text"]) for m in a.get("mentions", [])]
        for name in g["names"]:
            total += 1
            n = norm(name)
            found += any(n in t or t in n for t in texts if t)
    return {"items": len(by_sid), "unusable": bad,
            "argument_agreement": round(sum(a == b for a, b in zip(x, y)) / max(1, len(x)), 3),
            "argument_kappa": kappa(x, y),
            "quality_mae": round(sum(qd) / max(1, len(qd)), 2),
            "quality_within1": round(sum(d <= 1 for d in qd) / max(1, len(qd)), 3),
            "name_recall": round(found / max(1, total), 3), "gold_names": total}


def eval_pairs(gold, ann):
    rows = []
    for iid, g in gold.items():
        if g["relation"] == "unresolved":
            continue
        r = ann.get(iid)
        if not r or not r.get("ann"):
            continue
        p = (r.get("p_relation") or {}).get("direct")
        if p is None:
            p = 1.0 if r["ann"]["relation"] == "direct" else 0.0
        rows.append((g, r["ann"], p))
    n_pos = sum(g["relation"] == "direct" for g, _, _ in rows)
    acc = sum(g["relation"] == a["relation"] for g, a, _ in rows) / max(1, len(rows))
    curve = []
    for t in [0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95]:
        pred = [(g, p >= t) for g, _, p in rows]
        tp = sum(g["relation"] == "direct" and k for g, k in pred)
        fp = sum(g["relation"] != "direct" and k for g, k in pred)
        curve.append({"t": t, "kept": tp + fp, "precision": round(tp / max(1, tp + fp), 3),
                      "recall": round(tp / max(1, n_pos), 3)})
    ok = [c for c in curve if c["precision"] >= MIN_PRECISION and c["kept"] >= 5]
    best = max(ok, key=lambda c: (c["recall"], -c["t"])) if ok else None
    spans = []
    for g, a, _ in rows:
        if g["relation"] == "direct" and a["relation"] == "direct" and g["b"]:
            s1, s2 = set(g["b"]), set(a["b_sents"])
            spans.append(len(s1 & s2) / max(1, len(s1 | s2)))
    return {"items": len(rows), "gold_direct": n_pos, "relation_accuracy": round(acc, 3), "curve": curve,
            "threshold": best, "b_span_jaccard": round(sum(spans) / max(1, len(spans)), 3)}


def project(bench_dir, task, n_full):
    p = Path(bench_dir) / f"{task}_bench.json"
    if not p.exists():
        return None
    b = json.loads(p.read_text())
    per = b["seconds"] / max(1, b["requests"])
    return {"requests": b["requests"], "s_per_request": round(per, 4), "full_hours": round(per * n_full / 3600, 2),
            "prompt_tok": round(b["prompt_tokens"] / max(1, b["requests"])),
            "out_tok": round(b["output_tokens"] / max(1, b["requests"])),
            "parse_error_rate": round(b["parse_errors"] / max(1, b["requests"]), 4),
            "length_cut": b.get("length_cut", 0)}


def choose(res, cap):
    """Returns (model or None, partial). partial: no quality-eligible model fits the cap, so the cheapest one runs in
    priority order until the deadline."""
    qual = {}
    for m, r in res.items():
        why = []
        if not r["pairs"]["threshold"]:
            why.append(f"precision {MIN_PRECISION} not reached")
        if r["speech"]["unusable"] > MAX_UNUSABLE:
            why.append(f"{r['speech']['unusable']} gold speeches unusable")
        for k in ("speech_pass", "pair_pass"):
            if r[k] is None:
                why.append(f"no {k} benchmark")
            elif r[k]["parse_error_rate"] > MAX_PARSE_ERR:
                why.append(f"{k} parse errors {r[k]['parse_error_rate']:.1%}")
        r["ineligible"] = why
        r["over_cap"] = r["cost"] is None or r["cost"] > cap
        if not why:
            qual[m] = r
    if not qual:
        return None, False
    elig = {m: r for m, r in qual.items() if not r["over_cap"]}
    if not elig:
        return min(qual, key=lambda m: qual[m]["cost"]), True
    cheap = min(elig, key=lambda m: elig[m]["cost"])
    c = elig[cheap]
    better = [m for m in elig if m != cheap and (
        elig[m]["pairs"]["threshold"]["recall"] >= c["pairs"]["threshold"]["recall"] + RECALL_MARGIN
        or (elig[m]["speech"]["argument_kappa"] or 0) >= (c["speech"]["argument_kappa"] or 0) + KAPPA_MARGIN)]
    if not better:
        return cheap, False
    return max(better, key=lambda m: (elig[m]["pairs"]["threshold"]["recall"],
                                      elig[m]["speech"]["argument_kappa"] or 0)), False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pilot-root", required=True)
    ap.add_argument("--gold", required=True)
    ap.add_argument("--counts", required=True, help='{"speech_requests": N, "pairs": N} of the full pass')
    ap.add_argument("--cap", type=float, help="maximum projected cost of the full pass")
    ap.add_argument("--deadline", type=float,
                    help="epoch seconds; instead of --cap: cap = time left until the deadline x --per-hour")
    ap.add_argument("--per-hour", type=float, default=384.0, help="cost per GPU hour (h200q: 384 core-hours)")
    ap.add_argument("--unit", default="core-h")
    ap.add_argument("--overhead-h", type=float, default=0.1, help="model load and tail of the full pass")
    ap.add_argument("--json", required=True)
    ap.add_argument("--report", required=True)
    args = ap.parse_args()
    if args.cap is None:
        if args.deadline is None:
            ap.error("give --cap or --deadline")
        args.cap = round(max(0.0, args.deadline - time.time()) / 3600 * args.per_hour)
    gold = json.loads(Path(args.gold).read_text(encoding="utf-8"))
    counts = json.loads(Path(args.counts).read_text())
    res = {}
    for d in sorted(Path(args.pilot_root).glob("pilot_*")):
        if not (d / "model.txt").exists():
            continue
        model = (d / "model.txt").read_text().strip()
        sp = eval_speech(gold["speech"], merged_speech(d / "gold"))
        pr = eval_pairs(gold["pairs"], read_shards(d / "gold", "pair"))
        ps = project(d / "bench", "speech", counts["speech_requests"])
        pp = project(d / "bench", "pair", counts["pairs"])
        hours = (ps["full_hours"] + pp["full_hours"] + args.overhead_h) if ps and pp else None
        # keyed by folder + model: two pilots of the same model (local test) must not overwrite each other
        res[f"{d.name}: {model}"] = {"dir": d.name, "model": model, "speech": sp, "pairs": pr, "speech_pass": ps,
                                    "pair_pass": pp,
                      "hours": round(hours, 2) if hours else None,
                      "cost": round(hours * args.per_hour) if hours else None}
    chosen, partial = choose(res, args.cap)
    out = {"models": res, "chosen": chosen, "partial": partial, "chosen_dir": res[chosen]["dir"] if chosen else None,
           "threshold": res[chosen]["pairs"]["threshold"]["t"] if chosen else None,
           "cap": args.cap, "unit": args.unit, "per_hour": args.per_hour, "counts": counts,
           "rule": {"min_precision": MIN_PRECISION, "max_parse_err": MAX_PARSE_ERR, "max_unusable": MAX_UNUSABLE,
                    "recall_margin": RECALL_MARGIN, "kappa_margin": KAPPA_MARGIN}}
    Path(args.json).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

    def cell(r, f):
        try:
            return f(r)
        except (TypeError, KeyError):
            return "-"
    lines = ["# v7 S4: annotator pilot", "", ATTRIBUTION, "",
             f"Generated by `scripts/v7/s4_pilot_eval.py`. Full pass = {counts['speech_requests']:,} speech requests "
             f"+ {counts['pairs']:,} pairs; cost at {args.per_hour:g} {args.unit} per GPU hour, cap {args.cap:g} "
             f"{args.unit}. Gold: `reports/v7_gold.md`.", "",
             md_table(["", *res.keys()], [
                 ["Sentences: argument vs not, agreement with gold", *[cell(r, lambda r: r["speech"]["argument_agreement"]) for r in res.values()]],
                 ["Sentences: argument vs not, κ", *[cell(r, lambda r: r["speech"]["argument_kappa"]) for r in res.values()]],
                 ["Quality: mean abs. error / within 1", *[cell(r, lambda r: f"{r['speech']['quality_mae']} / {r['speech']['quality_within1']}") for r in res.values()]],
                 ["Name recall (gold names found)", *[cell(r, lambda r: f"{r['speech']['name_recall']} of {r['speech']['gold_names']}") for r in res.values()]],
                 ["Gold speeches unusable (bad JSON or role count)", *[cell(r, lambda r: r["speech"]["unusable"]) for r in res.values()]],
                 ["Pair relation accuracy (5 classes)", *[cell(r, lambda r: r["pairs"]["relation_accuracy"]) for r in res.values()]],
                 [f"P(direct) threshold for precision ≥ {MIN_PRECISION}", *[
                     (f"{r['pairs']['threshold']['t']}: precision {r['pairs']['threshold']['precision']}, "
                      f"recall {r['pairs']['threshold']['recall']}") if r["pairs"]["threshold"] else "not reached"
                     for r in res.values()]],
                 ["B answer span vs gold (Jaccard, both direct)", *[cell(r, lambda r: r["pairs"]["b_span_jaccard"]) for r in res.values()]],
                 ["Speech bench: s/request, tokens in/out, parse errors", *[cell(r, lambda r: f"{r['speech_pass']['s_per_request']}, {r['speech_pass']['prompt_tok']}/{r['speech_pass']['out_tok']}, {r['speech_pass']['parse_error_rate']:.1%}") for r in res.values()]],
                 ["Pair bench: s/request, tokens in/out, parse errors", *[cell(r, lambda r: f"{r['pair_pass']['s_per_request']}, {r['pair_pass']['prompt_tok']}/{r['pair_pass']['out_tok']}, {r['pair_pass']['parse_error_rate']:.1%}") for r in res.values()]],
                 [f"Projected full pass: hours / {args.unit}", *[f"{r['hours']} h / {r['cost']}" for r in res.values()]],
                 ["Not eligible because", *[("; ".join(r["ineligible"] + (["over the cap"] if r["over_cap"] else []))
                                             or "eligible") for r in res.values()]],
             ]), "", f"**Chosen: {chosen or 'none is eligible: the full pass does not start'}.**"
             + (" No eligible model fits the cap: the cheapest runs in priority order until the deadline."
                if partial else ""), ""]
    for m, r in res.items():
        lines += [f"Precision/recall curve for P(direct), {m}:", "",
                  md_table(["Threshold", "Kept", "Precision", "Recall"],
                           [[c["t"], c["kept"], c["precision"], c["recall"]] for c in r["pairs"]["curve"]]), ""]
    Path(args.report).write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps({m: {"cost": r["cost"], "hours": r["hours"], "thr": r["pairs"]["threshold"],
                          "kappa": r["speech"]["argument_kappa"], "ineligible": r["ineligible"]}
                      for m, r in res.items()}, indent=1))
    print("chosen:", chosen, flush=True)
    sys.exit(0 if chosen else 3)


if __name__ == "__main__":
    main()
