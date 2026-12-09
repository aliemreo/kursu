"""Parameter counts per top-level module for each candidate, built on the meta device (no weights loaded).
Shows how much would stay 16-bit under 4-bit quantisation (embeddings, towers) vs. NF4 linear layers."""
import sys
from collections import Counter

import torch
from accelerate import init_empty_weights
from transformers import AutoConfig, AutoModelForCausalLM, AutoModelForImageTextToText

repos = sys.argv[1:] or ["unsloth/gemma-4-E4B-it", "unsloth/gemma-4-12b-it", "unsloth/Qwen3.5-9B"]
for repo in repos:
    cfg = AutoConfig.from_pretrained(repo)
    with init_empty_weights():
        try:
            model = AutoModelForImageTextToText.from_config(cfg)
        except Exception:  # noqa: BLE001 (text-only model)
            model = AutoModelForCausalLM.from_config(cfg)
    groups, linear, other = Counter(), 0, 0
    for name, mod in model.named_modules():
        for pname, p in mod.named_parameters(recurse=False):
            key = ".".join(name.split(".")[:3])
            groups[key] += p.numel()
            if isinstance(mod, torch.nn.Linear) and "lm_head" not in name and ("language_model" in name or
                                                                               "model.layers" in name):
                linear += p.numel()
            else:
                other += p.numel()
    print(f"\n== {repo} ({type(model).__name__})  total {sum(groups.values()) / 1e9:.2f} B")
    print(f"   decoder linear (NF4): {linear / 1e9:.2f} B ≈ {linear * 0.5 / 2**30:.1f} GiB | "
          f"everything else (bf16): {other / 1e9:.2f} B ≈ {other * 2 / 2**30:.1f} GiB")
    for k, v in groups.most_common(8):
        print(f"   {k:55s} {v / 1e9:6.3f} B")
