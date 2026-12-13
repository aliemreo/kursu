"""Hybrid retrieval shared by Steps 4, 5 and app/: BM25 + dense (exact, in memory) -> RRF -> rerank.

GPU sharing (configs/rag.yaml `gpu:`): the fine-tuned 9B has priority. At load time the reranker and then the query
embedder go to the GPU only if they fit in the RAG budget; otherwise they run on the CPU. Dense vectors are always
searched on the CPU (~30 ms).
On this Windows/WSL machine the driver spills VRAM over-use into system RAM instead of raising out-of-memory
(14 GB allocated on the 12 GB card, 2 GB of it took 15 s to touch), so over-use shows up as a huge slowdown for every
GPU process, not as an error. Hence a pressure check before each query: if free VRAM falls below `safety_mib`, RAG's
GPU components move to the CPU, which also gives their memory back to the 9B. A real out-of-memory error (with the
driver's sysmem fallback turned off) is caught the same way.

  python scripts/retrieval.py "soru"            # top 10 for one query, with placement and timings
  python scripts/retrieval.py -i                # interactive: load once, then ask questions, set filters
  python scripts/retrieval.py --bench           # scenarios A (GPU free), B (9B simulated), C (CPU only)
  python scripts/retrieval.py --oom-test        # fill the GPU mid-run and check the CPU fallback
Prints headers and short samples only, never whole speeches.
"""
import argparse
import json
import logging
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, bm25_tokens, load_chunks, load_config  # noqa: E402

log = logging.getLogger("retrieval")
META = ["speech_id", "chunk_index", "date", "year", "speaker_name", "party", "party_status", "side", "minister",
        "topic", "topic_tr", "para_ids", "header", "text", "embed_text"]
# Columns of speeches.parquet that app/api.py serves (the whole-speech view); the serve bundle keeps only these.
SPEECH_META = ["speech_id", "date", "speaker_name", "party", "minister", "side", "topic", "topic_tr", "text",
               "para_ids", "n_paras"]
TEST_QUERIES = ["2016 asgari ücret artışı tartışması", "Hükümetin terörle mücadele politikası",
                "başkanlık sistemi anayasa değişikliği", "kadına yönelik şiddet İstanbul Sözleşmesi",
                "Suriyeli sığınmacılar göç politikası"]


# ---------------------------------------------------------------- device policy
def gpu_free_mib():
    """Whole-GPU free memory via NVML, ~2 ms (sees other processes, does not create a CUDA context). None = no GPU."""
    try:
        import pynvml
        pynvml.nvmlInit()
        return pynvml.nvmlDeviceGetMemoryInfo(pynvml.nvmlDeviceGetHandleByIndex(0)).free / 2**20
    except Exception:
        return None


def plan_devices(g, device="auto"):
    """Return ({component: "cuda"|"cpu"}, info). device = auto | cpu | gpu (gpu ignores the budget, for tests)."""
    order = g["placement_order"]
    if device in ("cpu", "gpu"):
        return {c: "cuda" if device == "gpu" else "cpu" for c in order}, {"mode": device}
    free = gpu_free_mib()
    if free is None:
        return {c: "cpu" for c in order}, {"mode": "auto", "gpu": False}
    budget = min(free - g["safety_mib"], g["max_total_mib"] - g["reserve_for_finetune_mib"]) - g["cuda_context_mib"]
    place, left = {}, budget
    for c in order:
        need = g["vram_mib"][c]
        place[c] = "cuda" if need <= left else "cpu"
        if place[c] == "cuda":
            left -= need
    return place, {"mode": "auto", "free_mib": round(free), "budget_mib": round(budget)}


# ---------------------------------------------------------------- retriever
class Retriever:
    def __init__(self, cfg=None, device="auto", stem=None, extra_stems=(), dense=True):
        """dense=False is BM25 only: no torch, no vectors and no models are loaded (no GPU, about 1.8 GB of RAM),
        and every search runs as mode="bm25" without the reranker. Used where no GPU is available (staging)."""
        self.cfg = cfg or load_config()
        r = self.cfg["retrieval"]
        self.dense = dense
        self.stem = stem or r["bm25_stem"]
        self.stemmer = None
        index = ROOT / self.cfg["paths"]["index"]
        self.meta = load_chunks(META if dense else [c for c in META if c != "embed_text"], self.cfg)
        self.bm25 = {}
        for s in dict.fromkeys([self.stem, *extra_stems]):  # extra stems: for comparisons (Step 4)
            self.load_bm25(s)
        if not dense:
            self.vectors = None
            self.place, self.place_info = {"embedder": "off", "reranker": "off"}, {"mode": "bm25"}
            self.fallbacks, self.models = [], {}
            return
        import torch
        torch.set_num_threads(r["cpu_threads"])
        shards = sorted((index / "dense" / "shards").glob("[0-9][0-9][0-9][0-9].npy"))
        self.vectors = np.concatenate([np.load(f) for f in shards]).astype(np.float32)
        assert len(self.vectors) == len(self.meta), "dense shards do not cover chunks.parquet; run 03_index.py dense"
        self.place, self.place_info = plan_devices(self.cfg["gpu"], device)
        self.fallbacks = []
        self.models = {"embedder": self._load("embedder"), "reranker": self._load("reranker")}

    def load_bm25(self, stem):
        import bm25s
        if stem == "snowball" and self.stemmer is None:
            import Stemmer
            self.stemmer = Stemmer.Stemmer("turkish")
        self.bm25[stem] = bm25s.BM25.load(str(ROOT / self.cfg["paths"]["index"] / f"bm25_{stem}"))

    def _load(self, name):
        import torch
        from sentence_transformers import CrossEncoder, SentenceTransformer
        dev = self.place[name]
        dtype = torch.float16 if dev == "cuda" else torch.float32
        ix = self.cfg["index"]
        if name == "embedder":
            m = SentenceTransformer(ix["dense"]["model"], device=dev, model_kwargs={"torch_dtype": dtype})
            m.max_seq_length = ix["dense"]["max_seq_length"]
        else:
            m = CrossEncoder(ix["reranker"], device=dev, model_kwargs={"torch_dtype": dtype})
        return m

    def _to_cpu(self, name, err):
        import torch
        self.fallbacks.append({"component": name, "error": str(err)[:120], "time": time.strftime("%H:%M:%S")})
        log.warning("%s in %s; moving it to the CPU", str(err)[:80], name)
        self.models[name] = None
        torch.cuda.empty_cache()
        self.place[name] = "cpu"
        self.models[name] = self._load(name)
        torch.cuda.empty_cache()

    def _run(self, name, fn):
        import torch
        try:
            return fn(self.models[name])
        except torch.OutOfMemoryError as e:
            if self.place[name] != "cuda":
                raise
            self._to_cpu(name, e)
            return fn(self.models[name])

    def check_pressure(self):
        """Move GPU components to the CPU when another process has filled the GPU (see module docstring)."""
        on_gpu = [n for n, d in self.place.items() if d == "cuda"]
        if not on_gpu:
            return
        free = gpu_free_mib()
        if free is not None and free < self.cfg["gpu"]["safety_mib"]:
            for name in on_gpu:
                self._to_cpu(name, f"VRAM pressure: {free:.0f} MiB free < safety {self.cfg['gpu']['safety_mib']}")

    def placement(self):
        return {"embedder": self.place["embedder"], "reranker": self.place["reranker"],
                "vectors": "cpu" if self.dense else "off",
                **self.place_info, "fallbacks": list(self.fallbacks)}

    def mask(self, date_from=None, date_to=None, topic=None, side=None):
        m = np.ones(len(self.meta), dtype=bool)
        if date_from:
            m &= (self.meta.date >= date_from).to_numpy()
        if date_to:
            m &= (self.meta.date <= date_to).to_numpy()
        if topic:
            m &= (self.meta.topic.eq(topic) | self.meta.topic_tr.eq(topic)).to_numpy()
        if side:
            m &= self.meta.side.eq(side).to_numpy()
        return m

    def search(self, query, k=10, rerank=True, rerank_top_n=None, rerank_max_length=None, mode="hybrid",
               stem=None, **filters):
        """Return (DataFrame of the top k chunks with ranks and scores, timings in ms).
        mode: hybrid (BM25 + dense, RRF) | bm25 | dense. stem: which loaded BM25 index (default: config)."""
        if not self.dense:
            mode, rerank = "bm25", False
        r = self.cfg["retrieval"]
        n_cand = r["candidates"]
        t = {}
        self.check_pressure()
        mask = self.mask(**filters) if filters else None

        stem = stem or self.stem
        dense = sparse = np.array([], dtype=int)
        t0 = time.perf_counter()
        if mode != "bm25":
            qv = self._run("embedder", lambda m: m.encode([query], normalize_embeddings=True, convert_to_numpy=True,
                                                          show_progress_bar=False)[0].astype(np.float32))
        t["embed"] = time.perf_counter() - t0

        t0 = time.perf_counter()
        if mode != "bm25":
            sims = self.vectors @ qv
            if mask is not None:
                sims[~mask] = -np.inf
            top = np.argpartition(-sims, n_cand)[:n_cand]
            dense = top[np.argsort(-sims[top])]
            dense = dense[np.isfinite(sims[dense])]
        t["dense"] = time.perf_counter() - t0

        t0 = time.perf_counter()
        toks = bm25_tokens(query, stem, self.stemmer) if mode != "dense" else []
        if toks:
            kw = {"weight_mask": mask.astype(np.float32)} if mask is not None else {}
            docs, scores = self.bm25[stem].retrieve([toks], k=n_cand, show_progress=False, **kw)
            sparse = docs[0][scores[0] > 0]
        t["bm25"] = time.perf_counter() - t0

        t0 = time.perf_counter()
        fused = {}
        for lst in (dense, sparse):
            for rank, i in enumerate(lst):
                fused[int(i)] = fused.get(int(i), 0.0) + 1.0 / (r["rrf_k"] + rank + 1)
        order = sorted(fused, key=fused.get, reverse=True)
        t["fuse"] = time.perf_counter() - t0

        t0 = time.perf_counter()
        rr_scores = {}
        if rerank and order:
            cfg_rr = r["rerank"]["gpu" if self.place["reranker"] == "cuda" else "cpu"]
            top_n = rerank_top_n or cfg_rr["top_n"]
            max_len = rerank_max_length or cfg_rr["max_length"]
            cand = order[:top_n]
            pairs = [(query, self.meta.embed_text.iat[i]) for i in cand]

            def score(m):
                m.max_length = max_len
                return m.predict(pairs, batch_size=16, show_progress_bar=False, convert_to_numpy=True)
            s = self._run("reranker", score)
            rr_scores = dict(zip(cand, map(float, s)))
            order = sorted(cand, key=rr_scores.get, reverse=True) + order[top_n:]
        t["rerank"] = time.perf_counter() - t0
        t["total"] = sum(t.values())

        idx = order[:k]
        dense_rank = {int(i): n + 1 for n, i in enumerate(dense)}
        sparse_rank = {int(i): n + 1 for n, i in enumerate(sparse)}
        out = self.meta.iloc[idx].drop(columns=["embed_text"], errors="ignore").copy()  # absent in bm25 mode
        out["chunk_id"] = self.meta.chunk_id.iloc[idx].to_numpy()
        out["dense_rank"] = [dense_rank.get(i) for i in idx]
        out["bm25_rank"] = [sparse_rank.get(i) for i in idx]
        out["rrf"] = [fused[i] for i in idx]
        out["rerank_score"] = [rr_scores.get(i) for i in idx]
        return out.reset_index(drop=True), {k_: round(v * 1000, 1) for k_, v in t.items()}

    def search_by_side(self, query, k=5, sides=("government", "opposition"), rerank=True, rerank_top_n=None,
                       rerank_max_length=None, stem=None, **filters):
        """Top k passages per side, at most one per speech: ({side: DataFrame}, timings in ms).

        The corpus leans to the opposition (71% of chunks), so the overall top k of search() often shows one side
        only. Here the query is embedded and scored once; each side then gets its own BM25 and dense candidate
        lists (the side as a mask), fused with RRF and cut to one passage per speech. The reranker scores the best
        top_n / len(sides) candidates of every side in one batch, so a query costs about as much as search().
        Passages after the reranked ones keep their fused order. The evaluated search() is unchanged; this
        method's quality next to it is in README.md (Step 4 note)."""
        r = self.cfg["retrieval"]
        n_cand = r["candidates"]
        stem = stem or self.stem
        t = {}
        self.check_pressure()
        base = self.mask(**filters) if filters else np.ones(len(self.meta), dtype=bool)
        side_col = self.meta.side.to_numpy()
        speech_col = self.meta.speech_id.to_numpy()

        sims = None
        t0 = time.perf_counter()
        if self.dense:
            qv = self._run("embedder", lambda m: m.encode([query], normalize_embeddings=True,
                                                          convert_to_numpy=True,
                                                          show_progress_bar=False)[0].astype(np.float32))
        t["embed"] = time.perf_counter() - t0
        t0 = time.perf_counter()
        if self.dense:
            sims = self.vectors @ qv
        else:
            rerank = False
        t["dense"] = time.perf_counter() - t0
        toks = bm25_tokens(query, stem, self.stemmer)

        fused, orders, t["bm25"], t["fuse"] = {}, {}, 0.0, 0.0
        for side in sides:
            mask = base & (side_col == side)
            t0 = time.perf_counter()
            dense = np.array([], dtype=int)
            n = min(n_cand, int(mask.sum()))
            if n and sims is not None:
                s = np.where(mask, sims, -np.inf)
                top = np.argpartition(-s, n - 1)[:n]
                dense = top[np.argsort(-s[top])]
            t["dense"] += time.perf_counter() - t0
            t0 = time.perf_counter()
            sparse = np.array([], dtype=int)
            if toks and n:
                docs, scores = self.bm25[stem].retrieve([toks], k=n_cand, show_progress=False,
                                                        weight_mask=mask.astype(np.float32))
                sparse = docs[0][scores[0] > 0]
            t["bm25"] += time.perf_counter() - t0
            t0 = time.perf_counter()
            for lst in (dense, sparse):
                for rank, i in enumerate(lst):
                    fused[int(i)] = fused.get(int(i), 0.0) + 1.0 / (r["rrf_k"] + rank + 1)
            seen, order = set(), []
            for i in sorted({int(i) for i in dense} | {int(i) for i in sparse}, key=fused.get, reverse=True):
                if speech_col[i] not in seen:  # best fused passage of each speech
                    seen.add(speech_col[i])
                    order.append(i)
            orders[side] = order
            t["fuse"] += time.perf_counter() - t0

        t0 = time.perf_counter()
        rr_scores = {}
        if rerank and any(orders.values()):
            cfg_rr = r["rerank"]["gpu" if self.place["reranker"] == "cuda" else "cpu"]
            per_side = max(1, (rerank_top_n or cfg_rr["top_n"]) // len(sides))
            max_len = rerank_max_length or cfg_rr["max_length"]
            cand = [i for side in sides for i in orders[side][:per_side]]
            pairs = [(query, self.meta.embed_text.iat[i]) for i in cand]

            def score(m):
                m.max_length = max_len
                return m.predict(pairs, batch_size=16, show_progress_bar=False, convert_to_numpy=True)
            rr_scores = dict(zip(cand, map(float, self._run("reranker", score))))
            for side in sides:
                head = sorted(orders[side][:per_side], key=rr_scores.get, reverse=True)
                orders[side] = head + orders[side][per_side:]
        t["rerank"] = time.perf_counter() - t0
        t["total"] = sum(t.values())

        out = {}
        for side in sides:
            idx = orders[side][:k]
            df = self.meta.iloc[idx].drop(columns=["embed_text"], errors="ignore").copy()
            df["chunk_id"] = self.meta.chunk_id.iloc[idx].to_numpy()
            df["rrf"] = [fused[i] for i in idx]
            df["rerank_score"] = [rr_scores.get(i) for i in idx]
            out[side] = df.reset_index(drop=True)
        return out, {k_: round(v * 1000, 1) for k_, v in t.items()}


# ---------------------------------------------------------------- benchmark
def torch_peak_mib():
    import torch
    return round(torch.cuda.max_memory_reserved() / 2**20) if torch.cuda.is_initialized() else 0


def hold_vram(mib):
    """Start a process that holds `mib` of VRAM (simulates the fine-tuned model). Returns the Popen once ready."""
    code = ("import torch, time, sys; x = torch.empty(int(%d * 2**20), dtype=torch.uint8, device='cuda'); "
            "x.fill_(1); print('ready', flush=True); time.sleep(1800)" % mib)
    p = subprocess.Popen([sys.executable, "-I", "-c", code], stdout=subprocess.PIPE, text=True)
    assert p.stdout.readline().strip() == "ready", "VRAM holder failed to start"
    return p


def run_queries(ret, **kw):
    ret.search(TEST_QUERIES[0], **kw)  # warm-up
    times, tops = [], []
    for q in TEST_QUERIES:
        res, t = ret.search(q, **kw)
        times.append(t)
        tops.append(res.chunk_id.tolist())
    stages = times[0].keys()
    summary = {s: {"p50": round(float(np.median([t[s] for t in times])), 1),
                   "p95": round(float(np.percentile([t[s] for t in times], 95)), 1)} for s in stages}
    return summary, tops


def scenario(name, device, holder_mib=0, variants=None):
    import gc
    import torch
    gc.collect()  # free the previous scenario's models before reading free VRAM
    if torch.cuda.is_initialized():
        torch.cuda.empty_cache()
        torch.cuda.reset_peak_memory_stats()
    holder = hold_vram(holder_mib) if holder_mib else None
    try:
        free_before = gpu_free_mib()
        ret = Retriever(device=device)
        res = {"scenario": name, "free_before_mib": round(free_before) if free_before else None,
               "placement": ret.placement()}
        res["latency_ms"], tops = run_queries(ret)
        res["torch_peak_reserved_mib"] = torch_peak_mib()
        res["gpu_free_after_mib"] = round(gpu_free_mib() or 0)
        if variants:
            res["variants"] = {}
            for top_n, max_len in variants:
                lat, vt = run_queries(ret, rerank_top_n=top_n, rerank_max_length=max_len)
                res["variants"][f"top{top_n}_len{max_len}"] = {"rerank": lat["rerank"], "total": lat["total"],
                                                               "tops": vt}
        if holder:
            res["holder_alive"] = holder.poll() is None
        res["tops"] = tops
        return res
    finally:
        if holder:
            holder.terminate()
            holder.wait()
        torch.cuda.empty_cache()


def component_vram():
    """Measure each component's GPU need on its own (torch reserved after load + one query batch)."""
    import torch
    cfg = load_config()
    out = {}
    for name in ("embedder", "reranker"):
        torch.cuda.empty_cache()
        torch.cuda.reset_peak_memory_stats()
        r = Retriever.__new__(Retriever)
        r.cfg, r.place = cfg, {name: "cuda"}
        m = r._load(name)
        if name == "embedder":
            m.encode(TEST_QUERIES, normalize_embeddings=True)
        else:
            m.max_length = 512
            m.predict([(TEST_QUERIES[0], "kelime " * 600)] * 50, batch_size=16, show_progress_bar=False)
        torch.cuda.synchronize()
        out[name] = round(torch.cuda.max_memory_reserved() / 2**20)
        del m
        torch.cuda.empty_cache()
    return out


def bench(which):
    res = {}
    if "vram" in which:
        res["component_vram_mib"] = component_vram()
        print("component VRAM (torch reserved, MiB):", res["component_vram_mib"], flush=True)
    g = load_config()["gpu"]
    if "A" in which:
        res["A"] = scenario("A: GPU free", "auto")
    if "B" in which:
        res["B"] = scenario("B: 9B simulated", "auto", holder_mib=g["reserve_for_finetune_mib"])
    if "C" in which:
        res["C"] = scenario("C: CPU only", "cpu", variants=[(50, 512), (50, 256), (20, 512), (20, 256), (10, 256)])
    if "A" in res and "C" in res:
        ref = res["A"]["tops"]
        same = res["C"]["variants"]["top50_len512"]["tops"]
        res["A_vs_C_same_settings_top10_overlap"] = [len(set(a) & set(b)) for a, b in zip(ref, same)]
    for key in ("A", "B", "C"):
        if key in res:
            r = {k: v for k, v in res[key].items() if k != "tops"}
            for v in r.get("variants", {}).values():
                v.pop("tops", None)
            print(json.dumps(r, ensure_ascii=False), flush=True)
    if "A_vs_C_same_settings_top10_overlap" in res:
        print("A vs C (top50/512) top-10 overlap per query:", res["A_vs_C_same_settings_top10_overlap"])
    out = ROOT / "reports" / "03_retrieval_bench.json"
    out.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")


def oom_test():
    """Load everything on the GPU, then let another process take almost all free VRAM, then query: the pressure check
    must move both components to the CPU before the query runs, and the holder (the "9B") must survive."""
    import torch
    ret = Retriever(device="gpu")
    ret.search(TEST_QUERIES[0])
    torch.cuda.empty_cache()  # give back cached activation memory, so the next query must allocate anew
    free = gpu_free_mib()
    holder = hold_vram(int(free - 16))  # a query's activations fit in ~300 MiB, so leave almost nothing
    try:
        print("GPU free after holder:", round(gpu_free_mib()), "MiB", flush=True)
        res, t = ret.search(TEST_QUERIES[1])
        print("query ok, timings ms:", t)
        print("placement:", json.dumps(ret.placement(), ensure_ascii=False))
        print("holder alive:", holder.poll() is None)
        print("GPU free after fallback:", round(gpu_free_mib()), "MiB")
    finally:
        holder.terminate()
        holder.wait()


HELP = """Soru yazın ve Enter'a basın. Komutlar:
  /from 2016-01-01   /to 2016-12-31     tarih aralığı
  /side government | opposition | other
  /topic Çalışma     (Türkçe veya İngilizce CAP konusu)
  /k 10              sonuç sayısı
  /norerank          yeniden sıralamayı aç/kapat
  /show 3            3. sonucun parçasını (chunk) tam göster
  /filters  /clear   filtreleri göster / temizle
  /where             modellerin GPU/CPU yerleşimi
  /quit"""


def interactive(ret):
    filters, k, rerank, last = {}, 10, True, None
    print(HELP)
    while True:
        try:
            line = input("\nsoru> ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if not line:
            continue
        cmd, _, arg = line.partition(" ")
        arg = arg.strip()
        if cmd == "/quit":
            break
        elif cmd in ("/from", "/to", "/side", "/topic"):
            key = {"/from": "date_from", "/to": "date_to", "/side": "side", "/topic": "topic"}[cmd]
            if arg:
                filters[key] = arg
            else:
                filters.pop(key, None)
            print("filtreler:", filters or "yok")
        elif cmd == "/k" and arg.isdigit():
            k = int(arg)
        elif cmd == "/norerank":
            rerank = not rerank
            print("yeniden sıralama:", "açık" if rerank else "kapalı")
        elif cmd == "/filters":
            print("filtreler:", filters or "yok", "| k:", k, "| rerank:", rerank)
        elif cmd == "/clear":
            filters = {}
            print("filtreler temizlendi")
        elif cmd == "/where":
            print(json.dumps(ret.placement(), ensure_ascii=False))
        elif cmd == "/show" and arg.isdigit() and last is not None and 1 <= int(arg) <= len(last):
            r = last.iloc[int(arg) - 1]
            print(f"\n[{r.speaker_name}, {r.party}, {r.date}, {r.speech_id}] paragraflar: {', '.join(r.para_ids)}\n")
            print(r.text)
        elif cmd.startswith("/"):
            print(HELP)
        else:
            last, t = ret.search(line, k=k, rerank=rerank, **filters)
            if last.empty:
                print("Sonuç yok (filtreleri kontrol edin).")
                continue
            sides = last.side.value_counts().to_dict()
            print(f"{t['total']:.0f} ms | taraf dağılımı: {sides}")
            for n, r in enumerate(last.itertuples(), 1):
                score = f"{r.rerank_score:.3f}" if r.rerank_score is not None else f"rrf {r.rrf:.4f}"
                print(f"{n:>2}. {score} | {r.date} · {r.speaker_name} ({r.party}, {r.side}) · {r.topic_tr} | "
                      f"{r.chunk_id}\n    \"{r.text[:160]}…\"")


def main():
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s")
    ap = argparse.ArgumentParser()
    ap.add_argument("query", nargs="?")
    ap.add_argument("-i", "--interactive", action="store_true", help="load once, then ask questions in a loop")
    ap.add_argument("--device", default="auto", choices=["auto", "cpu", "gpu"])
    ap.add_argument("--bench", nargs="?", const="vram,A,B,C", help="comma list of vram,A,B,C")
    ap.add_argument("--oom-test", action="store_true")
    a = ap.parse_args()
    if a.bench:
        bench(a.bench.split(","))
    elif a.oom_test:
        oom_test()
    elif a.interactive:
        for name in ("httpx", "httpx2", "huggingface_hub", "sentence_transformers"):
            logging.getLogger(name).setLevel(logging.ERROR)
        print("Modeller yükleniyor (15-20 sn)...", flush=True)
        interactive(Retriever(device=a.device))
    else:
        ret = Retriever(device=a.device)
        res, t = ret.search(a.query or TEST_QUERIES[0])
        print("placement:", ret.placement())
        print("timings ms:", t)
        for row in res.itertuples():
            print(f"{row.rerank_score if row.rerank_score is not None else row.rrf:.3f} | {row.header} | "
                  f"{row.text[:70]!r}")


if __name__ == "__main__":
    main()
