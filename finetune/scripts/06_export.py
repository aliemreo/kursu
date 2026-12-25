"""Step 6: export a LoRA adapter for local serving with llama.cpp (base GGUF + LoRA GGUF), optionally a merged 16-bit copy.

Why the adapter stays separate (measured 2026-11-16, v8): the DPO update is tiny (mean |delta| ~1.7e-5 on weights of
~0.01). Merged into the weights, it survives bf16 (cosine 0.78 with the true delta) but not 8-bit (0.34) or 4-bit
block quantisation (0.08: the rounding noise is ~14x the update), so a merged q4_K_M file behaves like the base model.
So the served model is the quantised BASE model plus the LoRA applied at runtime in 16-bit, which is how the model
was trained and evaluated (4-bit base + LoRA).

Phases (WSL, ~/venvs/kursu):
  base-gguf llama.cpp's convert_hf_to_gguf.py (pinned commit LLAMA_CPP_COMMIT, ~/llama.cpp) on the base model at the
            training revision -> BF16 GGUF; scripts/serve_v8.ps1 quantises it to q4_K_M once (llama-quantize).
  lora-gguf convert_lora_to_gguf.py on the adapter -> F16 LoRA GGUF.
  merge     (optional, kept for a 16-bit copy)     W' = W + (alpha / r) * B @ A for every LoRA pair, shard by shard on the CPU (float32 maths, saved as
            bf16), straight from the base model's original safetensors at the training revision. Every adapter
            pair must find its base weight and every one must be used, or the phase stops. Other files (config,
            tokenizer, chat template) are copied unchanged. Low memory: one shard (~5 GB) at a time.
Serving: scripts/serve_v8.ps1 (llama.cpp b12428 Windows CUDA build: llama-quantize to q4_K_M once, then
llama-server --lora). Ollama is not used: Ollama 0.40 rejects LoRA adapters ("LoRA adapters are no longer
supported"), and a merged 4-bit file would lose the update (above). Verified 2026-11-16: the server's rendered prompt
equals the training format exactly, and the judge-score gap v8 vs base matches the evaluated setup
(reports/model_card_v8.md).

Usage: python scripts/06_export.py base-gguf|lora-gguf|merge [--adapter outputs/adapter_v8] [--name kursu-v8]
"""
import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE_SNAPSHOT = Path.home() / ".cache/huggingface/hub/models--unsloth--Qwen3.5-9B/snapshots/005429cee5cb648998cf2b70eebdd83175989c9a"
LLAMA_CPP, LLAMA_CPP_COMMIT = Path.home() / "llama.cpp", "b4c0e00a4fcc0287d0bb32fd7cb0d8b286af73ed"  # release b12428 (= the Windows binaries)
WORK = Path.home() / "kursu_export"           # merged weights on the WSL disk (fast); not in the project
SAMPLING = {"temperature": 0.7, "top_p": 0.9, "repeat_penalty": 1.1}


def merge(adapter, merged):
    import torch
    from safetensors import safe_open
    from safetensors.torch import save_file
    cfg = json.loads((adapter / "adapter_config.json").read_text())
    assert not cfg.get("use_rslora") and not cfg.get("use_dora"), "plain LoRA only"
    scale = cfg["lora_alpha"] / cfg["r"]
    lora = {}
    with safe_open(str(adapter / "adapter_model.safetensors"), "pt") as f:
        for k in f.keys():
            lora[k] = f.get_tensor(k)
    pairs = {}
    for k in lora:
        if k.endswith(".lora_A.weight"):
            stem = k[:-len(".lora_A.weight")]
            base_key = stem.removeprefix("base_model.model.") + ".weight"
            pairs[base_key] = (lora[k], lora[stem + ".lora_B.weight"])
    assert len(pairs) * 2 == len(lora), f"unpaired adapter tensors: {len(lora)} tensors, {len(pairs)} pairs"
    index = json.loads((BASE_SNAPSHOT / "model.safetensors.index.json").read_text())
    missing = [k for k in pairs if k not in index["weight_map"]]
    assert not missing, f"adapter keys without a base weight: {missing[:3]}"
    merged.mkdir(parents=True, exist_ok=True)
    for p in BASE_SNAPSHOT.iterdir():  # config, tokenizer, chat template, index ...
        if not p.name.endswith(".safetensors"):
            shutil.copy(p, merged / p.name)
    used, max_delta = 0, 0.0
    for shard in sorted(set(index["weight_map"].values())):
        out = {}
        with safe_open(str(BASE_SNAPSHOT / shard), "pt") as f:
            meta = f.metadata()
            for k in f.keys():
                w = f.get_tensor(k)
                if k in pairs:
                    a, b = pairs[k]
                    delta = scale * (b.float() @ a.float())
                    assert delta.shape == w.shape, f"{k}: {delta.shape} vs {w.shape}"
                    w = (w.float() + delta).to(w.dtype)
                    used += 1
                    max_delta = max(max_delta, delta.abs().max().item())
                out[k] = w.contiguous()
        save_file(out, str(merged / shard), metadata=meta or {"format": "pt"})
        print(f"{shard}: {len(out)} tensors", flush=True)
    assert used == len(pairs), f"only {used} of {len(pairs)} LoRA pairs were applied"
    (merged / "MERGED_FROM.txt").write_text(f"base {BASE_SNAPSHOT.name}\nadapter {adapter}\nscale {scale}\n"
                                            f"pairs {used}\nmax |delta| {max_delta:.5f}\n")
    print(f"merge: {used} LoRA pairs applied (scale {scale}, max |delta| {max_delta:.4f}) -> {merged}")


def llama_cpp(script, args):
    head = subprocess.run(["git", "-C", str(LLAMA_CPP), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    assert head == LLAMA_CPP_COMMIT, f"llama.cpp at {head}, expected {LLAMA_CPP_COMMIT}"
    env = {"PYTHONPATH": str(LLAMA_CPP / "gguf-py"), "PATH": "/usr/bin:/bin", "HOME": str(Path.home())}
    cmd = [sys.executable, str(LLAMA_CPP / script)] + [str(x) for x in args]
    print(" ".join(cmd), flush=True)
    subprocess.run(cmd, check=True, env=env)


def base_gguf(out_file):
    out_file.parent.mkdir(parents=True, exist_ok=True)
    llama_cpp("convert_hf_to_gguf.py", [BASE_SNAPSHOT, "--outtype", "bf16", "--outfile", out_file])
    print(f"base-gguf: {out_file} ({out_file.stat().st_size / 2**30:.1f} GiB)")


def lora_gguf(adapter, out_file):
    out_file.parent.mkdir(parents=True, exist_ok=True)
    llama_cpp("convert_lora_to_gguf.py", [adapter, "--base", BASE_SNAPSHOT, "--outtype", "f16", "--outfile", out_file])
    print(f"lora-gguf: {out_file} ({out_file.stat().st_size / 2**20:.0f} MiB)")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("phase", choices=["base-gguf", "lora-gguf", "merge"])
    ap.add_argument("--adapter", type=Path, default=ROOT / "outputs/adapter_v8")
    ap.add_argument("--name", default="kursu-v8")
    a = ap.parse_args()
    export_dir = ROOT / f"outputs/export_{a.name}"
    base_name, lora_name = "qwen3.5-9b-base-bf16.gguf", f"{a.name}-lora-f16.gguf"
    if a.phase == "base-gguf":
        base_gguf(WORK / base_name)  # 18 GB: the WSL disk (writes to /mnt/c run at ~17 MB/s); llama-quantize reads it via \wsl.localhost
    elif a.phase == "lora-gguf":
        lora_gguf(a.adapter, export_dir / lora_name)
    else:
        merge(a.adapter, WORK / f"{a.name}-merged")


if __name__ == "__main__":
    main()
