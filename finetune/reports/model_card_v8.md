# Model card: Kürsü v8

**Data:** ParlaMint-TR 5.0 (http://hdl.handle.net/11356/2004), CC BY 4.0. Derived data: cleaned, structured, de-identified.

## What it is

A LoRA adapter for **Qwen3.5-9B**. It writes short rebuttals in Turkish to an opponent's speech, in the register of the Turkish Grand National Assembly.

- **Project:** an optional experiment of the Kürsü project (`finetune/`).
- **Scope:** it targets style and rebuttal skill only.
- **No factual grounding:** it does not know facts, figures or current events. The main app's retrieval and citations remain the source of facts.

| | |
|---|---|
| Base model | `unsloth/Qwen3.5-9B` at revision `005429cee5cb648998cf2b70eebdd83175989c9a` (Qwen3.5-9B, Apache 2.0) |
| Adapter | `outputs/adapter_v8`: LoRA r 16, alpha 32, on the q/k/v/o/gate/up/down projections of the language model (128 modules, 29.1 M parameters) |
| Training | DPO from the base model on 554 judge-ranked pairs of generated replies (`reports/train_log_v8.md`, `reports/data_card_v8.md`) |
| Thinking mode | off (trained and evaluated without reasoning traces) |
| Prompt | system prompt of Step 2.5 + `Konu: … / Rakibin konuşması: … / Görev: …` (`scripts/chat_prompt.wrap`) |

## How it was made

v1–v7 were supervised on real MP replies and lost the blind A/B test against the base model, scoring 2–30% (`reports/version_compare.md`). They learned the style of a reply, not how to answer the opponent.

v8 trains that behaviour directly:
1. **Candidates:** 3 replies from the base model and 1 from v7 for each of 1,500 opponent excerpts (2011 – 2021-06). The base model's training replies and all judging ran on İTÜ UHeM (h200q, ~186 core-hours).
2. **Judge:** the base model, asking "does the reply take up a specific claim the opponent made and argue against it?". It was checked first against a fresh blind AI rater: 72% agreement (bar 60%), 90% when confident.
3. **Pairs:** best vs worst reply when the judge is confident. Result: 554 pairs, with no length bias.
4. **Training:** DPO with the base model as the reference. Validation preference accuracy rose from 0% to 76.5%.

## Evaluation (`reports/eval_report_v8.md`)

Set-up:
- **Test set:** the 2022 test set (never used before Step 5).
- **Prompts:** the same 50 prompts as v3–v7, generated with temperature 0.7, top_p 0.9 and repetition penalty 1.1.
- **Rater:** blind; a fresh AI rater compared each pair against the base model.

| Criterion (plan) | Result | |
|---|---|---|
| Wins ≥ 65% of blind A/B pairs | **64%** (30 wins, 16 losses, 4 ties) | fail by 1 point (±13 points at n = 50) |
| Bits per character below the base | 1.168 vs 1.135 | fail (expected: DPO from the base moves away from real MP text) |
| No real names in outputs | 0 found by the anonymiser; 3 of 50 replies repeat a name it had missed in the prompt (`reports/eval_report_v8.md`, publication check) | pass by the anonymiser |
| Turkish share ≥ 99% | 100% | pass |
| Overlap with training text < 50 characters | 0 | pass |

By criterion: answers the opponent 66%, reasoning 63%, fluency 56%, less repetition 52% (48 ties).
- **Earlier best:** v4 at 30%.
- **Real MP replies:** 40% in the same test.

General questions are answered like the base model.

## Known limits

- **Invents facts and figures.** It sometimes misquotes the opponent's numbers. Never use its claims as facts.
- **Sometimes drifts into agreeing** with the opponent while claiming to rebut.
- **Some garbled or non-existent words,** and occasional English fragments.
- **A formula:** 29 of 50 replies open with "Sayın Başkan(ım), rakip…" and 41 of 50 contain "dolayısıyla". "Rakip" comes from the prompt; a real MP would not use it.
- **Weak on ceremonial, procedural or personal speeches:** it invents a disagreement to rebut.
- **Generic references:** de-identified training data, so it refers to people and parties with generic phrases. It reflects 2011–2021 debates.
- **Short replies:** built for 4–5 sentences (about 100 words).

## How to run (this laptop)

**Ollama is not used,** for two reasons:
- **Merging loses the update.** The DPO update is tiny (mean |Δ| ~1.7e-5 on weights of ~0.01). Merged into a 4-bit file it is lost in rounding: cosine 0.08 with the true update (bf16: 0.78).
- **Ollama 0.40 rejects runtime LoRA adapters** ("LoRA adapters are no longer supported").

Instead, **llama.cpp** serves the 4-bit base model with the adapter applied at runtime in 16-bit, as in training and evaluation.

```powershell
# laptop on AC power (on battery the RTX 4080 is switched off)
powershell -ExecutionPolicy Bypass -File scripts\serve_v8.ps1          # start (first run quantises the base, ~5 min)
python scripts\ask_v8.py --topic "Eğitim" "<rakibin konuşması>"        # a rebuttal in the trained format
python scripts\ask_v8.py --free "Türkiye'nin başkenti neresidir?"     # a plain question
python scripts\ask_v8.py --check                                       # rendered prompt + loaded adapter
powershell -ExecutionPolicy Bypass -File scripts\serve_v8.ps1 -Stop    # stop
```

The server listens on `http://127.0.0.1:8091` (this laptop only) with an OpenAI-style API (`/v1/chat/completions`). Other apps must send the system prompt themselves (`scripts/chat_prompt.SYSTEM_PROMPT`). The server defaults are the evaluation sampling:
- temperature 0.7, top_p 0.9, top_k 50, min_p 0;
- repetition penalty 1.1 over the context;
- sampler order penalties → temperature → top_k → top_p.

GPU memory is about 5.6 GB. A reply of ~100 words takes about 7 s (60 replies in 424 s).

**Files** (`outputs/export_kursu-v8/`):
- `qwen3.5-9b-base-q4_k_m.gguf` (5.4 GB);
- `kursu-v8-lora-f16.gguf` (56 MB, alpha 32 → scale 2.0);
- `llama.cpp-b12428/`: the llama.cpp release b12428, commit `b4c0e00`, Windows CUDA 12.4 build. The sha256 of both zips is in `assets.txt` and matched the GitHub release digests.

GGUF conversion used the same commit (`scripts/06_export.py`, `~/llama.cpp` at tag b12428).

**Export checks (2026-11-16):**
- **Prompt:** the server's rendered prompt equals the training format character for character, including the empty thinking block of non-thinking mode.
- **Adapter:** the server lists the adapter as loaded (`/lora-adapters`, scale 1.0). The file has 256 tensors and alpha 32 → effective scale 2.0, as in training.
- **Behaviour.** On 30 validation prompts, served v8 against the served base (adapter switched off), scored by the calibrated judge:
  - judge score 0.953 vs 0.925 (+0.028); v8 higher on 67% of prompts;
  - the evaluated Python setup gave +0.029, and 72% on the test prompts;
  - so the DPO effect survives the export.
