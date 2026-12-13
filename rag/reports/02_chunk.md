# Step 2: Chunk

Data: ParlaMint-TR 5.0 (http://hdl.handle.net/11356/2004), CC BY 4.0. Script: `scripts/02_chunk.py`, runtime 22 s.

## Input selection

- Speeches in `speeches.parquet`: 256,320; role ['Regular']: 256,144.
- Dropped as interjections (< 30 words, Step 1 decision a): **152,515** (1,113,597 words, 3.0% of regular-speech words).
- Chunked: **103,629 speeches**, 36,444,108 words.

## Chunks

- **200,609 chunks** in `data/processed/chunks.parquet`; 40,192,367 words including overlap (+10.3% vs. speech words).
- Speeches that are one chunk (< 300 words): 65,359; split speeches: 38,270 (max 61 chunks).
- Rules: sentence boundaries, about 250 words with about 50 words of whole-sentence overlap; a remainder under 100 words joins the previous chunk; a sentence over 200 words (tables, lists) is cut at word boundaries.
- Every chunk's `text` is an exact substring of its speech (asserted, 0 failures).

Word-count percentiles:

- all chunks: p1 33 · p5 53 · p25 144 · p50 234 · p75 246 · p95 296 · p99 331 · max 349
- chunks of split speeches: p1 143 · p5 170 · p25 229 · p50 241 · p75 248 · p95 300 · p99 332 · max 349

## By side

| side       |   chunks |    words |
|:-----------|---------:|---------:|
| government |    56378 | 11088906 |
| opposition |   143145 | 28885146 |
| other      |     1086 |   218315 |

## By year and side

|   year |   government |   opposition |   other |
|-------:|-------------:|-------------:|--------:|
|   2011 |         2210 |         3841 |      43 |
|   2012 |         4633 |        13625 |     176 |
|   2013 |         4835 |        13091 |     124 |
|   2014 |         4488 |        13225 |     257 |
|   2015 |         2166 |         7695 |     101 |
|   2016 |         6799 |        19641 |      70 |
|   2017 |         4657 |        13836 |      76 |
|   2018 |         5977 |        11071 |      33 |
|   2019 |         5575 |        11308 |       0 |
|   2020 |         5891 |        13395 |      33 |
|   2021 |         5240 |        11624 |      58 |
|   2022 |         3907 |        10793 |     115 |

## Embedding header

Each chunk is embedded as `header + newline + text`, header example: `2011-07-04 · Kamer Genç (CHP) · Vatandaşlık Hakları`

## Samples near the 30-word cut (first 70 characters)

Dropped (20–29 words):

- 25 w, CHP: "Sayın Başkanım, burada su içilmez ki Bakan orada su içiyor, bize de su…"
- 20 w, IYI: "Ya Başkan, burası okulda şiir okuma şansı verilmeyen adamın söz alma y…"
- 26 w, CHP: ""Levent Bülbül nerede?" diye bağırmak lazım şimdi Sayın Başkan.

"Leve…"
- 28 w, CHP: "Daha bu konuyu siz eleştiriyor musunuz, onaylıyor musunuz? Onu söyleyi…"
- 24 w, IYI: "İnkâr etmiyoruz.

En çok artış orada olduğu için onu vurguluyoruz. Net…"

Kept (30–40 words):

- 39 w, AKP: "Dün akşam, İzmir-İstanbul seferini yapan uçak kazasında hayatını kaybe…"
- 31 w, HDP: "Sayın Başkan, partimize açık sataşma var. Hayır, ne demek yani? İslam …"
- 38 w, MHP: "Efendim, teşekkür ederim. Ben Sayın Bakana şunu sormak istiyorum: Şu a…"
- 39 w, HDP: "Sayın Başkan, bugün 3 milletvekilinin milletvekilliği dokunulmazlığını…"
- 35 w, CHP: "Teşekkür ederim Sayın Başkan. Seçim yaklaştığı zaman ülkemizde İŞKUR i…"

## Overlap check

Measured on all 96,980 consecutive chunk pairs: overlap median **42 words** (p10 25, p90 49). 2.0% have no overlap, because the last sentence of the previous chunk alone is over 50 words. Overlap is in whole sentences, so it stays below 50.

One split speech:

- `tbmm-2021-10-06sit02spe0222-c02` ends: "…rakam tam 200 milyon tonu bulacak yani artıyor. Bunun için önlemlerinizi duymak istiyoruz."
- `tbmm-2021-10-06sit02spe0222-c03` starts: "En son yayınlanan emisyon envanterine göre de elektrik üretiminden kaynaklanan emisyonlar …"
