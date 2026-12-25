"""v8 on UHeM h200q (vLLM 0.21, one engine): the base model's candidate replies for the training prompts, then every
judge item for every prompt. Runs in scripts/v8_uhem_job.sh; the inputs are built by scripts/v8_uhem_prep.py.

Same model and settings as the local scripts, so the results drop into the local v8 files:
  - model unsloth/Qwen3.5-9B at the local revision (bf16 here; the local scripts load it in 4-bit NF4);
  - candidates as scripts/v8_sample.py: 3 per prompt, temperature 0.9, top_p 0.95, repetition penalty 1.1, 360 tokens,
    thinking off; "ended" = stopped on its own (not cut at 360 tokens);
  - judge as scripts/yes_judge.py: one forward pass, thinking off, the probability of the positive answer word against
    the negative one at the first output position (top-20 log-probabilities, raw logits);
  - every variant of scripts/v6_judge.py (templates in data/judge_templates.json) on every prompt: all ordered pairs
    of candidates (pairwise variants) and every candidate (yes/no variant), so the calibration and the build can run
    locally afterwards without a GPU. Keys as scripts/v6_judge.items_for: "variant|prompt id|i|j", "variant|id|i".
Candidate order per prompt = scripts/v8_judge.load_all: the base samples, then the v7 samples (none for train2).

Inputs (data/): prompts_train.jsonl, prompts_val.jsonl, samples_base_val.json, samples_v7.json, judge_templates.json
Outputs (out/): samples_base_<split>.json, judge_scores.json (+ status lines on stdout). Resumable: both are reused.
Usage: python v8_uhem.py --model DIR [--gpu-mem 0.90] [--limit N]   (--limit: smoke test with N prompts per split)
"""
import argparse
import json
import math
import re
import time
from pathlib import Path

SEED = 3407
K_BASE, MAX_NEW = 3, 360
SAMPLING = dict(temperature=0.9, top_p=0.95, repetition_penalty=1.1)
ANSWERS = {"pair": (("A",), ("B",)), "point": (("yes", "Yes"), ("no", "No"))}
MAMBA_LIMIT = re.compile(r"exceeds available Mamba cache blocks \((\d+)\)")  # as scripts/v7/s4_annotate.py


def load_jsonl(p):
    return [json.loads(line) for line in open(p, encoding="utf-8")]


def save(p, obj):
    tmp = Path(str(p) + ".tmp")
    tmp.write_text(json.dumps(obj, ensure_ascii=False), encoding="utf-8")
    tmp.replace(p)


def opponent(row):
    u = row["messages"][1]["content"]
    return u.split("Rakibin konuşması:\n", 1)[1].rsplit("\n\nGörev:", 1)[0].strip()


def make_llm(model, gpu_mem):
    from vllm import LLM
    kw = dict(model=model, max_model_len=4096, gpu_memory_utilization=gpu_mem, enable_prefix_caching=True, seed=SEED,
              max_num_batched_tokens=32768, gdn_prefill_backend="triton", language_model_only=True)
    try:
        return LLM(**kw)
    except Exception as e:  # hybrid models: one Mamba state block per sequence; retry at the reported limit
        m = MAMBA_LIMIT.search(str(e))
        if not m:
            raise
        kw["max_num_seqs"] = int(m.group(1))
        print(f"max_num_seqs lowered to {kw['max_num_seqs']}", flush=True)
        return LLM(**kw)


def sample(llm, rows, path):
    from vllm import SamplingParams
    res = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    todo = [r for r in rows if len(res.get(r["id"], [])) < K_BASE]
    print(f"sample: {len(todo)} of {len(rows)} prompts to do", flush=True)
    if not todo:
        return res
    params = [SamplingParams(n=K_BASE, max_tokens=MAX_NEW, seed=SEED + i, **SAMPLING) for i in range(len(todo))]
    t = time.time()
    outs = llm.chat([r["messages"][:2] for r in todo], params, use_tqdm=False,
                    chat_template_kwargs={"enable_thinking": False})
    for r, o in zip(todo, outs):
        res[r["id"]] = [{"text": c.text.strip(), "n_tokens": len(c.token_ids), "ended": c.finish_reason == "stop"}
                        for c in o.outputs]
    save(path, res)
    xs = [s for r in todo for s in res[r["id"]]]
    print(f"sample: {len(todo)} prompts in {time.time() - t:.0f} s; {len(xs)} replies, ended "
          f"{sum(s['ended'] for s in xs)}, median tokens {sorted(s['n_tokens'] for s in xs)[len(xs) // 2]}", flush=True)
    return res


def judge_items(rows, cands, templates):
    items = []
    for r in rows:
        texts = [s["text"] for s in cands[r["id"]]]
        a = opponent(r)
        for v, (kind, tmpl) in templates.items():
            if kind == "pair":
                items += [(f"{v}|{r['id']}|{i}|{j}", kind, tmpl.format(a=a, x=texts[i], y=texts[j]))
                          for i in range(len(texts)) for j in range(len(texts)) if i != j]
            else:
                items += [(f"{v}|{r['id']}|{i}", kind, tmpl.format(a=a, r=texts[i])) for i in range(len(texts))]
    return items


def judge(llm, items, path, chunk=4000):
    from vllm import SamplingParams
    tok = llm.get_tokenizer()
    first = lambda w: tok(w, add_special_tokens=False)["input_ids"][0]  # noqa: E731
    ids = {k: ({first(w) for w in pos}, {first(w) for w in neg}) for k, (pos, neg) in ANSWERS.items()}
    scores = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    todo = [it for it in items if it[0] not in scores]
    print(f"judge: {len(todo)} of {len(items)} items to do", flush=True)
    params = SamplingParams(max_tokens=1, temperature=0.0, logprobs=20)
    t0, mass, low_mass = time.time(), 0.0, 0
    for k in range(0, len(todo), chunk):
        part = todo[k:k + chunk]
        outs = llm.chat([[{"role": "user", "content": p}] for _, _, p in part], params, use_tqdm=False,
                        chat_template_kwargs={"enable_thinking": False})
        for (key, kind, _), o in zip(part, outs):
            lp = o.outputs[0].logprobs[0]
            pos, neg = ids[kind]
            y = sum(math.exp(lp[t].logprob) for t in pos if t in lp)
            n = sum(math.exp(lp[t].logprob) for t in neg if t in lp)
            scores[key] = round(y / (y + n), 4) if y + n > 0 else 0.0
            mass += y + n
            low_mass += (y + n) < 0.5
        save(path, scores)
        done = k + len(part)
        print(f"judge: {done}/{len(todo)} in {time.time() - t0:.0f} s; answer mass {mass / done:.3f}, "
              f"items with mass < 0.5: {low_mass}", flush=True)
    return scores


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--data", default="data")
    ap.add_argument("--out", default="out")
    ap.add_argument("--gpu-mem", type=float, default=0.90)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--splits", default="train,val",
                    help="prompt files prompts_<split>.jsonl; 'val' uses the uploaded local base candidates, every other "
                         "split is sampled here (train2 = the second job's extra prompts, base candidates only)")
    a = ap.parse_args()
    D, O = Path(a.data), Path(a.out)
    O.mkdir(parents=True, exist_ok=True)
    splits = a.splits.split(",")
    rows = {s: load_jsonl(D / f"prompts_{s}.jsonl") for s in splits}
    if a.limit:
        rows = {s: v[:a.limit] for s, v in rows.items()}
    v7 = json.loads((D / "samples_v7.json").read_text(encoding="utf-8"))
    base_val = json.loads((D / "samples_base_val.json").read_text(encoding="utf-8")) if "val" in splits else {}
    templates = json.loads((D / "judge_templates.json").read_text(encoding="utf-8"))
    need_v7 = [r["id"] for s in ("train", "val") if s in rows for r in rows[s] if r["id"] not in v7]
    missing = need_v7 + [r["id"] for r in rows.get("val", []) if r["id"] not in base_val]
    assert not missing, f"inputs incomplete: {len(missing)} prompts without samples, e.g. {missing[:3]}"

    t0 = time.time()
    llm = make_llm(a.model, a.gpu_mem)
    print(f"engine ready in {time.time() - t0:.0f} s", flush=True)
    cands = {}
    for s in splits:
        base = base_val if s == "val" else sample(llm, rows[s], O / f"samples_base_{s}.json")
        for r in rows[s]:
            cands[r["id"]] = base[r["id"]] + v7.get(r["id"], [])
    items = judge_items([r for s in splits for r in rows[s]], cands, templates)
    judge(llm, items, O / "judge_scores.json")
    print(f"done in {time.time() - t0:.0f} s", flush=True)


if __name__ == "__main__":
    main()
