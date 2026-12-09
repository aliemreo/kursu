# Opponent fine-tuning experiment

Can a small open-weight model learn to argue like a Turkish parliamentarian and rebut an opponent's
speech? This folder fine-tunes one on ParlaMint-TR and measures the result against its base model.
It is the optional "fine-tuning the opponent model" item of the Project Plan (see
[ADR 0008](../docs/decisions/0008-opponent-fine-tuning.md)). The game does not depend on it: the
backend keeps its own adapters, and facts still come from retrieval and citations. The fine-tune
targets **style and rebuttal skill in Turkish** only.

Data: ParlaMint-TR, ParlaMint 5.0 (http://hdl.handle.net/11356/2004), CC BY 4.0. The corpus,
the processed data, checkpoints and weights are never committed (`data/`, `outputs/`).

## Status

| Version | What changed | Test bits/char (base) | Blind A/B win rate | Report |
|---|---|---|---|---|
| v1 | Plan as written: 24,000 examples, 70% rebuttal pairs, 30% position speeches | 0.911 (1.052) | 2% | [eval_report_rep1.1.md](reports/eval_report_rep1.1.md) |
| v2 | Real rebuttals only (B answers the speech directly before it), lr 5e-5 | 0.982 (1.127) | 4% | [eval_report_v2.md](reports/eval_report_v2.md) |
| v3 | Short replies (40–110 words) paired with the part of A they answer; pairs kept only if the base model, as a zero-shot judge, sees a counter-argument | 0.953 (1.135) | 10% | [eval_report_v3.md](reports/eval_report_v3.md) |
| v4 | v3 + preference tuning (DPO) on 549 pairs of its own replies, ranked by the base model as a judge | 0.970 (1.135) | 30% | [eval_report_v4.md](reports/eval_report_v4.md) |
| v5 | Real MP passages as targets; the opponent text they answer is written by the base model (back-translation) | 0.979 (1.135) | 12% | [eval_report_v5.md](reports/eval_report_v5.md) |

v1 and v2 use their own 2022 test sets; v3–v5 share the v3 test set. Every version predicts real
replies better than the base model (lower bits per character) but loses the blind A/B comparison.
v1 and v2 copy the floor style (procedure, addresses to the minister, repetition) instead of
answering the opponent. Shorter, filtered pairs (v3) and especially preference tuning (v4) help, but
no version reaches the 65% bar in Step 5 below. v6 (DPO of v5 with a pairwise judge calibrated
against the blind rater, `scripts/v6_judge.py`, `run_v6_chain.sh`) was prepared but not run.

## Setup

WSL2 Ubuntu (or Linux) with CUDA. Python 3.12 venv at `~/venvs/kursu`, which the runner scripts
expect:

```bash
uv venv --managed-python --python 3.12 ~/venvs/kursu
~/venvs/kursu/bin/python -m pip install -r requirements.txt
```

`requirements.txt` explains the pins. Run everything from this folder. The PowerShell scripts
(`start_training.ps1`, `start_eval.ps1`, `score_*.ps1`) start the WSL jobs from Windows and keep the
laptop awake during long runs.

| Step | Command |
|---|---|
| 1 Inspect | `python scripts/01_inspect.py` |
| 2 Dataset | v1: `python scripts/02_build_dataset.py`; v2: `... --pairing v2 --topic-cap 0.25 --out data/processed/v2` |
| 3 Bake-off | `bash scripts/run_bakeoff.sh <model-key> bpc generate train`, then `python scripts/03_bakeoff.py --phase report` |
| 4 Training | `bash scripts/run_smoke.sh`, then `powershell -File scripts\start_training.ps1 [-Config configs/train_v2.yaml]` |
| 5 Evaluation | `powershell -File scripts\start_eval.ps1 -Tag <tag> ...`, rate `reports/ab_sheet_<tag>.md`, then `scripts\score_ab.ps1 -Tag <tag>` |
| v3–v6 | One chain per version, from judging or sampling to evaluation: `bash scripts/run_v3_chain.sh` (also `run_v4_chain.sh`, `run_v5_chain.sh`, `run_v6_chain.sh`); rerunning skips finished steps |
| Chat check | `bash scripts/run_chat_check.sh <tag> base= <name>=outputs/adapter_<v>`: scripted turn-based debates |
| Demo UI | `python scripts/web_ui.py` (Gradio, localhost only by default; outputs pass through the anonymiser in `output_filter.py`) |

`scripts/explore/` holds one-off diagnostics (counts and short excerpts only) that informed the
decisions in the data cards and evaluation reports.

## Layout

```
configs/    training configurations (train.yaml = v1, train_v2/v3/v5.yaml; v4 is DPO, scripts/v4_dpo.py)
scripts/    numbered pipeline steps, version scripts (02_build_v3/v5, v4_*, v5_*, v6_*), shared
            helpers (common.py, chat_prompt.py, yes_judge.py), runners, explore/ diagnostics
reports/    data cards, bake-off, training logs, evaluation reports and blind A/B sheets
data/       raw corpus and processed JSONL (gitignored)
outputs/    checkpoints, adapters, logs (gitignored)
```

## Plan

The plan below fixed the method before the first run. Reports refer to its step numbers, and every
deviation is recorded in the data card or the evaluation report where it was made.

### Constraints

- GPU: RTX 4080 Laptop, 12 GB VRAM. Peak VRAM stays under **11 GB**.
- The main training run may take at most **7 hours** (overnight).
- No budget: everything runs locally, no paid APIs.
- **2022 data is never used for training or model selection**: it is the final test set.
- Never print whole speeches to the terminal; print counts and short samples.
- Small smoke tests before anything long. Fix causes, not symptoms; never lower quality settings
  silently.

### Step 0: Data download

```bash
mkdir -p data/raw && cd data/raw
wget -O ParlaMint-TR.tgz "https://www.clarin.si/repository/xmlui/bitstream/handle/11356/2004/ParlaMint-TR.tgz?sequence=28&isAllowed=y"
md5sum ParlaMint-TR.tgz   # expected 9b0f2d5588c689e648555957f2668ff1
tar -xzf ParlaMint-TR.tgz
```

### Step 1: Inspect

Use the plain-text + TSV edition. Each sitting has a `.txt` file (`ID<TAB>text`, transcriber
comments in `[[...]]`) and two metadata files: `*-meta-en.tsv` (stable English labels, used for
filtering) and `*-meta.tsv` (Turkish names, used to collect party names for anonymisation). Each
row is a paragraph, not a speech: speeches are rebuilt from the `spe` part of the ID, and their
paragraphs can be interleaved with interruptions. Report files, rows and speeches per year, rows per
role and party status, topic distribution, speech lengths and the most frequent `[[...]]` comments.

### Step 2: Dataset

1. **Join, rebuild, filter.** Join each row to its metadata on `ID`; rebuild speeches by
   (`Text_ID`, `spe`) in document order. Keep `Speaker_role = Regular`. Speech topic = the most
   common CAP topic of its paragraphs, weighted by length, ignoring `Other` and `Mix`, else `Genel`.
   Keep 80–1,500 words after cleaning; drop procedural speeches (regex list, extended after
   samples) and speeches with more than 30% number tokens.
2. **Clean.** Remove `[[...]]` comments and parenthesised floor notes (applause, noise,
   microphone…); remove a greeting-only opening sentence; normalise whitespace and quotes, NFC.
3. **Anonymise.** The model must not speak for real parties or people. Party names (from both
   metadata files and the forms used in speeches, with suffixes) become `[PARTİ]`; full names and
   `Sayın Surname` become `[KİŞİ]`. Bare surnames that are also ordinary Turkish words are not
   replaced; the data card lists them. Place names, institutions and laws stay. Party, speaker and
   orientation never appear in prompts; party status is only used to build pairs.
4. **Deduplicate.** Exact hashes, then MinHash near-duplicates (Jaccard ≥ 0.9).
5. **Examples** (chat format), system prompt for all: `Sen bir meclis münazarasında konuşan bir
   milletvekilisin. Resmî ve anlaşılır Türkçe kullan, iddialarını gerekçelendir, kişilere değil
   fikirlere yanıt ver.`
   - Task A, **rebuttal** (~70%): speech B starts within the next 3 kept speeches after A, other
     party status, other speaker. User: `Konu: {topic_tr}` + `Rakibin konuşması:` A (≤ 450 words,
     sentence boundary) + `Görev: Karşı görüşü savun. Rakibin en güçlü iddialarına doğrudan yanıt
     ver.` Assistant: B (≤ 450 words).
   - Task B, **position speech** (~30%): user gets the topic and the first 2 sentences
     (`Görev: Konuşmayı gerekçeli ve tutarlı biçimde sürdür.`), the assistant the rest (≤ 450 words).
   - `topic_tr` maps the English CAP labels to Turkish (`data/processed/topics_tr.json`); `Genel`
     stays under 30% of training.
6. **Split by date.** Train up to 2021-06-30; validation 2021 H2 (~500); test 2022 (~300).
7. **Size and balance.** At most ~24,000 training examples, no CAP topic above 15%, 70/30 task
   ratio, no example over 2,048 tokens with the chosen tokenizer.
8. **Data card** (`reports/data_card*.md`): counts after each filter, pairs, topics, token length
   percentiles, short anonymised samples, licence.

### Step 3: Base model bake-off

Candidates: Qwen3.5-9B, Gemma 4 12B (only if a QLoRA test peaks under 11 GB at 2,048 tokens and
batch 1) and Gemma 4 E4B. For each: bits per character of the assistant text on 300 validation
examples given the prompt (comparable across tokenizers), 10 sample rebuttals (temperature 0.7,
top_p 0.9), peak VRAM and speed in a 20-step training test. Lowest bits per character that fits
the memory limit wins. Thinking mode stays off; the data has no reasoning traces.

### Step 4: Training

QLoRA with Unsloth + TRL: 4-bit NF4 base; LoRA r 16, alpha 32, dropout 0 on all linear layers;
sequence 2,048; batch 2 × 8 (fallback 1 × 16); adamw_8bit, lr 1e-4, cosine, 3% warm-up, weight
decay 0.01; bf16; Unsloth gradient checkpointing; loss on assistant tokens only; no packing;
1 epoch capped by the time budget; eval and save every 250 steps, keep the 3 best, load the best;
seed 3407 (`configs/train.yaml`).

Before the overnight run: a smoke test (50 steps on 200 examples: loss falls, VRAM < 11 GB, a
checkpoint saves and training resumes from it) and a 30-step throughput test that sets `max_steps`
for the 7-hour budget. The run logs to `outputs/train*.log` and the GPU every 60 s to
`outputs/gpu*.log`, keeps the laptop on AC and out of sleep, stops early after 3 consecutive rises
in validation loss, and resumes from the last checkpoint after a crash.

### Step 5: Evaluation

Base vs fine-tuned on the 2022 test set: bits per character; 50 rebuttals per model with identical
settings; Turkish share (≥ 99%), distinct-2, length, real-name leaks (must be zero), memorisation
(longest overlap with any training target < 50 characters); a **blind A/B sheet** (pairs in random
order as X and Y, rated on fluency, answering the opponent, reasoning and repetition; the key in a
separate file); 20 general Turkish questions as a regression check.

**The model counts as good if** test bits per character are below the base, it wins at least 65%
of the blind A/B pairs, there are no name leaks and the Turkish share is at least 99%.

### Step 6: Export

Save the LoRA adapter (the main artefact), export a quantised model for local serving with the
training system prompt, test one rebuttal through it, and write a model card (base model and
licence, data, purpose, known limits, evaluation results).
