"""v8 step 2: rank the candidate replies (base + v7, scripts/v8_sample.py) with the base model as a pairwise judge,
checked against the blind AI rater first, and build DPO pairs for preference tuning of the base model.

Same judge machinery as scripts/v6_judge.py (written for v6, never run): variants "overall", "answers" (pairwise,
both orders, so the position bias cancels) and "point" (yes/no), a lexical repetition term with weight LAMBDAS, the
calibration rule fixed before the run (highest agreement with the rater's Overall, at least MIN_AGREE on MIN_RATED
untied pairs), the same usability checks (cut, short, looping, minister address, placeholders, real names).

What is new in v8 (preference tuning starts from the BASE model, decided 2026-11-15):
  - candidates per prompt: the base model's own replies (indices 0..K_BASE-1, on-policy) + v7's (MP-style);
  - chosen   = the best usable candidate of either source (judge score - weight x repetition, judge score >= MIN_CHOSEN);
  - rejected = the lowest-scoring BASE candidate (a reply with a problem scores -1), so the rejected side is always
    the policy's own output; kept if the score margin >= MIN_MARGIN.
The 2022 test set is never used: prompts are v7/v3 training prompts (pairs) and v7/v3 validation prompts
(calibration sheet, validation pairs).

Phases (WSL: python scripts/v8_judge.py <phase>):
  calib-sheet  blind sheet of CALIB_N pairs of candidates on validation prompts -> outputs/v8_calib/sheet.md (+ key)
  calibrate    every variant x weight against the rated sheet -> outputs/v8_calib/result.json,
               reports/v8_calibration.md; exit 3 if below the bar
  judge        every ordered pair of usable candidates per prompt with the chosen variant (resumable)
  build        pairs -> data/processed/v8/{train,val}.jsonl, reports/data_card_v8.md,
               a reading sample outputs/v8_pairs_sample.md (opponent cut to 80 words)
"""
import unsloth  # noqa: F401  (before transformers)
import argparse
import importlib.util
import json
import random
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import SEED, load_jsonl, save_json  # noqa: E402

_spec = importlib.util.spec_from_file_location("v6j", str(Path(__file__).parent / "v6_judge.py"))
v6 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(v6)
VARIANTS, LAMBDAS, CRITS = v6.VARIANTS, v6.LAMBDAS, v6.CRITS
MIN_AGREE, MIN_RATED, MIN_CHOSEN, MIN_MARGIN = v6.MIN_AGREE, v6.MIN_RATED, v6.MIN_CHOSEN, v6.MIN_MARGIN
repetition, opponent, items_for, run_judge, win = v6.repetition, v6.opponent, v6.items_for, v6.run_judge, v6.win

DATA = Path("data/processed/v8")
SAMPLES = {"base": Path("outputs/v8_samples_base.json"), "v7": Path("outputs/v8_samples_v7.json")}
SCORES = Path("outputs/v8_judge_scores.json")
CALIB = Path("outputs/v8_calib")
SHEET, KEY, RESULT = CALIB / "sheet.md", CALIB / "key.json", CALIB / "result.json"
CALIB_REPORT, CARD = Path("reports/v8_calibration.md"), Path("reports/data_card_v8.md")
READ_SAMPLE = Path("outputs/v8_pairs_sample.md")
CALIB_N = 60
ATTR = "Data: ParlaMint-TR 5.0 (http://hdl.handle.net/11356/2004), CC BY 4.0, anonymised."


def load_all(splits=("train", "val")):
    """rows {split: [prompt rows with candidates]}, samples {id: [candidate dicts with 'src']}"""
    by_src = {s: json.loads(p.read_text(encoding="utf-8")) if p.exists() else {} for s, p in SAMPLES.items()}
    rows, samples = {}, {}
    for split in splits:
        rows[split] = []
        files = [DATA / f"prompts_{split}.jsonl"]
        if split == "train" and (DATA / "prompts_train2.jsonl").exists():
            files.append(DATA / "prompts_train2.jsonl")  # the second UHeM job's extra prompts (base candidates only)
        for r in (row for f in files for row in load_jsonl(f)):
            if r["id"] not in by_src["base"]:
                continue  # not sampled yet (smoke runs)
            cands = [dict(s, src="base") for s in by_src["base"][r["id"]]]
            cands += [dict(s, src="v7") for s in by_src["v7"].get(r["id"], [])]
            samples[r["id"]] = cands
            rows[split].append(r)
    return rows, samples


# ---------------------------------------------------------------- calibration
def calib_sheet(rows, samples):
    rng = random.Random(SEED)
    val = list(rows["val"])
    rng.shuffle(val)
    key, n = {}, 0
    L = ["# Blind A/B sheet: calibration pairs (validation prompts, 2021)\n",
         "Each pair answers the same opponent speech. **X** and **Y** are two AI-written rebuttals in random order.\n",
         "For each pair, write **X**, **Y** or **=** (tie) after each criterion:\n",
         "- **Fluency**: natural, correct Turkish.",
         "- **Answers the opponent**: responds directly to the opponent's strongest claims.",
         "- **Reasoning**: arguments are justified and coherent.",
         "- **Less repetition**: the one that repeats itself less.",
         "- **Overall**: which rebuttal is better.\n",
         "Formatting (headings, lists, bold) is not quality.\n",
         "Data: ParlaMint-TR 5.0 (CC BY 4.0), anonymised.\n"]
    for r in val:
        ok = [k for k, s in enumerate(samples[r["id"]]) if s["ended"] and s["text"]]
        if len(ok) < 2:
            continue
        i, j = rng.sample(ok, 2)
        n += 1
        key[f"pair{n:02d}"] = {"id": r["id"], "X": i, "Y": j}
        user = r["messages"][1]["content"]
        L += [f"---\n\n## Pair {n:02d} · {user.split(chr(10), 1)[0].replace('Konu: ', '')}\n",
              "**Opponent's speech:**\n", "> " + opponent(r).replace("\n\n", "\n>\n> ") + "\n",
              "### X\n", samples[r["id"]][i]["text"] + "\n", "### Y\n", samples[r["id"]][j]["text"] + "\n",
              "**Ratings** (X, Y or =):\n"] + [f"- {c}: " for c in CRITS] + [""]
        if n == CALIB_N:
            break
    CALIB.mkdir(parents=True, exist_ok=True)
    SHEET.write_text("\n".join(L) + "\n", encoding="utf-8")
    save_json(KEY, key)
    print(f"wrote {SHEET} ({n} pairs) and {KEY}")


def parse_sheet():
    blocks = re.split(r"\n## Pair (\d+)", SHEET.read_text(encoding="utf-8"))[1:]
    labels, missing = {}, []
    for num, body in zip(blocks[0::2], blocks[1::2]):
        lab = labels.setdefault(f"pair{int(num):02d}", {})
        for c in CRITS:
            m = re.search(rf"- {re.escape(c)}:\s*([XYxy=])", body)
            if m:
                lab[c] = m.group(1).upper()
            else:
                missing.append(f"{num}:{c}")
    return labels, missing


def calibrate(rows, samples):
    key = json.loads(KEY.read_text(encoding="utf-8"))
    labels, missing = parse_sheet()
    if missing:
        sys.exit(f"sheet not fully rated: {len(missing)} fields missing ({', '.join(missing[:5])})")
    by_id = {r["id"]: r for r in rows["val"]}
    scores = json.loads(SCORES.read_text(encoding="utf-8")) if SCORES.exists() else {}
    items = {v: [] for v in VARIANTS}
    for k in key.values():
        texts = [s["text"] for s in samples[k["id"]]]
        for v in VARIANTS:
            items[v] += items_for(v, by_id[k["id"]], texts, [k["X"], k["Y"]])
    run_judge(items, scores, SCORES)
    rep = {(k["id"], i): repetition(samples[k["id"]][i]["text"]) for k in key.values() for i in (k["X"], k["Y"])}

    def diff(v, k):
        x, y = k["X"], k["Y"]
        return win(v, scores, k["id"], x, [y]) - win(v, scores, k["id"], y, [x])

    def agree(pred, crit, min_abs=0.0):
        rated = [(p, labels[pk][crit]) for pk, p in pred.items() if labels[pk][crit] in "XY" and abs(p) >= min_abs]
        hits = sum(1.0 if (p > 0) == (g == "X") else 0.0 for p, g in rated if p != 0)
        hits += 0.5 * sum(p == 0 for p, _ in rated)
        return (hits / len(rated) if rated else 0.0), len(rated)

    table = []
    for v in VARIANTS:
        for lam in LAMBDAS:
            pred = {pk: diff(v, k) - lam * (rep[(k["id"], k["X"])] - rep[(k["id"], k["Y"])]) for pk, k in key.items()}
            a_over, n_over = agree(pred, "Overall")
            a_conf, n_conf = agree(pred, "Overall", MIN_MARGIN)
            a_ans, n_ans = agree(pred, "Answers the opponent")
            table.append({"variant": v, "lambda": lam, "agree_overall": round(a_over, 3), "n_overall": n_over,
                          "agree_confident": round(a_conf, 3), "n_confident": n_conf,
                          "agree_answers": round(a_ans, 3), "n_answers": n_ans})
    rep_only = {pk: rep[(k["id"], k["Y"])] - rep[(k["id"], k["X"])] for pk, k in key.items()}
    a_rep, n_rep = agree(rep_only, "Less repetition")
    ids = {kk["id"] for kk in key.values()}
    pair_keys = [k for k in scores if VARIANTS.get(k.split("|", 1)[0], ("",))[0] == "pair" and k.split("|")[1] in ids]
    pos_bias = sum(scores[k] for k in pair_keys) / max(1, len(pair_keys))
    # source mix of the rated pairs: how often the rater preferred the v7 candidate in base-vs-v7 pairs
    mixed = Counter()
    for pk, k in key.items():
        sx, sy = samples[k["id"]][k["X"]]["src"], samples[k["id"]][k["Y"]]["src"]
        if sx != sy:
            g = labels[pk]["Overall"]
            mixed["tie" if g == "=" else ("v7" if (g == "X") == (sx == "v7") else "base")] += 1
    order = {v: n for n, v in enumerate(VARIANTS)}
    best = max(table, key=lambda t: (t["agree_overall"], -order[t["variant"]], -t["lambda"]))
    ok = best["agree_overall"] >= MIN_AGREE and best["n_overall"] >= MIN_RATED
    result = {"variant": best["variant"], "lambda": best["lambda"], "agreement": best["agree_overall"],
              "n": best["n_overall"], "ok": ok, "rep_vs_less_repetition": round(a_rep, 3), "n_rep": n_rep,
              "mean_p_first": round(pos_bias, 3), "overall_labels": dict(Counter(l["Overall"] for l in labels.values())),
              "base_vs_v7_rater": dict(mixed), "table": table}
    save_json(RESULT, result)
    L = ["# v8 judge calibration", "", ATTR + " Validation prompts (2021 H2) only; the 2022 test set is not used.", "",
         f"A fresh blind AI rater (the A/B test's rubric) rated {len(labels)} pairs of candidate replies "
         "(base model and v7 samples, `outputs/v8_calib/sheet.md`). Each judge variant (`scripts/v6_judge.py` "
         "prompts; base model, thinking off; pairwise variants in both orders) and repetition weight predicts the "
         "rater's choice; agreement counts the pairs the rater did not tie.", "",
         f"Rule fixed before the run: the highest agreement with the rater's Overall wins; it must reach "
         f"{MIN_AGREE:.0%} on at least {MIN_RATED} pairs.", "",
         f"Rater's Overall: {result['overall_labels']}. In base-vs-v7 pairs the rater preferred: {dict(mixed)}.", "",
         f"| Variant | Repetition weight | Agrees with Overall | Pairs | Same, judge margin ≥ {MIN_MARGIN} | Pairs | "
         "Agrees with Answers the opponent | Pairs |", "|---|---|---|---|---|---|---|---|"]
    L += [f"| {t['variant']} | {t['lambda']:g} | {t['agree_overall']:.0%} | {t['n_overall']} | "
          f"{t['agree_confident']:.0%} | {t['n_confident']} | {t['agree_answers']:.0%} | {t['n_answers']} |"
          for t in table]
    L += ["", f"**Chosen: {best['variant']}, weight {best['lambda']:g}: {best['agree_overall']:.0%} on "
          f"{best['n_overall']} pairs → {'used for v8' if ok else 'below the bar'}.**", "",
          f"Repetition measure alone vs the rater's \"Less repetition\": {a_rep:.0%} of {n_rep} pairs. Position bias: "
          f"mean P(first reply) {pos_bias:.2f} (0.50 = none; both orders are averaged, so it cancels)."]
    CALIB_REPORT.write_text("\n".join(L) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in result.items() if k != "table"}))
    if not ok:
        sys.exit(3)


# ---------------------------------------------------------------- judge and build
def config():
    res = json.loads(RESULT.read_text(encoding="utf-8"))
    if not res.get("ok") and not res.get("override"):
        sys.exit("calibration below the bar")
    return res


def usable(rows, samples, checks):
    return {r["id"]: {k: checks(s) for k, s in enumerate(samples[r["id"]])} for split in rows for r in rows[split]}


def judge_all(rows, samples, cfg, checks):
    scores = json.loads(SCORES.read_text(encoding="utf-8")) if SCORES.exists() else {}
    probs = usable(rows, samples, checks)
    items = []
    for split in rows:
        for r in rows[split]:
            idx = [k for k, p in probs[r["id"]].items() if p is None]
            if len(idx) >= 2 or VARIANTS[cfg["variant"]][0] == "point":
                items += items_for(cfg["variant"], r, [s["text"] for s in samples[r["id"]]], idx)
    print(f"variant {cfg['variant']}, weight {cfg['lambda']}: {len(items)} judgements for "
          f"{sum(len(v) for v in rows.values())} prompts", flush=True)
    run_judge({cfg["variant"]: items}, scores, SCORES)


def build(rows, samples, cfg, checks):
    scores = json.loads(SCORES.read_text(encoding="utf-8"))
    v, lam = cfg["variant"], cfg["lambda"]
    probs_all = usable(rows, samples, checks)
    log, stats, final = Counter(), Counter(), {}
    DATA.mkdir(parents=True, exist_ok=True)
    for split, rs in rows.items():
        pairs = []
        for r in rs:
            ss, probs = samples[r["id"]], probs_all[r["id"]]
            good = [k for k, p in probs.items() if p is None]
            stats["samples"] += len(ss)
            stats.update(f"problem_{ss[k]['src']}_{p}" for k, p in probs.items() if p)
            log[f"{split}_prompts"] += 1
            cands = []
            for k, s in enumerate(ss):
                rep = repetition(s["text"])
                if probs[k]:
                    cands.append((-1.0, k, None, rep))
                    continue
                w = win(v, scores, r["id"], k, [j for j in good if j != k])
                if w is not None:
                    cands.append((w - lam * rep, k, w, rep))
            ok = [c for c in cands if c[2] is not None]
            if len(ok) < (1 if VARIANTS[v][0] == "point" else 2):
                log[f"{split}_too_few_usable"] += 1
                continue
            best = max(ok)
            base_c = [c for c in cands if ss[c[1]]["src"] == "base" and c[1] != best[1]]
            if not base_c:
                log[f"{split}_no_base_rejected"] += 1
                continue
            worst = min(base_c)
            if best[2] < MIN_CHOSEN:
                log[f"{split}_no_good_sample"] += 1
                continue
            if best[0] - worst[0] < MIN_MARGIN:
                log[f"{split}_margin_too_small"] += 1
                continue
            pairs.append({"id": r["id"], "src_prompt": r["src"], "topic": r["topic"], "prompt": r["messages"][:2],
                          "chosen": ss[best[1]]["text"], "rejected": ss[worst[1]]["text"],
                          "chosen_src": ss[best[1]]["src"], "score_chosen": round(best[0], 4),
                          "score_rejected": round(worst[0], 4), "win_chosen": round(best[2], 4),
                          "win_rejected": None if worst[2] is None else round(worst[2], 4),
                          "rep_chosen": round(best[3], 4), "rep_rejected": round(worst[3], 4),
                          "rejected_problem": probs[worst[1]]})
        log[f"{split}_pairs"] = len(pairs)
        log[f"{split}_chosen_from_v7"] = sum(p["chosen_src"] == "v7" for p in pairs)
        final[split] = pairs
        with open(DATA / f"{split}.jsonl", "w", encoding="utf-8") as f:
            for p in pairs:
                f.write(json.dumps(p, ensure_ascii=False) + "\n")
    write_card(cfg, stats, log, final)
    write_read_sample(final["train"])
    print(dict(stats), dict(log))


def write_card(cfg, stats, log, final):
    tr = final["train"]
    mean = lambda xs: sum(xs) / max(1, len(xs))  # noqa: E731
    words = lambda k: mean([len(p[k].split()) for p in tr])  # noqa: E731
    L = ["# Data card v8: preference pairs for the base model", "", ATTR, "",
         "Prompts: real opponent excerpts from v7 and v3 training prompts (2011 – 2021-06) and validation prompts "
         "(2021 H2). Replies are **generated**: 3 per prompt by the base Qwen3.5-9B (adapter off) and 1 by v7 "
         "(`scripts/v8_sample.py`: temperature 0.9, top_p 0.95, repetition penalty 1.1, 360 tokens). They are ranked by "
         "the base model as a pairwise judge (`scripts/v8_judge.py`). The 2022 test set is not used.", "",
         "## Rule", "",
         f"- Judge: variant **{cfg['variant']}**, repetition weight {cfg['lambda']:g}, chosen by agreement with the "
         f"blind AI rater on validation pairs (`reports/v8_calibration.md`: {cfg.get('agreement', float('nan')):.0%} "
         f"on {cfg.get('n', 0)} pairs).",
         "- Score = mean probability of being preferred over the other usable candidates − weight × repetition.",
         "- Not usable (score −1): cut at the token limit, under 20 words, looping, minister address, 2+ "
         "placeholders, a real name.",
         f"- Chosen = best usable candidate of either source (judge score ≥ {MIN_CHOSEN}); rejected = the "
         f"lowest-scoring base-model candidate; kept if the margin ≥ {MIN_MARGIN}.", "",
         "## Counts", "", "| Stage | Count |", "|---|---|"]
    L += [f"| {k} | {n} |" for k, n in list(stats.items()) + list(log.items())]
    L += ["", f"Train pairs: mean words chosen {words('chosen'):.0f}, rejected {words('rejected'):.0f} (length bias "
          f"check); mean judge score chosen {mean([p['win_chosen'] for p in tr]):.2f}, rejected "
          f"{mean([p['win_rejected'] for p in tr if p['win_rejected'] is not None]):.2f}; repetition chosen "
          f"{mean([p['rep_chosen'] for p in tr]):.3f}, rejected {mean([p['rep_rejected'] for p in tr]):.3f}.",
          f"Chosen from v7: {sum(p['chosen_src'] == 'v7' for p in tr)} of {len(tr)}; prompts from v7 / v3: "
          f"{sum(p['src_prompt'] == 'v7' for p in tr)} / {sum(p['src_prompt'] == 'v3' for p in tr)}.",
          f"Rejected with a problem: {dict(Counter(p['rejected_problem'] for p in tr if p['rejected_problem']))}."]
    CARD.write_text("\n".join(L) + "\n", encoding="utf-8")


def write_read_sample(tr, n=20):
    rng = random.Random(SEED)
    L = ["# v8 pairs: reading sample (generated replies; opponent cut to 80 words)", "", ATTR, ""]
    for p in rng.sample(tr, min(n, len(tr))):
        opp = " ".join(opponent({"messages": p["prompt"]}).split()[:80])
        L += [f"## {p['id']} ({p['src_prompt']} prompt, chosen from {p['chosen_src']}, scores "
              f"{p['score_chosen']} vs {p['score_rejected']}, rejected problem {p['rejected_problem']})", "",
              f"**Opponent:** {opp} …", "", f"**Chosen:** {p['chosen']}", "", f"**Rejected:** {p['rejected']}", ""]
    READ_SAMPLE.write_text("\n".join(L) + "\n", encoding="utf-8")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("phase", choices=["calib-sheet", "calibrate", "judge", "build"])
    a = ap.parse_args()
    if a.phase == "calib-sheet":
        rows, samples = load_all(("val",))
        return calib_sheet(rows, samples)
    if a.phase == "calibrate":
        rows, samples = load_all(("val",))
        return calibrate(rows, samples)
    rows, samples = load_all()
    cfg = config()
    checks = v6.Checks()
    if a.phase == "judge":
        judge_all(rows, samples, cfg, checks)
    else:
        build(rows, samples, cfg, checks)


if __name__ == "__main__":
    main()
