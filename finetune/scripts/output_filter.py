"""Output filter for the demo UI: runs the exact Step 2 anonymiser on what the model writes, so a real party or
speaker name that slips through (from the base model's own knowledge) is shown as [PARTİ] / [KİŞİ].

Building the anonymiser scans the whole raw corpus (a few minutes), so it is built once and cached in
data/processed/anonymiser.pkl (gitignored with data/). The evaluation (05_eval.py) still measures the raw,
unfiltered outputs.

Usage (WSL): python scripts/output_filter.py "metin..."   (builds the cache if missing, prints the filtered text)
"""
import importlib.util
import pickle
import sys
from pathlib import Path

CACHE = Path("data/processed/anonymiser.pkl")


def _build_module():
    spec = importlib.util.spec_from_file_location("build", "scripts/02_build_dataset.py")
    b = importlib.util.module_from_spec(spec)
    sys.modules["build"] = b  # pickled Anonymiser objects refer to build.Anonymiser
    spec.loader.exec_module(b)
    return b


def load_anonymiser():
    if CACHE.exists():
        _build_module()
        with open(CACHE, "rb") as f:
            return pickle.load(f)
    spec = importlib.util.spec_from_file_location("ev", "scripts/05_eval.py")
    ev = importlib.util.module_from_spec(spec)
    sys.modules["ev"] = ev
    spec.loader.exec_module(ev)
    anon, _ = ev.build_anonymiser()
    with open(CACHE, "wb") as f:
        pickle.dump(anon, f)
    return anon


def make_filter():
    anon = load_anonymiser()

    def apply(text):
        out = anon(text)
        return out[0] if isinstance(out, tuple) else out
    return apply


if __name__ == "__main__":
    print(make_filter()(" ".join(sys.argv[1:]) or "Sayın Cengiz Gündüz konuştu."))
