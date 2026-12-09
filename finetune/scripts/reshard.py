"""Split a single-file Hugging Face checkpoint into ~4 GB shards with an index, without changing any weight.

Why: Gemma 4 12B ships as one 22 GB model.safetensors. torch maps the whole file copy-on-write, which counts
against WSL's memory commit limit (15 GB RAM) and fails with "Cannot allocate memory". Shards avoid that.
safetensors' own reader maps the whole file the same way, so tensors are read here with plain file reads from
the documented layout: 8-byte little-endian header length, JSON header (dtype, shape, byte offsets), raw data.

Usage: python scripts/reshard.py <hf repo id> <output dir> [--shard-gb 4]
"""
import argparse
import json
import shutil
from pathlib import Path

import struct

import torch
from huggingface_hub import snapshot_download
from safetensors.torch import save_file

DTYPES = {"BF16": torch.bfloat16, "F16": torch.float16, "F32": torch.float32, "I64": torch.int64,
          "I32": torch.int32, "I8": torch.int8, "U8": torch.uint8, "BOOL": torch.bool}


def iter_tensors(path):
    """Yield (name, tensor) from a .safetensors file using ordinary reads (no whole-file mmap)."""
    with open(path, "rb") as f:
        (n,) = struct.unpack("<Q", f.read(8))
        header = json.loads(f.read(n))
        base = 8 + n
        meta = header.pop("__metadata__", None)
        for name, info in sorted(header.items(), key=lambda kv: kv[1]["data_offsets"][0]):
            start, end = info["data_offsets"]
            f.seek(base + start)
            buf = bytearray(f.read(end - start))
            t = torch.frombuffer(buf, dtype=DTYPES[info["dtype"]]) if buf else torch.empty(0, dtype=DTYPES[info["dtype"]])
            yield name, t.reshape(info["shape"]), meta


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("repo")
    ap.add_argument("out")
    ap.add_argument("--shard-gb", type=float, default=4.0)
    a = ap.parse_args()
    src = Path(snapshot_download(a.repo))  # already in the cache: resolves the local snapshot
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    for f in src.iterdir():  # config, tokenizer, chat template, processor files
        if not f.name.endswith(".safetensors") and f.name != "model.safetensors.index.json":
            (out / f.name).unlink(missing_ok=True)
            shutil.copyfile(f, out / f.name)  # contents only: the cache's read-only mode would block reruns

    limit = int(a.shard_gb * 2**30)
    shards, current, size, weight_map = [], {}, 0, {}
    total, metadata = 0, None

    def flush():
        nonlocal current, size
        if current:
            name = f"model-{len(shards) + 1:05d}.safetensors"
            save_file(current, out / name, metadata={"format": "pt"})
            shards.append((name, list(current)))
            print(f"  wrote {name}: {len(current)} tensors, {size / 2**30:.2f} GiB", flush=True)
            current, size = {}, 0

    for path in sorted(src.glob("*.safetensors")):
        for key, t, meta in iter_tensors(path):
            metadata = metadata or meta
            n = t.numel() * t.element_size()
            if size + n > limit:
                flush()
            current[key] = t
            size += n
            total += n
    flush()
    n = len(shards)
    index = {"metadata": {"total_size": total}, "weight_map": {}}
    for i, (name, keys) in enumerate(shards, 1):
        final = f"model-{i:05d}-of-{n:05d}.safetensors"
        (out / name).rename(out / final)
        for k in keys:
            index["weight_map"][k] = final
    (out / "model.safetensors.index.json").write_text(json.dumps(index, indent=2))
    print(f"done: {n} shards, {total / 2**30:.2f} GiB, {len(index['weight_map'])} tensors -> {out}")


if __name__ == "__main__":
    main()
