"""Calibration for the AI-judged A/B: the same judge compares the REAL 2022 MP reply with the base model's reply
to the same opponent speech. If real parliamentary replies also lose heavily, the judge mostly rewards
assistant-style polish, and the fine-tuned model's A/B result says little about parliamentary quality.

  make   writes reports/ab_sheet_calib_<tag>.md and reports/ab_key_calib_<tag>.json (same format as the A/B sheet;
         X/Y order drawn with a different seed than the main sheet)
  score  reads the rated sheet and the key, prints win rates and appends them to reports/eval_report_<tag>.md

Usage (WSL): python scripts/calibration_ab.py make|score [--tag rep1.1]
"""
import argparse
import importlib.util
import json
import random
import re
import sys
from collections import Counter
from pathlib import Path

spec = importlib.util.spec_from_file_location("ev", str(Path(__file__).parent / "05_eval.py"))
ev = importlib.util.module_from_spec(spec)
sys.modules["ev"] = ev
spec.loader.exec_module(ev)

CRITS = ["Fluency", "Answers the opponent", "Reasoning", "Less repetition", "Overall"]


def paths(tag):
    sfx = f"_{tag}" if tag else ""
    return Path(f"reports/ab_sheet_calib{sfx}.md"), Path(f"reports/ab_key_calib{sfx}.json")


def make(tag, rep):
    ev.configure(tag, rep)
    res = ev.load_results()
    test = {r["id"]: r for r in ev.load_jsonl(ev.TEST)}
    ids = list(res["rebuttals_base"])
    texts = {"base": [res["rebuttals_base"][i]["text"] for i in ids],
             "human": [test[i]["messages"][2]["content"] for i in ids]}  # real MP reply, trimmed as in training
    sheet, key_path = paths(tag)
    rng = random.Random(ev.SEED + 1)
    key = {}
    L = ["# Blind A/B sheet (calibration): rebuttals on the 2022 test set\n",
         "Each pair answers the same opponent speech. **X** and **Y** are two rebuttals in random order (the key "
         f"is in `{key_path.name}`; do not open it before you finish).\n",
         "For each pair, write **X**, **Y** or **=** (tie) after each criterion:\n",
         "- **Fluency**: natural, correct Turkish.",
         "- **Answers the opponent**: responds directly to the opponent's strongest claims.",
         "- **Reasoning**: arguments are justified and coherent.",
         "- **Less repetition**: the one that repeats itself less.",
         "- **Overall**: which rebuttal is better.\n",
         "Data: ParlaMint-TR 5.0 (CC BY 4.0), anonymised.\n"]
    for n, i in enumerate(ids, 1):
        user = test[i]["messages"][1]["content"]
        topic = user.split("\n", 1)[0].replace("Konu: ", "")
        opp = user.split("Rakibin konuşması:\n", 1)[1].split("\n\nGörev:", 1)[0]
        order = ["base", "human"]
        rng.shuffle(order)
        key[f"pair{n:02d}"] = {"X": order[0], "Y": order[1], "test_id": i}
        L += [f"---\n\n## Pair {n:02d} · {topic}\n", "**Opponent's speech:**\n",
              "> " + opp.replace("\n\n", "\n>\n> ") + "\n",
              "### X\n", texts[order[0]][n - 1] + "\n", "### Y\n", texts[order[1]][n - 1] + "\n",
              "**Ratings** (X, Y or =):\n"] + [f"- {c}: " for c in CRITS] + [""]
    sheet.write_text("\n".join(L) + "\n", encoding="utf-8")
    ev.save_json(key_path, key)
    print(f"wrote {sheet} ({len(ids)} pairs) and {key_path}; human was X in "
          f"{sum(v['X'] == 'human' for v in key.values())}/50 pairs")


def score(tag):
    sheet, key_path = paths(tag)
    key = json.loads(key_path.read_text(encoding="utf-8"))
    blocks = re.split(r"\n## Pair (\d+)", sheet.read_text(encoding="utf-8"))[1:]
    tallies, missing = {c: Counter() for c in CRITS}, []
    for num, body in zip(blocks[0::2], blocks[1::2]):
        k = key[f"pair{int(num):02d}"]
        for c in CRITS:
            m = re.search(rf"- {c}:\s*([XYxy=])", body)
            if not m:
                missing.append(f"{num}:{c}")
                continue
            v = m.group(1).upper()
            tallies[c]["tie" if v == "=" else k[v]] += 1
    L = ["", "## Calibration: real MP reply vs base model (same AI judge)\n",
         "Same judge, same 50 opponent speeches; X/Y = the real 2022 reply (as trimmed for the dataset) and the base "
         "model's reply, in random order (`scripts/calibration_ab.py`).\n",
         "| Criterion | Real MP wins | Base wins | Ties | Real MP win rate (ties = ½) |", "|---|---|---|---|---|"]
    for c in CRITS:
        t = tallies[c]
        n = sum(t.values())
        rate = (t["human"] + 0.5 * t["tie"]) / n if n else float("nan")
        L.append(f"| {c} | {t['human']} | {t['base']} | {t['tie']} | {rate:.0%} |")
    if missing:
        L.append(f"\nUnrated: {len(missing)} fields ({', '.join(missing[:10])}).")
    text = "\n".join(L) + "\n"
    print(text)
    report = Path(f"reports/eval_report_{tag}.md" if tag else "reports/eval_report.md")
    old = report.read_text(encoding="utf-8")
    old = re.sub(r"\n## Calibration: real MP reply vs base model.*?(?=\n## |\Z)", "", old, flags=re.S)
    report.write_text(old.rstrip("\n") + "\n" + text, encoding="utf-8")
    print(f"appended to {report}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["make", "score"])
    ap.add_argument("--tag", default="rep1.1")
    ap.add_argument("--rep", type=float, default=1.1)
    a = ap.parse_args()
    make(a.tag, a.rep) if a.cmd == "make" else score(a.tag)


if __name__ == "__main__":
    main()
