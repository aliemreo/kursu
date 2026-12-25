"""v7 S6: build the training data from the annotations. Targets are real MP sentences only.

  python scripts/v7/s6_build.py candidates --ann data/processed/v7/uhem/out/full
  python scripts/v7/s5_deidentify.py --ann data/processed/v7/uhem/out/full
  python scripts/v7/s6_build.py final --ann data/processed/v7/uhem/out/full

Sentence roles come from the S4b roles pass (--roles, index-anchored, job_roles.sh), never from the full speech pass:
its one-string roles drift with the sentence index (reports/v7_s4_pilot.md). The roles pass labels windows of the
speeches S6 uses; a sentence outside every window is "?", which no rule treats as argument, so spans stop there.

candidates -> _work/cand_examples.jsonl (sentence refs, raw text; S5 de-identifies them):
- rebuttal: annotated pairs with P(direct) >= the pilot threshold and directness >= MIN_DIRECTNESS. Prompt = the A
  sentences B answers, with one sentence of context each side (frame/procedural/crosstalk dropped), 40-200 words.
  Target = B's answer span as a contiguous run, crosstalk sentences removed, trimmed at sentence boundaries to
  50-180 words; the span may extend forward over B's next argument sentences to reach 50 words. One per B.
- position: the longest run of argument sentences in a speech of quality >= POSITION_QUALITY; first 2 sentences are
  the prompt, the next <= 180 words the target.
- pref: for an A with a direct rebuttal (chosen), a real reply in the same sitting that the annotator labelled
  topic/other/none (rejected). For a later DPO stage.
final -> data/processed/v7/{train,val,pref_train,pref_val}.jsonl + topics_tr.json + reports/data_card_v7.md
"""
import argparse
import hashlib
import json
import random
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from v7common import ATTRIBUTION, OUT, REPORTS, ROOT, SEED, WORK, load_build, md_table, short, write_json  # noqa: E402

b = load_build()
from chat_prompt import SYSTEM_PROMPT, wrap  # noqa: E402

MIN_DIRECTNESS = 3          # gold calibration (reports/v7_s4_pilot.md): >= 4 adds no precision for the chosen
                            # annotator and drops 74% of direct pairs; 1-2 contradict the label "direct"
SPEECH_QUALITY = 3          # B's speech quality for rebuttal targets
POSITION_QUALITY = 4
OPP_MIN, OPP_MAX = 40, 200
TGT_MIN, TGT_MAX = 50, 180
# Rebuttal targets (and DPO rejected replies) keep at most this many sentences: the rebuttal prompt
# (chat_prompt.CHAT_TASK, shared with the web UI) asks for "en fazla 4-5 cümle, tek bir ana fikir" (decided on
# 2026-11-15). Position targets have no such instruction and keep up to TGT_MAX words.
REB_MAX_SENTS = 5
POSITION_SHARE = 0.30       # of rebuttal + position examples (the plan's 70/30)
MINISTER_CAP = 0.03
TOPIC_CAP, GENEL_CAP = 0.15, 0.29
MAX_TOKENS = 2048
DROP_IN_OPP = set("FPC")
INNER_DROP = set("C")       # removed inside a target span (crosstalk only, as decided)
REJECT_IN_TGT = set("PRQM")  # procedural, reading, questions, ceremony inside a span: not a clean rebuttal
POSITION_TASK = "Görev: Konuşmayı gerekçeli ve tutarlı biçimde sürdür."
MINISTER = re.compile(r"sayın bakan|bakanım")
# Speaker headers that S1 missed: S1 cuts "NAME (İl|Devamla) –" but not the dash-less form (38 sentences in 35
# speeches, mostly a heckler's interjection). Any example containing one is dropped.
UPW = r"[A-ZÇĞİÖŞÜÂÎÛ][A-ZÇĞİÖŞÜÂÎÛ'’.\-]+"
HEADER_ANY = re.compile(rf"(?:{UPW}[ ,]+){{1,12}}{UPW}\s*\((?:Devamla|[A-ZÇĞİÖŞÜ][a-zçğıöşüâîû\-]+)\)")
UHEM = OUT / "uhem"         # S4 ran on UHeM (scripts/v7/uhem/); bundle in up/data, outputs in out/


def read_roles(roles_dir, n_sents):
    """sid -> role string over the whole speech, "?" for sentences outside the labelled windows."""
    from prompts import merge_roles
    recs = {}
    for p in sorted(Path(roles_dir).glob("roles_0*.jsonl")):
        for line in open(p, encoding="utf-8"):
            r = json.loads(line)
            recs[r["id"]] = r
    out = {}
    for sid, lab in merge_roles(recs).items():
        n = n_sents.get(sid)
        if n:
            out[sid] = "".join(lab.get(i, "?") for i in range(n))
    return out


def read_ann(ann_dir, task):
    from prompts import merge_speech
    out = {}
    for p in sorted(Path(ann_dir).glob(f"{task}_0*.jsonl")):
        for line in open(p, encoding="utf-8"):
            r = json.loads(line)
            out[r["id"]] = r
    if task == "speech":
        return merge_speech(out)
    return {k: v for k, v in out.items() if v.get("ann")}


def words(sents):
    return sum(len(s.split()) for s in sents)


def refs(sid, sents, idx):
    return [{"sid": sid, "i": int(i), "text": sents[i]} for i in idx]


def opp_excerpt(sents, roles, a_sents):
    lo, hi = max(0, min(a_sents) - 1), min(len(sents), max(a_sents) + 2)
    idx = [i for i in range(lo, hi) if roles[i] not in DROP_IN_OPP]
    while words([sents[i] for i in idx]) < OPP_MIN and (lo > 0 or hi < len(sents)):
        if hi < len(sents):
            if roles[hi] == "A":
                idx.append(hi)
            hi += 1
        elif lo > 0:
            lo -= 1
            if roles[lo] == "A":
                idx.insert(0, lo)
    out, n = [], 0
    for i in sorted(idx):
        w = len(sents[i].split())
        if out and n + w > OPP_MAX:
            break
        out.append(i)
        n += w
    return out if OPP_MIN <= n else None


# Floor requests and short words to the chair at a span's edge (agent read 2026-11-15: 3 of 100 targets opened with
# one, e.g. a request for the floor over "sataşma", even when the roles called them argument).
CHAIR_EDGE = re.compile(r"söz (?:istiyorum|rica ediyorum|verir misiniz|verin)|sataşma|69'uncu madde|60'ıncı madde"
                        r"|yerimden|^(?:Sayın Başkan(?:ım)?|Başkanım|Teşekkür ederim|Teşekkürler)(?!\w).{0,60}$")


def edge_off(sent, role):
    return role in "FPC" or bool(CHAIR_EDGE.search(sent))


def target_span(sents, roles, b_sents):
    lo, hi = min(b_sents), max(b_sents) + 1
    while lo < hi and edge_off(sents[lo], roles[lo]):       # trim frame/procedural/crosstalk at the edges
        lo += 1
    while hi > lo and edge_off(sents[hi - 1], roles[hi - 1]):
        hi -= 1
    if hi <= lo:
        return None, "empty"
    inner = [i for i in range(lo, hi)]
    if any(roles[i] in REJECT_IN_TGT for i in inner):
        return None, "procedural_or_reading_inside"
    idx = [i for i in inner if roles[i] not in INNER_DROP]
    if sum(roles[i] == "K" for i in idx) > 0.2 * len(idx):
        return None, "personal"
    j = hi
    while words([sents[i] for i in idx]) < TGT_MIN and j < len(sents) and roles[j] in "AC":
        if roles[j] == "A":
            idx.append(j)
        j += 1
    out, n = [], 0
    for i in idx:
        w = len(sents[i].split())
        if out and (n + w > TGT_MAX or len(out) >= REB_MAX_SENTS):
            break
        out.append(i)
        n += w
    return (out, None) if n >= TGT_MIN else (None, "too_short")


def position_span(sents, roles):
    best, cur = [], []
    for i, r in enumerate(roles):
        if r == "A":
            cur.append(i)
        else:
            cur = []
        if words([sents[k] for k in cur]) > words([sents[k] for k in best]):
            best = list(cur)
    if len(best) < 4:
        return None
    intro, rest, n = best[:2], [], 0
    for i in best[2:]:
        w = len(sents[i].split())
        if rest and n + w > TGT_MAX:
            break
        rest.append(i)
        n += w
    return (intro, rest) if n >= TGT_MIN else None


def cmd_candidates(args):
    import pandas as pd
    pe = json.loads((UHEM / "out/pilot_eval.json").read_text(encoding="utf-8"))
    thr = pe["models"][pe["chosen"]]["pairs"]["threshold"]["t"]
    sp = pd.read_parquet(WORK / "speeches.parquet")
    S = {r.sid: r for r in sp.itertuples()}
    sa = read_ann(args.ann, "speech")
    pa = read_ann(args.ann, "pair")
    roles = read_roles(args.roles, {sid: len(r.sents) for sid, r in S.items()})
    sel = {p["id"]: p for p in json.loads((UHEM / "up/data/all_pairs.json").read_text(encoding="utf-8"))}
    topics_tr = json.loads((ROOT / "data/processed/v2/topics_tr.json").read_text(encoding="utf-8"))
    log, cands = Counter({"speeches_with_roles": len(roles)}), []

    def roles_of(sid):
        return roles.get(sid)

    def topic_of(sid):
        t = (sa.get(sid) or {}).get("ann", {}).get("topic", "").strip()
        return t or topics_tr.get(S[sid].topic, "Genel")

    best_by_b, rejected_by_a = {}, defaultdict(list)
    for pid, r in pa.items():
        p, a = sel.get(pid), r["ann"]
        if p is None:
            continue
        log["pairs_annotated"] += 1
        pdir = (r.get("p_relation") or {}).get("direct", 1.0 if a["relation"] == "direct" else 0.0)
        if a["relation"] in ("topic", "other", "none") and pdir < 0.2:
            rejected_by_a[p["a_sid"]].append((p["b_sid"], p["b_idx"]))
        if pdir < thr or a["relation"] != "direct":
            continue
        log["pairs_direct"] += 1
        if a["directness"] < MIN_DIRECTNESS or not a["a_sents"] or not a["b_sents"]:
            log["drop:directness_or_empty_span"] += 1
            continue
        if p["b_sid"] not in best_by_b or pdir > best_by_b[p["b_sid"]][0]:
            best_by_b[p["b_sid"]] = (pdir, p, a)
    for b_sid, (pdir, p, a) in best_by_b.items():
        A, B = S[p["a_sid"]], S[b_sid]
        ra, rb = roles_of(p["a_sid"]), roles_of(b_sid)
        if not ra or not rb:
            log["drop:no_speech_annotation"] += 1
            continue
        if sa[b_sid]["ann"]["quality"] < SPEECH_QUALITY:
            log["drop:b_quality"] += 1
            continue
        oi = opp_excerpt(list(A.sents), ra, a["a_sents"])
        if not oi:
            log["drop:opp_too_short"] += 1
            continue
        ti, why = target_span(list(B.sents), rb, a["b_sents"])
        if not ti:
            log[f"drop:target_{why}"] += 1
            continue
        cands.append({"id": f"R_{p['id']}", "task": "rebuttal", "date": B.date, "split": b.split_of(B.date),
                      "topic": topic_of(p["a_sid"]), "cap": topics_tr.get(B.topic, "Genel"),
                      "meta": {"a_sid": p["a_sid"], "b_sid": b_sid, "p_direct": pdir, "directness": a["directness"],
                               "b_quality": sa[b_sid]["ann"]["quality"], "b_slot": B.slot, "a_minister": A.minister},
                      "parts": {"opp": refs(p["a_sid"], A.sents, oi), "target": refs(b_sid, B.sents, ti)}})
        log["rebuttal_candidates"] += 1
        for rb_sid, rb_idx in rejected_by_a.get(p["a_sid"], [])[:1]:
            rr = roles_of(rb_sid)
            if not rr:
                continue
            ri = [i for i in rb_idx if rr[i] == "A"]
            out, n = [], 0
            for i in ri:
                w = len(S[rb_sid].sents[i].split())
                if out and (n + w > TGT_MAX or len(out) >= REB_MAX_SENTS):
                    break
                out.append(i)
                n += w
            if n >= TGT_MIN:
                cands.append({"id": f"P_{p['id']}", "task": "pref", "date": B.date, "split": b.split_of(B.date),
                              "topic": topic_of(p["a_sid"]), "cap": topics_tr.get(B.topic, "Genel"),
                              "meta": {"a_sid": p["a_sid"], "chosen_sid": b_sid, "rejected_sid": rb_sid},
                              "parts": {"opp": refs(p["a_sid"], A.sents, oi), "target": refs(b_sid, B.sents, ti),
                                        "rejected": refs(rb_sid, S[rb_sid].sents, out)}})
                log["pref_candidates"] += 1
    used_b = set(best_by_b)
    for sid, r in sa.items():
        a = r["ann"]
        if sid in used_b or a["quality"] < POSITION_QUALITY or sid not in S or sid not in roles:
            continue
        ro = roles_of(sid)
        if not ro:
            continue
        ps = position_span(list(S[sid].sents), ro)
        if not ps:
            continue
        intro, rest = ps
        cands.append({"id": f"S_{sid}", "task": "position", "date": S[sid].date, "split": b.split_of(S[sid].date),
                      "topic": topic_of(sid), "cap": topics_tr.get(S[sid].topic, "Genel"),
                      "meta": {"sid": sid, "quality": a["quality"], "slot": S[sid].slot},
                      "parts": {"intro": refs(sid, S[sid].sents, intro), "target": refs(sid, S[sid].sents, rest)}})
        log["position_candidates"] += 1
    with open(WORK / "cand_examples.jsonl", "w", encoding="utf-8") as f:
        for c in cands:
            f.write(json.dumps(c, ensure_ascii=False) + "\n")
    log["threshold_p_direct"] = thr
    write_json(WORK / "s6_candidates_log.json", dict(log))
    print(dict(log))


# ---------------------------------------------------------------- final
def distinct2(t):
    w = t.split()
    bg = list(zip(w, w[1:]))
    return len(set(bg)) / max(1, len(bg))


# Repetition gate for real MP text (2026-11-15). The first setting (distinct-2 < 0.95 or any repeated 4-gram, made for
# model-written text) dropped 23% of the de-identified targets, nearly all normal speech: institution names
# ("türkiye büyük millet meclisi") and rhetorical repeats. Loops are what it must catch: distinct-2 < 0.90 (2.8% of
# targets) or one 4-gram three or more times.
MIN_DISTINCT2, MAX_4GRAM_REPEATS = 0.90, 2


def repeated4(t):
    w = b.tr_lower(t).split()
    return any(v > MAX_4GRAM_REPEATS for v in Counter(" ".join(w[i:i + 4]) for i in range(len(w) - 3)).values())


def messages(c):
    d = c["deid"]
    target = " ".join(d["target"])
    if c["task"] == "position":
        user = f"Konu: {c['topic']}\n\nKonuşmanın girişi:\n{' '.join(d['intro'])}\n\n{POSITION_TASK}"
    else:
        user = wrap(c["topic"], " ".join(d["opp"]))
    msgs = [{"role": "system", "content": SYSTEM_PROMPT}, {"role": "user", "content": user},
            {"role": "assistant", "content": target}]
    if c["task"] == "pref":
        return {"prompt": msgs[:2], "chosen": target, "rejected": " ".join(d["rejected"])}
    return msgs


def near_dedup(items, key):
    from datasketch import MinHashLSH
    lsh, out, removed = MinHashLSH(threshold=0.9, num_perm=128), [], 0
    seen = set()
    for k, it in enumerate(items):
        t = key(it)
        h = hashlib.sha1(re.sub(r"\s+", " ", b.tr_lower(t)).encode()).hexdigest()
        if h in seen:
            removed += 1
            continue
        seen.add(h)
        mh = b.minhash_worker(t)
        if lsh.query(mh):
            removed += 1
            continue
        lsh.insert(str(k), mh)
        out.append(it)
    return out, removed


def cmd_final(args):
    from transformers import AutoTokenizer
    from common import ChatFormatter
    rng = random.Random(SEED)
    cands = [json.loads(line) for line in open(WORK / "deid_examples.jsonl", encoding="utf-8")]
    log = Counter({"deidentified_kept": len(cands)})
    tok = AutoTokenizer.from_pretrained("unsloth/Qwen3.5-9B")
    fmt = ChatFormatter(tok)
    keep = []
    for c in cands:
        if c["split"] not in ("train", "val"):
            log["drop:split"] += 1
            continue
        tgt = " ".join(c["deid"]["target"])
        if any(HEADER_ANY.search(t) for part in c["deid"].values() for t in part):
            log["drop:embedded_header"] += 1
            continue
        if "[KİŞİ]" in tgt or "[PARTİ]" in tgt:
            log["drop:placeholder"] += 1
            continue
        if distinct2(tgt) < MIN_DISTINCT2 or repeated4(tgt):
            log["drop:repetition"] += 1
            continue
        m = messages(c)
        if c["task"] != "pref":
            n_tok = len(fmt.encode(m)["input_ids"])
            if n_tok > MAX_TOKENS:
                log["drop:too_long"] += 1
                continue
            c["n_tokens"] = n_tok
        c["messages"] = m
        c["minister"] = bool(MINISTER.search(b.tr_lower(tgt)))
        keep.append(c)
    # SFT examples and preference pairs separately: a pair's chosen text is its rebuttal's target by design
    sft_keep, n_dup = near_dedup([c for c in keep if c["task"] != "pref"], lambda c: " ".join(c["deid"]["target"]))
    pref_keep, n_dup_pref = near_dedup([c for c in keep if c["task"] == "pref"],
                                       lambda c: " ".join(c["deid"]["target"]) + " || " + " ".join(c["deid"]["rejected"]))
    keep = sft_keep + pref_keep
    log["drop:duplicates"] = n_dup
    log["drop:duplicates_pref"] = n_dup_pref
    out = {}
    for split in ("train", "val"):
        sft = [c for c in keep if c["split"] == split and c["task"] in ("rebuttal", "position")]
        reb = [c for c in sft if c["task"] == "rebuttal"]
        pos = [c for c in sft if c["task"] == "position"]
        # minister address <= MINISTER_CAP of targets
        for group in (reb, pos):
            mins = [c for c in group if c["minister"]]
            allow = int(MINISTER_CAP * len(group))
            rng.shuffle(mins)
            for c in mins[allow:]:
                group.remove(c)
                log[f"drop:minister_cap_{split}"] += 1
        n_pos = min(len(pos), int(round(len(reb) * POSITION_SHARE / (1 - POSITION_SHARE))))
        pos.sort(key=lambda c: -c["meta"]["quality"])
        pos = pos[:n_pos]
        sft = cap_topics(reb + pos, rng, log, split)
        rng.shuffle(sft)
        out[split] = sft
        out[f"pref_{split}"] = [c for c in keep if c["split"] == split and c["task"] == "pref"]
    for name, items in out.items():
        with open(OUT / f"{name}.jsonl", "w", encoding="utf-8") as f:
            for c in items:
                rec = {"id": c["id"], "task": c["task"], "date": c["date"], "topic": c["topic"], "cap": c["cap"]}
                if c["task"] == "pref":
                    rec.update(c["messages"])
                else:
                    rec["messages"] = c["messages"]
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    write_json(OUT / "topics_tr.json", json.loads((ROOT / "data/processed/v2/topics_tr.json")
                                                  .read_text(encoding="utf-8")))
    write_json(WORK / "s6_final_log.json", dict(log))
    print(dict(log), {k: len(v) for k, v in out.items()})
    write_card(out, log, args)


def cap_topics(items, rng, log, split):
    by = defaultdict(list)
    for c in items:
        by[c["cap"]].append(c)
    n = len(items)
    for _ in range(5):  # caps interact with n; iterate to a fixed point
        cap = int(TOPIC_CAP * n)
        for t, g in by.items():
            lim = int(GENEL_CAP * n) if t == "Genel" else cap
            if len(g) > lim:
                rng.shuffle(g)
                g.sort(key=lambda c: c["task"] != "rebuttal")  # keep rebuttals first
                log[f"drop:topic_cap_{split}"] += len(g) - lim
                by[t] = g[:lim]
        n = sum(len(g) for g in by.values())
    return [c for g in by.values() for c in g]


def write_card(out, log, args):
    s1 = (REPORTS / "v7_s1_structure.md").exists()
    cl = json.loads((WORK / "s6_candidates_log.json").read_text(encoding="utf-8"))
    s5 = json.loads((WORK / "s5_log.json").read_text(encoding="utf-8"))
    corpus = corpus_map(args)
    tr = out["train"]
    lines = ["# Data card v7: real, aligned rebuttals", "", ATTRIBUTION, "",
             "Pipeline: `scripts/v7/` (plan in README.md, \"v7 data pipeline\"). Targets are real MP sentences; the "
             "only edits are generic phrases in place of names and the removal of crosstalk sentences. 2022 is not "
             "read. Stage reports: `reports/v7_s1_structure.md`, `v7_s2_candidates.md`, `v7_gold.md`, "
             "`v7_s4_pilot.md`, `v7_ceiling.md`." if s1 else "", "",
             "## What the corpus contains (annotator, random sample of non-procedural speeches 2011-2021)", "",
             corpus, "",
             "## Counts", "",
             md_table(["Stage", "Count"], [[k, v] for k, v in cl.items()] + [[f"S5 {k}", v] for k, v in s5.items()]
                      + [[f"final {k}", v] for k, v in log.items()]), "",
             md_table(["File", "Rebuttal", "Position", "Pairs"],
                      [[f"{k}.jsonl", sum(c["task"] == "rebuttal" for c in v), sum(c["task"] == "position" for c in v),
                        sum(c["task"] == "pref" for c in v)] for k, v in out.items()]), ""]
    caps = Counter(c["cap"] for c in tr)
    lines += ["## Topics (train, CAP label)", "", md_table(["Topic", "Examples", "Share"],
              [[t, n, f"{n / max(1, len(tr)):.1%}"] for t, n in caps.most_common()]), ""]
    toks = sorted(c.get("n_tokens", 0) for c in tr)
    tw = sorted(len(c["messages"][2]["content"].split()) for c in tr)
    pct = lambda v, q: v[min(len(v) - 1, int(q * len(v)))] if v else 0  # noqa: E731
    lines += ["## Lengths (train)", "", md_table(["", "p10", "p50", "p90", "p99", "max"], [
        ["Tokens (full chat)", *[pct(toks, q) for q in (.1, .5, .9, .99)], toks[-1] if toks else 0],
        ["Target words", *[pct(tw, q) for q in (.1, .5, .9, .99)], tw[-1] if tw else 0]]), ""]
    lines += ["## Samples (train, short)", ""]
    rng = random.Random(SEED)
    for task in ("rebuttal", "position"):
        for c in rng.sample([c for c in tr if c["task"] == task], min(3, sum(c["task"] == task for c in tr))):
            u = c["messages"][1]["content"].split("\n\n")[1] if "\n\n" in c["messages"][1]["content"] else ""
            lines += [f"- **{task} · {c['topic']}**", f"  - Prompt: {short(u, 40)}",
                      f"  - Target: {short(c['messages'][2]['content'], 50)}", ""]
    (REPORTS / "data_card_v7.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("report: reports/data_card_v7.md")


def corpus_map(args):
    """Roles: the S4b random sample (map_sids.json, first MAP_WINDOW sentences of each); quality: every speech."""
    import pandas as pd
    sa = read_ann(args.ann, "speech")
    sp = pd.read_parquet(WORK / "speeches.parquet", columns=["sid", "slot", "year", "sents"])
    sample = set(json.loads((UHEM / "up_roles/data/map_sids.json").read_text(encoding="utf-8")))
    roles = read_roles(args.roles, {r.sid: len(r.sents) for r in sp.itertuples() if r.sid in sample})
    role_by = defaultdict(Counter)
    qual = defaultdict(list)
    for r in sp.itertuples():
        a = sa.get(r.sid)
        if a:
            qual[r.slot].append(a["ann"]["quality"])
        if r.sid not in roles:
            continue
        for s, ro in zip(r.sents, roles[r.sid]):
            if ro != "?":
                role_by[r.slot][ro] += len(s.split())
                role_by["ALL"][ro] += len(s.split())
    names = {"A": "argument", "F": "frame", "P": "procedural", "C": "crosstalk", "K": "personal", "R": "reading",
             "M": "ceremony", "Q": "questions"}
    rows = []
    for slot in ["ALL"] + sorted(k for k in role_by if k != "ALL"):
        c = role_by[slot]
        tot = sum(c.values())
        q = qual.get(slot) or [x for v in qual.values() for x in v]
        rows.append([slot, f"{tot:,}"] + [f"{c[k] / max(1, tot):.0%}" for k in names]
                    + [f"{sum(q) / max(1, len(q)):.2f}", f"{sum(x >= 4 for x in q) / max(1, len(q)):.0%}"])
    return ("Share of words by sentence role, per slot, with mean speech quality and the share of speeches rated "
            "4-5.\n\n" + md_table(["Slot", "Words", *names.values(), "Quality", "≥ 4"], rows))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["candidates", "final"])
    ap.add_argument("--ann", required=True)
    ap.add_argument("--roles", default=str(OUT / "uhem/out/roles/full"), help="folder with the S4b roles shards")
    args = ap.parse_args()
    {"candidates": cmd_candidates, "final": cmd_final}[args.mode](args)


if __name__ == "__main__":
    main()
