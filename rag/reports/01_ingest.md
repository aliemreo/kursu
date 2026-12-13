# Step 1: Ingest

Data: ParlaMint-TR 5.0 (http://hdl.handle.net/11356/2004), CC BY 4.0. Script: `scripts/01_ingest.py`, runtime 23 s on 6 CPU workers.

## Output

- `data/processed/speeches.parquet`: **256,320 speeches** that are not by the chair (256,144 Regular, 176 Guest), 37,573,072 words after cleaning.
- `data/processed/votes.parquet`: **44,950 vote outcomes** detected in the chair's paragraphs (35,993 accepted, 8,957 rejected), each with the paragraph ID, position and up to 300 characters of context.
- Chair rows left out of the speeches: 194,642.
- Paragraphs empty after cleaning (only `[[...]]` or stage notes): 0; speeches left with no text: 0.
- Speeches whose rows disagree on speaker, party, status or role: 0.
- Speeches with more than one specific CAP topic: 20,504 (the topic with the most words wins; `Other`/`Mix` only when nothing else is present).

Columns: `speech_id, Text_ID, pos, date, year, term, role, speaker_id, speaker_name, gender, minister, party, party_name_tr, party_name_en, party_status, side, topic, topic_tr, text, para_ids, n_paras, word_count`.

## Word-count distribution (cleaned speeches)

p10 3 · p25 4 · p50 13 · p75 119 · p90 496 · p95 717 · p99 1515 · max 12367

| words | n |
|---|---:|
| <10 | 114,257 |
| 10-29 | 38,393 |
| 30-79 | 18,869 |
| 80-299 | 44,119 |
| 300-999 | 33,807 |
| 1000-2999 | 6,689 |
| 3000+ | 186 |

Most speeches are short interjections. The tables below use speeches with **≥ 80 words** (84,801, 33.1%), which hold 94.4% of all words.

## Per year

|   year |   speeches |   words |   speeches_80w |
|-------:|-----------:|--------:|---------------:|
|   2011 |       8081 | 1138561 |           2078 |
|   2012 |      23122 | 3450812 |           6605 |
|   2013 |      24207 | 3390100 |           6663 |
|   2014 |      26107 | 3457403 |           6619 |
|   2015 |      17185 | 1867903 |           4158 |
|   2016 |      39037 | 4994514 |          11183 |
|   2017 |      26654 | 3430211 |           8136 |
|   2018 |      20577 | 3129808 |           8045 |
|   2019 |      17389 | 3148924 |           7744 |
|   2020 |      19999 | 3633929 |           8939 |
|   2021 |      18452 | 3188249 |           7585 |
|   2022 |      15510 | 2742658 |           7046 |

## Side (derived) by year, speeches ≥ 80 words

|   year |   government |   opposition |   other |
|-------:|-------------:|-------------:|--------:|
|   2011 |          718 |         1348 |      12 |
|   2012 |         1671 |         4847 |      87 |
|   2013 |         1638 |         4973 |      52 |
|   2014 |         1487 |         5059 |      73 |
|   2015 |          891 |         3221 |      46 |
|   2016 |         2731 |         8421 |      31 |
|   2017 |         2058 |         6046 |      32 |
|   2018 |         2733 |         5295 |      17 |
|   2019 |         2721 |         5020 |       3 |
|   2020 |         2896 |         6027 |      16 |
|   2021 |         2457 |         5081 |      47 |
|   2022 |         2042 |         4904 |     100 |

## Party_status → side (all speeches)

|                              |      n |
|:-----------------------------|-------:|
| ('-', 'government')          |   6332 |
| ('-', 'other')               |    969 |
| ('Coalition', 'government')  |  94251 |
| ('Opposition', 'opposition') | 154768 |

## Top parties by side, speeches ≥ 80 words

|                           |     n |
|:--------------------------|------:|
| ('CHP', 'opposition')     | 32525 |
| ('AKP', 'government')     | 20301 |
| ('HDP', 'opposition')     | 13330 |
| ('MHP', 'opposition')     |  8782 |
| ('IYI', 'opposition')     |  4900 |
| ('MHP', 'government')     |  3715 |
| ('BDP', 'opposition')     |   302 |
| ('-', 'other')            |   208 |
| ('EMEP', 'other')         |   174 |
| ('Saadet', 'opposition')  |   120 |
| ('TIP', 'opposition')     |   110 |
| ('Memleket', 'other')     |    99 |
| ('BDP;DBP', 'opposition') |    73 |
| ('BBP', 'opposition')     |    51 |
| ('DBP', 'other')          |    31 |

## Topic, speeches ≥ 80 words

|                                               |     n |
|:----------------------------------------------|------:|
| ('Civil Rights', 'Vatandaşlık Hakları')       | 14328 |
| ('Law and Crime', 'Hukuk ve Suç')             | 11093 |
| ('Macroeconomics', 'Makro Ekonomi')           |  6784 |
| ('Mix', 'Karışık')                            |  5606 |
| ('Government Operations', 'Hükümet İşleyişi') |  5303 |
| ('Agriculture', 'Tarım')                      |  5018 |
| ('International Affairs', 'Dışişleri')        |  4809 |
| ('Education', 'Eğitim')                       |  4082 |
| ('Labor', 'Çalışma')                          |  3931 |
| ('Health', 'Sağlık')                          |  3840 |
| ('Other', 'Diğer')                            |  3294 |
| ('Environment', 'Çevre')                      |  2244 |
| ('Defense', 'Savunma')                        |  2176 |
| ('Domestic Commerce', 'Yurtiçi Ticaret')      |  1898 |
| ('Energy', 'Enerji')                          |  1891 |
| ('Transportation', 'Ulaşım')                  |  1853 |
| ('Housing', 'Barınma')                        |  1819 |
| ('Public Lands', 'Kamu Arazileri')            |  1343 |
| ('Social Welfare', 'Sosyal Refah')            |   983 |
| ('Immigration', 'Göç')                        |   868 |
| ('Culture', 'Kültür')                         |   659 |
| ('Technology', 'Teknoloji')                   |   568 |
| ('Foreign Trade', 'Uluslararası Ticaret')     |   411 |

## Short samples (first 80 characters)

- `tbmm-2012-04-05sit01spe0131` Sadullah Ergin, AKP, 2012-04-05, Hukuk ve Suç, 80 words: "Gayriinsani şartlarda olan cezaevlerimizi kapatıyoruz, daha modern, insanca barı…"
- `tbmm-2014-12-20sit03spe0266` Lütfü Türkkan, MHP, 2014-12-20, Karışık, 958 words: "Hazine garantisiyle ilgili konuşurken yap-işlet-devret modeliyle söze başlamanın…"
- `tbmm-2021-03-10sit01spe0030` Filiz Kerestecioğlu Demir, HDP, 2021-03-10, Hukuk ve Suç, 649 words: "Sanık avukatını sürekli dinlenen tanığa müdahaleleri sonrasında "Adalet arıyoruz…"

Vote samples:

- `tbmm-2018-10-10sit06spe0211par0001` accepted: "…Teklifin maddelerine geçilmesini oylarınıza sunuyorum: Kabul edenler… Kabul etmeyenler… Kabul edilmiştir."
- `tbmm-2017-02-14sit02spe0120par0283` accepted: "…Maddelerine geçilmesini oylarınıza sunuyorum: Kabul edenler… Kabul etmeyenler… Kabul edilmiştir."
- `tbmm-2016-12-12sit06spe0516par0637` accepted: "…04 Ekonomik İşler ve Hizmetler 45.778.000 Kabul edenler… Etmeyenler… Kabul edilmiştir."
