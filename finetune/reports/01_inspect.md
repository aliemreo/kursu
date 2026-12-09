# Step 1: Corpus inspection

Data: ParlaMint-TR 5.0, http://hdl.handle.net/11356/2004, licence CC BY 4.0.

Files: 1335 sittings, 681,052 rows (paragraphs), 359,485 reconstructed speeches.

## Structural checks

- Columns (24): `Text_ID, ID, Title, Date, Body, Term, Session, Meeting, Sitting, Agenda, Subcorpus, Lang, Speaker_role, Speaker_MP, Speaker_minister, Speaker_party, Speaker_party_name, Party_status, Party_orientation, Speaker_ID, Speaker_name, Speaker_gender, Speaker_birth, Topic`
- Problems: none
- `Sitting` values: {'-': 681052}; `Agenda` values: {'-': 681052}
- `Lang` values: {'Turkish': 681052}
- Speeches whose paragraphs are interleaved with other rows: 115,513 (32.1%)
- Speeches with more than one `Speaker_role`: 0; with more than one `Party_status`: 0

## Per year

| Year | Files | Rows | Speeches | Regular speeches |
|---|---|---|---|---|
| 2011 | 56 | 23,373 | 11,003 | 8,075 |
| 2012 | 133 | 60,063 | 31,734 | 23,110 |
| 2013 | 132 | 62,507 | 32,860 | 24,197 |
| 2014 | 135 | 67,763 | 35,015 | 26,092 |
| 2015 | 85 | 45,322 | 22,876 | 17,176 |
| 2016 | 153 | 101,564 | 53,458 | 38,994 |
| 2017 | 118 | 69,681 | 37,016 | 26,642 |
| 2018 | 106 | 56,257 | 30,456 | 20,568 |
| 2019 | 104 | 47,295 | 25,966 | 17,384 |
| 2020 | 117 | 55,282 | 29,751 | 19,993 |
| 2021 | 104 | 50,664 | 26,813 | 18,408 |
| 2022 | 92 | 41,281 | 22,537 | 15,505 |

## Rows by speaker role and party status

| Role | Party_status | Rows | Share |
|---|---|---|---|
| Regular | Opposition | 294,671 | 43.3% |
| Regular | Coalition | 179,812 | 26.4% |
| Chairperson | Coalition | 106,233 | 15.6% |
| Chairperson | Opposition | 77,150 | 11.3% |
| Regular | - | 11,714 | 1.7% |
| Chairperson | - | 11,259 | 1.7% |
| Guest | - | 213 | 0.0% |

Totals by role: {'Chairperson': 194642, 'Regular': 486197, 'Guest': 213}; by status: {'Opposition': 371821, 'Coalition': 286045, '-': 23186}

## Topics

Speech-level topic = most common paragraph topic weighted by words, ignoring `Other`/`Mix`, else `Genel`. Turkish label = most frequent label in `-meta.tsv` for the same rows.

| Topic | Turkish label (meta.tsv) | Rows | Row share | Speeches | Speech share |
|---|---|---|---|---|---|
| Other | Diğer | 432,663 | 63.5% | 0 | 0.0% |
| Law and Crime | Hukuk ve Suç | 39,525 | 5.8% | 23,653 | 6.6% |
| Mix | Karışık | 39,494 | 5.8% | 0 | 0.0% |
| Civil Rights | Vatandaşlık Hakları | 36,493 | 5.4% | 21,892 | 6.1% |
| Macroeconomics | Makro Ekonomi | 19,859 | 2.9% | 12,104 | 3.4% |
| Government Operations | Hükümet İşleyişi | 15,803 | 2.3% | 9,807 | 2.7% |
| International Affairs | Dışişleri | 13,731 | 2.0% | 7,877 | 2.2% |
| Agriculture | Tarım | 10,914 | 1.6% | 7,543 | 2.1% |
| Health | Sağlık | 9,475 | 1.4% | 6,109 | 1.7% |
| Education | Eğitim | 9,277 | 1.4% | 6,172 | 1.7% |
| Labor | Çalışma | 9,258 | 1.4% | 6,248 | 1.7% |
| Defense | Savunma | 6,437 | 0.9% | 4,181 | 1.2% |
| Domestic Commerce | Yurtiçi Ticaret | 5,667 | 0.8% | 3,799 | 1.1% |
| Environment | Çevre | 5,255 | 0.8% | 3,519 | 1.0% |
| Transportation | Ulaşım | 5,152 | 0.8% | 3,390 | 0.9% |
| Housing | Barınma | 4,889 | 0.7% | 3,114 | 0.9% |
| Energy | Enerji | 4,812 | 0.7% | 3,203 | 0.9% |
| Public Lands | Kamu Arazileri | 3,044 | 0.4% | 2,094 | 0.6% |
| Social Welfare | Sosyal refah | 2,603 | 0.4% | 1,660 | 0.5% |
| Immigration | Göç | 2,153 | 0.3% | 1,350 | 0.4% |
| Technology | Teknoloji | 2,126 | 0.3% | 1,403 | 0.4% |
| Culture | Kültür | 1,244 | 0.2% | 879 | 0.2% |
| Foreign Trade | Uluslararası Ticaret | 1,178 | 0.2% | 730 | 0.2% |
| Genel | - | 0 | 0.0% | 228,758 | 63.6% |

## Word counts of reconstructed regular speeches

After removing `[[...]]` only. n = 256,144; mean 147; in 80–1,500 words: 82,206 (32.1%)

| Percentile | 5 | 10 | 25 | 50 | 75 | 90 | 95 | 99 |
|---|---|---|---|---|---|---|---|---|
| Words | 2 | 3 | 4 | 13 | 119 | 496 | 718 | 1517 |

| Words | Speeches | Share |
|---|---|---|
| 0–19 | 142,825 | 55.8% |
| 20–49 | 18,492 | 7.2% |
| 50–79 | 10,015 | 3.9% |
| 80–149 | 30,616 | 12.0% |
| 150–299 | 13,490 | 5.3% |
| 300–499 | 15,426 | 6.0% |
| 500–799 | 14,032 | 5.5% |
| 800–1499 | 8,640 | 3.4% |
| 1500–2999 | 2,422 | 0.9% |
| 3000+ | 186 | 0.1% |

### Regular speeches with 80–1,500 words

By party status: {'Opposition': 58507, 'Coalition': 19685, '-': 4014}

| Topic | Speeches | Share |
|---|---|---|
| Civil Rights | 14,023 | 17.1% |
| Law and Crime | 10,821 | 13.2% |
| Genel | 8,793 | 10.7% |
| Macroeconomics | 6,332 | 7.7% |
| Government Operations | 5,121 | 6.2% |
| Agriculture | 4,940 | 6.0% |
| International Affairs | 4,460 | 5.4% |
| Education | 3,960 | 4.8% |
| Labor | 3,845 | 4.7% |
| Health | 3,746 | 4.6% |
| Environment | 2,173 | 2.6% |
| Defense | 2,075 | 2.5% |
| Transportation | 1,828 | 2.2% |
| Domestic Commerce | 1,814 | 2.2% |
| Energy | 1,812 | 2.2% |
| Housing | 1,788 | 2.2% |
| Public Lands | 1,313 | 1.6% |
| Social Welfare | 954 | 1.2% |
| Immigration | 856 | 1.0% |
| Culture | 626 | 0.8% |
| Technology | 541 | 0.7% |
| Foreign Trade | 385 | 0.5% |

## Most frequent `[[...]]` comments

65,479 comments, 1,120 distinct.

| Comment (first 80 chars) | Count |
|---|---|
| İstanbul | 6,595 |
| Mikrofon otomatik cihaz tarafından kapatıldı | 4,372 |
| CHP sıralarından alkışlar | 3,072 |
| Devam | 2,923 |
| AK PARTİ sıralarından alkışlar | 2,201 |
| İzmir | 1,927 |
| Elektronik cihazla yoklama yapıldı | 1,813 |
| Ankara | 1,687 |
| Adana | 1,584 |
| Bursa | 1,561 |
| TL | 1,559 |
| Elektronik cihazla oylama yapıldı | 1,533 |
| Mersin | 1,520 |
| Antalya | 1,206 |
| Manisa | 1,144 |
| Kocaeli | 1,130 |
| Balıkesir | 1,087 |
| Diyarbakır | 1,067 |
| Hatay | 1,029 |
| x | 979 |
| Aydın | 929 |
| Gaziantep | 927 |
| Tekirdağ | 770 |
| Muğla | 723 |
| Çanakkale | 671 |
| Kayseri | 636 |
| Denizli | 604 |
| Samsun | 550 |
| Konya | 532 |
| Van | 530 |

## Parenthesised notes left outside `[[...]]` that match the cleaning words

12,934 notes, 703 distinct.

| Note (first 80 chars) | Count |
|---|---|
| CHP sıralarından alkışlar | 4,598 |
| AK PARTİ sıralarından alkışlar | 3,184 |
| AK PARTİ sıralarından gürültüler | 663 |
| HDP sıralarından alkışlar | 530 |
| İYİ Parti sıralarından alkışlar | 284 |
| AK PARTİ sıralarından “Bravo” sesleri, alkışlar | 277 |
| CHP sıralarından gürültüler | 265 |
| İYİ PARTİ sıralarından alkışlar | 256 |
| CHP sıralarından “Bravo” sesleri, alkışlar | 222 |
| MHP sıralarından alkışlar | 220 |
| MHP ve AK PARTİ sıralarından alkışlar | 175 |
| AK PARTİ ve MHP sıralarından alkışlar | 146 |
| CHP ve İYİ PARTİ sıralarından alkışlar | 103 |
| İYİ PARTİ ve CHP sıralarından alkışlar | 79 |
| AK PARTİ ve Bakanlar Kurulu sıralarından alkışlar | 76 |

## Parties in metadata

| Speaker_party | English name | Rows |
|---|---|---|
| AKP | Justice and Development Party | 286,045 |
| CHP | Republican People's Party | 201,425 |
| HDP | Peoples' Democratic Party | 94,447 |
| MHP | Nationalist Movement Party | 78,278 |
| IYI | İYİ Party | 15,246 |
| BDP | Peace and Democracy Party | 2,201 |
| - | - | 1,198 |
| TIP | Workers' Party of Turkey | 693 |
| Saadet | Felicity Party | 413 |
| EMEP | Labour Party | 276 |
| BBP | Great Unity Party | 199 |
| BDP;DBP | Peace and Democracy Party;Democratic Regions Party | 189 |
| DBP | Democratic Regions Party | 113 |
| Memleket | Homeland Party | 107 |
| DP | Democratic Party | 76 |
| ANAP | Motherland Party | 69 |
| DEVA | Democracy and Progress Party | 68 |
| Zafer | Victory Party | 5 |
| DYP | True Path Party | 3 |
| eParti | Electronic Democracy Party | 1 |

| Speaker_party (meta.tsv) | Turkish name | Rows |
|---|---|---|
| AKP | Adalet ve Kalkınma Partisi | 286,045 |
| CHP | Cumhuriyet Halk Partisi | 201,425 |
| HDP | Halkların Demokratik Partisi | 94,447 |
| MHP | Milliyetçi Hareket Partisi | 78,278 |
| IYI | İYİ Parti | 15,246 |
| BDP | Barış ve Demokrasi Partisi | 2,201 |
| - | - | 1,198 |
| TIP | Türkiye İşçi Partisi | 693 |
| Saadet | Saadet Partisi | 413 |
| EMEP | Emek Partisi | 276 |
| BBP | Büyük Birlik Partisi | 199 |
| BDP;DBP | Barış ve Demokrasi Partisi;Demokratik Bölgeler Partisi | 189 |
| DBP | Demokratik Bölgeler Partisi | 113 |
| Memleket | Memleket Partisi | 107 |
| DP | Demokrat Parti | 76 |
| ANAP | Anavatan Partisi | 69 |
| DEVA | Demokrasi ve Atılım Partisi | 68 |
| Zafer | Zafer Partisi | 5 |
| DYP | Doğru Yol Partisi | 3 |
| eParti | Elektronik Demokrasi Partisi | 1 |
