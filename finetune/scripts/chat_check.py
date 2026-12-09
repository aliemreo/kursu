"""Turn-based chat check: does the model give short, to-the-point answers and keep debating over several turns?

Plays scripted debates (fixed user turns, fictional claims, no real parties or people) through the same prompts
as the web UI's chat tab (scripts/chat_prompt.py). Each model answers turn by turn and sees its own earlier
answers. Sampling as in the UI: temperature 0.7, top_p 0.9, repetition penalty 1.1, same seed per turn.
The token limit is set high (--max-new 400) so the natural answer length is visible (UI limit: chat_prompt.CHAT_MAX_NEW).

Reports words per answer, the share that ends on its own (end-of-turn token) and the share that would fit in the
UI limit, loops, distinct-2 and placeholder use. Results: outputs/chat_check_<tag>.json (resumable) and the
transcripts in reports/chat_check_<tag>.md.

Usage (WSL): python scripts/chat_check.py --models v2=outputs/adapter_v2 base= [--tag v2] [--max-new 400]
"""
import unsloth  # noqa: F401  (before transformers/peft)
import argparse
import importlib.util
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from chat_prompt import CHAT_MAX_NEW, chat_messages, cut_to_sentence  # noqa: E402
from common import SEED, load_model, save_json  # noqa: E402
from loop_check import loops  # noqa: E402

spec = importlib.util.spec_from_file_location("ev", str(Path(__file__).parent / "05_eval.py"))
ev = importlib.util.module_from_spec(spec)
sys.modules["ev"] = ev
spec.loader.exec_module(ev)

SAMPLING = dict(do_sample=True, temperature=0.7, top_p=0.9, repetition_penalty=1.1)
DEBATES = [
    ("Eğitim", ["Merkezî sınavı kaldırırsak özel okullar kazanır, fırsat eşitliği biter.",
                "Okul notları her okulda farklı verilir; tek ölçü sınavdır, başka adil yol yok.",
                "Dershane yasağı da işe yaramadı, aileler yine para harcıyor. Sınav kalmalı."]),
    ("Makro Ekonomi", ["Asgari ücrete büyük zam enflasyonu körükler, en çok dar gelirli kaybeder.",
                       "Verimlilik artmadan ücret artarsa işveren kayıt dışına kaçar.",
                       "Önce enflasyonu düşürmeliyiz; ücret artışı sonra gelir."]),
    ("Enerji", ["Yeni kömür santralleri olmadan sanayimiz enerji kesintisi yaşar.",
                "Rüzgâr ve güneş kesintilidir, depolama da çok pahalı.",
                "Yerli kömür dışa bağımlılığı azaltır, maden bölgelerinde istihdam yaratır."]),
    ("Sağlık", ["Kamu-özel iş birliğiyle kurulan büyük hastaneler sağlıkta devrimdir.",
                "Garanti ödemeleri bir maliyet değil, modern hizmetin bedelidir.",
                "Vatandaş artık her hizmete tek çatı altında ulaşıyor, memnuniyet arttı."]),
    ("Tarım", ["Gıda fiyatlarını düşürmenin en hızlı yolu ithalattır.",
               "Çiftçiye destek vermek yerine piyasayı serbest bırakmalıyız.",
               "Rekabet olursa yerli üretici de verimliliğini artırmak zorunda kalır."]),
    ("Çevre", ["Kalkınma için madencilik şarttır; maden bitince ağaçlandırma yapılır.",
               "İstihdam yaratmayan bir çevrecilik gençlere hiçbir şey vaat etmez.",
               "Çevre denetimleri yatırımcıyı kaçırıyor, izin süreçleri kısalmalı."]),
    ("Ulaşım", ["Köprü ve otoyollar için verilen geçiş garantileri ülkeye kazandırıyor.",
                "Bu yollar olmasa ticaret yavaşlar, lojistik maliyetleri artar.",
                "Kullanmayan vatandaş da dolaylı olarak bu yatırımlardan faydalanıyor."]),
    ("Hukuk ve Suç", ["Suçla mücadelede cezaları artırmak en etkili yoldur.",
                      "Caydırıcılık olmazsa suç oranları düşmez.",
                      "Cezaevi kapasitesini artırmak bir maliyet değil, güvenlik yatırımıdır."]),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--models", nargs="+", required=True, help="name=adapter_path pairs; empty path = base model")
    ap.add_argument("--tag", default="v2")
    ap.add_argument("--max-new", type=int, default=400)
    a = ap.parse_args()
    models = dict(x.split("=", 1) for x in a.models)
    out = Path(f"outputs/chat_check_{a.tag}.json")

    import torch
    from peft import PeftModel
    from transformers import set_seed

    res = json.loads(out.read_text(encoding="utf-8")) if out.exists() else {}
    model, tok, cls = load_model(ev.MODEL)
    adapters = {n: p for n, p in models.items() if p}
    for i, (n, p) in enumerate(adapters.items()):
        if i == 0:
            model = PeftModel.from_pretrained(model, p, adapter_name=n)
        else:
            model.load_adapter(p, adapter_name=n)
    cls.for_inference(model)

    def answer(name, msgs, seed):
        prompt = tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True, enable_thinking=False)
        ids = tok(prompt, add_special_tokens=False, return_tensors="pt").to("cuda")
        set_seed(seed)
        kw = dict(**ids, max_new_tokens=a.max_new, pad_token_id=tok.pad_token_id or tok.eos_token_id, **SAMPLING)
        with torch.no_grad():
            if name in adapters:
                model.set_adapter(name)
                o = model.generate(**kw)
            else:
                with model.disable_adapter():
                    o = model.generate(**kw)
        new = o[0, ids["input_ids"].shape[1]:]
        n = len(new)
        ended = n < a.max_new or new[-1].item() in (tok.eos_token_id, tok.pad_token_id)
        return tok.decode(new, skip_special_tokens=True).strip(), n, bool(ended)

    for name in models:
        for d, (topic, turns) in enumerate(DEBATES):
            key = f"{d}"
            if len(res.get(name, {}).get(key, [])) == len(turns):
                continue
            history, rows = [], []
            for t, user in enumerate(turns):
                t0 = time.time()
                text, n, ended = answer(name, chat_messages(topic, history, user), SEED + 100 * d + t)
                rows.append({"user": user, "text": text, "n_tokens": n, "ended": ended})
                history += [("user", user), ("assistant", cut_to_sentence(text))]  # what the UI keeps
                print(f"{name} debate {d + 1}/{len(DEBATES)} turn {t + 1}: {n} tokens, "
                      f"{'ended' if ended else 'cut'}, {time.time() - t0:.0f} s", flush=True)
            res.setdefault(name, {})[key] = rows
            save_json(out, res)

    from lingua import Language, LanguageDetectorBuilder
    det = LanguageDetectorBuilder.from_all_languages().build()
    lines = [f"# Chat check ({a.tag})", "",
             f"{len(DEBATES)} scripted debates × 3 user turns per model, prompts from `scripts/chat_prompt.py`, "
             f"temperature 0.7, top_p 0.9, repetition penalty 1.1, token limit {a.max_new} (UI: {CHAT_MAX_NEW}).", "",
             "| Model | Words (median) | Ends on its own | Fits UI limit | Looping | Distinct-2 | Placeholders | Turkish |",
             "|---|---|---|---|---|---|---|---|"]
    print(f"\n{'model':8s} {'words':>6s} {'ended':>7s} {'fits':>6s} {'loops':>6s} {'d2':>6s} {'placeh':>7s} {'tr':>6s}")
    for name in models:
        rows = [r for d in sorted(res[name], key=int) for r in res[name][d]]
        texts = [r["text"] for r in rows]
        words = sorted(len(t.split()) for t in texts)
        med = words[len(words) // 2]
        ended = sum(r["ended"] for r in rows)
        fits = sum(r["ended"] and r["n_tokens"] <= CHAT_MAX_NEW for r in rows)
        lp = sum(map(loops, texts))
        d2 = sum(map(ev.distinct2, texts)) / len(texts)
        ph = sum("[KİŞİ]" in t or "[PARTİ]" in t for t in texts)
        tr = ev.turkish_share(texts, det, Language)
        tr = tr if isinstance(tr, float) else tr[0]
        n = len(rows)
        print(f"{name:8s} {med:6d} {ended:4d}/{n} {fits:3d}/{n} {lp:3d}/{n} {d2:6.3f} {ph:4d}/{n} {tr:6.3f}")
        lines.append(f"| {name} | {med} | {ended}/{n} | {fits}/{n} | {lp}/{n} | {d2:.3f} | {ph}/{n} | {tr:.3f} |")
    lines += ["", "Ends on its own = stopped with the end-of-turn token before the limit. Fits UI limit = ended within "
              f"{CHAT_MAX_NEW} tokens. Looping = a 6-word phrase repeated 3+ times. Placeholders = `[KİŞİ]`/`[PARTİ]` "
              "in the answer.", "", "## Transcripts", ""]
    for d, (topic, _) in enumerate(DEBATES):
        lines.append(f"### {d + 1}. {topic}")
        for name in models:
            lines.append(f"\n**{name}**\n")
            for t, r in enumerate(res[name][str(d)]):
                lines.append(f"- *Kullanıcı {t + 1}:* {r['user']}")
                lines.append(f"  - *Model ({r['n_tokens']} token{'' if r['ended'] else ', kesildi'}):* "
                             + " ".join(r["text"].split()))
        lines.append("")
    Path(f"reports/chat_check_{a.tag}.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"transcripts: reports/chat_check_{a.tag}.md")


if __name__ == "__main__":
    main()
