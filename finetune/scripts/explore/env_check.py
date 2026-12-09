"""Check the GPU stack and list 4-bit / original repos (with download size) for the bake-off candidates."""
import json
import urllib.request

import torch

print("torch", torch.__version__, "cuda", torch.version.cuda, "available", torch.cuda.is_available(),
      "bf16", torch.cuda.is_bf16_supported(), torch.cuda.get_device_name(0))
free, total = torch.cuda.mem_get_info()
print(f"VRAM free {free / 2**30:.2f} / {total / 2**30:.2f} GiB")
import unsloth  # noqa: E402,F401  (prints its banner)

for q in ["Qwen3.5-9B", "gemma-4-12b", "gemma-4-E4B"]:
    rows = json.load(urllib.request.urlopen(
        f"https://huggingface.co/api/models?author=unsloth&search={q}&limit=50", timeout=30))
    for m in rows:
        mid = m["id"]
        if "GGUF" in mid or "MTP" in mid:
            continue
        info = json.load(urllib.request.urlopen(f"https://huggingface.co/api/models/{mid}?blobs=true", timeout=30))
        size = sum(s.get("size", 0) for s in info.get("siblings", []) if s["rfilename"].endswith(".safetensors"))
        print(f"  {mid:55s} {size / 2**30:6.1f} GiB  gated={info.get('gated')}")
