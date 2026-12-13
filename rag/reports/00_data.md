# Step 0: Data

Data: **ParlaMint-TR 5.0** (Turkish parliamentary corpus), http://hdl.handle.net/11356/2004, licence **CC BY 4.0**.

## Download and integrity

- The archive was already in `data/raw/ParlaMint-TR.tgz` (the same archive the fine-tune experiment in `finetune/` uses; it was only read).
- `md5sum ParlaMint-TR.tgz` = `9b0f2d5588c689e648555957f2668ff1`, the **expected value**.
- All 5,375 files in the archive are extracted on disk, with no missing or extra files (`tar -tzf` listing compared to `find`).
- Plain-text + TSV version used: `data/raw/ParlaMint-TR.txt/<year>/ParlaMint-TR_<date>-tbmm-T<term>{.txt,-meta-en.tsv,-meta.tsv}`.

## Full-corpus format check (`scripts/00_check_data.py`, 75 s, CPU only)

| Check | Result |
|---|---|
| Sittings (`.txt` files) | **1,335** (2011: 56 … 2022: 92) |
| Rows (paragraph rows) | **681,052**, no empty lines, no extra tabs |
| `.txt` / `-meta-en.tsv` / `-meta.tsv` row counts | equal in every file |
| IDs in the same order in all three files | yes, 0 mismatches |
| Header | one identical 24-column header in all 2,670 TSVs |
| `Text_ID` = file name | yes |
| ID pattern `tbmm-YYYY-MM-DDsitNNspeNNNNparNNNN` | 100% |
| Speeches (`sit`, `spe`) | **359,485** |
| Interleaving | 290,673 rows return to a speech after other rows came in between, so speeches must be grouped by key, not by consecutive rows |
| `[[...]]` comments | 65,479 |
| Raw words | 44.5 M |
| **Date range** | **2011-06-28 to 2022-11-17** |

Full value tables: `reports/00_data_check.json`. Format notes for the parser: `reports/data_card.md`.

## Findings that change the plan's assumptions

1. **The corpus ends on 2022-11-17, not in December 2022.** The coverage statement in answers should say "Kasım 2022" (or "17 Kasım 2022").
2. **`Coalition` = AKP only.** From 2018, **MHP has `Party_status` = `-`** (10,228 regular rows from 2018 to 2022). MHP supports the government in the Cumhur İttifakı but is not formally in it. Before 2018, MHP is `Opposition`. If balance uses `Party_status` alone, post-2018 MHP speeches belong to neither side. A decision is needed before Step 1 (Step 0 decision a in the README).
3. `Speaker_role` also has `Guest` (213 rows). `Party_status = -` also covers 254 rows from ministers without a party and small parties (EMEP, DBP, Memleket, Zafer).

## Environment

- WSL2 Ubuntu, new venv `~/venvs/kursu-rag` (Python 3.12.13, uv 0.11.26), separate from the fine-tune venv.
- GPU: RTX 4080 Laptop, 12,282 MiB. **The fine-tune v3 training run is currently using about 8.6 GB.** Steps 1–2 are CPU-only. GPU tests (Step 3) wait until the GPU is free.
- WSL RAM is 15 GB, of which about 6 GB is used by the training run, so ingest streams one sitting at a time.
- Ollama 0.40.10 installed on Windows, no models pulled yet.
