# v7 S4: whole-corpus annotation on UHeM

Data: ParlaMint-TR 5.0 (http://hdl.handle.net/11356/2004), CC BY 4.0. Derived data: cleaned, structured and annotated.

S4 ran as one `h200q` job on İTÜ UHeM: pilot of both annotators on the gold set and a 1,000-item benchmark, an automatic gate, then the full pass with the chosen model.
- Outputs: `data/processed/v7/uhem/out/` (md5-checked against UHeM).
- Logs: `data/processed/v7/uhem/logs/`.
- Gold set: `reports/v7_gold.md`.

## Run

| | Job 562849 | Job 562863 |
|---|---|---|
| Date | 2026-11-15 03:03 | 2026-11-15 03:34 – 07:14 |
| Result | failed at engine start | completed |
| Wall time | 13 min | 3 h 40 min |
| Core-hours (guide formula, h × 384) | 84 | 1,410 |

- **Total: about 1,493 core-hours.** That is 6.0% of the 25,000 shared free budget.
- `sacct` reports `billing=192` per hour, half of the guide's formula; the table uses the guide's number to stay conservative.

**Timeline of job 562863:**
- 03:34 start;
- 03:39 27B model ready;
- 03:39–03:49 pilot B;
- 03:49–03:53 pilot A, then the gate;
- 03:53–03:56 first full-pass attempt (out of memory, see below);
- 03:56–04:39 pair pass;
- 04:39–07:14 speech pass.

**Incidents:**
1. **Job 562849:** vLLM's FP8 kernels tried to compile CUDA code at startup. The node's `nvcc` pairs with gcc 8.5, which cannot build them.
   - Fix: DeepGEMM and FlashInfer block-FP8 off, Triton GDN prefill. Recorded in `UHEM_FINETUNING.md` section 10b.
2. **Job 562863, first full-pass attempt:** CUDA out of memory in the Triton GDN prefill kernel. The engine had already served both pilots, at `gpu_memory_utilization=0.94` and 32,768 batched tokens.
   - The job's automatic retry started a fresh process with the same settings and ran to the end.
   - Lost time: about 3 minutes.

## Gate (pilot, measured on the gold set)

|  | A: Qwen3.6-35B-A3B-FP8 | B: Qwen3.6-27B-FP8 |
|---|---|---|
| Sentences: argument vs not, agreement / κ | 0.564 / 0.18 | 0.653 / 0.32 |
| Quality: mean abs. error / within 1 | 0.93 / 0.74 | 0.87 / 0.81 |
| Name recall (180 gold names) | 0.906 | 0.983 |
| Pair relation accuracy (5 classes) | 0.447 | 0.667 |
| P(direct) threshold for precision ≥ 0.8 | 0.5: precision 0.885 (23/26), recall 0.575 | 0.3: precision 0.917 (33/36), recall 0.825 |
| B answer span vs gold (Jaccard) | 0.536 | 0.627 |
| Projected full pass | 2.9 h | 9.3 h |

**Chosen: A (35B-A3B).** B was better on every quality measure, but its full pass (9.3 h) did not fit in the 5.4 h left in the job. A met every quality threshold of the gate.
- Note: the precision difference (0.885 vs 0.917) rests on 26 and 36 kept pairs, so it is within noise.

## Full pass (model A)

| Pass | Requests | Tokens in / out per request | Time | Parse errors | Cut at length limit |
|---|---|---|---|---|---|
| Speech | 90,216 (87,392 speeches) | 1,620 / 214 | 2 h 35 min | 1 | 1 |
| Pair | 84,839 | 1,157 / 34 | 43 min | 0 | 0 |

**Pair relations:**

| Relation | Pairs |
|---|---|
| none | 48,773 |
| direct | 17,133 |
| topic | 9,498 |
| personal | 8,173 |
| other | 1,262 |

- **13,503 pairs** have P(direct) ≥ 0.5 (the gate's threshold) and the argmax label "direct".
- They involve **11,282 distinct B speeches** and **11,252 distinct A speeches**.

**Directness score (calibration on gold, model A):** adding "directness ≥ 4" on top of P(direct) ≥ 0.5 keeps 6 gold pairs at precision 0.667, against 26 at 0.885 without it. A's directness score does not add precision, so S6 must not use the planned `MIN_DIRECTNESS = 4`: it would drop 74% of the direct pairs for nothing.

**Speech quality (A):**

| Quality | Speeches |
|---|---|
| 1 | 702 |
| 2 | 6,556 |
| 3 | 29,310 |
| 4 | 50,223 |
| 5 | 601 |

## Open issue: sentence roles are not usable as annotated

The sentence-role string (one letter per sentence) agrees poorly with gold. The two signs below point to the output format, not only the model.

**1. Agreement falls with sentence position** (exact role agreement with gold, by sentence index):

| Sentence index | 0–4 | 5–9 | 10–14 | 15–19 | 20+ |
|---|---|---|---|---|---|
| A (35B-A3B) | 0.55 | 0.41 | 0.26 | 0.17 | 0.22 |
| B (27B) | 0.63 | 0.56 | 0.50 | 0.43 | 0.36 |

The model writes all labels as one run of letters, and the further into the run, the less often a letter matches its sentence.

**2. Labels the build depends on are wrong:**
- "Crosstalk": model A's precision is 0.06; 98 of its 117 crosstalk labels are on gold argument sentences.
- 181 of the 745 gold argument sentences are labelled "procedural".

S6 uses these roles to cut the target spans:
- it trims frame/procedural/crosstalk at the edges;
- it rejects spans with procedural or reading sentences;
- it drops crosstalk sentences inside a span;
- it builds the position task from runs of argument sentences.

With these labels, S6 would delete real argument sentences from inside targets and reject many good spans.

Quality, stance, topic and name mentions are unaffected. Each mention carries its own sentence number.

**The format is the cause (local test, same model, roles only):** qwen3:8b via Ollama, thinking off, temperature 0, on the 100 gold speeches.

| Format | Exact agreement | κ argument vs not | Gold argument labelled crosstalk | Agreement by index (0–4 … 20+) |
|---|---|---|---|---|
| One letter string (as in the full pass) | 0.375 | 0.15 | 139 | 0.36 … 0.46 |
| Index-anchored `{"0":"A","1":"F",…}` | **0.715** | **0.48** | 8 | 0.62 … 0.86 |
| Anchored + reworded A/P/C definitions | 0.696 | 0.39 | 3 | 0.58 … 0.85 |

- The reworded definitions do not help.
- The fix keeps the gold raters' rubric unchanged and changes only the format.

**Fix (S4b, job 563271, run 2026-11-15):** an index-anchored roles pass, limited to the sentence windows S6 uses.
- **Windows:** 29,288 requests and 549,180 sentences, in priority order:
  1. B targets: 11,278 speeches;
  2. A prompts: 7,208;
  3. position pool: 6,321;
  4. random corpus-map sample: 1,408;
  5. rejected replies for DPO: 2,981.
- **Code:**
  - `scripts/v7/uhem/job_roles.sh`, `s4_roles.sbatch`, `upload_roles.sh`;
  - `scripts/v7/s4_roles_eval.py` (gate);
  - roles task in `s4_annotate.py` and `prompts.py`;
  - `s4_prepare.py roles`.
- **Gate:** both H200 models label the gold speeches first. A model must beat the free local result (exact ≥ 0.715). The faster 35B-A3B is chosen unless the 27B is ≥ 0.05 better.
- **Estimated run:** about 50 min (35B-A3B) or 1.7 h (27B), from measured rates and token counts. The cap is 2 h 15 min.
- **S6 change:** S6 now reads roles only from this pass. Sentences outside a window count as unknown.

## S4b result (job 563271)

- **Approved;** ran 43 min 17 s, about **277 core-hours**.
- **Total S4 on UHeM:** about 1,770 core-hours, 7.1% of the 25,000 shared budget.
- **Output:** 29,288 requests, 0 parse errors. Every window was fully labelled.
- **Location:** `data/processed/v7/uhem/out/roles/` (md5-checked); gate report `out/roles/v7_s4_roles.md`.

| Index-anchored roles, 100 gold speeches | A: 35B-A3B | B: 27B |
|---|---|---|
| Exact role agreement with gold | **0.817** (was 0.400 in the one-string form) | 0.825 (was 0.551) |
| Argument vs not, κ | **0.687** (was 0.18) | 0.699 (was 0.32) |
| Crosstalk precision / recall | 0.69 / 0.38 | 0.74 / 0.38 |
| Gold argument labelled crosstalk / procedural | 4 / 8 | 1 / 6 |
| Exact agreement by index (0–4 … 20+) | 0.76 … 0.89 | 0.77 … 0.94 |

**Chosen: A.** B was not ≥ 0.05 better on either measure, and A is three times faster.
- The position drift is gone: later sentences now agree as well as early ones.
- Crosstalk recall stays low (0.38). S6 therefore also trims floor requests at span edges by rule (see `reports/v7_s5_s6.md`).
