"""v7 S4: annotate speeches and candidate pairs with an open-weight model in vLLM (runs on the H200 / rented GPU).

  python s4_annotate.py speech --model M --sids gold_speech_sids.json --out out/pilot_a
  python s4_annotate.py pair   --model M --pairs gold_pairs.json --out out/pilot_a
  python s4_annotate.py roles  --model M --sids gold_speech_sids.json --out out/roles/x/gold   # sentence roles only
  python s4_annotate.py plan   --model M --plan plan.json [--deadline EPOCH]   # several steps, one model load

A plan is a JSON list of steps, run in order with one vLLM instance:
  {"task": "pair", "pairs": "all_pairs.json", "out": "out/full"}
  {"task": "speech", "sids": "ids.json" | "all": true, "out": "out/full",
   "order_from_pairs": {"pairs": "all_pairs.json", "out": "out/full", "threshold": 0.6}}   # optional
  {"task": "roles", "sids": "ids.json" (whole speeches) | "windows": "windows.json", "out": "out/roles/full"}
A windows file is a JSON list of {"sid", "lo", "hi"} (sentences lo..hi-1 to label), in priority order. Roles requests
use the index-anchored form (prompts.roles_messages); their ids are "<sid>@<lo>-<hi>" (merged by prompts.merge_roles).
"order_from_pairs" annotates first the speeches of pairs with P(direct) >= threshold (highest first: A and B), then
every other non-procedural speech; the order is saved to <out>/speech_order.json and reused on resume.

Inputs (--data, default this folder): speeches.parquet (from S1), prompts.py. Speeches longer than prompts.CHUNK
sentences are sent as several requests "<sid>#<k>" (merged later by prompts.merge_speech). Pair files are JSON lists
of {"id", "a_sid", "b_sid", "a_idx", "b_idx"}. Each shard of SHARD requests is written to <out>/<task>_<k>.jsonl with
the raw JSON answer, parse status, token counts and, for pairs, P(relation) read from the log-probabilities where the
relation value starts. <out>/<task>_bench.json records wall time and tokens. Finished shards are skipped (resumable).
With --deadline, a shard is not started when it would end after the deadline (estimated from the shards so far).
Thinking is off (chat_template_kwargs enable_thinking=False); decoding is greedy and schema-constrained.
"""
import argparse
import json
import math
import os
import re
import sys
import time
from pathlib import Path

# No just-in-time CUDA compilation: on UHeM's H200 nodes nvcc (CUDA 13.4) gets gcc 8.5 as host compiler, which cannot
# build C++17/20 kernels (job 562849 failed in DeepGEMM's JIT). So: PyTorch sampler instead of FlashInfer's (decoding
# is greedy, no cost), no DeepGEMM / FlashInfer FP8 block GEMMs (vLLM falls back to precompiled CUTLASS kernels), and
# Triton for the Gated DeltaNet prefill (make_llm). Triton compiles with its own bundled ptxas.
os.environ.setdefault("VLLM_USE_FLASHINFER_SAMPLER", "0")
os.environ.setdefault("VLLM_USE_DEEP_GEMM", "0")
os.environ.setdefault("VLLM_BLOCKSCALE_FP8_GEMM_FLASHINFER", "0")

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import prompts as P  # noqa: E402

SHARD = 4000
RELATION_KEY = re.compile(r'"relation"\s*:\s*"?$')
MAMBA_LIMIT = re.compile(r"exceeds available Mamba cache blocks \((\d+)\)")


def load_speeches(data, sids=None):
    import pandas as pd
    df = pd.read_parquet(Path(data) / "speeches.parquet",
                         columns=["sid", "date", "chair_before", "sents", "proc", "n_words"])
    if sids is not None:
        df = df[df.sid.isin(set(sids))]
    return {r.sid: {"date": r.date, "chair": r.chair_before, "sents": list(r.sents), "proc": r.proc}
            for r in df.itertuples()}


def structured(schema, max_tokens, logprobs=None):
    """Greedy, schema-constrained (compact JSON is set on the engine: make_llm)."""
    from vllm import SamplingParams
    kw = dict(temperature=0.0, max_tokens=max_tokens, logprobs=logprobs)
    try:
        from vllm.sampling_params import StructuredOutputsParams
        return SamplingParams(structured_outputs=StructuredOutputsParams(json=schema), **kw)
    except ImportError:  # older vLLM
        from vllm.sampling_params import GuidedDecodingParams
        return SamplingParams(guided_decoding=GuidedDecodingParams(json=schema), **kw)


def relation_probs(out, tokenizer):
    """P(relation), read from the log-probs where the relation value starts ('{"relation": "<here>'). The opening
    quote can be its own token, so every position after '"relation":' is tried until one offers relation names."""
    if not out.logprobs:
        return None
    text = ""
    for tid, lp in zip(out.token_ids, out.logprobs):
        if RELATION_KEY.search(text):
            probs = {r: 0.0 for r in P.RELATIONS}
            for cand in lp.values():
                t = (cand.decoded_token or "").strip().lstrip('"').strip()
                if not t:
                    continue
                for r in P.RELATIONS:
                    if r.startswith(t) or t.startswith(r):
                        probs[r] += math.exp(cand.logprob)
                        break
            z = sum(probs.values())
            if z > 0:
                return {r: round(v / z, 4) for r, v in probs.items()}
        elif '"relation"' in text:
            return None  # passed the value without finding it
        text += tokenizer.decode([tid])
    return None


def read_shards(d, task):
    out = {}
    for p in sorted(Path(d).glob(f"{task}_0*.jsonl")):
        for line in open(p, encoding="utf-8"):
            r = json.loads(line)
            out[r["id"]] = r
    return out


def run(llm, reqs, out_dir, task, max_tokens, want_logprobs, deadline=None, shard=SHARD):
    """reqs: list of (id, messages, schema). Writes shards of `shard` requests (keep the size fixed across resumes),
    skipping finished ones. Returns (bench, complete)."""
    out_dir.mkdir(parents=True, exist_ok=True)
    tok = llm.get_tokenizer()
    bench = {"requests": 0, "prompt_tokens": 0, "output_tokens": 0, "seconds": 0.0, "parse_errors": 0,
             "length_cut": 0}
    bpath = out_dir / f"{task}_bench.json"
    if bpath.exists():
        bench = {**bench, **json.loads(bpath.read_text())}
    for k in range(0, len(reqs), shard):
        path = out_dir / f"{task}_{k // shard:04d}.jsonl"
        if path.exists():
            continue
        chunk = reqs[k:k + shard]
        if deadline and bench["requests"]:
            est = bench["seconds"] / bench["requests"] * len(chunk)
            if time.time() + est > deadline:
                print(f"{task}: deadline reached, stopping before shard {k // shard} "
                      f"({k:,} of {len(reqs):,} requests done or skipped)", flush=True)
                return bench, False
        params = [structured(schema, max_tokens(schema), 20 if want_logprobs else None) for _, _, schema in chunk]
        t = time.time()
        outs = llm.chat([m for _, m, _ in chunk], params, use_tqdm=False,
                        chat_template_kwargs={"enable_thinking": False})
        dt = time.time() - t
        tmp = path.with_suffix(".tmp")
        with open(tmp, "w", encoding="utf-8") as f:
            for (rid, _, _), o in zip(chunk, outs):
                c = o.outputs[0]
                rec = {"id": rid, "raw": c.text, "finish": c.finish_reason,
                       "prompt_tokens": len(o.prompt_token_ids), "output_tokens": len(c.token_ids)}
                try:
                    rec["ann"] = json.loads(c.text)
                except json.JSONDecodeError:
                    rec["ann"] = None
                    bench["parse_errors"] += 1
                bench["length_cut"] += c.finish_reason == "length"
                if want_logprobs:
                    rec["p_relation"] = relation_probs(c, tok)
                bench["prompt_tokens"] += rec["prompt_tokens"]
                bench["output_tokens"] += rec["output_tokens"]
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        tmp.rename(path)
        bench["requests"] += len(chunk)
        bench["seconds"] += dt
        bpath.write_text(json.dumps(bench, indent=1))
        print(f"{time.strftime('%H:%M:%S')} {task} shard {k // shard} ({min(k + shard, len(reqs)):,}/{len(reqs):,}): "
              f"{len(chunk)} in {dt:.0f}s ({bench['prompt_tokens'] / bench['seconds']:.0f} prompt tok/s, "
              f"{bench['output_tokens'] / bench['seconds']:.0f} out tok/s cumulative, "
              f"{bench['parse_errors']} parse errors)", flush=True)
    return bench, True


def speech_order(data, spec, all_ids):
    """Speeches of likely direct pairs first (by P(direct), A and B), then the rest in sid order."""
    out = Path(spec["out"])
    path = out / "speech_order.json"
    if path.exists():
        return json.loads(path.read_text())
    pairs = {p["id"]: p for p in json.loads(Path(spec["pairs"]).read_text())}
    ann = read_shards(out, "pair")
    scored = []
    for pid, r in ann.items():
        p = (r.get("p_relation") or {}).get("direct")
        if p is None and r.get("ann"):
            p = 1.0 if r["ann"].get("relation") == "direct" else 0.0
        if p is not None and p >= spec["threshold"] and pid in pairs:
            scored.append((p, pid))
    first, seen = [], set()
    allowed = set(all_ids)
    for _, pid in sorted(scored, reverse=True):
        for sid in (pairs[pid]["b_sid"], pairs[pid]["a_sid"]):
            if sid in allowed and sid not in seen:
                first.append(sid)
                seen.add(sid)
    order = first + [s for s in all_ids if s not in seen]
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(order))
    print(f"speech order: {len(first):,} speeches of {len(scored):,} pairs with P(direct) >= {spec['threshold']} "
          f"first, then {len(order) - len(first):,} others", flush=True)
    return order


def speech_reqs(data, spec):
    sp = load_speeches(data)
    if spec.get("sids"):
        ids = json.loads(Path(spec["sids"]).read_text())
    else:
        ids = sorted(s for s, v in sp.items() if not v["proc"])
        if spec.get("order_from_pairs"):
            ids = speech_order(data, spec["order_from_pairs"], ids)
    ids = [i for i in ids if i in sp][:spec.get("limit")]
    reqs = []
    for i in ids:
        chunks = P.speech_chunks(len(sp[i]["sents"]))
        for k, (lo, hi) in enumerate(chunks):
            rid = i if len(chunks) == 1 else f"{i}#{k}"
            reqs.append((rid, P.speech_messages(sp[i]["sents"], sp[i]["chair"], sp[i]["date"], lo, hi),
                         P.speech_schema(lo, hi)))
    return reqs


def speech_max_tokens(schema):
    """One letter per sentence plus room for the schema's maximum of 60 mentions (~50 tokens each), so a valid answer
    is never cut; unused budget costs nothing (the KV cache is paged)."""
    n = int(schema["properties"]["roles"]["pattern"].split("{")[1].split("}")[0])
    return 200 + n + 3200


def pair_reqs(data, spec):
    pairs = json.loads(Path(spec["pairs"]).read_text())[:spec.get("limit")]
    need = {p["a_sid"] for p in pairs} | {p["b_sid"] for p in pairs}
    sp = load_speeches(data, need)
    return [(p["id"], P.pair_messages(sp[p["a_sid"]]["sents"], p["a_idx"], sp[p["b_sid"]]["sents"], p["b_idx"]),
             P.pair_schema(p["a_idx"], p["b_idx"])) for p in pairs]


def roles_reqs(data, spec):
    if spec.get("windows"):
        wins = json.loads(Path(spec["windows"]).read_text())
        sp = load_speeches(data, {w["sid"] for w in wins})
        wins = [(w["sid"], w["lo"], w["hi"]) for w in wins if w["sid"] in sp]
    else:
        ids = json.loads(Path(spec["sids"]).read_text())
        sp = load_speeches(data, ids)
        wins = [(i, 0, len(sp[i]["sents"])) for i in ids if i in sp]
    reqs = []
    for sid, lo, hi in wins[:spec.get("limit")]:
        s = sp[sid]
        for a, z in P.role_windows(len(s["sents"]), lo, hi):
            reqs.append((P.roles_rid(sid, a, z), P.roles_messages(s["sents"], s["chair"], s["date"], a, z),
                         P.roles_schema(a, z)))
    return reqs


def roles_max_tokens(schema):
    """About 6 tokens per '"12":"A",' entry; 12 leaves room for any tokenisation."""
    return 30 + 12 * len(schema["properties"]["roles"]["required"])


def make_llm(args):
    from vllm import LLM
    # Compact JSON: pretty-printed answers spent ~20% of the output tokens on indentation in the local test, and free
    # whitespace lets a model loop on blank lines. vLLM 0.21 reads this from the engine config, not per request.
    # xgrammar pinned: the schemas were compile-tested with it ("auto" may switch backends per schema).
    # language_model_only: the Qwen3.5/3.6 checkpoints are multimodal; text-only skips the vision tower and its
    # encoder cache (vLLM reserved a 32k-token image budget in job 562849).
    kw = dict(model=args.model, max_model_len=args.max_model_len, gpu_memory_utilization=args.gpu_mem,
              tensor_parallel_size=args.tp, enable_prefix_caching=args.prefix_caching, seed=3407,
              structured_outputs_config={"backend": "xgrammar", "disable_any_whitespace": True},
              gdn_prefill_backend="triton", language_model_only=True)
    if args.max_num_seqs:
        kw["max_num_seqs"] = args.max_num_seqs
    if args.max_num_batched_tokens:
        kw["max_num_batched_tokens"] = args.max_num_batched_tokens
    try:
        return LLM(**kw)
    except Exception as e:  # hybrid models: one Mamba state block per sequence; retry at the reported limit
        m = MAMBA_LIMIT.search(str(e))
        if not m:
            raise
        kw["max_num_seqs"] = int(m.group(1))
        print(f"max_num_seqs lowered to the Mamba cache limit {kw['max_num_seqs']}", flush=True)
        return LLM(**kw)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("task", choices=["speech", "pair", "roles", "plan"])
    ap.add_argument("--model", required=True)
    ap.add_argument("--data", default=str(HERE))
    ap.add_argument("--out", help="output folder (speech / pair)")
    ap.add_argument("--sids", help="JSON list of speech ids (speech task)")
    ap.add_argument("--all", action="store_true", help="every non-procedural speech (speech task)")
    ap.add_argument("--pairs", help="JSON list of pairs (pair task)")
    ap.add_argument("--plan", help="JSON list of steps (plan task)")
    ap.add_argument("--limit", type=int)
    ap.add_argument("--deadline", type=float, help="epoch seconds: no shard is started that would end after it")
    ap.add_argument("--max-model-len", type=int, default=16384)
    ap.add_argument("--gpu-mem", type=float, default=0.92)
    ap.add_argument("--tp", type=int, default=1)
    ap.add_argument("--max-num-seqs", type=int, default=None,
                    help="concurrent sequences (default: vLLM's); hybrid models need one Mamba state block each")
    ap.add_argument("--max-num-batched-tokens", type=int, default=None,
                    help="tokens per scheduler step (default: vLLM's); larger helps this prefill-heavy workload")
    ap.add_argument("--prefix-caching", action="store_true",
                    help="experimental for hybrid models in vLLM 0.21; the prompts share almost no prefix")
    args = ap.parse_args()

    if args.task == "plan":
        steps = json.loads(Path(args.plan).read_text())
    elif args.task == "speech":
        steps = [{"task": "speech", "sids": args.sids, "all": args.all, "out": args.out, "limit": args.limit}]
    elif args.task == "roles":
        steps = [{"task": "roles", "sids": args.sids, "out": args.out, "limit": args.limit}]
    else:
        steps = [{"task": "pair", "pairs": args.pairs, "out": args.out, "limit": args.limit}]

    llm = make_llm(args)
    t0 = time.time()
    queue = list(steps)
    while queue:
        step = queue.pop(0)
        if step["task"] == "gate":
            queue = gate(step) + queue
            continue
        if step["task"] == "speech":
            reqs = speech_reqs(args.data, step)
            mt, lp = speech_max_tokens, False
        elif step["task"] == "roles":
            reqs = roles_reqs(args.data, step)
            mt, lp = roles_max_tokens, False
        else:
            reqs = pair_reqs(args.data, step)
            mt, lp = (lambda schema: 300), True
        print(f"{time.strftime('%H:%M:%S')} {step['task']} -> {step['out']}: {len(reqs):,} requests, "
              f"model {args.model}", flush=True)
        bench, complete = run(llm, reqs, Path(step["out"]), step["task"], mt, lp, args.deadline,
                              step.get("shard", SHARD))
        print(json.dumps(bench), flush=True)
        if not complete:
            print("stopped at the deadline; remaining steps skipped", flush=True)
            sys.exit(4)
    print(f"all steps done in {time.time() - t0:.0f}s", flush=True)


def gate(step):
    """Plan step {"task": "gate", "cmd": [args of s4_pilot_eval.py], "eval": "out/pilot_eval.json",
    "self": "pilot_A", "then": [steps; "$THR" is replaced by the chosen P(direct) threshold]}.
    Runs the gate while this model stays loaded. Exit 3: no eligible annotator. Exit 10: another model was chosen
    (the job script loads it). Otherwise returns the "then" steps, so the full pass needs no second model load."""
    import subprocess
    rc = subprocess.call([sys.executable, *step["cmd"]])
    if rc == 3:
        print("gate: no eligible annotator; stopping before the full pass", flush=True)
        sys.exit(3)
    if rc != 0:
        print(f"gate script failed (exit {rc})", flush=True)
        sys.exit(1)
    ev = json.loads(Path(step["eval"]).read_text(encoding="utf-8"))
    if ev["chosen_dir"] != step["self"]:
        print(f"gate chose {ev['chosen']} ({ev['chosen_dir']}), not this model ({step['self']}): stopping here",
              flush=True)
        sys.exit(10)
    print(f"gate chose this model ({ev['chosen']}), P(direct) threshold {ev['threshold']}, partial {ev['partial']}; "
          f"continuing without reloading", flush=True)
    return json.loads(json.dumps(step["then"]).replace('"$THR"', json.dumps(ev["threshold"])))


if __name__ == "__main__":
    main()
