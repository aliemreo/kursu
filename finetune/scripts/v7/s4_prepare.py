"""v7 S4 (local): build what goes to the rented GPU.

  python scripts/v7/s4_prepare.py pilot          # data/processed/v7/pod/up/: speeches.parquet, scripts, gold ids,
                                                 # 1,000 random speeches for the throughput benchmark
  python scripts/v7/s4_prepare.py full --pairs N # selected_pairs.json: N pool pairs, strata with the highest gold
                                                 # rate of direct rebuttals first (needs gold.json)
"""
import argparse
import json
import random
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from v7common import OUT, SEED, WORK, write_json  # noqa: E402
from prompts import head_idx  # noqa: E402

POD = OUT / "pod"
UP = POD / "up"
HERE = Path(__file__).resolve().parent
REPLY_SLOTS = {"satasma", "yerinden_60", "unlabelled", "soru_cevap"}


def stratum(df):
    return (df.cue.map({True: "cue", False: "nocue"}) + "_" + (df.dist == 1).map({True: "d1", False: "d2+"}) + "_"
            + df.b_slot.isin(REPLY_SLOTS).map({True: "reply", False: "debate"}))


def pair_records(df, sents_by_sid, prefix):
    out = []
    for k, r in enumerate(df.itertuples()):
        out.append({"id": f"{prefix}{k:06d}", "a_sid": r.a_sid, "b_sid": r.b_sid,
                    "a_idx": [int(i) for i in r.a_excerpt], "b_idx": head_idx(sents_by_sid[r.b_sid])})
    return out


def cmd_pilot(args):
    import pandas as pd
    UP.mkdir(parents=True, exist_ok=True)
    gold = OUT / "gold"
    skey = json.loads((gold / "speech_key.json").read_text(encoding="utf-8"))
    pkey = json.loads((gold / "pairs_key.json").read_text(encoding="utf-8"))
    write_json(UP / "gold_speech_sids.json", sorted({v["sid"] for v in skey.values()}))
    write_json(UP / "gold_pairs.json", [{"id": k, "a_sid": v["a_sid"], "b_sid": v["b_sid"], "a_idx": v["a_idx"],
                                        "b_idx": v["b_idx"]} for k, v in pkey.items()])
    df = pd.read_parquet(WORK / "speeches.parquet", columns=["sid", "proc"])
    pool = sorted(df[df.proc == ""].sid)
    write_json(UP / "bench_sids.json", random.Random(SEED).sample(pool, 1000))
    shutil.copy(WORK / "speeches.parquet", UP / "speeches.parquet")
    for f in ("s4_annotate.py", "prompts.py", "rent/setup.sh", "rent/pilot.sh"):
        shutil.copy(HERE / f, UP / Path(f).name)
    shutil.copy(HERE.parents[1] / "requirements-annotate.txt", UP / "requirements-annotate.txt")
    print(f"upload bundle: {UP} ({sum(p.stat().st_size for p in UP.iterdir()) / 2**20:.0f} MiB)")


def ordered_pool():
    """Pool pairs minus gold, strata with the highest gold rate of direct rebuttals first, then by similarity."""
    import pandas as pd
    g = json.loads((OUT / "gold/gold.json").read_text(encoding="utf-8"))["pairs"]
    rate = {}
    for v in g.values():
        s = rate.setdefault(v["stratum"], [0, 0])
        s[0] += v["relation"] == "direct"
        s[1] += 1
    pairs = pd.read_parquet(WORK / "pairs.parquet")
    pool = pairs[pairs.keep].copy()
    pool["stratum"] = stratum(pool)
    gold_ids = {(v["a_sid"], v["b_sid"]) for v in g.values()}
    pool = pool[[(a, b) not in gold_ids for a, b in zip(pool.a_sid, pool.b_sid)]]
    pool["prio"] = pool.stratum.map(lambda s: rate.get(s, [0, 1])[0] / max(1, rate.get(s, [0, 1])[1]))
    return pool.sort_values(["prio", "sim"], ascending=False), rate


def cmd_full(args):
    import pandas as pd
    pool, rate = ordered_pool()
    sel = pool.head(args.pairs)
    sp = pd.read_parquet(WORK / "speeches.parquet", columns=["sid", "sents"])
    sents = {r.sid: list(r.sents) for r in sp.itertuples() if r.sid in set(sel.b_sid)}
    recs = pair_records(sel, sents, "F")
    write_json(UP / "selected_pairs.json", recs)
    sel[["a_sid", "b_sid", "stratum", "prio", "sim"]].assign(id=[r["id"] for r in recs]).to_parquet(
        POD / "selected_pairs.parquet", index=False)
    print(f"selected {len(sel):,} of {len(pool):,} pool pairs; by stratum:")
    print(sel.stratum.value_counts().to_string())
    print("gold direct rate per stratum:", {k: f"{a}/{n}" for k, (a, n) in sorted(rate.items())})


def cmd_uhem(args):
    """Bundle for the UHeM h200q job (scripts/v7/uhem/): data/ and code/ under data/processed/v7/uhem/up/."""
    import pandas as pd
    from prompts import speech_chunks
    up = OUT / "uhem/up"
    data, code = up / "data", up / "code"
    if up.exists():
        shutil.rmtree(up)
    data.mkdir(parents=True)
    code.mkdir(parents=True)
    pool, rate = ordered_pool()
    sp = pd.read_parquet(WORK / "speeches.parquet", columns=["sid", "sents", "proc"])
    sents = {r.sid: list(r.sents) for r in sp.itertuples()}
    recs = pair_records(pool, sents, "F")
    write_json(data / "all_pairs.json", recs)
    pool[["a_sid", "b_sid", "stratum", "prio", "sim"]].assign(id=[r["id"] for r in recs]).to_parquet(
        OUT / "uhem/all_pairs.parquet", index=False)
    rng = random.Random(SEED)
    write_json(data / "bench_pairs.json", pair_records(pool.iloc[sorted(rng.sample(range(len(pool)), 1000))],
                                                       sents, "B"))
    for f in ("gold_speech_sids.json", "gold_pairs.json", "bench_sids.json"):
        shutil.copy(UP / f, data / f)  # same gold and benchmark ids as the pod bundle
    shutil.copy(OUT / "gold/gold.json", data / "gold.json")
    shutil.copy(WORK / "speeches.parquet", data / "speeches.parquet")
    nonproc = sp[sp.proc == ""]
    counts = {"speeches": len(nonproc), "speech_requests": int(sum(len(speech_chunks(len(s))) for s in nonproc.sents)),
              "pairs": len(recs)}
    write_json(data / "counts.json", counts)
    for f in ("s4_annotate.py", "prompts.py", "s4_pilot_eval.py", "rent/requirements-uhem.txt", "uhem/job.sh",
              "uhem/s4.sbatch"):
        shutil.copy(HERE / f, code / Path(f).name)
    size = sum(p.stat().st_size for p in up.rglob("*") if p.is_file()) / 2**20
    print(f"UHeM bundle: {up} ({size:.0f} MiB); counts {counts}")
    print("gold direct rate per stratum:", {k: f"{a}/{n}" for k, (a, n) in sorted(rate.items())})


POSITION_POOL, MAP_SAMPLE, POSITION_WINDOW, MAP_WINDOW = 7000, 2000, 60, 80


def cmd_roles(args):
    """Bundle for the S4b roles job (scripts/v7/uhem/job_roles.sh): data/roles_windows.json + code/ under
    data/processed/v7/uhem/up_roles/. Windows (sentences to label) in priority order:
      1. B of every rebuttal S6 can build (P(direct) >= the gate threshold, argmax direct, directness >= 3, best pair
         per B, as in s6_build.py): sentences 0 .. last answer sentence + 8 (the span may extend forward);
      2. A of those pairs: first claim sentence - 4 .. last + 6 (the excerpt takes one sentence of context and may
         grow to 40 words);
      3. position pool: POSITION_POOL speeches of quality >= 4 that are not a used B, quality 5 first, then random;
         sentences 0 .. POSITION_WINDOW;
      4. corpus map: MAP_SAMPLE random non-procedural speeches, sentences 0 .. MAP_WINDOW;
      5. DPO rejected replies (s6_build's rule): the B opening shown to the pair annotator.
    A speech used several times gets one window covering all its uses, at its highest priority."""
    import glob
    import pandas as pd
    from prompts import merge_speech, role_windows
    U = OUT / "uhem"
    thr = json.loads((U / "out/pilot_eval.json").read_text(encoding="utf-8"))
    thr = thr["models"][thr["chosen"]]["pairs"]["threshold"]["t"]
    allp = {p["id"]: p for p in json.loads((U / "up/data/all_pairs.json").read_text(encoding="utf-8"))}
    pa = {}
    for p in sorted(glob.glob(str(U / "out/full/pair_0*.jsonl"))):
        for line in open(p, encoding="utf-8"):
            r = json.loads(line)
            if r.get("ann"):
                pa[r["id"]] = r
    best, rejected = {}, {}
    for pid, r in pa.items():
        a, p = r["ann"], allp[pid]
        pdir = (r.get("p_relation") or {}).get("direct", 1.0 if a["relation"] == "direct" else 0.0)
        if a["relation"] in ("topic", "other", "none") and pdir < 0.2:
            rejected.setdefault(p["a_sid"], (p["b_sid"], p["b_idx"]))
        if pdir < thr or a["relation"] != "direct" or a["directness"] < 3 or not a["a_sents"] or not a["b_sents"]:
            continue
        if p["b_sid"] not in best or pdir > best[p["b_sid"]][0]:
            best[p["b_sid"]] = (pdir, pid)
    sp = pd.read_parquet(WORK / "speeches.parquet", columns=["sid", "sents", "proc"])
    n_s = dict(zip(sp.sid, sp.sents.map(len)))
    win, prio = {}, {}

    def add(sid, lo, hi, k):
        lo, hi = max(0, lo), min(n_s[sid], hi)
        if hi <= lo:
            return
        if sid in win:
            lo, hi = min(lo, win[sid][0]), max(hi, win[sid][1])
        win[sid] = (lo, hi)
        prio.setdefault(sid, k)

    ranked = sorted(best.items(), key=lambda kv: -kv[1][0])
    for b_sid, (_, pid) in ranked:
        add(b_sid, 0, max(pa[pid]["ann"]["b_sents"]) + 9, 1)
    for b_sid, (_, pid) in ranked:
        s = pa[pid]["ann"]["a_sents"]
        add(allp[pid]["a_sid"], min(s) - 4, max(s) + 7, 2)
    spa = {}
    for p in sorted(glob.glob(str(U / "out/full/speech_0*.jsonl"))):
        for line in open(p, encoding="utf-8"):
            r = json.loads(line)
            spa[r["id"]] = r
    qual = {s: v["ann"]["quality"] for s, v in merge_speech(spa).items()}
    rng = random.Random(SEED)
    pool = sorted(s for s, q in qual.items() if q >= 4 and s not in best and s in n_s)
    rng.shuffle(pool)
    pool.sort(key=lambda s: -qual[s])  # stable: quality 5 first, random within a level
    for s in pool[:POSITION_POOL]:
        add(s, 0, POSITION_WINDOW, 3)
    map_sids = rng.sample(sorted(sp[sp.proc == ""].sid), MAP_SAMPLE)
    for s in map_sids:
        add(s, 0, MAP_WINDOW, 4)
    for b_sid, (_, pid) in ranked:
        rj = rejected.get(allp[pid]["a_sid"])
        if rj:
            add(rj[0], min(rj[1]), max(rj[1]) + 1, 5)
    order = sorted(win, key=lambda s: prio[s])  # dict order inside a level = the order added
    windows = [{"sid": s, "lo": win[s][0], "hi": win[s][1]} for s in order]
    up = U / "up_roles"
    if up.exists():
        shutil.rmtree(up)
    (up / "data").mkdir(parents=True)
    (up / "code").mkdir(parents=True)
    write_json(up / "data/roles_windows.json", windows)
    write_json(up / "data/map_sids.json", map_sids)  # read by s6_build.corpus_map (stays local)
    for f in ("s4_annotate.py", "prompts.py", "s4_roles_eval.py", "uhem/job_roles.sh", "uhem/s4_roles.sbatch"):
        shutil.copy(HERE / f, up / "code" / Path(f).name)
    n_req = sum(len(role_windows(n_s[w["sid"]], w["lo"], w["hi"])) for w in windows)
    n_sent = sum(w["hi"] - w["lo"] for w in windows)
    by = {k: sum(prio[s] == k for s in win) for k in range(1, 6)}
    print(f"P(direct) threshold {thr}; rebuttal B speeches {len(best):,}")
    print(f"windows {len(windows):,} (by priority {by}); requests {n_req:,}; sentences to label {n_sent:,}")
    write_json(up / "data/roles_counts.json", {"windows": len(windows), "requests": n_req, "sentences": n_sent,
                                               "by_priority": by, "threshold": thr})


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["pilot", "full", "uhem", "roles"])
    ap.add_argument("--pairs", type=int, default=40000)
    args = ap.parse_args()
    {"pilot": cmd_pilot, "full": cmd_full, "uhem": cmd_uhem, "roles": cmd_roles}[args.mode](args)


if __name__ == "__main__":
    main()
