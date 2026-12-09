"""Talk to the fine-tuned model (base Qwen3.5-9B + LoRA adapter) in the terminal.

Each message is answered on its own (single turn, as in training), with the training system prompt and
thinking off. Commands:
  /rebut     guided rebuttal: asks for a topic and the opponent's speech, builds the training prompt
  /base      switch the adapter off (base model) / back on (fine-tuned), to compare on the same input
  /again     answer the last input again (new sample)
  /temp 0.7  sampling temperature (default 0.7, top_p 0.9 as in the bake-off)
  /rep 1.1   repetition penalty (default 1.1 here to avoid loops; 1.0 = off, as in the Step 5 evaluation)
  /max 700   maximum new tokens
  /quit
Multi-line input: type <<< on its own line, paste the text, then >>> on its own line.

Usage (WSL): python scripts/chat.py [--adapter outputs/adapter_best] [--once "question"]
"""
import unsloth  # noqa: F401  (must load before transformers/peft so its patches apply)
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import ChatFormatter, load_model  # noqa: E402

SYSTEM_PROMPT = ("Sen bir meclis münazarasında konuşan bir milletvekilisin. Resmî ve anlaşılır Türkçe kullan, "
                 "iddialarını gerekçelendir, kişilere değil fikirlere yanıt ver.")


def read_input(prompt):
    first = input(prompt)
    if first.strip() != "<<<":
        return first
    lines = []
    while True:
        line = input()
        if line.strip() == ">>>":
            return "\n".join(lines)
        lines.append(line)


def rebut_prompt():
    topic = input("Konu (ör. Eğitim, Sağlık, Makro Ekonomi): ").strip() or "Genel"
    print("Rakibin konuşmasını yapıştırın; bitirince tek başına >>> yazın:")
    lines = []
    while True:
        line = input()
        if line.strip() == ">>>":
            break
        lines.append(line)
    return (f"Konu: {topic}\n\nRakibin konuşması:\n" + "\n".join(lines).strip() +
            "\n\nGörev: Karşı görüşü savun. Rakibin en güçlü iddialarına doğrudan yanıt ver.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--adapter", default="outputs/adapter_best")
    ap.add_argument("--once", help="answer one message and exit (for testing)")
    a = ap.parse_args()

    import torch
    from peft import PeftModel
    from transformers import TextStreamer

    print("Loading Qwen3.5-9B + adapter (1-2 min)...", flush=True)
    model, tok, cls = load_model("unsloth/Qwen3.5-9B")
    model = PeftModel.from_pretrained(model, a.adapter)
    cls.for_inference(model)
    fmt = ChatFormatter(tok)
    streamer = TextStreamer(tok, skip_prompt=True, skip_special_tokens=True)
    state = {"base": False, "temp": 0.7, "rep": 1.1, "max": 700, "last": None}

    def answer(user_text):
        msgs = [{"role": "system", "content": SYSTEM_PROMPT}, {"role": "user", "content": user_text}]
        ids = tok(fmt.prompt_text(msgs), add_special_tokens=False, return_tensors="pt").to("cuda")
        kw = dict(max_new_tokens=state["max"], do_sample=True, temperature=state["temp"], top_p=0.9,
                  repetition_penalty=state["rep"], pad_token_id=tok.pad_token_id or tok.eos_token_id,
                  streamer=streamer)
        label = "BASE" if state["base"] else "FINE-TUNED"
        print(f"\n[{label} | temp {state['temp']} | repetition penalty {state['rep']}]")
        with torch.no_grad():
            if state["base"]:
                with model.disable_adapter():
                    model.generate(**ids, **kw)
            else:
                model.generate(**ids, **kw)
        print()

    if a.once:
        answer(a.once)
        return
    print(__doc__.split("Usage")[0])
    while True:
        try:
            text = read_input(f"\n[{'base' if state['base'] else 'fine-tuned'}] > ")
        except (EOFError, KeyboardInterrupt):
            break
        cmd = text.strip()
        if not cmd:
            continue
        if cmd == "/quit":
            break
        if cmd == "/base":
            state["base"] = not state["base"]
            print("adapter OFF (base model)" if state["base"] else "adapter ON (fine-tuned)")
            continue
        if cmd.startswith("/temp"):
            state["temp"] = float(cmd.split()[1])
            continue
        if cmd.startswith("/rep"):
            state["rep"] = float(cmd.split()[1])
            continue
        if cmd.startswith("/max"):
            state["max"] = int(cmd.split()[1])
            continue
        if cmd == "/again":
            if state["last"]:
                answer(state["last"])
            continue
        if cmd == "/rebut":
            text = rebut_prompt()
        state["last"] = text
        try:
            answer(text)
        except KeyboardInterrupt:
            print("\n(stopped)")


if __name__ == "__main__":
    main()
