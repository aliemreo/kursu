"""v7 S6 checks: sample sheets for the agent read and the de-identification read.

  python scripts/v7/s6_reads.py

- _work/agent_read/sheet_{1,2}.md: 100 random train examples (70 rebuttal, 30 position), 50 per sheet, for fresh
  agents to judge against a fixed checklist (directness, names, crosstalk, broken generic phrases). De-identified
  text only.
- _work/deid_read.md: 40 random train examples with every changed sentence shown before -> after, so a person can
  check the replacements. It contains real names, so it stays under data/ (never in reports/).
"""
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from v7common import OUT, SEED, WORK  # noqa: E402

N_REB, N_POS, N_DEID = 70, 30, 40


def main():
    train = [json.loads(l) for l in open(OUT / "train.jsonl", encoding="utf-8")]
    deid = {}
    for line in open(WORK / "deid_examples.jsonl", encoding="utf-8"):
        r = json.loads(line)
        deid[r["id"]] = r
    rng = random.Random(SEED)
    reb = [c for c in train if c["task"] == "rebuttal"]
    pos = [c for c in train if c["task"] == "position"]
    sample = rng.sample(reb, N_REB) + rng.sample(pos, N_POS)
    rng.shuffle(sample)
    d = WORK / "agent_read"
    d.mkdir(exist_ok=True)
    for k in range(2):
        part = sample[k * 50:(k + 1) * 50]
        lines = [f"# v7 agent read, sheet {k + 1} (50 examples)", ""]
        for c in part:
            user, target = c["messages"][1]["content"], c["messages"][2]["content"]
            lines += [f"## {c['id']} ({c['task']})", "", "**Prompt (user message):**", "", user, "",
                      "**Target (assistant):**", "", target, ""]
        (d / f"sheet_{k + 1}.md").write_text("\n".join(lines), encoding="utf-8")
    (d / "ids.json").write_text(json.dumps([c["id"] for c in sample]), encoding="utf-8")
    # de-identification read: before -> after for every changed sentence
    lines = ["# v7 de-identification read (contains real names: keep under data/)", "",
             "Each block: one train example; every sentence the de-identification changed, before -> after.", ""]
    shown = 0
    for c in rng.sample(train, len(train)):
        r = deid[c["id"]]
        changes = []
        for part, refs in r["parts"].items():
            for ref, new in zip(refs, r["deid"][part]):
                if ref["text"] != new:
                    changes.append((part, ref["text"], new))
        if not changes:
            continue
        lines += [f"## {c['id']} ({c['task']})", ""]
        for part, old, new in changes:
            lines += [f"- *{part}* before: {old}", f"  - after: {new}"]
        lines.append("")
        shown += 1
        if shown == N_DEID:
            break
    (WORK / "deid_read.md").write_text("\n".join(lines), encoding="utf-8")
    n_changed = sum(any(ref["text"] != new for part, refs in deid[c["id"]]["parts"].items()
                        for ref, new in zip(refs, deid[c["id"]]["deid"][part])) for c in train)
    print(f"agent sheets: {d} (2 x 50); deid read: {WORK / 'deid_read.md'} ({shown} examples); "
          f"train examples with at least one replacement: {n_changed} of {len(train)}")


if __name__ == "__main__":
    main()
