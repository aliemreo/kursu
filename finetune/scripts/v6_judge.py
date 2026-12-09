"""v6 step 2: rank the v5 model's sampled replies with the base model as a PAIRWISE judge, checked against the blind
AI rater first, and build preference pairs for DPO (scripts/v4_dpo.py).

Why (reports/eval_report_v5.md): v4's yes/no judge called almost every reply a rebuttal (mean P 0.90 for v4, 0.93
for the base), so it could not tell a reply that takes up the opponent's points from a standalone counter-speech,
which is how v5 loses the blind A/B test (answers the opponent 8%, less repetition 0%). Here the judge compares two
replies to the same opponent text in both orders (the position bias cancels), and a lexical repetition term is
subtracted. Before any pair is built, the judge is checked against the blind AI rater of the A/B test on validation
prompts (2021 H2); the 2022 test set is never used.

Phases (WSL: python scripts/v6_judge.py <phase>):
  calib-sheet  a blind sheet of CALIB_N pairs of v5 samples on validation prompts, in the A/B sheet format
               -> outputs/v6_calib/sheet.md (key: outputs/v6_calib/key.json)
  calibrate    every judge variant x repetition weight on the rated sheet: agreement with the rater's Overall on
               the pairs it did not tie. Rule fixed before the run: the highest agreement wins (ties: the order of
               VARIANTS, then the smaller weight); it must reach MIN_AGREE on at least MIN_RATED pairs, otherwise
               exit 3 and the chain stops -> outputs/v6_calib/result.json, reports/v6_calibration.md. Also reported:
               agreement on the pairs where the judge is confident (|preference| >= MIN_MARGIN), the regime the DPO
               pairs come from.
  judge        every comparison between the usable samples of each prompt with the chosen variant (resumable)
  build        per prompt: score = judge score - weight x repetition; chosen = best usable sample, rejected = worst
               -> data/processed/v6/{train,val}.jsonl, reports/data_card_v6.md
  show         print --n random training pairs (opponent cut to 70 words) for reading before training
--smoke: outputs/v6_smoke_samples.json, separate scores and pairs, variant "overall" with weight 1.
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
from loop_check import loops  # noqa: E402

SPLITS = {"train": Path("data/processed/v3/train.jsonl"), "val": Path("data/processed/v3/val.jsonl")}
CALIB = Path("outputs/v6_calib")
SHEET, KEY, RESULT = CALIB / "sheet.md", CALIB / "key.json", CALIB / "result.json"
CALIB_REPORT = Path("reports/v6_calibration.md")
PATHS = {False: dict(samples=Path("outputs/v6_samples.json"), scores=Path("outputs/v6_judge_scores.json"),
                     out=Path("data/processed/v6"), card=Path("reports/data_card_v6.md")),
         True: dict(samples=Path("outputs/v6_smoke_samples.json"), scores=Path("outputs/v6_smoke_scores.json"),
                    out=Path("outputs/v6_smoke_pairs"), card=Path("outputs/v6_smoke_pairs/card.md"))}
CALIB_N = 60
# 0.60 on ~45 untied pairs is above chance (p ~0.1); DPO pairs also need a judge margin, which raises their accuracy
MIN_AGREE, MIN_RATED = 0.60, 20
LAMBDAS = (0.0, 1.0, 2.0, 4.0)
MIN_CHOSEN, MIN_MARGIN = 0.5, 0.3
CRITS = ["Fluency", "Answers the opponent", "Reasoning", "Less repetition", "Overall"]
MINISTER = re.compile(r"sayın bakan|bakanım")
PLACEHOLDER = re.compile(r"\[(KİŞİ|PARTİ|İTTİFAK)\]")
WORD = re.compile(r"[^\W\d_]+")

PAIR_HEAD = """Below is an excerpt of an opponent's speech in a Turkish parliamentary debate and two replies, A and B, \
by members of the other side.

Opponent: {a}

Reply A: {x}

Reply B: {y}

"""
# kind "pair": P(A) for (x, y); kind "point": P(yes) for one reply. The order is the tie-break order of calibrate.
VARIANTS = {
    "overall": ("pair", PAIR_HEAD + """Question: Which reply is the better rebuttal? The better rebuttal responds \
directly and specifically to the opponent's strongest claims and argues against them with justified, coherent and \
relevant reasons, in natural formal Turkish, without repeating itself. A reply is worse if it gives a general speech \
on the topic, agrees with or extends the opponent's position, argues against a point the opponent did not make, \
drifts to other matters, or repeats the same words and ideas. Length alone is not a reason to prefer a reply.
Answer with one letter: A or B."""),
    "answers": ("pair", PAIR_HEAD + """Question: Which reply responds more directly and specifically to what the \
opponent actually said: it takes up the opponent's strongest claims (naming or paraphrasing them) and argues against \
them with reasons, rather than giving a general speech on the topic or arguing against a different point? Length \
alone is not a reason to prefer a reply.
Answer with one letter: A or B."""),
    "point": ("point", """Below is an excerpt of an opponent's speech in a Turkish parliamentary debate and a reply by a \
member of the other side.

Opponent: {a}

Reply: {r}

Question: Does the reply take up a specific claim the opponent made (naming or paraphrasing it) and argue against \
that claim with a reason?
Answer "no" if the reply only gives a general speech on the topic, agrees with or extends the opponent's position, or \
argues against a point the opponent did not make.
Answer with one word: yes or no."""),
}


def low(s):
    return s.replace("I", "ı").replace("İ", "i").lower()


def opponent(row):
    u = row["messages"][1]["content"]
    return u.split("Rakibin konuşması:\n", 1)[1].rsplit("\n\nGörev:", 1)[0].strip()


def repetition(text):
    """Share of content-word uses (5+ letters, compared by their first 5 letters so suffixed forms count as one word)
    beyond the second use of the same word: about 0 for varied text, higher for "keeps repeating key words"."""
    words = [low(w) for w in WORD.findall(text) if len(w) >= 5]
    stems = Counter(w[:5] for w in words)
    return sum(max(0, c - 2) for c in stems.values()) / max(1, len(words))


class Checks:
    """Why a sample cannot be a chosen reply: the Step 2 anonymiser (what the evaluation counts as a name leak) plus
    the names it misses (scripts/v5_passages.py:NAMED), minister address, placeholders, loops, cut at the limit."""

    def __init__(self):
        from output_filter import load_anonymiser
        self.anon = load_anonymiser()
        spec = importlib.util.spec_from_file_location("v5p", str(Path(__file__).parent / "v5_passages.py"))
        v5p = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(v5p)
        self.named = v5p.NAMED

    def __call__(self, s):
        t = s["text"]
        if not s["ended"]:
            return "cut"
        if len(t.split()) < 20:
            return "too_short"
        if loops(t):
            return "looping"
        if MINISTER.search(low(t)):
            return "minister"
        if len(PLACEHOLDER.findall(t)) > 1:
            return "placeholders"
        _, c = self.anon(t)
        if any(v for k, v in c.items() if k != "collapsed_name_lists") or self.named.search(t):
            return "name"
        return None


def load_rows(samples):
    return {s: [r for r in load_jsonl(p) if r["id"] in samples] for s, p in SPLITS.items()}


def items_for(variant, row, texts, idx):
    """Judge prompts for the samples idx of one row: ordered pairs (both orders) or single replies."""
    kind, tmpl = VARIANTS[variant]
    a = opponent(row)
    if kind == "pair":
        return [(f"{variant}|{row['id']}|{i}|{j}", tmpl.format(a=a, x=texts[i], y=texts[j]))
                for i in idx for j in idx if i != j]
    return [(f"{variant}|{row['id']}|{i}", tmpl.format(a=a, r=texts[i])) for i in idx]


def run_judge(items_by_variant, scores, path):
    from yes_judge import YesJudge
    judge = None
    for variant, items in items_by_variant.items():
        if all(k in scores for k, _ in items):
            continue
        judge = judge or YesJudge()
        if VARIANTS[variant][0] == "pair":
            judge.use_answers(("A",), ("B",))
        else:
            judge.use_answers(("yes", "Yes"), ("no", "No"))
        print(f"variant {variant}:", flush=True)
        judge.score(items, scores, path)
    return scores


def win(variant, scores, rid, i, others):
    """Mean probability that sample i beats each of `others` (pairwise, both orders), or P(yes) (pointwise)."""
    if VARIANTS[variant][0] == "point":
        return scores[f"{variant}|{rid}|{i}"]
    if not others:
        return None
    return sum(0.5 * (scores[f"{variant}|{rid}|{i}|{j}"] + 1 - scores[f"{variant}|{rid}|{j}|{i}"])
               for j in others) / len(others)


# ---------------------------------------------------------------- calibration
def calib_sheet(samples, rows):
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
            m = re.search(rf"- {c}:\s*([XYxy=])", body)
            if m:
                lab[c] = m.group(1).upper()
            else:
                missing.append(f"{num}:{c}")
    return labels, missing


def calibrate(samples, rows, scores_path):
    key = json.loads(KEY.read_text(encoding="utf-8"))
    labels, missing = parse_sheet()
    if missing:
        sys.exit(f"sheet not fully rated: {len(missing)} fields missing ({', '.join(missing[:5])})")
    by_id = {r["id"]: r for r in rows["val"]}
    scores = json.loads(scores_path.read_text(encoding="utf-8")) if scores_path.exists() else {}
    items = {v: [] for v in VARIANTS}
    for k in key.values():
        texts = [s["text"] for s in samples[k["id"]]]
        for v in VARIANTS:
            items[v] += items_for(v, by_id[k["id"]], texts, [k["X"], k["Y"]])
    run_judge(items, scores, scores_path)

    rep = {(k["id"], i): repetition(samples[k["id"]][i]["text"]) for k in key.values() for i in (k["X"], k["Y"])}

    def diff(v, k):  # judge preference for X over Y, without the repetition term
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
    pair_keys = [k for k in scores if k.split("|", 1)[0] in VARIANTS and VARIANTS[k.split("|", 1)[0]][0] == "pair"
                 and k.split("|")[1] in {kk["id"] for kk in key.values()}]
    pos_bias = sum(scores[k] for k in pair_keys) / max(1, len(pair_keys))
    order = {v: n for n, v in enumerate(VARIANTS)}
    best = max(table, key=lambda t: (t["agree_overall"], -order[t["variant"]], -t["lambda"]))
    ok = best["agree_overall"] >= MIN_AGREE and best["n_overall"] >= MIN_RATED
    tally = Counter(lab["Overall"] for lab in labels.values())
    result = {"variant": best["variant"], "lambda": best["lambda"], "agreement": best["agree_overall"],
              "n": best["n_overall"], "ok": ok, "rep_vs_less_repetition": round(a_rep, 3), "n_rep": n_rep,
              "mean_p_first": round(pos_bias, 3), "overall_labels": dict(tally), "table": table}
    save_json(RESULT, result)
    write_calib_report(result)
    print(json.dumps({k: v for k, v in result.items() if k != "table"}))
    if not ok:
        sys.exit(3)


def write_calib_report(res):
    L = ["# v6 judge calibration", "",
         "Data: ParlaMint-TR 5.0 (http://hdl.handle.net/11356/2004), CC BY 4.0, anonymised. Validation prompts (2021 "
         "H2) only; the 2022 test set is not used.", "",
         f"The blind AI rater of the A/B test (same instructions) rated {sum(res['overall_labels'].values())} pairs of "
         "v5 samples (`outputs/v6_calib/sheet.md`). Each judge variant of `scripts/v6_judge.py` (base model, thinking "
         "off; pairwise variants in both orders) and each repetition weight predicts the rater's choice; agreement "
         "counts the pairs the rater did not tie.", "",
         f"Rule fixed before the run: the highest agreement with the rater's Overall wins; it must reach "
         f"{MIN_AGREE:.0%} on at least {MIN_RATED} pairs.", "",
         f"Rater's Overall: {res['overall_labels']}.", "",
         f"| Variant | Repetition weight | Agrees with Overall | Pairs | Same, judge margin ≥ {MIN_MARGIN} | Pairs | "
         "Agrees with Answers the opponent | Pairs |",
         "|---|---|---|---|---|---|---|---|"]
    L += [f"| {t['variant']} | {t['lambda']:g} | {t['agree_overall']:.0%} | {t['n_overall']} | "
          f"{t['agree_confident']:.0%} | {t['n_confident']} | {t['agree_answers']:.0%} | {t['n_answers']} |"
          for t in res["table"]]
    L += ["", f"**Chosen: {res['variant']}, weight {res['lambda']:g}: {res['agreement']:.0%} on {res['n']} pairs → "
          f"{'used for v6' if res['ok'] else 'below the bar, chain stopped'}.**", "",
          f"The repetition measure alone agrees with the rater's \"Less repetition\" on {res['rep_vs_less_repetition']:.0%} "
          f"of {res['n_rep']} pairs. Pairwise position bias: mean P(first reply) {res['mean_p_first']:.2f} "
          "(0.50 = none; both orders are averaged, so it cancels)."]
    CALIB_REPORT.write_text("\n".join(L) + "\n", encoding="utf-8")


# ---------------------------------------------------------------- judge and build
def chosen_config(smoke):
    if smoke and not RESULT.exists():
        return {"variant": "overall", "lambda": 1.0}
    res = json.loads(RESULT.read_text(encoding="utf-8"))
    if not res.get("ok") and not res.get("override"):
        sys.exit("calibration below the bar; write an override into outputs/v6_calib/result.json to proceed")
    return res


def usable(samples, rows, checks):
    """{row id: (indices of usable samples, {index: problem})}"""
    out = {}
    for r in rows["train"] + rows["val"]:
        probs = {k: checks(s) for k, s in enumerate(samples[r["id"]])}
        out[r["id"]] = ([k for k, p in probs.items() if p is None], {k: p for k, p in probs.items() if p})
    return out


def judge_all(samples, rows, paths, cfg, checks):
    scores = json.loads(paths["scores"].read_text(encoding="utf-8")) if paths["scores"].exists() else {}
    use = usable(samples, rows, checks)
    items = []
    for r in rows["train"] + rows["val"]:
        idx = use[r["id"]][0]
        if len(idx) >= 2 or VARIANTS[cfg["variant"]][0] == "point":
            items += items_for(cfg["variant"], r, [s["text"] for s in samples[r["id"]]], idx)
    print(f"variant {cfg['variant']}, weight {cfg['lambda']}: {len(items)} judgements for "
          f"{len(rows['train']) + len(rows['val'])} prompts", flush=True)
    run_judge({cfg["variant"]: items}, scores, paths["scores"])


def build(samples, rows, paths, cfg, checks):
    scores = json.loads(paths["scores"].read_text(encoding="utf-8"))
    v, lam = cfg["variant"], cfg["lambda"]
    use = usable(samples, rows, checks)
    log, stats, final = Counter(), Counter(), {}
    paths["out"].mkdir(parents=True, exist_ok=True)
    for split, rs in rows.items():
        pairs = []
        for r in rs:
            ss, (good, probs) = samples[r["id"]], use[r["id"]]
            stats["samples"] += len(ss)
            stats.update(f"problem_{p}" for p in probs.values())
            log[f"{split}_prompts"] += 1
            cands = []
            for k, s in enumerate(ss):
                rep = repetition(s["text"])
                if k in probs:
                    cands.append((-1.0, k, None, rep))
                    continue
                w = win(v, scores, r["id"], k, [j for j in good if j != k])
                if w is not None:
                    cands.append((w - lam * rep, k, w, rep))
            ok = [c for c in cands if c[2] is not None]
            if len(ok) < (1 if VARIANTS[v][0] == "point" else 2) or len(cands) < 2:
                log[f"{split}_too_few_usable"] += 1
                continue
            best, worst = max(ok), min(cands)
            if best[2] < MIN_CHOSEN:
                log[f"{split}_no_good_sample"] += 1
                continue
            if best[0] - worst[0] < MIN_MARGIN:
                log[f"{split}_margin_too_small"] += 1
                continue
            pairs.append({"id": r["id"], "topic": r["topic"], "prompt": r["messages"][:2],
                          "chosen": ss[best[1]]["text"], "rejected": ss[worst[1]]["text"],
                          "score_chosen": round(best[0], 4), "score_rejected": round(worst[0], 4),
                          "win_chosen": round(best[2], 4),
                          "win_rejected": None if worst[2] is None else round(worst[2], 4),
                          "rep_chosen": round(best[3], 4), "rep_rejected": round(worst[3], 4),
                          "rejected_problem": probs.get(worst[1])})
        log[f"{split}_pairs"] = len(pairs)
        final[split] = pairs
        with open(paths["out"] / f"{split}.jsonl", "w", encoding="utf-8") as f:
            for p in pairs:
                f.write(json.dumps(p, ensure_ascii=False) + "\n")
    write_card(paths["card"], cfg, stats, log, final, scores)
    print(dict(stats), dict(log))


def write_card(card, cfg, stats, log, final, scores):
    tr = final["train"]
    mean = lambda xs: sum(xs) / max(1, len(xs))  # noqa: E731
    words = lambda k: mean([len(p[k].split()) for p in tr])  # noqa: E731
    pair_vals = [s for k, s in scores.items() if k.startswith(cfg["variant"] + "|") and k.count("|") == 3]
    probs = Counter(p["rejected_problem"] for p in tr if p["rejected_problem"])
    L = ["# Data card v6: preference pairs from the v5 model", "",
         "Data: ParlaMint-TR 5.0 (http://hdl.handle.net/11356/2004), CC BY 4.0, anonymised. Prompts are v3 training "
         "and validation prompts (real opponent excerpts, 2011–2021); the replies are **generated by the v5 model** "
         "(`scripts/v4_sample.py --adapter outputs/adapter_v5`: temperature 0.9, top_p 0.95, repetition penalty 1.1, "
         "300 tokens, 4 per prompt) and ranked by the base model as a pairwise judge (`scripts/v6_judge.py`). The "
         "2022 test set is not used.", "",
         "## Rule", "",
         f"- Judge: variant **{cfg['variant']}**, chosen by agreement with the blind AI rater on validation pairs "
         f"(`reports/v6_calibration.md`: {cfg.get('agreement', float('nan')):.0%} on {cfg.get('n', 0)} pairs).",
         "- Pairwise variants compare every two usable samples of a prompt in both orders; a sample's judge score is "
         "its mean probability of being preferred.",
         f"- Score = judge score − {cfg['lambda']:g} × repetition (share of content-word uses beyond the second use "
         "of the same word).",
         "- Not usable as chosen (scored −1, so they are the rejected side when present): cut at the token limit, "
         "under 20 words, looping, addressing the minister, 2+ placeholders, a real name.",
         f"- Pair per prompt: chosen = best usable sample, rejected = lowest score; kept if the chosen judge score ≥ "
         f"{MIN_CHOSEN} and the score margin ≥ {MIN_MARGIN}.", "",
         "## Counts", "", "| Stage | Count |", "|---|---|"]
    L += [f"| {k} | {n} |" for k, n in list(stats.items()) + list(log.items())]
    L += ["", f"Train pairs: mean words chosen {words('chosen'):.0f}, rejected {words('rejected'):.0f} (length bias "
          f"check); mean judge score chosen {mean([p['win_chosen'] for p in tr]):.2f}, rejected "
          f"{mean([p['win_rejected'] for p in tr if p['win_rejected'] is not None]):.2f}; repetition chosen "
          f"{mean([p['rep_chosen'] for p in tr]):.3f}, rejected {mean([p['rep_rejected'] for p in tr]):.3f}.",
          f"Rejected side is an unusable sample in {sum(probs.values())} train pairs: {dict(probs)}.",
          f"Pairwise position bias over all judgements: mean P(first reply) "
          f"{mean(pair_vals):.2f} (0.50 = none; both orders are averaged)." if pair_vals else "", "",
          "## Samples (train, short)", ""]
    for p in tr[:3]:
        L += [f"- **Chosen ({p['score_chosen']:.2f}):** {' '.join(p['chosen'].split()[:45])}…",
              f"  **Rejected ({p['score_rejected']:.2f}):** {' '.join(p['rejected'].split()[:45])}…", ""]
    card.write_text("\n".join(L) + "\n", encoding="utf-8")


def show(paths, n):
    pairs = load_jsonl(paths["out"] / "train.jsonl")
    for p in random.Random(SEED + 1).sample(pairs, min(n, len(pairs))):
        opp = p["prompt"][1]["content"].split("Rakibin konuşması:\n", 1)[1].rsplit("\n\nGörev:", 1)[0].split()
        print(f"\n===== {p['id']} · {p['topic']} · score {p['score_chosen']:.2f} vs {p['score_rejected']:.2f}"
              f"{' (' + p['rejected_problem'] + ')' if p['rejected_problem'] else ''}")
        print("OPPONENT:", " ".join(opp[:70]) + (" …" if len(opp) > 70 else ""))
        print("CHOSEN:", p["chosen"])
        print("REJECTED:", p["rejected"])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("phase", choices=["calib-sheet", "calibrate", "judge", "build", "show"])
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--n", type=int, default=20)
    a = ap.parse_args()
    paths = PATHS[a.smoke]
    if a.phase == "show":
        return show(paths, a.n)
    samples = json.loads(paths["samples"].read_text(encoding="utf-8"))
    rows = load_rows(samples)
    if a.phase == "calib-sheet":
        return calib_sheet(samples, rows)
    if a.phase == "calibrate":
        return calibrate(samples, rows, paths["scores"])
    cfg, checks = chosen_config(a.smoke), Checks()
    if a.phase == "judge":
        return judge_all(samples, rows, paths, cfg, checks)
    return build(samples, rows, paths, cfg, checks)


if __name__ == "__main__":
    main()
