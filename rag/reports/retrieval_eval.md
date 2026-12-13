# Step 4: Retrieval evaluation

Data: ParlaMint-TR 5.0 (http://hdl.handle.net/11356/2004), CC BY 4.0. Scripts: `scripts/04_eval_retrieval.py` (run 8.9 min), `scripts/04_bias_check.py`. Gold set: `eval/questions.jsonl`, 60 questions (15 fact, 45 contested, 18 topics, 1-5 judged relevant speeches each), reviewed and approved before the run; see `eval/questions_review.md`.

Placement during the run: reranker CUDA, query embedder CPU, vectors CPU (Step 3 GPU policy, RAG budget 2164 MiB).

## Two views of the gold set

Each gold speech was found either by phrase matching only (**R**, 223), by phrase matching and also in the question's bge-m3 top 5 (**D+R**, 68), or only in that dense top 5 (**D**, 8). The 76 of 299 speeches (25%) that came through the dense top 5 were surfaced by the same model with almost the same query as the `dense` configuration, so the **all-gold** view favours dense retrieval. The **R-only** view (phrase-matched speeches only; all 60 questions keep at least one) removes that, but leans towards lexical matching instead. Neither view is neutral, so the choice uses the **worst case** of the two.

## Results

| Configuration | recall@10 all | recall@10 R-only | **worst case** | MRR@10 all | MRR@10 R-only | hit@10 all | recall@50 all | recall@10 fact / contested (all) | p50 ms | p95 ms |
|---|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|
| `bm25_prefix5` | 0.190 | 0.178 | **0.178** | 0.320 | 0.239 | 0.700 | 0.525 | 0.173 / 0.196 | 2 | 3 |
| `bm25_snowball` | 0.204 | 0.207 | **0.204** | 0.385 | 0.252 | 0.700 | 0.492 | 0.230 / 0.196 | 1 | 2 |
| `dense` | 0.364 | 0.181 | **0.181** | 0.525 | 0.196 | 0.917 | 0.628 | 0.417 / 0.347 | 237 | 444 |
| `hybrid_prefix5` | 0.281 | 0.223 | **0.223** | 0.442 | 0.270 | 0.767 | 0.679 | 0.310 / 0.271 | 268 | 466 |
| `hybrid_snowball` | 0.281 | 0.205 | **0.205** | 0.450 | 0.276 | 0.833 | 0.666 | 0.323 / 0.267 | 235 | 418 |
| `hybrid_prefix5+rerank` **(chosen)** | 0.323 | 0.229 | **0.229** | 0.379 | 0.260 | 0.850 | – | 0.370 / 0.307 | 963 | 1066 |
| `hybrid_snowball+rerank` | 0.318 | 0.227 | **0.227** | 0.377 | 0.254 | 0.850 | – | 0.380 / 0.298 | 955 | 1049 |
| `hybrid_prefix5+rerank_cpu_settings` | 0.281 | 0.223 | **0.223** | 0.385 | 0.286 | 0.767 | – | 0.310 / 0.271 | 535 | 662 |
| `hybrid_prefix5+rerank_cpu_settings`, **all on CPU** | 0.281 | – | – | 0.385 | – | 0.767 | – | 0.310 / 0.271 | 4448 | 4801 |

**Choice rule:** highest worst-case recall@10 (then MRR@10 all) among configurations with p95 ≤ 2000 ms, the retrieval share of the 15 s target. The CPU-settings row is the fallback when the GPU is full, not a candidate.

**Chosen: `hybrid_prefix5+rerank`.**

## Differences against the chosen configuration (paired bootstrap over questions, 95% CI)

| Configuration | Δ recall@10 all | Δ recall@10 R-only | Δ MRR@10 all | Δ MRR@10 R-only |
|---|---|---|---|---|
| `bm25_prefix5` | +0.133 [+0.083, +0.186] | +0.051 [+0.001, +0.101] | +0.059 [-0.068, +0.185] | +0.021 [-0.085, +0.123] |
| `bm25_snowball` | +0.118 [+0.063, +0.180] | +0.023 [-0.037, +0.079] | -0.006 [-0.125, +0.116] | +0.008 [-0.091, +0.109] |
| `dense` | -0.042 [-0.100, +0.017] | +0.048 [+0.000, +0.098] | -0.146 [-0.249, -0.041] | +0.064 [-0.013, +0.145] |
| `hybrid_prefix5` | +0.042 [-0.013, +0.095] | +0.007 [-0.049, +0.057] | -0.063 [-0.174, +0.050] | -0.010 [-0.092, +0.072] |
| `hybrid_snowball` | +0.042 [-0.007, +0.093] | +0.025 [-0.020, +0.070] | -0.071 [-0.171, +0.032] | -0.016 [-0.097, +0.067] |
| `hybrid_snowball+rerank` | +0.004 [-0.017, +0.027] | +0.003 [-0.025, +0.031] | +0.002 [-0.018, +0.026] | +0.006 [-0.013, +0.029] |
| `hybrid_prefix5+rerank_cpu_settings` | +0.042 [-0.013, +0.095] | +0.007 [-0.049, +0.057] | -0.006 [-0.097, +0.082] | -0.026 [-0.096, +0.042] |

Δ = chosen − this configuration. A CI that excludes 0 is a reliable difference on this gold set.

## Balance on contested questions (top 10 chunks)

| Configuration | Party_status share | side share | both sides in top 10 |
|---|---|---|---:|
| `bm25_prefix5` | {'Opposition': 0.769, 'Coalition': 0.158, '-': 0.073} | {'opposition': 0.769, 'government': 0.216, 'other': 0.016} | 71% |
| `bm25_snowball` | {'Opposition': 0.753, 'Coalition': 0.153, '-': 0.093} | {'opposition': 0.753, 'government': 0.236, 'other': 0.011} | 78% |
| `dense` | {'Opposition': 0.747, 'Coalition': 0.2, '-': 0.053} | {'opposition': 0.747, 'government': 0.249, 'other': 0.004} | 87% |
| `hybrid_prefix5` | {'Opposition': 0.747, 'Coalition': 0.178, '-': 0.076} | {'opposition': 0.747, 'government': 0.244, 'other': 0.009} | 80% |
| `hybrid_snowball` | {'Opposition': 0.738, 'Coalition': 0.198, '-': 0.064} | {'opposition': 0.738, 'government': 0.258, 'other': 0.004} | 78% |
| `hybrid_prefix5+rerank` | {'Opposition': 0.698, 'Coalition': 0.207, '-': 0.096} | {'opposition': 0.698, 'government': 0.291, 'other': 0.011} | 84% |
| `hybrid_snowball+rerank` | {'Opposition': 0.702, 'Coalition': 0.204, '-': 0.093} | {'opposition': 0.702, 'government': 0.282, 'other': 0.016} | 87% |
| `hybrid_prefix5+rerank_cpu_settings` | {'Opposition': 0.747, 'Coalition': 0.178, '-': 0.076} | {'opposition': 0.747, 'government': 0.244, 'other': 0.009} | 80% |

Corpus base rate (chunks): government 28.1%, opposition 71.4%, other 0.5%. Retrieval follows the corpus imbalance, so Step 5 has to select evidence per side (for example the top chunks of each side from the top 50) instead of taking the overall top 10.

## CPU fallback

With everything on the CPU, the CPU-settings configuration (rerank top 10 × 256 tokens) gives recall@10 0.281 at p50 4448 ms / p95 4801 ms. Its top 10 equals the same settings on the GPU (overlap mean 10.0 of 10, min 10), so fp32 on CPU and fp16 on GPU rank the same.

## Failures of the chosen configuration (recall@10 = 0 on all gold): 9

Phrase check of their top 10 chunks against the question's own gold phrases (`Y` = phrases inside the date window, `p` = phrases but outside the window, `.` = no match): 58 of 90 retrieved chunks are `Y`. Most of these failures retrieved on-topic speeches that are missing from the 1-5 speech gold lists, i.e. they are gaps in the judgments, not misses. Several `p` cases are relevant too: the date windows were set narrower than the debate actually ran (for example EYT was already discussed in 2014).

- **q04** (contested, Çalışma) `ppppYYYYYY`: Emeklilikte yaşa takılanların talepleri karşısında iktidar ve muhalefet ne söyledi?
  - top 3 retrieved: 2014-07-19 · Faruk Çelik (AKP) · Çalışma | 2014-07-23 · Erol Dora (HDP) · Çalışma | 2014-07-19 · Süleyman Çelebi (CHP) · Çalışma
- **q14** (contested, Hukuk ve Suç) `pppppppppp`: 15 Temmuz darbe girişiminin ardından ilan edilen olağanüstü hal Meclis'te nasıl değerlendirildi?
  - top 3 retrieved: 2016-10-12 · İsmail Faruk Aksu (MHP) · Hukuk ve Suç | 2017-05-03 · Yılmaz Tunç (AKP) · Vatandaşlık Hakları | 2017-01-03 · İsmail Faruk Aksu (MHP) · Hukuk ve Suç
- **q18** (contested, Vatandaşlık Hakları) `YYYYpppYYp`: 2016'da milletvekili dokunulmazlıklarının kaldırılması hangi gerekçelerle desteklendi ve eleştirildi?
  - top 3 retrieved: 2016-04-20 · Bülent Turan (AKP) · Vatandaşlık Hakları | 2016-05-17 · Yusuf Başer (AKP) · Vatandaşlık Hakları | 2016-05-17 · Zekeriya Birkan (-) · Hukuk ve Suç
- **q23** (fact, Vatandaşlık Hakları) `YYYYYYYY.Y`: Ailenin korunması ve kadına karşı şiddetin önlenmesine dair 6284 sayılı Kanun'un uygulanmasıyla ilgili hangi sorunlar dile getirildi?
  - top 3 retrieved: 2015-12-15 · Sema Ramazanoğlu (AKP) · Sosyal Refah | 2016-11-25 · Emine Yavuz Gözgeç (AKP) · Vatandaşlık Hakları | 2017-10-03 · Ayşe Keşir (AKP) · Sosyal Refah
- **q33** (contested, Savunma) `YYYYYYYYYY`: S-400 hava savunma sisteminin satın alınması hakkında milletvekilleri ne söyledi?
  - top 3 retrieved: 2019-05-29 · Muhammed Levent Bülbül (MHP) · Savunma | 2018-12-17 · Hulusi Akar (AKP) · Savunma | 2018-12-17 · Aydın Adnan Sezgin (IYI) · Savunma
- **q42** (contested, Enerji) `YYYYYYYYYY`: Akkuyu Nükleer Santrali hakkında Meclis'te hangi görüşler dile getirildi?
  - top 3 retrieved: 2014-10-22 · Ali Rıza Öztürk (CHP) · Enerji | 2013-04-02 · Ali Öz (MHP) · Enerji | 2015-03-02 · Alim Işık (MHP) · Enerji
- **q45** (contested, Çevre) `ppppYppp.p`: Kaz Dağları'ndaki maden projesi ve ağaç kesimleri Meclis'te nasıl gündeme geldi?
  - top 3 retrieved: 2011-11-16 · Abdullah Levent Tüzel (EMEP) · Çevre | 2017-12-19 · Mehmet Tüm (CHP) · Çevre | 2020-10-13 · Murat Çepni (HDP) · Çalışma
- **q53** (contested, Barınma) `pYYYYYY.Yp`: İmar barışı düzenlemesi hangi gerekçelerle savunuldu ve eleştirildi?
  - top 3 retrieved: 2022-04-07 · Hayrettin Nuhoğlu (IYI) · Barınma | 2018-05-10 · Serdal Kuyucuoğlu (CHP) · Barınma | 2018-12-26 · Süreyya Sadi Bilgiç (AKP) · Vatandaşlık Hakları
- **q60** (fact, Sosyal Refah) `YYYYYYYpYY`: Engelli bireylerin istihdamı ve evde bakım maaşı konusunda Meclis'te hangi talepler dile getirildi?
  - top 3 retrieved: 2014-05-13 · Celal Dinçer (CHP) · Karışık | 2018-12-06 · Hülya Nergis (AKP) · Sosyal Refah | 2018-12-05 · Ömer Fethi Gürer (CHP) · Karışık

## The reranker

- Reranking the top 50 raises recall@10 from 0.281 to 0.323 (all) and 0.223 to 0.229 (R-only) (Δ recall@10 all +0.042 [-0.013, +0.095], R-only +0.007 [-0.049, +0.057]), but these gains are **not statistically reliable** on 60 questions, and MRR@10 goes down on the all-gold view (0.442 → 0.379).
- It costs about 695 ms per query on the GPU and ~1.4 GB of VRAM (Step 3).
- The CPU-fallback settings rerank only the top 10, so they reorder but cannot change which 10 chunks are shown: their recall@10 equals hybrid without reranking by construction.
- Decision: keep the reranker on the GPU path (it wins on recall@10 in both views, as the plan asks), but treat it as optional. If the GPU is needed for the fine-tuned model, plain hybrid retrieval is a near-equal, GPU-free alternative. Step 5 can re-check this with answer quality.

## Caveats

- **Judgments are incomplete.** Each question lists only 1-5 relevant speeches; most topics have many more. A relevant speech not on the list counts as a miss, so absolute recall is a lower bound and only differences between configurations are meaningful.
- Relevance was judged from ~250-character snippets, not full speeches.
- The two gold views pull in opposite directions (dense vs lexical); configurations that rank well in both are the robust choice. Differences between the top hybrid configurations are small; see the CIs.
- Latency is per query on this laptop with the query embedder on the CPU (GPU budget policy), after one warm-up query.
