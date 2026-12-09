"""Shared helpers for steps 3-5: data loading, chat formatting with assistant-only masks, model loading,
GPU memory monitoring."""
import json
import os
import subprocess
import threading
import time
from pathlib import Path

CANDIDATES = {
    "qwen3.5-9b": "unsloth/Qwen3.5-9B",
    "gemma-4-12b": "unsloth/gemma-4-12b-it",
    "gemma-4-e4b": "unsloth/gemma-4-E4B-it",
}
# Gemma 4 E4B keeps 2.8 B per-layer embedding parameters (5.3 GiB in bf16) that 4-bit does not shrink. They are
# lookup tables, designed to live in host RAM; only looked-up rows cross to the GPU, so quality is unchanged.
# Unsloth's load planner only acts with offload_layers="auto"; it moves the spare embedding tables first and
# swaps decoder layers only if the rest still does not fit (the log line "offload_layers = 'auto': ..." says which).
LOAD_KWARGS = {"unsloth/gemma-4-E4B-it": {"offload_embedding": True, "offload_layers": "auto"}}
# Gemma 4 12B ships as one 22 GB file that torch cannot map within WSL's memory limit; scripts/reshard.py splits it
# into 4 GB shards with identical weights. Load from that local copy.
LOCAL_PATHS = {"unsloth/gemma-4-12b-it": os.path.expanduser("~/models/gemma-4-12b-it-sharded")}
LORA_TARGETS = ["q_proj", "k_proj", "v_proj", "o_proj", "gate_proj", "up_proj", "down_proj"]
SEED = 3407


def load_jsonl(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f]


class ChatFormatter:
    """Builds token ids as the model sees them at inference: generation prompt (thinking off) + answer + end of turn.

    Some templates (Gemma 4 12B) add an empty thought block to the generation prompt but not to a finished
    conversation, so the training sequence is built from the generation prompt, not from the full template.
    """

    def __init__(self, tok):
        self.tok = tok
        probe = [{"role": "system", "content": "S"}, {"role": "user", "content": "U"},
                 {"role": "assistant", "content": "ANSWER_SENTINEL"}]
        full = tok.apply_chat_template(probe, tokenize=False, enable_thinking=False)
        tail = full.split("ANSWER_SENTINEL", 1)[1]
        eos = tok.eos_token
        self.end = tail[:tail.index(eos) + len(eos)] if eos and eos in tail else tail

    def prompt_text(self, messages):
        return self.tok.apply_chat_template(messages[:2], tokenize=False, add_generation_prompt=True,
                                            enable_thinking=False)

    def encode(self, messages):
        """Return input_ids, completion_mask (answer + end token), score_mask (answer only), answer chars."""
        enc = lambda s: self.tok(s, add_special_tokens=False)["input_ids"]  # noqa: E731
        prompt_ids = enc(self.prompt_text(messages))
        answer = messages[2]["content"]
        answer_ids, end_ids = enc(answer), enc(self.end)
        ids = prompt_ids + answer_ids + end_ids
        completion = [0] * len(prompt_ids) + [1] * (len(answer_ids) + len(end_ids))
        score = [0] * len(prompt_ids) + [1] * len(answer_ids) + [0] * len(end_ids)
        return {"input_ids": ids, "completion_mask": completion, "score_mask": score, "n_chars": len(answer)}


def load_model(repo, max_seq_length=2048):
    """Load a 4-bit (NF4) base with Unsloth. Text-only models use FastLanguageModel; multimodal ones FastModel.
    Returns (model, text tokenizer, loader class)."""
    from unsloth import FastLanguageModel, FastModel
    errors = []
    for cls in (FastLanguageModel, FastModel):
        try:
            model, tok = cls.from_pretrained(LOCAL_PATHS.get(repo, repo), max_seq_length=max_seq_length,
                                             load_in_4bit=True, dtype=None, **LOAD_KWARGS.get(repo, {}))
            text_tok = getattr(tok, "tokenizer", tok)
            return model, text_tok, cls
        except Exception as e:  # noqa: BLE001  (try the other loader, report both if neither works)
            errors.append(f"{cls.__name__}: {type(e).__name__}: {e}")
    raise RuntimeError("could not load " + repo + "\n" + "\n".join(errors))


def add_lora(model, cls, r=16, alpha=32):
    kwargs = dict(r=r, lora_alpha=alpha, lora_dropout=0, bias="none", target_modules=LORA_TARGETS,
                  use_gradient_checkpointing="unsloth", random_state=SEED)
    if cls.__name__ == "FastModel":
        kwargs.update(finetune_vision_layers=False, finetune_language_layers=True,
                      finetune_attention_modules=True, finetune_mlp_modules=True)
    return cls.get_peft_model(model, **kwargs)


def gpu_used_mib():
    out = subprocess.run(["nvidia-smi", "--query-gpu=memory.used", "--format=csv,noheader,nounits"],
                         capture_output=True, text=True, check=True).stdout
    return int(out.strip().splitlines()[0])


class GpuMonitor:
    """Polls whole-GPU memory with nvidia-smi. `process_peak_mib` = peak minus the usage before this process
    touched the GPU (display etc.), so it is the memory this run needed."""

    def __init__(self, interval=0.5):
        self.interval, self.baseline = interval, gpu_used_mib()
        self.peak, self._stop = self.baseline, threading.Event()
        self._t = threading.Thread(target=self._run, daemon=True)

    def _run(self):
        while not self._stop.is_set():
            self.peak = max(self.peak, gpu_used_mib())
            time.sleep(self.interval)

    def __enter__(self):
        self._t.start()
        return self

    def __exit__(self, *a):
        self._stop.set()
        self._t.join()

    @property
    def process_peak_mib(self):
        return self.peak - self.baseline


def save_json(path, data):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
