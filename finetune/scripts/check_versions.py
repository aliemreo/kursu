"""Print the latest PyPI version (and upload date) of the packages we pin, and look up candidate models on Hugging Face."""
import json
import sys
import urllib.request

PACKAGES = ["unsloth", "unsloth_zoo", "transformers", "trl", "peft", "bitsandbytes", "torch",
            "datasets", "accelerate", "datasketch", "xformers", "triton", "lingua-language-detector", "matplotlib", "gradio"]
MODEL_SEARCHES = ["unsloth/Qwen3.5-9B", "unsloth/gemma-4", "Qwen/Qwen3.5-9B", "google/gemma-4"]


def get(url):
    with urllib.request.urlopen(url, timeout=30) as r:
        return json.load(r)


def main():
    for p in PACKAGES:
        try:
            d = get(f"https://pypi.org/pypi/{p}/json")
            v = d["info"]["version"]
            files = d["releases"].get(v) or [{}]
            print(f"{p:14s} {v:14s} {files[0].get('upload_time', '')[:10]}")
        except Exception as e:  # noqa: BLE001
            print(f"{p:14s} error {e}")
    if "--deps" in sys.argv:
        d = get("https://pypi.org/pypi/unsloth/json")
        print(f"\n== unsloth {d['info']['version']} requires")
        for r in d["info"]["requires_dist"] or []:
            if "extra ==" not in r:
                print("  ", r)
    if "--models" in sys.argv:
        for q in MODEL_SEARCHES:
            author, _, name = q.partition("/")
            rows = get(f"https://huggingface.co/api/models?author={author}&search={name}&limit=40")
            print(f"\n== {q}")
            for m in rows:
                print(f"  {m['id']}  {m.get('createdAt', '')[:10]}")


if __name__ == "__main__":
    main()
