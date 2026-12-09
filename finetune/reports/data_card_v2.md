# Data card: Kürsü fine-tune dataset

**Source:** ParlaMint-TR 5.0, Turkish parliamentary corpus (http://hdl.handle.net/11356/2004), licence **CC BY 4.0**. Derived data: cleaned, anonymised and re-structured as chat examples.

## Counts after each filter (speech level)

| Stage | Speeches |
|---|---|
| All reconstructed speeches | 359,485 |
| Speaker_role = Regular | 256,144 |
| ≥ 80 raw words (pre-filter) | 84,812 |
| 80–1500 words after cleaning | 81,367 |
| Not procedural | 80,044 |
| ≤ 30% number tokens | 80,041 |
| Exact dedup (−7) | 80,034 |
| Near dedup, Jaccard ≥ 0.9 (−24) | 80,010 |

Procedural matches (first matching pattern):

- `söz talebi`: 514
- `yoklama`: 464
- `karar yeter sayısı`: 165
- `kabul edenler`: 115
- `kabul etmeyenler`: 31
- `oylarınıza sunuyorum`: 30
- `birleşimi kapatıyorum`: 3
- `birleşimi açıyorum`: 1

## Anonymisation

Replacements in kept speeches: {'alliance': 1160, 'party_full': 52374, 'party_abbrev': 47944, 'person_full': 32784, 'person_sayin': 23230, 'person_bare': 30395, 'person_apostrophe': 3286, 'person_honorific': 659, 'person_given_honorific': 4850, 'collapsed_name_lists': 36}

Bare surnames replaced (rare as ordinary words): 744. Skipped surnames (ordinary word, province, nationality/institution word or ≤ 2 letters), with lowercase corpus count: Tüm (39791), Yeni (38443), Madde (32760), Doğru (31877), Özel (25807), Temel (19941), Geldi (14642), Su (12614), Parti (12376), Yüce (11372), Güzel (11200), Başkan (11163), Tan (11067), Uzun (11064), Sürekli (10113), Kurum (9397), Savaş (7016), Küçük (6425), Can (5807), Kara (5721), Kaynak (4982), Genç (4872), Bakan (4349), Güven (3813), İşler (3708), Birlik (3591), Bak (3568), Ürün (3526), Özgür (3475), Eksik (3454), Kan (3258), Erkek (3201), Şeker (3024), Baş (2852), Demir (2835), Toprak (2790), Zengin (2634), Gider (2321), Taş (2319), Oran (2231), Tüzel (2172), Öz (2164), Yeşil (2056), Kahraman (2038), Bilen (1878), Üstün (1557), Sağlam (1451), Düzgün (1416), Ayrım (1381), Gönül (1354), Doğan (1347), Emir (1283), Bayram (1243), Şükür (1136), Beyaz (1131), Sert (1101), Güneş (1099), Onur (1078), Balık (1065), Yurttaş (932), Köylü (883), Şanlı (834), Bal (773), Koca (766), Eser (751), Temelli (687), Işık (663), Bağış (659), Çelik (654), Özen (630), Erbaş (616), Ünlü (614), Dağ (598), Kalsın (594), Kalkan (586), Çirkin (562), Zorlu (552), Sağlar (547), Aydınlık (532), Sarı (496), İnce (479), Kuş (479), İçten (469), Aydın (435), Cesur (422), Çiçek (408), Usta (403), Satır (370), Gül (357), Kart (346), Dursun (323), Yiğit (313), Tatlı (303), Hürriyet (295), Üçer (283), Bakır (276), Dindar (273), Taşkın (263), Okur (258), Yaşar (256), Ayar (250), Şık (248), Keskin (246), Güler (240), Ata (230), Sürücü (227), Gök (224), Sapan (223), Arı (219), Çalışkan (218), Gümüş (206), Çetin (203), Akın (200), Kurtulmuş (193), Kuzu (191), Ören (188), Aslan (184), Çanak (180), Kök (180), Kaya (178), Gür (169), Kurt (163), Kılıç (156), Erdem (146), Yaman (145), Oruç (144), Yıldız (141), Seçer (135), Akar (132), Engin (131), Çam (121), Çığlık (120), Dal (120), Kurtulan (114), Ayna (112), Bekle (106), Kışla (106), Kaptan (105), Yanık (105), Başaran (104), Kılavuz (102), Soluk (102), Soylu (101), Kaçar (97), Yıldırım (96), Yılmaz (93), Gülüm (93), Konuk (92), Durmaz (87), Candan (86), Önder (83), Çınar (83), Âlâ (81), Ödünç (80), Okutan (79), Berber (79), Günaydın (74), Bozkurt (71), Dede (71), Ok (70), İpek (68), Kasap (67), Barut (66), Aksak (65), Akış (64), Safi (63), Kesici (60), Topal (58), Şafak (56), Emre (54), Irmak (54), Göçer (52), İsen (51), Bostan (51), Bulut (50), Uçar (48), Şahin (46), Dönmez (46), Köprülü (45), Cevheri (45), Özlü (45), Bilgin (41), Bülbül (39), Koç (38), Nazlı (38), Öğüt (37), Gazel (37), Yel (36), Avcı (35), Erenler (35), Biçer (34), Kahveci (33), Muş (33), Irgat (33), Kayan (33), Kartal (33), Korkmaz (32), Balta (31), Uca (31), Torun (29), Uysal (29), Tunç (29), Ceylan (27), Ergin (26), Bağcı (26), Yokuş (25), Ş (25), Susam (23), Kaçmaz (23), Yavuz (22), Çakar (22), Bozkır (22), Uslu (21), Yeniçeri (21), Coşkun (20), Soydan (20), Denizli (1), Ök (0), Adıyaman (0), Türkmen (0), Karaman (0), Çankırı (0), Bingöl (0), Türk (0)

Most frequent remaining `… Parti(si)` phrases (should be generic, not real parties): `Ana Muhalefet Partisi` (44), `İktidar Partisi` (13), `Baas Partisi` (8), `Demokrasi Partisi` (6), `Özgürlükler Partisi` (6), `İşçi Partisi` (5), `Yeşiller Partisi` (5), `Çin Komünist Partisi` (5), `Özgürlükler Hareketi Partisi` (4), `Sosyalist Parti` (3), `Komünist Parti` (3), `Komünist Partisi` (3), `Türkiye Komünist Partisi` (3), `Kürdistan Özgürlük Partisi` (3), `Almanya Sol Parti` (2), `Sosyalist Demokrasi Partisi` (2), `Halkçı Parti` (2), `Sosyal Demokrasi Partisi` (2), `Barış Partisi` (2), `Demokrat Türkiye Partisi` (2), `Arap Baas Partisi` (2), `Nazi Partisi` (2), `Kürdistan Sosyalist Partisi` (2), `Siyasi Parti` (2), `Halkların Partisi` (2)

## Examples

Rebuttal pairs found: 24,923; position-speech candidates: 72,977.

Pairing v2: 5,410 of the consecutive other-side pairs have a rebuttal cue in B's first 150 words (4,278 strong, 1,132 only `biraz önce/evvel`); pairs kept: 5,410.

Dropped for > 2048 tokens with any candidate tokenizer: {'rebuttal': 360, 'position': 0} (per tokenizer: {'qwen3.5-9b': 360, 'gemma-4-12b': 89, 'gemma-4-e4b': 89}).

Pools after the token filter: {'train': {'rebuttal': 4654, 'position': 63810}, 'val': {'rebuttal': 185, 'position': 3244}, 'test': {'rebuttal': 211, 'position': 5923}}

| Split | Examples | Rebuttal | Position | Date range |
|---|---|---|---|---|
| train | 6,648 | 4,654 | 1,994 | 2011-07-11 – 2021-06-30 |
| val | 264 | 185 | 79 | 2021-07-06 – 2021-12-22 |
| test | 300 | 210 | 90 | 2022-01-04 – 2022-11-16 |

## Topic distribution (train)

| Topic | Turkish | Examples | Share |
|---|---|---|---|
| Civil Rights | Vatandaşlık Hakları | 1,478 | 22.2% |
| Law and Crime | Hukuk ve Suç | 1,241 | 18.7% |
| Government Operations | Hükümet İşleyişi | 595 | 9.0% |
| International Affairs | Dışişleri | 457 | 6.9% |
| Macroeconomics | Makro Ekonomi | 431 | 6.5% |
| Genel | Genel | 341 | 5.1% |
| Health | Sağlık | 278 | 4.2% |
| Education | Eğitim | 270 | 4.1% |
| Agriculture | Tarım | 250 | 3.8% |
| Labor | Çalışma | 225 | 3.4% |
| Defense | Savunma | 181 | 2.7% |
| Housing | Barınma | 147 | 2.2% |
| Environment | Çevre | 118 | 1.8% |
| Energy | Enerji | 115 | 1.7% |
| Transportation | Ulaşım | 101 | 1.5% |
| Domestic Commerce | Yurtiçi Ticaret | 99 | 1.5% |
| Public Lands | Kamu Arazileri | 79 | 1.2% |
| Social Welfare | Sosyal Refah | 77 | 1.2% |
| Immigration | Göç | 69 | 1.0% |
| Technology | Teknoloji | 38 | 0.6% |
| Culture | Kültür | 35 | 0.5% |
| Foreign Trade | Uluslararası Ticaret | 23 | 0.3% |

## Token length percentiles (train, full chat format)

| Tokenizer | p50 | p90 | p95 | p99 | max |
|---|---|---|---|---|---|
| qwen3.5-9b | 1145 | 1671 | 1809 | 2010 | 2048 |
| gemma-4-12b | 1072 | 1561 | 1690 | 1877 | 1947 |
| gemma-4-e4b | 1072 | 1561 | 1690 | 1877 | 1947 |

## Samples: rebuttal (shortened)

- **Topic:** Konu: Hukuk ve Suç
  - **User:** Rakibin konuşması: Avukatsınız CMK 172/2'yi unutmayın. 172/2 der ki: "Bir konu savcılıkta görüşülmüş, mahkemede görüşülmüşse tekrar yeni bir belge elde edilmeden bu yeniden gündeme gelmez." Bakanlarla ilgili olan kısımlar, soruşturma vardı mademki memurlar niye yargılanmadı, ona engel bir durum mu var? Bugün hepsi soruşturulur. Hepsi gitti, takipsizlik kararı verildi. Şimdi siz, bu takipsizlik kararlarını görmeyeceksiniz, bu yargılamaları görmeyeceksiniz… Meclis soruşturma …
  - **Assistant:** Öneriyi veren bir grup olarak biraz önce [PARTİ] Grubu adına konuşan değerli hatibin de ifadelerini dikkate aldığımızda, 17-25 Aralık soruşturmasının darbe olduğuna, hukuka aykırılıkların yaşandığına, bir tezgâh olduğuna ilişkin ifadeleri dikkate aldığımızda, [PARTİ]'nin bu grup önerisini kabul edeceklerini göstermeleri bakımından oldukça önemliydi. Şimdi, işte, bakalım, bu iddialar, dedikleri iddialar sözde mi yoksa özde midir? Bugün şimdi oylama yapacağız, hodri meydan! …
- **Topic:** Konu: Dışişleri
  - **User:** Rakibin konuşması: Ama Sayın Siyasetçimiz konuşmasında, siyasetçi olmanın gereği olarak, siyaset yapmanın gereği olarak kullandığı ifadeyi, herhâlde maksadı aşan bir ifade olarak kendisi de kabul eder diye düşünüyorum. Çünkü, biz şu kürsüde konuşurken, her saniyesi, her dakikası millete ait olan bu aziz Mecliste gerginlik istemiyoruz, provokasyon istemiyoruz, Meclis çalışsın, milletin derdine derman olacak çalışmaları yapsın istiyoruz. O yüzden, biz gerilimin …
  - **Assistant:** Sayın Başkan, [KİŞİ]'ın bu kadar alınmasına doğrusu üzüldüm. Çünkü, Türkiye'yi yöneten siyasi iktidar olarak kimlerle iş birliği yapmıyorsunuz ki? Büyük Orta Doğu Projesi'yle, stratejik ortaklıkla, Avrupa Birliğiyle iyi ilişkiler… Sayın Başkanım, efendim, müsaade ederseniz… Sayın Başkanım, arkadaşım Sayın Grup Başkan Vekili grubumuza mensup bir sayın milletvekilinin konuşmasını yanlış anlama çekecek şekilde değerlendirdi. Lütfen, tutanaklara geçmesi açısından, müsaade ederseniz bir açıklama… …
- **Topic:** Konu: Barınma
  - **User:** Rakibin konuşması: Biraz önce anlatıldığı üzere, konu aslında tamamen, [PARTİ] iktidarının bugüne kadar sürdüregeldiği çözüm önerilerinden en önemlisi olan mülkiyet sorununu çözmektir. 1950 yılından bu yana, özellikle Sultanbeyli'deki tapuların bir bölümü iptal edilmiş, yüzde 27'si 2/B idi, 2/B'yi geçmiş dönemde muhalefetle birlikte yaptığımız çalışmalar sonucunda halletmiştik. Ancak, 9 bin dönüm arazinin asıl tapusu var, tapu iptal edilmiş. 1950'li yıllardan sonra, …
  - **Assistant:** Sayın Başkan, [KİŞİ] ismimi anarak, verdiğim bilgilerin de doğru olmadığını söyleyerek sataşmada bulunmuştur, söz istiyorum efendim. [KİŞİ]'ın konuşmasını üzüntüyle izledim. Bu, benim konuşmamın ne kadar doğru olduğunu gösteriyor. [KİŞİ] diyor ki: "O Maslak'taki arazi eski bir mevzu. O şimdi yok. Şimdi, Yenibosna'dan 74 dönüm büyüklüğünde bir arazi verilecek." Yani, her şey planlanmış, ayarlanmış, hangi arazi alınacak, karşılığında hangi arazi verilecek …

## Samples: position (shortened)

- **Topic:** Konu: Hükümet İşleyişi
  - **User:** Konuşmanın girişi: Yapılan plana göre dönemin İstanbul Büyükşehir Belediye Başkanı, millî… …görüş hareketinin başına geçecek ve Başbakan olacaktı. Görev: Konuşmayı gerekçeli ve tutarlı biçimde sürdür.
  - **Assistant:** Bu büyük amaca ulaşırken her yol mübahtı, haktı ve helaldi. Bu büyük projenin gerçekleştirilmesi için kapsamlı bir plan hazırlandı. Bu planın ekonomik boyutuna göre İstanbul Büyükşehir Belediyesi kaynakları imar… …ve ihaleler üzerinden seçilmiş şirketlere aktarılacak ve bu emanetçi şirketler gelecekte uygulanacak büyük planın finansörü olacaktı. Model başarıyla uygulandı. Değerli arkadaşlar, şu konuda sizinle anlaşalım: Biz, yolsuzluk konusundaki her suçlamayı ahlakımıza …
- **Topic:** Konu: Vatandaşlık Hakları
  - **User:** Konuşmanın girişi: Teşekkür ederim Sayın Başkan, zatıalinizi ve yüce Genel Kurulu saygıyla selamlıyorum efendim. 27 Mayıs 1960 tarihi, bizim için, üstünde düşünülmesi, ders alınması gereken "demokrasi tarihimizin en kara günü" diye nitelediğimiz bir gün. Görev: Konuşmayı gerekçeli ve tutarlı biçimde sürdür.
  - **Assistant:** Peşinen, Adnan Menderes, merhum Başbakan; Fatin Rüştü Zorlu, merhum Dışişleri Bakanı; Hasan Polatkan, merhum Maliye Bakanı, dış kaynaklı emperyal bir proje olarak da değerlendirdiğimiz 27 Mayıs askerî darbesinden sonra idam edildiler. Bu, demokrasimiz adına bir ayıptır, utançtır, hepimizin ibret alması gereken bir tablodur. Türkiye, işkencelisi, elektroniği, postallısı, postmoderni, kravatlısı, idamlısı, çeşitli darbelerle ve muhtıralarla son altmış yılı geçirdiyse bunların tümünün …
- **Topic:** Konu: Barınma
  - **User:** Konuşmanın girişi: Tapu Kanunu ve Bazı Kanunlarda Değişiklik Yapılmasına Dair Kanun Teklifi üzerine konuşuyoruz. Torba kanun niteliğindeki bu teklifle Tapu Kanunu, İmar Kanunu, Kat Mülkiyeti Kanunu, Türk Medeni Kanunu, Toprak Koruma ve Arazi Kullanımı Kanunu, Afet Riski Altındaki Alanların Dönüştürülmesi Hakkında Kanun, Hazineye Ait Taşınmaz Malların Değerlendirilmesi ve Katma Değer Vergisi Kanununda Değişiklik Yapılması Hakkında Kanun ile orman ve hazine …
  - **Assistant:** Yürürlüğe girerse sonuçları itibarıyla toplumun hayatını doğrudan etkileyecek böyle önemli bir teklifin yasalaşmadan önce sağlıklı bir istişare sürecinden geçtiğini söylemek mümkün değildir. Teknik kısımlarının yoğun olması dolayısıyla sağlıklı istişare için kamuoyu gündemine makul süre önce gelmesi, konuyla ilgili meslek odaları, üniversite çevreleri ve sivil toplum kuruluşları tarafından yeterli ölçüde tartışılması elbette daha doğru olurdu. Toplumu ikna etmenin yolu da aslında …

## Decisions and deviations from the plan

- **Speech key** is (`Text_ID`, `sit`, `spe`), and rebuttal pairs are built within one sitting (`sit`). Files hold 1–11 sittings each, so pairing across a whole file would mix sittings.
- **Word count** is measured after cleaning (2.2), so cleaning runs before the 80–1,500 filter.
- **Procedural list not extended.** Candidate patterns (`sataşma`, `söz istiyorum`, `usul tartışması`, `grup önerisinin`, `tutanaklara geç`) were reviewed on samples. They match argued speeches, and replies to personal attacks (`sataşma`) are good rebuttal material. The fixed list also drops some argued speeches that only mention a vote (e.g. `yoklama`); this costs about 1.6% of speeches.
- **Opening salutation**: up to 3 leading segments made only of greeting words are removed, and the next letter is upper-cased (unless the text starts with a digit).
- **Alliances** (`Cumhur İttifakı`, `Millet İttifakı`) become `[İTTİFAK]`, because they name real party blocs. The plan does not mention them.
- **Titles**: `Başkan`, `Bakan` and similar are MP surnames, but `Sayın Başkan` is the chair. Title words are excluded from the `Sayın + surname` rule.
- **Ordinary-word threshold**: a surname is ordinary if its lowercase form occurs ≥ 20 times in the corpus (50M words). With 3, real leaders such as Bahçeli (11) and Babacan (14) stayed in the text.
- **Apostrophe rule (beyond the plan)**: an ordinary-word surname followed by an apostrophe suffix (`Soylu'nun`, `Akar'ın`) is replaced. Turkish writes suffixes on ordinary words without an apostrophe, so this form is always a name. The same surnames are also replaced before an honorific (`Yıldırım Bey`, `Soylu Hanım`). Provinces and nationality words are excluded.
- **Known limit**: an ordinary-word surname used bare with no suffix or honorific (e.g. `Soylu diyor`) stays, as the plan requires. Step 5 should count these in its leak check.
- **Name lists**: runs of 3+ `[KİŞİ]` (read-out signatory lists) are collapsed to one.
- **One target per speech**: each speech is the assistant answer in at most one example per split.
- **Rebuttal pairs v2 (agreed after the v1 evaluation)**: replaces plan step 2.5's 'B within the next 3 kept speeches'. A is the kept speech directly before B (other side, other speaker), and B's first 150 words address the previous speaker or what they said (`sayın hatip`, `konuşmacı`, `dediniz`, `iddia etti`, `sataş`, `69'a göre`, `cevap vermek istiyorum`, ... or `biraz önce`). On 100 labelled training-year pairs (`reports/rebuttal_labels.md`), this rule gave 82% real replies to A (14/17) and no non-replies; `biraz önce` alone ~73%. No topic rule: the cue links B to A. The v1 pairs answered the opponent in only about 22% of cases (calibration in `reports/eval_report_rep1.1.md`).
- **Given name + honorific (v2)**: a speaker's given name directly before `Bey/Hanım` (`Zeyid Bey`) is replaced by `[KİŞİ]`; found while labelling.
- **Topic cap 25% (agreed for v2)**: Plan step 2.7 caps each CAP topic at 15%. Real rebuttals cluster in Civil Rights and Law and Crime, so 15% dropped ~950 of 4,654 real training rebuttals; we chose to relax the cap to keep them.
- **Rebuttal topic**: the topic of speech A, or of B when A is `Genel`.
- **Token filter**: an example is kept only if it fits 2,048 tokens with every candidate tokenizer (unsloth/Qwen3.5-9B, unsloth/gemma-4-12b-it, unsloth/gemma-4-E4B-it), so the data stays valid whichever model wins Step 3.
- **Topic labels** come from the corpus's own Turkish metadata (`-meta.tsv`); only `Sosyal refah` was re-cased.

## Licence

ParlaMint-TR 5.0 is distributed under CC BY 4.0. Cite: Erjavec, T. et al., ParlaMint 5.0, CLARIN.SI, http://hdl.handle.net/11356/2004. Changes: cleaning, anonymisation, deduplication, pairing into chat examples.
