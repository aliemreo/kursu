"""Step 5 follow-up: do decoding settings remove the fine-tuned model's repetition loops?

Fine-tuned model only, the first 10 evaluation rebuttal prompts with the same seeds as 05_eval.py. Reference =
the existing outputs (temperature 0.7, top_p 0.9, no penalty) from outputs/eval/results.json. Variants:
  a  repetition_penalty 1.1 (temperature 0.7, top_p 0.9)
  b  temperature 1.0, top_p 0.9
  c  no_repeat_ngram_size 8 tokens (~3-4 Turkish words; temperature 0.7, top_p 0.9)
Writes outputs/eval/decoding_test.json and prints metrics plus the first words of each output.
"""
import unsloth  # noqa: F401
import importlib.util
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
spec = importlib.util.spec_from_file_location("ev", "scripts/05_eval.py")
ev = importlib.util.module_from_spec(spec)
sys.modules["ev"] = ev
spec.loader.exec_module(ev)
from common import SEED, ChatFormatter, load_jsonl, load_model, save_json  # noqa: E402

N = 10
OUT = Path("outputs/eval/decoding_test.json")
BASE = dict(do_sample=True, top_p=0.9)
VARIANTS = {
    "a_rep1.1": dict(BASE, temperature=0.7, repetition_penalty=1.1),
    "b_temp1.0": dict(BASE, temperature=1.0),
    "c_norepeat8": dict(BASE, temperature=0.7, no_repeat_ngram_size=8),
}


def loops(t, n=6, k=3):
    w = t.split()
    from collections import Counter
    c = Counter(" ".join(w[j:j + n]) for j in range(len(w) - n + 1))
    return any(v >= k for v in c.values())


def report(name, texts):
    d2 = [ev.distinct2(t) for t in texts]
    print(f"{name:14s} distinct-2 mean {sum(d2) / len(d2):.3f} min {min(d2):.3f} | looping {sum(map(loops, texts))}/"
          f"{len(texts)} | avg words {sum(len(t.split()) for t in texts) / len(texts):.0f}", flush=True)


def main():
    import torch
    from peft import PeftModel
    from transformers import set_seed

    res = json.loads(Path(ev.RESULTS).read_text(encoding="utf-8"))
    out = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {}
    test = load_jsonl(ev.TEST)
    prompts = [r for r in test if r["task"] == "rebuttal"][:N]
    ref = [res["rebuttals_fine-tuned"][r["id"]]["text"] for r in prompts]

    model, tok, cls = load_model(ev.MODEL)
    model = PeftModel.from_pretrained(model, ev.ADAPTER)
    cls.for_inference(model)
    fmt = ChatFormatter(tok)
    for name, kw in VARIANTS.items():
        gens = out.setdefault(name, {})
        for i, r in enumerate(prompts):
            if r["id"] in gens:
                continue
            set_seed(SEED + i)
            ids = tok(fmt.prompt_text(r["messages"]), add_special_tokens=False, return_tensors="pt").to("cuda")
            t0 = time.time()
            with torch.no_grad():
                o = model.generate(**ids, max_new_tokens=ev.MAX_NEW, pad_token_id=tok.pad_token_id or tok.eos_token_id,
                                   **kw)
            new = o[0, ids["input_ids"].shape[1]:]
            gens[r["id"]] = {"text": tok.decode(new, skip_special_tokens=True).strip(), "n_tokens": len(new)}
            save_json(OUT, out)
            print(f"{name} {len(gens)}/{N}: {len(new)} tokens in {time.time() - t0:.0f} s", flush=True)

    print("\n=== results (fine-tuned, 10 prompts)")
    report("reference", ref)
    for name in VARIANTS:
        report(name, [out[name][r["id"]]["text"] for r in prompts])
    print("\n=== first 30 words of prompt 1-3 per variant")
    for name in ["reference"] + list(VARIANTS):
        texts = ref if name == "reference" else [out[name][r["id"]]["text"] for r in prompts]
        for t in texts[:3]:
            print(f"[{name}] {' '.join(t.split()[:30])}")


if __name__ == "__main__":
    main()
