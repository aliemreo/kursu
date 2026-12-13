"""Step 0: verify the ParlaMint-TR plain-text + TSV files before writing the parser.

Checks, for every sitting: the .txt, -meta-en.tsv and -meta.tsv files exist, have the same row count and the
same IDs in the same order; headers are identical; IDs parse as sit..spe..par..; Text_ID matches the filename.
Also counts value sets, interleaved speeches, [[...]] comments and non-NFC rows.

Usage (WSL venv):  python scripts/00_check_data.py
Prints counts and short samples only, never whole speeches. Writes reports/00_data_check.json.
"""
import csv
import json
import re
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

csv.field_size_limit(2**31 - 1)

RAW = Path("data/raw/ParlaMint-TR.txt")
REPORTS = Path("reports")
ID_RE = re.compile(r"^(?P<prefix>tbmm-\d{4}-\d{2}-\d{2})sit(?P<sit>\d+)spe(?P<spe>\d+)par(?P<par>\d+)$")
COMMENT_RE = re.compile(r"\[\[.*?\]\]")
VALUE_COLS = ["Speaker_role", "Speaker_MP", "Speaker_minister", "Party_status", "Subcorpus", "Lang", "Body",
              "Sitting", "Agenda", "Topic", "Speaker_party"]


def read_tsv(path):
    with open(path, encoding="utf-8", newline="") as f:
        r = csv.reader(f, delimiter="\t", quoting=csv.QUOTE_NONE)
        header = next(r)
        return header, list(r)


def main():
    txts = sorted(p for p in RAW.rglob("*.txt") if p.name != "00README.txt")
    c = Counter()
    problems = defaultdict(list)
    headers = Counter()
    values = defaultdict(Counter)
    tr_values = defaultdict(Counter)
    differing_cols = Counter()
    per_year = Counter()
    dates = []
    comment_samples = Counter()

    for txt in txts:
        stem = str(txt.with_suffix(""))
        en_p, tr_p = Path(stem + "-meta-en.tsv"), Path(stem + "-meta.tsv")
        if not en_p.exists() or not tr_p.exists():
            problems["missing_meta"].append(txt.name)
            continue
        h_en, en = read_tsv(en_p)
        h_tr, tr = read_tsv(tr_p)
        headers[tuple(h_en)] += 1
        headers[tuple(h_tr)] += 1
        with open(txt, encoding="utf-8") as f:
            lines = [ln.rstrip("\n") for ln in f]
        if lines and lines[-1] == "":
            lines.pop()
        c["empty_lines"] += sum(1 for ln in lines if not ln.strip())
        rows = [ln.split("\t", 1) for ln in lines if ln.strip()]
        c["rows"] += len(rows)
        c["sittings"] += 1
        per_year[txt.parent.name] += 1
        if not (len(rows) == len(en) == len(tr)):
            problems["row_count_mismatch"].append(f"{txt.name}: {len(rows)}/{len(en)}/{len(tr)}")
            continue
        i_id, i_tid, i_date = h_en.index("ID"), h_en.index("Text_ID"), h_en.index("Date")
        prev_spe, seen_spe = None, set()
        for row, me, mt in zip(rows, en, tr):
            if len(row) != 2:
                c["rows_without_tab"] += 1
                continue
            pid, text = row
            if "\t" in text:
                c["text_with_extra_tab"] += 1
            if not (pid == me[i_id] == mt[i_id]):
                problems["id_order_mismatch"].append(f"{txt.name}: {pid}")
                break
            if me[i_tid] != txt.stem:
                problems["text_id_mismatch"].append(f"{txt.name}: {me[i_tid]}")
            m = ID_RE.match(pid)
            if not m:
                problems["bad_id"].append(pid)
                continue
            if len(me) != len(h_en) or len(mt) != len(h_tr):
                c["short_meta_rows"] += 1
            for col in VALUE_COLS:
                values[col][me[h_en.index(col)]] += 1
                tr_values[col][mt[h_tr.index(col)]] += 1
            for j, col in enumerate(h_en):
                if me[j] != mt[j]:
                    differing_cols[col] += 1
            key = (m["sit"], m["spe"])
            if key != prev_spe and key in seen_spe:
                c["interleaved_returns"] += 1
            seen_spe.add(key)
            prev_spe = key
            if unicodedata.normalize("NFC", text) != text:
                c["non_nfc_rows"] += 1
            for cm in COMMENT_RE.findall(text):
                c["comments"] += 1
                comment_samples[cm] += 1
            c["words_raw"] += len(text.split())
        c["speeches"] += len(seen_spe)
        dates.append(en[0][i_date] if en else "")

    out = {
        "counts": dict(c),
        "sittings_per_year": dict(sorted(per_year.items())),
        "date_range": [min(dates), max(dates)],
        "distinct_headers": len(headers),
        "header": list(next(iter(headers))),
        "columns_differing_tr_vs_en": dict(differing_cols.most_common()),
        "values_en": {k: dict(v.most_common(25)) for k, v in values.items()},
        "values_tr": {k: dict(v.most_common(25)) for k, v in tr_values.items()
                      if k in ("Speaker_role", "Topic", "Party_status")},
        "top_comments": dict(comment_samples.most_common(15)),
        "problems": {k: {"n": len(v), "samples": v[:5]} for k, v in problems.items()},
    }
    REPORTS.mkdir(exist_ok=True)
    (REPORTS / "00_data_check.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: out[k] for k in ("counts", "sittings_per_year", "date_range", "distinct_headers",
                                          "columns_differing_tr_vs_en", "problems")}, ensure_ascii=False, indent=1))
    for col in ("Speaker_role", "Party_status", "Speaker_minister", "Topic", "Speaker_party"):
        print(col, dict(values[col].most_common(25)))


if __name__ == "__main__":
    main()
