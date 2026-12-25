"""Ask the local Kursu v8 server (scripts/serve_v8.ps1) in the format v8 was trained and evaluated with.

  python scripts/ask_v8.py --topic "Eğitim" "<the opponent's speech>"   # rebuttal (system prompt + task, as Step 2.5)
  python scripts/ask_v8.py --free "Türkiye'nin başkenti neresidir?"        # plain question, no system prompt
  python scripts/ask_v8.py --check                                        # prompt format + loaded adapter

Sampling comes from the server defaults (the Step 5 settings); at most 768 new tokens. Standard library only.
Data note: the model was trained on ParlaMint-TR 5.0 (CC BY 4.0) derived data; it has no factual grounding.
"""
import argparse
import json
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from chat_prompt import SYSTEM_PROMPT, wrap  # noqa: E402


def call(port, path, body=None):
    req = urllib.request.Request(f"http://127.0.0.1:{port}{path}", data=None if body is None else json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=600) as r:
        return json.loads(r.read().decode("utf-8"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("text", nargs="?")
    ap.add_argument("--topic", default="Genel")
    ap.add_argument("--free", help="a plain question, without the debate system prompt")
    ap.add_argument("--check", action="store_true", help="show the rendered prompt and the loaded LoRA adapters")
    ap.add_argument("--port", type=int, default=8091)
    ap.add_argument("--seed", type=int, default=-1)
    a = ap.parse_args()
    if a.free:
        messages = [{"role": "user", "content": a.free}]
    elif a.text or a.check:
        messages = [{"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": wrap(a.topic, a.text or "Örnek konuşma.")}]
    else:
        ap.error("give the opponent's speech, --free QUESTION or --check")
    if a.check:
        print("adapters:", call(a.port, "/lora-adapters"))
        print("prompt:", repr(call(a.port, "/apply-template", {"messages": messages})["prompt"]))
        return
    out = call(a.port, "/v1/chat/completions", {"messages": messages, "max_tokens": 768, "seed": a.seed})
    print(out["choices"][0]["message"]["content"].strip())


if __name__ == "__main__":
    main()
