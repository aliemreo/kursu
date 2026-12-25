"""v7 S3: gold set for calibrating the annotator, labelled by blind AI raters.

The sheets show raw text (real names: the raters must find them), so they live in data/processed/v7/gold/, not in
reports/. Each sheet has two rater copies (_r1, _r2) filled by two fresh agents independently; disagreements go to
a third sheet (_adj) for a third agent; `final` merges everything into gold.json.

  python scripts/v7/s3_gold.py sheets   # sample and write sheets + keys
  python scripts/v7/s3_gold.py score    # parse r1/r2, agreement, write adjudication sheets
  python scripts/v7/s3_gold.py final    # parse adjudication, write gold.json and reports/v7_gold.md
"""
import argparse
import json
import random
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from v7common import ATTRIBUTION, REPORTS, SEED, WORK, OUT, md_table, write_json  # noqa: E402

GOLD = OUT / "gold"
N_SPEECH_SHEETS, SPEECHES_PER_SHEET, SPEECH_MAX_WORDS = 2, 50, 400
N_PAIR_SHEETS, PAIRS_PER_SHEET, B_HEAD_WORDS = 3, 50, 300
ROLE_CODES = "AFPCKRMQ"
RELATIONS = ["direct", "topic", "personal", "other", "none"]
REPLY_SLOTS = {"satasma", "yerinden_60", "unlabelled", "soru_cevap"}

SPEECH_RUBRIC = """# Gold sheet: speeches from the Turkish parliament (2011-2021)

Each item is one speech, split into numbered sentences. The line "Chair before" is what the chair said just before
the speech (context only). Fill in the three label lines of every item. Judge only what is shown.

**Not argument:** list every sentence that is NOT part of the speaker's argument, as number + code, separated by
commas (e.g. `0F, 1F, 9C, 14M`). Leave empty (`-`) if every sentence is argument. Codes:

- **F** frame: salutation, thanks, "… söz almış bulunuyorum", closing greetings ("saygılarımla").
- **P** procedural: the agenda, the rules, speaking time, voting, requests to the chair about procedure.
- **C** crosstalk: words to individuals in the hall during an interruption, answers to heckles, fragments, or text
  that clearly belongs to another speaker.
- **K** personal: attacks on or defence of a person or party as such (insults, "you are liars"), not about an idea.
- **R** reading: reading out a motion, law or document word for word.
- **M** ceremony: commemoration, condolences, congratulations, greetings to visitors.
- **Q** questions to the minister read as a list (soru-cevap).

Every other sentence is **A** argument: claims, reasons, evidence, criticism of a policy, answers to a claim.

**Quality (1-5):** the argument as a whole. 5 = clear position with reasons or evidence, coherent; 4 = good but
partly generic; 3 = a position with weak support or rambling; 2 = mostly slogans or accusations; 1 = no argument.

**Names:** every name of a real person, party or alliance in the text, written exactly as it appears (with its
suffix), separated by ` ; ` (e.g. `CHP'nin ; Sayın Bakan Ahmet Yılmaz ; Cumhur İttifakı`). Historic figures
(Atatürk, Mehmet Akif…) too. Not places, institutions, laws, or titles alone ("Sayın Bakan"). `-` if none.

Do not open any other file in this folder. Do not edit this sheet: write your labels to the answers file named in
your instructions, one block per item, in sheet order, exactly like this (save after every 10 items):

    ## <item id>
    **<label line 1>:** <answer>
    **<label line 2>:** <answer>
    **<label line 3>:** <answer>

---
"""

PAIR_RUBRIC = """# Gold sheet: does B answer A? (Turkish parliament, 2011-2021)

Each item shows an excerpt of a speech **A** and the opening of a later speech **B** in the same sitting, both with
sentence numbers. Fill in the three label lines of every item. Judge only what is shown.

**Relation:** one word:

- **direct**: B disputes, corrects or counters a specific claim or argument that is in A's excerpt, on substance.
- **topic**: same issue, but B does not answer what A says (its own speech on the topic), or B agrees with A.
- **personal**: B answers A, but about persons (insults, accusations against the speaker or party, defending its own
  honour), not the substance of A's claims.
- **other**: B answers someone or something else (another speaker, the chair, an earlier debate).
- **none**: unrelated.

**A sentences answered:** for `direct` only, the numbers of A's sentences whose claim B answers (e.g. `14, 15`);
otherwise `-`.

**B answer sentences:** for `direct` only, the numbers of B's sentences that make the answer, a contiguous run where
possible (e.g. `2-6`); otherwise `-`.

Do not open any other file in this folder. Do not edit this sheet: write your labels to the answers file named in
your instructions, one block per item, in sheet order, exactly like this (save after every 10 items):

    ## <item id>
    **<label line 1>:** <answer>
    **<label line 2>:** <answer>
    **<label line 3>:** <answer>

---
"""


def numbered(sents, idx):
    return "\n".join(f"[{i}] {sents[i]}" for i in idx)


def head_idx(sents, max_words):
    out, n = [], 0
    for i, s in enumerate(sents):
        if out and n + len(s.split()) > max_words:
            break
        out.append(i)
        n += len(s.split())
    return out


def cmd_sheets(args):
    import pandas as pd
    rng = random.Random(SEED)
    GOLD.mkdir(parents=True, exist_ok=True)
    df = pd.read_parquet(WORK / "speeches.parquet")
    df = df[(df.proc == "") & (df.n_words <= SPEECH_MAX_WORDS)]
    if args.part in ("all", "speech"):
        speech_sheets(df, rng)
    if args.part in ("all", "pairs"):
        pair_sheets(pd)


def speech_sheets(df, rng):
    # speeches: stratified by slot, round-robin until full
    by_slot = {s: g.sample(frac=1, random_state=SEED).to_dict("records") for s, g in df.groupby("slot")}
    picked, slots = [], sorted(by_slot)
    while len(picked) < N_SPEECH_SHEETS * SPEECHES_PER_SHEET:
        for s in slots:
            if by_slot[s] and len(picked) < N_SPEECH_SHEETS * SPEECHES_PER_SHEET:
                picked.append(by_slot[s].pop())
    rng.shuffle(picked)
    key = {}
    for k in range(N_SPEECH_SHEETS):
        items = picked[k * SPEECHES_PER_SHEET:(k + 1) * SPEECHES_PER_SHEET]
        parts = [SPEECH_RUBRIC]
        for j, sp in enumerate(items):
            iid = f"S{k + 1}{j + 1:02d}"
            key[iid] = {"sid": sp["sid"], "slot": sp["slot"], "n_sents": len(sp["sents"])}
            chair = " ".join(sp["chair_before"].split()[-40:]) or "-"
            parts.append(f"## {iid}\n\nChair before: {chair}\n\n{numbered(sp['sents'], range(len(sp['sents'])))}"
                         "\n\n**Not argument:** \n\n**Quality (1-5):** \n\n**Names:** \n\n---\n")
        for r in ("r1", "r2"):
            (GOLD / f"speech_{k + 1}_{r}.md").write_text("\n".join(parts), encoding="utf-8")
    write_json(GOLD / "speech_key.json", key)
    print(f"{N_SPEECH_SHEETS} speech sheets (x2 rater copies) in {GOLD}")


def pair_sheets(pd):
    pairs = pd.read_parquet(WORK / "pairs.parquet")
    pool = pairs[pairs.keep].copy()
    pool["stratum"] = (pool.cue.map({True: "cue", False: "nocue"}) + "_"
                       + (pool.dist == 1).map({True: "d1", False: "d2+"}) + "_"
                       + pool.b_slot.isin(REPLY_SLOTS).map({True: "reply", False: "debate"}))
    sizes = pool.stratum.value_counts().to_dict()
    n_total = N_PAIR_SHEETS * PAIRS_PER_SHEET
    per = {s: n_total // len(sizes) for s in sizes}
    for s in list(sizes)[:n_total - sum(per.values())]:
        per[s] += 1
    chosen = pd.concat([g.sample(min(per[s], len(g)), random_state=SEED) for s, g in pool.groupby("stratum")])
    chosen = chosen.sample(frac=1, random_state=SEED).to_dict("records")
    sp_by = df_all_by_sid(pd)
    key = {}
    for k in range(N_PAIR_SHEETS):
        parts = [PAIR_RUBRIC]
        for j, p in enumerate(chosen[k * PAIRS_PER_SHEET:(k + 1) * PAIRS_PER_SHEET]):
            iid = f"P{k + 1}{j + 1:02d}"
            a, bsp = sp_by[p["a_sid"]], sp_by[p["b_sid"]]
            a_idx = [int(i) for i in p["a_excerpt"]]
            b_idx = head_idx(bsp["sents"], B_HEAD_WORDS)
            key[iid] = {"a_sid": p["a_sid"], "b_sid": p["b_sid"], "stratum": p["stratum"], "a_idx": a_idx,
                        "b_idx": b_idx, "sim": round(float(p["sim"]), 4)}
            parts.append(f"## {iid}\n\n**A (excerpt):**\n\n{numbered(a['sents'], a_idx)}\n\n"
                         f"**B (opening):**\n\n{numbered(bsp['sents'], b_idx)}\n\n"
                         "**Relation:** \n\n**A sentences answered:** \n\n**B answer sentences:** \n\n---\n")
        for r in ("r1", "r2"):
            (GOLD / f"pairs_{k + 1}_{r}.md").write_text("\n".join(parts), encoding="utf-8")
    write_json(GOLD / "pairs_key.json", key)
    write_json(GOLD / "pairs_strata.json", {"pool_sizes": sizes, "sampled": per})
    print(f"{N_PAIR_SHEETS} pair sheets (x2 rater copies) in {GOLD}")
    print("pool strata:", sizes)


def df_all_by_sid(pd):
    df = pd.read_parquet(WORK / "speeches.parquet", columns=["sid", "sents"])
    return {r.sid: {"sents": list(r.sents)} for r in df.itertuples()}


# ---------------------------------------------------------------- parsing
def parse_ints(s):
    out = []
    for part in re.split(r"[,\s;]+", s.strip()):
        m = re.fullmatch(r"(\d+)\s*[-–]\s*(\d+)", part)
        if m:
            out += list(range(int(m.group(1)), int(m.group(2)) + 1))
        elif part.isdigit():
            out.append(int(part))
    return sorted(set(out))


def parse_sheet(path):
    text = Path(path).read_text(encoding="utf-8")
    items = {}
    for block in re.split(r"^## ", text, flags=re.M)[1:]:
        iid = block.split("\n", 1)[0].strip()
        fields = dict(re.findall(r"^\*\*([^*]+):\*\*[ \t]*(.*)$", block, flags=re.M))
        items[iid] = {k.strip(): v.strip() for k, v in fields.items()}
    return items


def speech_label(f, n_sents):
    roles = ["A"] * n_sents
    for code in re.findall(r"(\d+)\s*([A-Z])", f.get("Not argument", "")):
        i, c = int(code[0]), code[1]
        if i < n_sents and c in ROLE_CODES:
            roles[i] = c
    q = re.search(r"[1-5]", f.get("Quality (1-5)", ""))
    names = [x.strip() for x in f.get("Names", "").split(";") if x.strip() and x.strip() != "-"]
    return {"roles": "".join(roles), "quality": int(q.group()) if q else None, "names": names}


def pair_label(f):
    rel = f.get("Relation", "").strip().lower().split()
    rel = rel[0] if rel and rel[0] in RELATIONS else None
    return {"relation": rel, "a": parse_ints(f.get("A sentences answered", "")),
            "b": parse_ints(f.get("B answer sentences", ""))}


def kappa(x, y):
    n = len(x)
    po = sum(a == b for a, b in zip(x, y)) / n
    cx, cy = Counter(x), Counter(y)
    pe = sum(cx[k] * cy[k] for k in set(cx) | set(cy)) / n / n
    return (po - pe) / (1 - pe) if pe < 1 else 1.0


def load_rated(kind):
    key = json.loads((GOLD / f"{kind}_key.json").read_text(encoding="utf-8"))
    n = N_SPEECH_SHEETS if kind == "speech" else N_PAIR_SHEETS
    r = {"r1": {}, "r2": {}, "adj": {}}
    for k in range(1, n + 1):
        for who in r:
            p = GOLD / f"{'speech' if kind == 'speech' else 'pairs'}_{k}_{who}.labels.md"
            if p.exists():
                r[who].update(parse_sheet(p))
    return key, r


def cmd_score(args):
    stats = {}
    # speeches: disagreement = binary argument/not differs on >= 2 sentences, or quality differs by >= 2
    key, r = load_rated("speech")
    lab = {w: {i: speech_label(r[w][i], key[i]["n_sents"]) for i in key if i in r[w]} for w in ("r1", "r2")}
    both = [i for i in key if i in lab["r1"] and i in lab["r2"]]
    x = [c == "A" for i in both for c in lab["r1"][i]["roles"]]
    y = [c == "A" for i in both for c in lab["r2"][i]["roles"]]
    q1 = [lab["r1"][i]["quality"] for i in both]
    q2 = [lab["r2"][i]["quality"] for i in both]
    dis_s = [i for i in both if sum(a != b for a, b in zip(lab["r1"][i]["roles"], lab["r2"][i]["roles"])
                                    if (a == "A") != (b == "A")) >= 2
             or abs((lab["r1"][i]["quality"] or 0) - (lab["r2"][i]["quality"] or 0)) >= 2]
    stats["speech"] = {"items": len(both), "sentences": len(x),
                       "argument_agreement": round(sum(a == b for a, b in zip(x, y)) / max(1, len(x)), 3),
                       "argument_kappa": round(kappa(x, y), 3),
                       "quality_exact": round(sum(a == b for a, b in zip(q1, q2)) / max(1, len(q1)), 3),
                       "quality_within1": round(sum(abs((a or 0) - (b or 0)) <= 1 for a, b in zip(q1, q2))
                                                / max(1, len(q1)), 3),
                       "to_adjudicate": len(dis_s)}
    write_adjudication("speech", dis_s, N_SPEECH_SHEETS)
    if not (GOLD / "pairs_key.json").exists():
        write_json(GOLD / "agreement.json", stats)
        print(json.dumps(stats, indent=1))
        return
    # pairs: disagreement on the relation
    key_p, rp = load_rated("pairs")
    labp = {w: {i: pair_label(rp[w][i]) for i in key_p if i in rp[w]} for w in ("r1", "r2")}
    bothp = [i for i in key_p if i in labp["r1"] and i in labp["r2"]]
    rel1 = [labp["r1"][i]["relation"] for i in bothp]
    rel2 = [labp["r2"][i]["relation"] for i in bothp]
    dis_p = [i for i, a, b in zip(bothp, rel1, rel2) if a != b]
    stats["pairs"] = {"items": len(bothp), "relation_agreement": round(sum(a == b for a, b in zip(rel1, rel2))
                                                                       / max(1, len(bothp)), 3),
                      "relation_kappa": round(kappa(rel1, rel2), 3),
                      "direct_kappa": round(kappa([a == "direct" for a in rel1], [b == "direct" for b in rel2]), 3),
                      "r1": dict(Counter(rel1)), "r2": dict(Counter(rel2)), "to_adjudicate": len(dis_p)}
    write_json(GOLD / "agreement.json", stats)
    print(json.dumps(stats, indent=1))
    write_adjudication("pairs", dis_p, N_PAIR_SHEETS)


def write_adjudication(kind, ids, n_sheets):
    """Third rater: a fresh, blind copy of the disputed items (no earlier labels shown)."""
    prefix = "speech" if kind == "speech" else "pairs"
    rubric = SPEECH_RUBRIC if kind == "speech" else PAIR_RUBRIC
    blocks = {}
    for k in range(1, n_sheets + 1):
        text = (GOLD / f"{prefix}_{k}_r1.md").read_text(encoding="utf-8")
        for block in re.split(r"^## ", text, flags=re.M)[1:]:
            blocks[block.split("\n", 1)[0].strip()] = block
    if not ids:
        return
    out = [rubric]
    for i in ids:
        b = re.sub(r"^(\*\*[^*]+:\*\*)[ \t]*.*$", r"\1 ", blocks[i], flags=re.M)  # clear r1's labels
        out.append("## " + b)
    (GOLD / f"{prefix}_1_adj.md").write_text("\n".join(out), encoding="utf-8")
    print(f"{kind}: {len(ids)} items to adjudicate -> {GOLD / f'{prefix}_1_adj.md'}")


def cmd_final(args):
    stats = json.loads((GOLD / "agreement.json").read_text(encoding="utf-8"))
    gold = {"speech": {}, "pairs": {}}
    key, r = load_rated("speech")
    for i, k in key.items():
        labs = [speech_label(r[w][i], k["n_sents"]) for w in ("r1", "r2", "adj") if i in r[w]]
        if not labs:
            continue
        n = k["n_sents"]
        roles = "".join(Counter(l["roles"][j] for l in labs).most_common(1)[0][0] for j in range(n))
        qs = sorted(l["quality"] for l in labs if l["quality"])
        names = sorted({x for l in labs for x in l["names"]})
        gold["speech"][i] = {**k, "roles": roles, "quality": qs[len(qs) // 2] if qs else None, "names": names}
    key_p, rp = load_rated("pairs")
    for i, k in key_p.items():
        labs = [pair_label(rp[w][i]) for w in ("r1", "r2", "adj") if i in rp[w]]
        rels = Counter(l["relation"] for l in labs if l["relation"])
        if not rels:
            continue
        rel, n = rels.most_common(1)[0]
        if n < 2 and len(labs) >= 2:
            rel = "unresolved"
        agree = [l for l in labs if l["relation"] == rel]
        gold["pairs"][i] = {**k, "relation": rel, "a": agree[0]["a"] if agree else [],
                            "b": agree[0]["b"] if agree else []}
    write_json(GOLD / "gold.json", gold)
    rel = Counter(g["relation"] for g in gold["pairs"].values())
    by_stratum = {}
    for g in gold["pairs"].values():
        s = by_stratum.setdefault(g["stratum"], Counter())
        s[g["relation"]] += 1
    strata = json.loads((GOLD / "pairs_strata.json").read_text(encoding="utf-8"))
    q = Counter(g["quality"] for g in gold["speech"].values())
    roles = Counter(c for g in gold["speech"].values() for c in g["roles"])
    lines = ["# v7 S3: gold set", "", ATTRIBUTION, "",
             "Generated by `scripts/v7/s3_gold.py`. Labelled by blind AI raters: two fresh agents per sheet, a third "
             "on the disagreements, majority vote. Sheets show raw text, so they stay in `data/processed/v7/gold/`.",
             "", "## Agreement between the first two raters", "",
             md_table(["Measure", "Value"], [
                 ["Speeches rated", stats["speech"]["items"]],
                 ["Sentences: argument vs not, agreement", stats["speech"]["argument_agreement"]],
                 ["Sentences: argument vs not, Cohen's κ", stats["speech"]["argument_kappa"]],
                 ["Quality: exact / within 1", f"{stats['speech']['quality_exact']} / "
                                               f"{stats['speech']['quality_within1']}"],
                 ["Pairs rated", stats["pairs"]["items"]],
                 ["Pair relation: agreement", stats["pairs"]["relation_agreement"]],
                 ["Pair relation: Cohen's κ (5 classes)", stats["pairs"]["relation_kappa"]],
                 ["Direct vs not: Cohen's κ", stats["pairs"]["direct_kappa"]],
             ]), "", "## Final labels", "",
             "Pair relations: " + ", ".join(f"{k} {v}" for k, v in rel.most_common()), "",
             md_table(["Stratum (cue, distance, B slot)", "Pool size", "Gold items", "direct", "Rate"],
                      [[s, f"{strata['pool_sizes'].get(s, 0):,}", sum(c.values()), c["direct"],
                        f"{c['direct'] / max(1, sum(c.values())):.0%}"] for s, c in sorted(by_stratum.items())]),
             "", "Speech quality: " + ", ".join(f"{k}: {v}" for k, v in sorted(q.items(), key=lambda x: str(x[0]))),
             "", "Sentence roles: " + ", ".join(f"{k} {v}" for k, v in roles.most_common()), ""]
    (REPORTS / "v7_gold.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("gold:", {k: len(v) for k, v in gold.items()}, dict(rel))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["sheets", "score", "final"])
    ap.add_argument("--part", choices=["all", "speech", "pairs"], default="all")
    args = ap.parse_args()
    {"sheets": cmd_sheets, "score": cmd_score, "final": cmd_final}[args.mode](args)


if __name__ == "__main__":
    main()
