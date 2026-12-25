"""v7 S2: candidate (A, B) pairs, ranked by semantic alignment.

A candidate: A before B in the same sitting, B within the next PAIR_WINDOW kept (non-procedural) speeches, different
speakers, and at least one of: opposite Party_status, opposite slot (lehinde/aleyhinde), minister vs MP, a reply cue
at the start of B. Each speech is cut into sentence-aligned windows (<= WIN_WORDS words) and embedded. A pair's score
is the best cosine between any A window and any window in B's first B_HEAD_WORDS words (where replies are made).
The labelled v3 pairs showed that this score separates related pairs (yes + topic) from unrelated ones (AUC ~0.98)
but not real rebuttals from same-topic speeches (AUC ~0.53), so it is used only as a relatedness filter: a pair is
in the pool if its score reaches the threshold that keeps 95% of the labelled related pairs, and it is among the
TOP_PER_B related A's of its B. Which pool pairs go to the annotator is decided after the gold set (S3), from the
measured rebuttal rate per stratum (cue, distance, slot).

Modes (WSL venv, from the project root):
  python scripts/v7/s2_candidates.py select   # pick the embedding model on the 120 labelled v3 pairs
  python scripts/v7/s2_candidates.py embed --model BAAI/bge-m3
  python scripts/v7/s2_candidates.py pairs
Outputs: data/processed/v7/_work/{windows.parquet, emb.npy, pairs.parquet, s2_select.json}, reports/v7_s2_candidates.md
"""
import argparse
import re
import sys
import time
from collections import Counter
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from v7common import ATTRIBUTION, REPORTS, ROOT, WORK, load_build, md_table, write_json  # noqa: E402

b = load_build()
PAIR_WINDOW = 8
WIN_WORDS = 60
B_HEAD_WORDS = 300
TOP_PER_B = 2
RELATED_RECALL = 0.95
A_EXCERPT_WORDS = 220
MODELS = ["BAAI/bge-m3", "Qwen/Qwen3-Embedding-0.6B"]
OPPOSED_SLOTS = ({"oneri_lehinde", "oneri_aleyhinde"}, {"lehinde", "aleyhinde"})


def windows(sents, max_words=WIN_WORDS):
    """Greedy sentence-aligned windows: list of (start, end) sentence indices, end exclusive."""
    out, start, n = [], 0, 0
    for i, s in enumerate(sents):
        w = len(s.split())
        if n and n + w > max_words:
            out.append((start, i))
            start, n = i, 0
        n += w
    if start < len(sents):
        out.append((start, len(sents)))
    return out


def win_text(sents, s, e, cap=120):
    return " ".join(" ".join(sents[s:e]).split()[:cap])


def load_model(name):
    import torch
    from sentence_transformers import SentenceTransformer
    m = SentenceTransformer(name, device="cuda", model_kwargs={"torch_dtype": torch.float16})
    m.max_seq_length = 256
    return m


def encode(model, texts, bs=128):
    order = np.argsort([len(t) for t in texts])[::-1]  # long first: fewer padding steps, OOM shows early
    out = np.zeros((len(texts), model.get_sentence_embedding_dimension()), dtype=np.float16)
    t0, step = time.time(), bs * 20
    for i in range(0, len(order), step):
        idx = order[i:i + step]
        out[idx] = model.encode([texts[j] for j in idx], batch_size=bs, normalize_embeddings=True,
                                convert_to_numpy=True, show_progress_bar=False).astype(np.float16)
        done = min(len(order), i + step)
        if len(order) > step and (i // step) % 25 == 0:  # progress line, long texts first so the rate rises
            el = time.time() - t0
            print(f"  {done:,}/{len(order):,} windows, {el / 60:.1f} min, {done / el:.0f}/s", flush=True)
    return out


# ---------------------------------------------------------------- select
def v3_items():
    text = (ROOT / "reports/v3_labels.md").read_text(encoding="utf-8")
    items = []
    for block in text.split("## Item ")[1:]:
        a = re.search(r"^\*\*A:\*\* (.*)$", block, re.M)
        bb = re.search(r"^\*\*B:\*\* (.*)$", block, re.M)
        lab = re.search(r"^\*\*Label:\*\* (\w+)", block, re.M)
        if a and bb and lab:
            items.append((a.group(1), bb.group(1), lab.group(1)))
    return items


def pair_sim(ea, eb):
    return float((ea.astype(np.float32) @ eb.astype(np.float32).T).max())


def cmd_select(args):
    from sklearn.metrics import roc_auc_score
    items = v3_items()
    labels = Counter(l for _, _, l in items)
    print(f"v3 labelled pairs: {len(items)} {dict(labels)}")
    res = {}
    for name in MODELS:
        model = load_model(name)
        sims = []
        for a, bt, _ in items:
            sa = [s for s, _ in b.sentences(a)]
            sb = [s for s, _ in b.sentences(bt)]
            ta = [win_text(sa, s, e) for s, e in windows(sa)]
            tb = [win_text(sb, s, e) for s, e in windows(sb)]
            sims.append(pair_sim(encode(model, ta), encode(model, tb)))
        y = np.array([l for _, _, l in items])
        sims = np.array(sims)
        res[name] = {
            "auc_yes_vs_rest": round(roc_auc_score(y == "yes", sims), 3),
            "auc_related_vs_no": round(roc_auc_score(y != "no", sims), 3),
            "auc_yes_vs_topic": round(roc_auc_score(y[y != "no"] == "yes", sims[y != "no"]), 3),
            "mean_sim": {k: round(float(sims[y == k].mean()), 3) for k in labels},
            "_related_sims": sims[y != "no"].tolist(),
        }
        print(name, {k: v for k, v in res[name].items() if not k.startswith("_")})
        del model
        import torch
        torch.cuda.empty_cache()
    # S2's job is relatedness (the annotator decides responsiveness), so the related-vs-no AUC decides.
    best = max(res, key=lambda k: (res[k]["auc_related_vs_no"], res[k]["auc_yes_vs_rest"]))
    rel = np.sort(np.array(res[best].pop("_related_sims")))
    for k in res:
        res[k].pop("_related_sims", None)
    tau = float(rel[int((1 - RELATED_RECALL) * len(rel))])
    write_json(WORK / "s2_select.json", {"labels": dict(labels), "results": res, "chosen": best,
                                         "tau": round(tau, 4), "tau_recall": RELATED_RECALL})
    print("chosen:", best, "tau", round(tau, 4))


# ---------------------------------------------------------------- embed
def load_speeches():
    import pandas as pd
    df = pd.read_parquet(WORK / "speeches.parquet")
    df = df[df.proc == ""].sort_values(["text_id", "sit", "order"]).reset_index(drop=True)
    return df


def cmd_embed(args):
    import pandas as pd
    df = load_speeches()
    rows = []
    for i, r in enumerate(df.itertuples()):
        offset = 0
        for s, e in windows(list(r.sents)):
            rows.append((r.sid, s, e, offset, win_text(r.sents, s, e)))
            offset += len(" ".join(r.sents[s:e]).split())
    win = pd.DataFrame(rows, columns=["sid", "start", "end", "word_offset", "text"])
    print(f"embed: {len(df):,} speeches, {len(win):,} windows, model {args.model}")
    t = time.time()
    model = load_model(args.model)
    emb = encode(model, win.text.tolist(), bs=args.bs)
    np.save(WORK / "emb.npy", emb)
    win.drop(columns="text").to_parquet(WORK / "windows.parquet", index=False)
    import torch
    write_json(WORK / "s2_embed.json", {"model": args.model, "windows": len(win), "speeches": len(df),
                                       "seconds": round(time.time() - t), "dim": int(emb.shape[1]),
                                       "peak_vram_mib": int(torch.cuda.max_memory_allocated() / 2**20)})
    print(f"done in {time.time() - t:.0f}s, peak {torch.cuda.max_memory_allocated() / 2**30:.1f} GiB")


# ---------------------------------------------------------------- pairs
def excerpt_a(win_ranges, order, n_sents, sent_words):
    """A excerpt: the best window with one sentence of context each side, plus the next-best non-overlapping
    window while the total stays <= A_EXCERPT_WORDS. Returns sorted sentence indices."""
    chosen = set()
    for k, wi in enumerate(order):
        s, e = win_ranges[wi]
        add = set(range(max(0, s - 1), min(n_sents, e + 1))) if k == 0 else set(range(s, e))
        if chosen & add:
            continue
        if chosen and sum(sent_words[i] for i in chosen | add) > A_EXCERPT_WORDS:
            break
        chosen |= add
        if k >= 2:
            break
    return sorted(chosen)


def cmd_pairs(args):
    import pandas as pd
    df = load_speeches()
    win = pd.read_parquet(WORK / "windows.parquet")
    emb = np.load(WORK / "emb.npy").astype(np.float32)
    win["row"] = np.arange(len(win))
    by_sid = {sid: (g.row.to_numpy(), list(zip(g.start, g.end)), g.word_offset.to_numpy())
              for sid, g in win.groupby("sid", sort=False)}
    recs = []
    for (_, _), g in df.groupby(["text_id", "sit"], sort=False):
        rows = g.to_dict("records")
        for i, bsp in enumerate(rows):
            b_rows, b_ranges, b_off = by_sid[bsp["sid"]]
            head = b_off < B_HEAD_WORDS
            eb = emb[b_rows[head]]
            for dist, asp in enumerate(reversed(rows[max(0, i - PAIR_WINDOW):i]), start=1):
                if asp["speaker"] == bsp["speaker"]:
                    continue
                opp = asp["status"] != bsp["status"] and "-" not in (asp["status"], bsp["status"])
                slot_opp = {asp["slot"], bsp["slot"]} in OPPOSED_SLOTS
                mvm = asp["minister"] != bsp["minister"]
                cue = bool(bsp["cue_strong"] or bsp["cue_recent"])
                if not (opp or slot_opp or mvm or cue):
                    continue
                a_rows, a_ranges, _ = by_sid[asp["sid"]]
                sim = emb[a_rows] @ eb.T                       # [A windows, B head windows]
                best_a = sim.max(axis=1)
                order = np.argsort(-best_a)
                bi = int(sim[order[0]].argmax())
                sw = [len(s.split()) for s in asp["sents"]]
                recs.append({
                    "a_sid": asp["sid"], "b_sid": bsp["sid"], "date": bsp["date"], "dist": dist,
                    "opp": opp, "slot_opp": slot_opp, "mvm": mvm, "cue": cue,
                    "a_slot": asp["slot"], "b_slot": bsp["slot"], "a_words": asp["n_words"],
                    "b_words": bsp["n_words"], "sim": float(best_a[order[0]]),
                    "a_excerpt": excerpt_a(a_ranges, order, len(asp["sents"]), sw),
                    "b_best_win": list(np.array(b_ranges)[head][bi]),
                })
    pairs = pd.DataFrame(recs)
    print(f"candidates: {len(pairs):,}")
    import json
    thr = json.loads((WORK / "s2_select.json").read_text(encoding="utf-8"))["tau"]
    pairs["related"] = pairs.sim >= thr
    pairs["rank_in_b"] = pairs[pairs.related].groupby("b_sid")["sim"].rank(ascending=False, method="first")
    pairs["rank_in_b"] = pairs.rank_in_b.fillna(99).astype(int)
    pairs["keep"] = pairs.related & (pairs.rank_in_b <= TOP_PER_B)
    pairs.to_parquet(WORK / "pairs.parquet", index=False)
    print(f"pool: {pairs.keep.sum():,} (related: sim >= {thr:.3f}, top {TOP_PER_B} related A's per B)")
    write_report(pairs, thr)


def write_report(pairs, thr):
    import json
    sel = json.loads((WORK / "s2_select.json").read_text(encoding="utf-8"))
    emb = json.loads((WORK / "s2_embed.json").read_text(encoding="utf-8"))
    kept = pairs[pairs.keep]
    lines = ["# v7 S2: candidate pairs", "", ATTRIBUTION, "", "Generated by `scripts/v7/s2_candidates.py`.", "",
             "## Embedding model", "",
             f"Chosen on the 120 labelled v3 pairs (`reports/v3_labels.md`, labels {sel['labels']}). Score = best "
             "cosine between any A window and any B window.", "",
             md_table(["Model", "AUC yes vs rest", "AUC yes+topic vs no", "AUC yes vs topic", "Mean sim by label"],
                      [[m, r["auc_yes_vs_rest"], r["auc_related_vs_no"], r["auc_yes_vs_topic"], r["mean_sim"]]
                       for m, r in sel["results"].items()]), "",
             "Both models find related pairs (yes + topic vs no) almost perfectly but cannot tell a rebuttal from a "
             "same-topic speech (yes vs topic below 0.5: same-topic speeches are even more similar). So the score "
             "is only a relatedness filter, and the choice uses the related-vs-no AUC (the two models are within "
             "noise of each other on 120 items).", "",
             f"**Chosen: `{sel['chosen']}`**, relatedness threshold {sel['tau']} (keeps "
             f"{sel['tau_recall']:.0%} of the labelled related pairs). Embedded {emb['windows']:,} windows of {emb['speeches']:,} speeches "
             f"in {emb['seconds'] // 60} min, peak VRAM {emb['peak_vram_mib']:,} MiB.", "",
             "## Candidates", "",
             f"A before B in the same sitting, B within the next {PAIR_WINDOW} non-procedural kept speeches, "
             "different speakers, and at least one condition below. "
             f"Pool: score ≥ {thr:.3f} (related), and among the top {TOP_PER_B} related A's of its B. Which pool "
             "pairs the annotator reads is decided after the gold set, from the rebuttal rate per stratum.", "",
             md_table(["", "All candidates", "Pool"], [
                 ["Pairs", f"{len(pairs):,}", f"{len(kept):,}"],
                 ["Distinct B speeches", f"{pairs.b_sid.nunique():,}", f"{kept.b_sid.nunique():,}"],
                 ["Opposite party status", f"{pairs.opp.sum():,}", f"{kept.opp.sum():,}"],
                 ["Opposite slot (lehinde/aleyhinde)", f"{pairs.slot_opp.sum():,}", f"{kept.slot_opp.sum():,}"],
                 ["Minister vs MP", f"{pairs.mvm.sum():,}", f"{kept.mvm.sum():,}"],
                 ["Reply cue in B", f"{pairs.cue.sum():,}", f"{kept.cue.sum():,}"],
                 ["B directly after A (distance 1)", f"{(pairs.dist == 1).sum():,}", f"{(kept.dist == 1).sum():,}"],
             ]), "",
             "Score percentiles (all candidates): " + ", ".join(
                 f"p{int(q * 100)} {pairs.sim.quantile(q):.3f}" for q in (.1, .25, .5, .75, .9, .99)), "",
             "## Pool by B's slot", "",
             md_table(["B slot", "Pool", "Share of that slot's candidates"],
                      [[s, f"{n:,}", f"{n / (pairs.b_slot == s).sum():.0%}"]
                       for s, n in kept.b_slot.value_counts().items()]), "",
             "## Pool by year", "",
             md_table(["Year", "Pool"], [[y, f"{n:,}"] for y, n in
                                          kept.date.str[:4].value_counts().sort_index().items()]), ""]
    (REPORTS / "v7_s2_candidates.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("report: reports/v7_s2_candidates.md")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["select", "embed", "pairs"])
    ap.add_argument("--model", default=None)
    ap.add_argument("--bs", type=int, default=128)
    args = ap.parse_args()
    if args.mode == "embed" and not args.model:
        import json
        args.model = json.loads((WORK / "s2_select.json").read_text(encoding="utf-8"))["chosen"]
    {"select": cmd_select, "embed": cmd_embed, "pairs": cmd_pairs}[args.mode](args)


if __name__ == "__main__":
    main()
