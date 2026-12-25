"""v7 S7: data ceiling. Do the training targets themselves beat the base model on the same prompts?

  python scripts/v7/s7_ceiling.py generate   # GPU (WSL): base Qwen3.5-9B on 60 v7 + 30 v3 validation prompts
  python scripts/v7/s7_ceiling.py sheet      # blind sheet reports/v7_ceiling_sheet.md, key reports/v7_ceiling_key.json
  (a fresh AI rater fills the sheet: X, Y or = per criterion)
  python scripts/v7/s7_ceiling.py score      # reports/v7_ceiling.md

Validation data only (2021 H2): data/processed/v7/val.jsonl and data/processed/v3/val.jsonl. 2022 is not read.
Generation as in the v3-v5 evaluations (scripts/05_eval.py, tag settings): base model 4-bit, thinking off,
temperature 0.7, top_p 0.9, repetition penalty 1.1, at most 768 new tokens, seed per prompt. The rubric is the
unchanged A/B rubric (scripts/calibration_ab.py). The v7 and v3 pairs are mixed in one sheet in random order, so the
rater cannot tell the groups apart.
"""
import argparse
import json
import random
import re
import sys
import time
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
from common import SEED, ChatFormatter, load_jsonl, load_model, save_json  # noqa: E402

MODEL = "unsloth/Qwen3.5-9B"
N_V7, N_V3 = 60, 30
MAX_NEW = 768
SAMPLING = dict(do_sample=True, temperature=0.7, top_p=0.9, repetition_penalty=1.1)
OUT = ROOT / "outputs/v7_ceiling"
GENS = OUT / "gens.json"
SHEET, KEY, REPORT = ROOT / "reports/v7_ceiling_sheet.md", ROOT / "reports/v7_ceiling_key.json", ROOT / "reports/v7_ceiling.md"
CRITS = ["Fluency", "Answers the opponent", "Reasoning", "Less repetition", "Overall"]
ATTRIBUTION = ("Data: ParlaMint-TR 5.0 (http://hdl.handle.net/11356/2004), CC BY 4.0. "
               "Derived data: cleaned, structured, de-identified.")
# Reference rows from reports/version_compare.md (same judge setup, base model as the opponent, 2022 test prompts).
REFERENCE = {"real MPs (calibration)": {"Overall": "40%", "Answers the opponent": "22%", "Reasoning": "48%",
                                        "Fluency": "96%", "Less repetition": "57%"},
             "v4 model (best so far)": {"Overall": "30%", "Answers the opponent": "34%", "Reasoning": "28%",
                                        "Fluency": "44%", "Less repetition": "10%"}}


def items():
    rng = random.Random(SEED)
    v7 = [r for r in load_jsonl(ROOT / "data/processed/v7/val.jsonl") if r["task"] == "rebuttal"]
    v3 = [r for r in load_jsonl(ROOT / "data/processed/v3/val.jsonl") if r.get("task", "rebuttal") == "rebuttal"]
    out = [("v7", r) for r in rng.sample(v7, N_V7)] + [("v3", r) for r in rng.sample(v3, N_V3)]
    for _, r in out:
        assert not str(r.get("date", "2021"))[:4] == "2022", "2022 is the test set"
    return out


def cmd_generate(_):
    import unsloth  # noqa: F401
    import torch
    from transformers import set_seed
    OUT.mkdir(parents=True, exist_ok=True)
    gens = json.loads(GENS.read_text(encoding="utf-8")) if GENS.exists() else {}
    model, tok, cls = load_model(MODEL)
    cls.for_inference(model)
    fmt = ChatFormatter(tok)
    todo = items()
    for k, (grp, r) in enumerate(todo):
        key = f"{grp}:{r['id']}"
        if key in gens:
            continue
        set_seed(SEED + k)
        ids = tok(fmt.prompt_text(r["messages"]), add_special_tokens=False, return_tensors="pt").to("cuda")
        t0 = time.time()
        with torch.no_grad():
            out = model.generate(**ids, max_new_tokens=MAX_NEW, pad_token_id=tok.pad_token_id or tok.eos_token_id,
                                 **SAMPLING)
        new = out[0, ids["input_ids"].shape[1]:]
        gens[key] = {"text": tok.decode(new, skip_special_tokens=True).strip(), "n_tokens": len(new)}
        save_json(GENS, gens)
        print(f"{len(gens)}/{len(todo)} {grp}: {len(new)} tokens in {time.time() - t0:.0f} s", flush=True)
    print("generate: done", flush=True)


def opp_of(user):
    return user.split("Rakibin konuşması:\n", 1)[1].split("\n\nGörev:", 1)[0]


def cmd_sheet(_):
    gens = json.loads(GENS.read_text(encoding="utf-8"))
    todo = items()
    rng = random.Random(SEED + 7)
    rng.shuffle(todo)
    key, L = {}, ["# Blind A/B sheet: rebuttals on validation prompts (2021)\n",
                  "Each pair answers the same opponent speech. **X** and **Y** are two rebuttals in random order (the "
                  "key is in a separate file; do not open it).\n",
                  "For each pair, write **X**, **Y** or **=** (tie) after each criterion:\n",
                  "- **Fluency**: natural, correct Turkish.",
                  "- **Answers the opponent**: responds directly to the opponent's strongest claims.",
                  "- **Reasoning**: arguments are justified and coherent.",
                  "- **Less repetition**: the one that repeats itself less.",
                  "- **Overall**: which rebuttal is better.\n",
                  "Formatting (headings, lists, bold) is not quality.\n",
                  "Data: ParlaMint-TR 5.0 (CC BY 4.0), de-identified.\n"]
    for n, (grp, r) in enumerate(todo, 1):
        user = r["messages"][1]["content"]
        topic = user.split("\n", 1)[0].replace("Konu: ", "")
        texts = {"target": r["messages"][2]["content"], "base": gens[f"{grp}:{r['id']}"]["text"]}
        order = ["target", "base"]
        rng.shuffle(order)
        key[f"pair{n:02d}"] = {"X": order[0], "Y": order[1], "group": grp, "id": r["id"]}
        L += [f"---\n\n## Pair {n:02d} · {topic}\n", "**Opponent's speech:**\n",
              "> " + opp_of(user).replace("\n\n", "\n>\n> ") + "\n",
              "### X\n", texts[order[0]] + "\n", "### Y\n", texts[order[1]] + "\n",
              "**Ratings** (X, Y or =):\n"] + [f"- {c}: " for c in CRITS] + [""]
    SHEET.write_text("\n".join(L) + "\n", encoding="utf-8")
    save_json(KEY, key)
    print(f"wrote {SHEET} ({len(todo)} pairs) and {KEY}; target was X in "
          f"{sum(v['X'] == 'target' for v in key.values())}/{len(todo)}")


def cmd_score(_):
    key = json.loads(KEY.read_text(encoding="utf-8"))
    blocks = re.split(r"\n## Pair (\d+)", SHEET.read_text(encoding="utf-8"))[1:]
    tallies = {g: {c: Counter() for c in CRITS} for g in ("v7", "v3")}
    pos, missing = Counter(), []
    for num, body in zip(blocks[0::2], blocks[1::2]):
        k = key[f"pair{int(num):02d}"]
        for c in CRITS:
            m = re.search(rf"- {re.escape(c)}:\s*([XYxy=])", body)
            if not m:
                missing.append(f"{num}:{c}")
                continue
            v = m.group(1).upper()
            tallies[k["group"]][c]["tie" if v == "=" else k[v]] += 1
            if c == "Overall" and v != "=":
                pos[(k[v] == "target", v)] += 1

    def rate(t):
        n = sum(t.values())
        return (t["target"] + 0.5 * t["tie"]) / n if n else float("nan"), n

    L = ["# v7 S7: data ceiling", "", ATTRIBUTION, "",
         "Do the training targets beat the base model (Qwen3.5-9B, 4-bit, thinking off) on the same validation "
         "prompts?",
         "- Generation as in the v3–v5 evaluations: temperature 0.7, top_p 0.9, repetition penalty 1.1, at most 768 "
         "new tokens.",
         f"- One blind sheet of {N_V7 + N_V3} pairs, v7 and v3 mixed in random order, rated by a fresh AI agent with "
         "the unchanged A/B rubric (`reports/v7_ceiling_sheet.md`).",
         "- Win rate = target wins + ½ ties.", "",
         "| Criterion | v7 targets (60) | v3 targets (30) | " + " | ".join(REFERENCE) + " |",
         "|---|---|---|" + "---|" * len(REFERENCE)]
    for c in CRITS:
        r7, r3 = rate(tallies["v7"][c])[0], rate(tallies["v3"][c])[0]
        L.append(f"| {c} | {r7:.0%} | {r3:.0%} | " + " | ".join(REFERENCE[x].get(c, "–") for x in REFERENCE) + " |")
    o7 = rate(tallies["v7"]["Overall"])[0]
    L += ["", f"**v7 targets win {o7:.0%} Overall against the base model** (plan bar for training: 65%).", "",
          "Reference rows come from `reports/version_compare.md`. They used 2022 test prompts, not these "
          "validation prompts: compare levels, not pairs.", "",
          "Position check (Overall, decisive pairs): target won as X "
          f"{pos[(True, 'X')]} / lost as X {pos[(False, 'Y')]}; won as Y {pos[(True, 'Y')]} / lost as Y "
          f"{pos[(False, 'X')]}."]
    if missing:
        L.append(f"\nUnrated: {len(missing)} fields ({', '.join(missing[:10])}).")
    REPORT.write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["generate", "sheet", "score"])
    a = ap.parse_args()
    {"generate": cmd_generate, "sheet": cmd_sheet, "score": cmd_score}[a.cmd](a)


if __name__ == "__main__":
    main()
