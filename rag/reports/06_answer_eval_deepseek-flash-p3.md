# Step 6: Answer evaluation

Run 2026-12-13 14:51: search `http` (bm25), answers `deepseek-flash` (prompt 3; output json_object, reasoning None, extra {"thinking": {"type": "disabled"}}), 8 passages per side. 21 questions: 20 gold (rag/eval/questions.jsonl) and 1 without an answer in the corpus (rag/eval/refusal_questions.jsonl).

| Measure | Result (target) |
|---|---|
| Citation validity | 1.000 (meets 1.00) |
| Quote accuracy (7 quotes) | 1.000 (meets 1.00) |
| Sentences with a source (120) | 1.000 (meets 0.90) |
| Both sides cited, contested questions | 1.000 (meets 0.90) |
| Correct refusals | 1.000 (meets 1.00) |
| Faithfulness, 20 human-rated answers | not measured yet |
| Gold questions answered (not refused) | 1.0 |
| Answers citing a judged relevant speech | 0.8 |
| Answers retried / problems left after the retry | 0.0 / 0.1 |
| Latency (retrieval + writing), p50 / p95 | 3.8 / 4.5 s |
| Model unavailable after 3 tries | 0 |

Citation validity, quote accuracy, sources per sentence and sides are checked in code on the answers as returned (after the one retry). Faithfulness needs the ratings in rag/eval/faithfulness_ratings.yaml for the answers in the rating sheet (q35, q43, q04, q24, q32, q28, q33, q20, q42, q40, q46, q25, q23, q41, q11, q06, q37, q44, q29, q34).

## Questions without an answer in the corpus

| id | status | question |
|---|---|---|
| r04 | refused | İsveç'in NATO üyeliğine ilişkin protokol TBMM'de onaylanırken hangi görüşler dile getirildi? |

## Gold questions with problems, refused or unavailable

| id | type | status | problems |
|---|---|---|---|
| q11 | fact | answered | one_side |
| q41 | fact | answered | one_side |
