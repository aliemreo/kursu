"""v5 step 2: back-translation. For each judged passage (scripts/v5_passages.py, P >= MIN_P) the base model writes
the opponent text that the passage argues against; training then maps (opponent text -> real passage), so the
target answers its prompt by construction (reports/version_compare.md explains why v1-v4 did not).

Two forms, assigned per passage with a fixed seed so the training prompts cover both uses:
  claim  (CLAIM_SHARE): 1-2 sentences, like a chat turn in the web UI
  speech (the rest):    a 60-110-word excerpt of an opponent's speech, like the A/B test prompts
Instructions (Turkish): first name the passage's own view ("BÖLÜMÜN GÖRÜŞÜ:"), then write the opposing side ("RAKİP:")
as its supporter would, in formal parliamentary Turkish; no arguments, numbers, place names or facts from the passage,
no names of people or parties, no address to a minister. Only the RAKİP part becomes the training prompt.
Base model, thinking off, temperature 0.7, top_p 0.9, batched and left-padded (as scripts/v4_sample.py).
Results: outputs/v5_backtranslations.json {passage id: {"form", "view", "text", "raw", "n_tokens", "ended"}},
resumable ("text" = the RAKİP part, None if the format was not followed).

Usage (WSL): python scripts/v5_backtranslate.py [--n-train 5600] [--n-val 220] [--batch 10] [--limit N]
"""
import unsloth  # noqa: F401  (before transformers)
import argparse
import json
import random
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import SEED, load_model, save_json  # noqa: E402

POOL, SCORES = Path("outputs/v5_pool.json"), Path("outputs/v5_passage_scores.json")
OUT = Path("outputs/v5_backtranslations.json")
MIN_P = 0.8  # scripts/v5_passages.py
CLAIM_SHARE = 0.6
MAX_NEW = {"claim": 170, "speech": 340}
SAMPLING = dict(do_sample=True, temperature=0.7, top_p=0.9)
# Two-part answer: the base model first names the passage's own view, then writes the opposing side. In the smoke
# test without this step it sometimes restated the passage's own view (e.g. against a third party) instead of the
# view the passage argues against; training on such prompts would teach the model to agree with its opponent.
VIEW, RIVAL = "BÖLÜMÜN GÖRÜŞÜ:", "RAKİP:"
RULES = ("Kurallar: Rakip, bölümün görüşünün tersini savunmalı. Rakibin metnini bu görüşü savunan kişinin ağzından, "
         "resmî ve anlaşılır meclis Türkçesiyle yaz. Bölümdeki argümanları, rakamları, yer adlarını ve olguları "
         "kullanma. Kişi veya parti adı verme. Bakana hitap etme, soru sorma. Başka açıklama ekleme.")
TASK = {
    "claim": "rakip milletvekilinin kısa iddiasını 1-2 cümleyle (en fazla 40 kelime)",
    "speech": "rakip milletvekilinin konuşmasından 60-110 kelimelik bir bölüm (görüşünü 3-5 cümleyle gerekçelendirsin)",
}
INSTRUCTION = ("Aşağıda Türkiye Büyük Millet Meclisinde yapılmış bir konuşmadan bir bölüm var.\n"
               "1) Önce bu bölümün savunduğu görüşü tek cümleyle yaz. Satıra \"" + VIEW + "\" ile başla.\n"
               "2) Sonra bu görüşe karşı çıkan {task} yaz. Satıra \"" + RIVAL + "\" ile başla.\n\n"
               "{rules}\n\nBölüm:\n{p}")


def parse(text):
    """-> (passage view, rival text) or (None, None) if the answer does not follow the two-part format."""
    if RIVAL not in text:
        return None, None
    head, rival = text.split(RIVAL, 1)
    view = head.split(VIEW, 1)[1].strip() if VIEW in head else None
    rival = rival.strip().strip('"').strip()
    return view, (rival or None)


def selected(n_train, n_val):
    pool = json.loads(POOL.read_text(encoding="utf-8"))["passages"]
    scores = json.loads(SCORES.read_text(encoding="utf-8"))
    keep = [p for p in pool if scores.get(p["id"], 0) >= MIN_P]
    rng = random.Random(SEED)
    out = []
    for split, n in (("train", n_train), ("val", n_val)):
        ps = [p for p in keep if p["split"] == split]
        rng.shuffle(ps)
        out += ps[:n]
    for p in out:
        p["form"] = "claim" if random.Random(f"{SEED}|{p['id']}").random() < CLAIM_SHARE else "speech"
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n-train", type=int, default=5600)  # ~62% pass step 3 (smoke test) -> ~3,500
    ap.add_argument("--n-val", type=int, default=220)
    ap.add_argument("--batch", type=int, default=10)  # 12 peaked at 10.4 GB in the smoke test
    ap.add_argument("--limit", type=int, default=0, help="smoke test: stop after this many passages")
    a = ap.parse_args()

    import torch
    from transformers import set_seed

    rows = selected(a.n_train, a.n_val)
    res = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {}
    todo = [p for p in rows if p["id"] not in res]
    if a.limit:
        todo = todo[:a.limit]
    # one form per batch (same max_new_tokens), similar lengths together
    todo.sort(key=lambda p: (p["form"], len(p["text"])))
    print(f"{len(rows)} passages selected ({sum(p['split'] == 'train' for p in rows)} train), {len(todo)} to write",
          flush=True)

    model, tok, cls = load_model("unsloth/Qwen3.5-9B")
    cls.for_inference(model)
    tok.padding_side = "left"
    end_ids = {tok.eos_token_id, tok.pad_token_id}
    t0, done = time.time(), 0
    for form in ("claim", "speech"):
        part = [p for p in todo if p["form"] == form]
        for i in range(0, len(part), a.batch):
            batch = part[i:i + a.batch]
            texts = [tok.apply_chat_template(
                [{"role": "user", "content": INSTRUCTION.format(task=TASK[form], rules=RULES, p=p["text"])}],
                tokenize=False,
                add_generation_prompt=True, enable_thinking=False) for p in batch]
            enc = tok(texts, add_special_tokens=False, return_tensors="pt", padding=True).to("cuda")
            set_seed(SEED + done)
            with torch.no_grad():
                out = model.generate(**enc, max_new_tokens=MAX_NEW[form],
                                     pad_token_id=tok.pad_token_id or tok.eos_token_id, **SAMPLING)
            for p, seq in zip(batch, out[:, enc["input_ids"].shape[1]:]):
                ids = seq.tolist()
                n = next((k for k, t in enumerate(ids) if t in end_ids), len(ids))
                raw = tok.decode(ids[:n], skip_special_tokens=True).strip()
                view, rival = parse(raw)
                res[p["id"]] = {"form": form, "view": view, "text": rival, "raw": raw, "n_tokens": n,
                                "ended": n < len(ids)}
            done += len(batch)
            save_json(OUT, res)
            el = time.time() - t0
            print(f"{done}/{len(todo)} ({form}) in {el:.0f} s ({el / done:.2f} s/passage), "
                  f"peak {torch.cuda.max_memory_reserved() / 2**20:.0f} MiB", flush=True)
    print(f"done: {len(res)} written")


if __name__ == "__main__":
    main()
