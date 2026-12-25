"""Shared paths and helpers for the v7 data pipeline (plan: README.md, "v7 data pipeline").

Reuses the Step 2 builder (scripts/02_build_dataset.py) for loading, cleaning, sentence splitting, splits, MinHash
dedup and the name-list anonymiser, so v7 and v1-v5 clean text the same way.
"""
import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPTS = ROOT / "scripts"
RAW = ROOT / "data/raw/ParlaMint-TR.txt"
OUT = ROOT / "data/processed/v7"
WORK = OUT / "_work"
REPORTS = ROOT / "reports"
SEED = 3407
LAST_DATE = "2021-12-31"  # 2022 is the final test set: v7 never reads it
ATTRIBUTION = ("Data: ParlaMint-TR 5.0 (http://hdl.handle.net/11356/2004), CC BY 4.0. "
               "Derived data: cleaned, structured and annotated.")

if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))


def load_build():
    """scripts/02_build_dataset.py as a module (its file name is not importable)."""
    spec = importlib.util.spec_from_file_location("build", str(SCRIPTS / "02_build_dataset.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def write_json(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")


def md_table(header, rows):
    out = ["| " + " | ".join(map(str, header)) + " |", "|" + "---|" * len(header)]
    out += ["| " + " | ".join(map(str, r)) + " |" for r in rows]
    return "\n".join(out)


def short(text, n=25):
    """First n words, for reports and terminal samples (never whole speeches)."""
    w = text.split()
    return " ".join(w[:n]) + (" …" if len(w) > n else "")
