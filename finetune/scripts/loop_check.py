"""Quick loop check before a full evaluation: do the adapters still fall into repetition loops?

Loads the 4-bit base once with every adapter given, generates the same N rebuttal prompts from a VALIDATION set
(never the test set) with the plan's sampling (temperature 0.7, top_p 0.9, no repetition penalty) and the same
seed per prompt, and reports distinct-2, the loop rate (a 6-word phrase repeated 3+ times), length and the share
of outputs that stop before the token limit. Results: outputs/loop_check.json (resumable).

Usage (WSL): python scripts/loop_check.py --adapters v1=outputs/adapter_best v2=outputs/adapter_v2
             [--val data/processed/v2/val.jsonl] [--n 10]
"""
import unsloth  # noqa: F401  (before transformers/peft)
import argparse
import importlib.util
import json
import sys
import time
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import SEED, ChatFormatter, load_jsonl, load_model, save_json  # noqa: E402

spec = importlib.util.spec_from_file_location("ev", str(Path(__file__).parent / "05_eval.py"))
ev = importlib.util.module_from_spec(spec)
sys.modules["ev"] = ev
spec.loader.exec_module(ev)

OUT = Path("outputs/loop_check.json")
MAX_NEW = 768
SAMPLING = dict(do_sample=True, temperature=0.7, top_p=0.9, repetition_penalty=1.0)


def loops(t, n=6, k=3):
    w = t.split()
    return any(v >= k for v in Counter(" ".join(w[j:j + n]) for j in range(len(w) - n + 1)).values())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--adapters", nargs="+", required=True, help="name=path pairs")
    ap.add_argument("--val", default="data/processed/v2/val.jsonl")
    ap.add_argument("--n", type=int, default=10)
    a = ap.parse_args()
    adapters = dict(x.split("=", 1) for x in a.adapters)

    import torch
    from peft import PeftModel
    from transformers import set_seed

    prompts = [r for r in load_jsonl(a.val) if r["task"] == "rebuttal"][:a.n]
    res = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {}
    model, tok, cls = load_model(ev.MODEL)
    names = list(adapters)
    model = PeftModel.from_pretrained(model, adapters[names[0]], adapter_name=names[0])
    for name in names[1:]:
        model.load_adapter(adapters[name], adapter_name=name)
    cls.for_inference(model)
    fmt = ChatFormatter(tok)
    for name in names:
        model.set_adapter(name)
        gens = res.setdefault(name, {})
        for i, r in enumerate(prompts):
            if r["id"] in gens:
                continue
            set_seed(SEED + i)
            ids = tok(fmt.prompt_text(r["messages"]), add_special_tokens=False, return_tensors="pt").to("cuda")
            t0 = time.time()
            with torch.no_grad():
                o = model.generate(**ids, max_new_tokens=MAX_NEW, pad_token_id=tok.pad_token_id or tok.eos_token_id,
                                   **SAMPLING)
            new = o[0, ids["input_ids"].shape[1]:]
            gens[r["id"]] = {"text": tok.decode(new, skip_special_tokens=True).strip(), "n_tokens": len(new)}
            save_json(OUT, res)
            print(f"{name} {len(gens)}/{len(prompts)}: {len(new)} tokens in {time.time() - t0:.0f} s", flush=True)

    print(f"\n=== loop check: {len(prompts)} validation rebuttal prompts, temperature 0.7, top_p 0.9, no penalty")
    print(f"{'adapter':10s} {'distinct-2':>10s} {'min':>6s} {'looping':>8s} {'words':>6s} {'finished':>9s}")
    for name in names:
        texts = [res[name][r["id"]]["text"] for r in prompts]
        d2 = [ev.distinct2(t) for t in texts]
        fin = sum(res[name][r["id"]]["n_tokens"] < MAX_NEW for r in prompts)
        print(f"{name:10s} {sum(d2) / len(d2):10.3f} {min(d2):6.3f} {sum(map(loops, texts)):5d}/{len(texts):<2d} "
              f"{sum(len(t.split()) for t in texts) / len(texts):6.0f} {fin:6d}/{len(texts)}")
    print("\n=== first 35 words, prompts 1-3")
    for name in names:
        for r in prompts[:3]:
            print(f"[{name}] {' '.join(res[name][r['id']]['text'].split()[:35])}")


if __name__ == "__main__":
    main()
