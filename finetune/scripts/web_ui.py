"""Temporary web UI (Gradio) for the fine-tuned model: turn-based debate chat (short answers), one-shot rebuttal,
free question, model switch, streaming. Outputs pass through the Step 2 anonymiser (scripts/output_filter.py).

Runs on this laptop's GPU; one request at a time. Access:
  default   http://localhost:7860 on this laptop only
  --lan     also reachable from the same network at http://<laptop-ip>:7860
  --share   temporary public https://....gradio.live link (up to 72 h, tunnels to this laptop); requires --auth
  --auth user:password   simple login (required with --share)

Usage (WSL): python scripts/web_ui.py [--lan] [--share --auth friend:somepassword]
"""
import unsloth  # noqa: F401  (before transformers/peft)
import argparse
import json
import sys
from pathlib import Path
from threading import Thread

sys.path.insert(0, str(Path(__file__).parent))
from chat_prompt import (CHAT_MAX_NEW, SYSTEM_PROMPT, chat_messages, cut_to_sentence, text_of,  # noqa: E402
                         trim_words)
from common import load_model  # noqa: E402
from output_filter import make_filter  # noqa: E402

ADAPTERS = {"v2 (gerçek cevaplarla eğitildi)": "outputs/adapter_v2", "v1": "outputs/adapter_best"}
BASE = "Orijinal model (Qwen3.5-9B, eğitimsiz)"
TOPICS = sorted(set(json.loads(Path("data/processed/v2/topics_tr.json").read_text(encoding="utf-8")).values()))
NOTICE = """
**Deneysel model.** Qwen3.5-9B, ParlaMint-TR meclis konuşmalarıyla (CC BY 4.0) bir milletvekili gibi tartışmak üzere
ince ayarlandı. **Gerçeklere dayanmaz:** rakamlar, tarihler ve alıntılar uydurulmuş olabilir. Eğitim verisi
anonimleştirildiği için gerçek parti ve kişi adları yerine `[PARTİ]`, `[KİŞİ]` görebilirsiniz; model hiçbir gerçek
parti veya kişi adına konuşmaz.

*Experimental model fine-tuned on Turkish parliamentary speeches. Not factual; names are anonymised.*
"""
EXAMPLES = [
    ["Eğitim", "Değerli milletvekilleri, merkezî sınav sistemi fırsat eşitliğinin en güçlü teminatıdır. Aynı soruları "
     "aynı sürede cevaplayan öğrenciler arasında kayırmacılığa yer yoktur. Sınavı kaldırmak, okul notlarını şişiren "
     "özel okullara kapıyı ardına kadar açmak demektir. Bu nedenle sınav sistemini korumalı, yalnızca soru kalitesini "
     "artırmalıyız."],
    ["Makro Ekonomi", "Asgari ücrete yapılacak yüksek bir artış enflasyonu körükler. İşveren artan maliyeti fiyatlara "
     "yansıtır, sonunda en çok dar gelirli vatandaşımız kaybeder. Kalıcı refah, ücret artışıyla değil verimlilik "
     "artışıyla sağlanır."],
    ["Enerji", "Enerji arz güvenliği için yeni kömür santralleri zorunludur. Rüzgâr ve güneş kesintilidir, sanayimiz "
     "kesintiye tahammül edemez. Yerli kömür hem dışa bağımlılığı azaltır hem istihdam yaratır."],
]
CHAT_EXAMPLES = ["Sınavı kaldırırsak özel okullar kazanır, fırsat eşitliği biter.",
                 "Asgari ücrete büyük zam enflasyonu körükler, en çok dar gelirli kaybeder.",
                 "Yeni kömür santralleri olmadan sanayimiz enerji kesintisi yaşar."]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lan", action="store_true", help="listen on all interfaces (same network)")
    ap.add_argument("--share", action="store_true", help="create a temporary public gradio.live link")
    ap.add_argument("--auth", help="user:password login")
    ap.add_argument("--port", type=int, default=7860)
    a = ap.parse_args()
    # Checked before the slow model load. A public link without a login lets anyone with the URL use the model.
    if a.share and not a.auth:
        ap.error("--share makes the demo public on the internet; add --auth user:password")
    if a.auth and ":" not in a.auth:
        ap.error("--auth must look like user:password")

    import gradio as gr
    import torch
    from peft import PeftModel
    from transformers import TextIteratorStreamer

    print("Loading the name filter (first time: builds data/processed/anonymiser.pkl, a few minutes)...", flush=True)
    name_filter = make_filter()
    print("Loading Qwen3.5-9B + adapters (1-2 min)...", flush=True)
    model, tok, cls = load_model("unsloth/Qwen3.5-9B")
    names = list(ADAPTERS)
    model = PeftModel.from_pretrained(model, ADAPTERS[names[0]], adapter_name="a0")
    for i, n in enumerate(names[1:], 1):
        model.load_adapter(ADAPTERS[n], adapter_name=f"a{i}")
    cls.for_inference(model)

    def generate(which, msgs, temperature, rep_penalty, max_new):
        prompt = tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True, enable_thinking=False)
        ids = tok(prompt, add_special_tokens=False, return_tensors="pt").to("cuda")
        streamer = TextIteratorStreamer(tok, skip_prompt=True, skip_special_tokens=True)
        kw = dict(**ids, max_new_tokens=int(max_new), do_sample=True, temperature=float(temperature), top_p=0.9,
                  repetition_penalty=float(rep_penalty), pad_token_id=tok.pad_token_id or tok.eos_token_id,
                  streamer=streamer)

        def run():
            with torch.no_grad():
                if which == BASE:
                    with model.disable_adapter():
                        model.generate(**kw)
                else:
                    model.set_adapter(f"a{names.index(which)}")
                    model.generate(**kw)

        Thread(target=run, daemon=True).start()
        out = ""
        for piece in streamer:
            out += piece
            yield name_filter(out)  # real party/speaker names -> [PARTİ]/[KİŞİ], as in the training data

    def rebut(which, topic, speech, temperature, rep_penalty, max_new):
        if not speech.strip():
            yield "Lütfen rakibin konuşmasını yazın."
            return
        user = (f"Konu: {topic}\n\nRakibin konuşması:\n{trim_words(speech.strip())}\n\n"
                "Görev: Karşı görüşü savun. Rakibin en güçlü iddialarına doğrudan yanıt ver.")
        yield from generate(which, [{"role": "system", "content": SYSTEM_PROMPT}, {"role": "user", "content": user}],
                            temperature, rep_penalty, max_new)

    def free(which, question, use_system, temperature, rep_penalty, max_new):
        if not question.strip():
            yield "Lütfen bir soru yazın."
            return
        msgs = ([{"role": "system", "content": SYSTEM_PROMPT}] if use_system else []) + \
               [{"role": "user", "content": question.strip()}]
        yield from generate(which, msgs, temperature, rep_penalty, max_new)

    def chat(message, history, which, topic, temperature, rep_penalty, max_new):
        message = text_of(message)
        if not message.strip():
            yield "Lütfen bir şey yazın."
            return
        past = [(h["role"], text_of(h["content"])) for h in history if h.get("role") in ("user", "assistant")]
        msgs = chat_messages(topic, past, message)
        out = ""
        for out in generate(which, msgs, temperature, rep_penalty, max_new):
            yield out
        yield cut_to_sentence(out)

    with gr.Blocks(title="Kürsü: meclis münazara modeli") as demo:
        gr.Markdown("# Kürsü: meclis münazara modeli")
        gr.Markdown(NOTICE)
        which = gr.Radio(names + [BASE], value=names[0], label="Model")
        with gr.Accordion("Ayarlar", open=False):
            temperature = gr.Slider(0.1, 1.2, value=0.7, step=0.05, label="Sıcaklık (temperature)")
            rep_penalty = gr.Slider(1.0, 1.3, value=1.1, step=0.01,
                                    label="Tekrar cezası (1.0 = kapalı; döngüleri önlemek için 1.1 önerilir)")
            max_new = gr.Slider(100, 900, value=600, step=50, label="En fazla token")
        with gr.Tab("Sohbet (tur tur)"):
            gr.Markdown("Bir iddia yazın; model kısa bir karşı cevap verir. Siz cevaplayın, tartışma aynı konuda sürsün.")
            chat_topic = gr.Dropdown(TOPICS, value="Genel" if "Genel" in TOPICS else TOPICS[0], label="Konu")
            chat_max = gr.Slider(60, 400, value=CHAT_MAX_NEW, step=20, label="En fazla token (kısa cevap)")
            gr.ChatInterface(chat, additional_inputs=[which, chat_topic, temperature, rep_penalty, chat_max],
                             examples=[[e] for e in CHAT_EXAMPLES], cache_examples=False)
        with gr.Tab("Karşı argüman"):
            topic = gr.Dropdown(TOPICS, value="Genel" if "Genel" in TOPICS else TOPICS[0], label="Konu")
            speech = gr.Textbox(lines=8, label="Rakibin konuşması", placeholder="Rakibin konuşmasını buraya yapıştırın…")
            btn = gr.Button("Cevap ver", variant="primary")
            out = gr.Textbox(lines=16, label="Cevap")
            gr.Examples(EXAMPLES, inputs=[topic, speech], label="Örnek konuşmalar")
            btn.click(rebut, [which, topic, speech, temperature, rep_penalty, max_new], out)
        with gr.Tab("Serbest soru"):
            question = gr.Textbox(lines=4, label="Soru veya istek")
            use_system = gr.Checkbox(value=True, label="Milletvekili rolü (sistem talimatı)")
            btn2 = gr.Button("Gönder", variant="primary")
            out2 = gr.Textbox(lines=14, label="Cevap")
            btn2.click(free, [which, question, use_system, temperature, rep_penalty, max_new], out2)
    demo.queue(default_concurrency_limit=1, max_size=8)
    auth = tuple(a.auth.split(":", 1)) if a.auth else None
    demo.launch(server_name="0.0.0.0" if a.lan else "127.0.0.1", server_port=a.port, share=a.share, auth=auth,
                show_error=True)


if __name__ == "__main__":
    main()
