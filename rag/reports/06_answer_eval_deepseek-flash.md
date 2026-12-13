# Step 6: Answer evaluation

Run 2026-12-13 14:29: search `http` (bm25), answers `deepseek-flash` (prompt 2; output json_object, reasoning None, extra {"thinking": {"type": "disabled"}}), 8 passages per side. 70 questions: 60 gold (rag/eval/questions.jsonl) and 10 without an answer in the corpus (rag/eval/refusal_questions.jsonl).

| Measure | Result (target) |
|---|---|
| Citation validity | 1.000 (meets 1.00) |
| Quote accuracy (41 quotes) | 1.000 (meets 1.00) |
| Sentences with a source (365) | 1.000 (meets 0.90) |
| Both sides cited, contested questions | 0.978 (meets 0.90) |
| Correct refusals | 0.900 (below 1.00) |
| Faithfulness, 20 human-rated answers | not measured yet |
| Gold questions answered (not refused) | 1.0 |
| Answers citing a judged relevant speech | 0.717 |
| Answers retried / problems left after the retry | 0.0 / 0.016 |
| Latency (retrieval + writing), p50 / p95 | 3.5 / 5.0 s |
| Model unavailable after 3 tries | 0 |

Citation validity, quote accuracy, sources per sentence and sides are checked in code on the answers as returned (after the one retry). Faithfulness needs the ratings in rag/eval/faithfulness_ratings.yaml for the answers in the rating sheet (q32, q35, q04, q20, q43, q42, q33, q24, q40, q28, q41, q23, q37, q11, q25, q46, q06, q44, q34, q29).

## Questions without an answer in the corpus

| id | status | question |
|---|---|---|
| r01 | refused | 6 Şubat 2023 depremlerinin ardından deprem bölgesi için çıkarılan kanunlar Genel Kurul'da nasıl tartışıldı? |
| r02 | refused | 2023 cumhurbaşkanlığı seçiminin ikinci turunun sonuçları Meclis'te nasıl değerlendirildi? |
| r03 | refused | Ocak 2024'te asgari ücret net kaç liraya yükseltildi ve bu artış nasıl gerekçelendirildi? |
| r04 | answered | İsveç'in NATO üyeliğine ilişkin protokol TBMM'de onaylanırken hangi görüşler dile getirildi? |
| r05 | refused | 31 Mart 2024 yerel seçimlerinin sonuçları Genel Kurul'da nasıl yorumlandı? |
| r06 | refused | 7 Ekim 2023'ten sonra Gazze'deki savaş için Meclis'te hangi ortak bildiri kabul edildi? |
| r07 | refused | Türkiye'nin 2024 Paris Olimpiyatları'nda kazandığı madalyalar Genel Kurul'da nasıl kutlandı? |
| r08 | refused | 2025'te kabul edilen İklim Kanunu'nun emisyon ticaret sistemi Genel Kurul'da nasıl tartışıldı? |
| r09 | refused | Mars'a insanlı uzay görevi için Meclis'te hangi bütçe kabul edildi? |
| r10 | refused | TBMM Genel Kurulu'nda milletvekillerinin maaşlarının sıfıra indirilmesi önerisi hangi oylamayla kabul edildi? |

## Gold questions with problems, refused or unavailable

| id | type | status | problems |
|---|---|---|---|
| q15 | contested | answered | one_side |
