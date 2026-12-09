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

Replacements in kept speeches: {'alliance': 1160, 'party_full': 52373, 'party_abbrev': 47944, 'person_full': 32784, 'person_sayin': 23230, 'person_bare': 30395, 'person_apostrophe': 3286, 'person_honorific': 659, 'collapsed_name_lists': 36}

Bare surnames replaced (rare as ordinary words): 744. Skipped surnames (ordinary word, province, nationality/institution word or ≤ 2 letters), with lowercase corpus count: Tüm (39791), Yeni (38443), Madde (32760), Doğru (31877), Özel (25807), Temel (19941), Geldi (14642), Su (12614), Parti (12376), Yüce (11372), Güzel (11200), Başkan (11163), Tan (11067), Uzun (11064), Sürekli (10113), Kurum (9397), Savaş (7016), Küçük (6425), Can (5807), Kara (5721), Kaynak (4982), Genç (4872), Bakan (4349), Güven (3813), İşler (3708), Birlik (3591), Bak (3568), Ürün (3526), Özgür (3475), Eksik (3454), Kan (3258), Erkek (3201), Şeker (3024), Baş (2852), Demir (2835), Toprak (2790), Zengin (2634), Gider (2321), Taş (2319), Oran (2231), Tüzel (2172), Öz (2164), Yeşil (2056), Kahraman (2038), Bilen (1878), Üstün (1557), Sağlam (1451), Düzgün (1416), Ayrım (1381), Gönül (1354), Doğan (1347), Emir (1283), Bayram (1243), Şükür (1136), Beyaz (1131), Sert (1101), Güneş (1099), Onur (1078), Balık (1065), Yurttaş (932), Köylü (883), Şanlı (834), Bal (773), Koca (766), Eser (751), Temelli (687), Işık (663), Bağış (659), Çelik (654), Özen (630), Erbaş (616), Ünlü (614), Dağ (598), Kalsın (594), Kalkan (586), Çirkin (562), Zorlu (552), Sağlar (547), Aydınlık (532), Sarı (496), Kuş (479), İnce (479), İçten (469), Aydın (435), Cesur (422), Çiçek (408), Usta (403), Satır (370), Gül (357), Kart (346), Dursun (323), Yiğit (313), Tatlı (303), Hürriyet (295), Üçer (283), Bakır (276), Dindar (273), Taşkın (263), Okur (258), Yaşar (256), Ayar (250), Şık (248), Keskin (246), Güler (240), Ata (230), Sürücü (227), Gök (224), Sapan (223), Arı (219), Çalışkan (218), Gümüş (206), Çetin (203), Akın (200), Kurtulmuş (193), Kuzu (191), Ören (188), Aslan (184), Kök (180), Çanak (180), Kaya (178), Gür (169), Kurt (163), Kılıç (156), Erdem (146), Yaman (145), Oruç (144), Yıldız (141), Seçer (135), Akar (132), Engin (131), Çam (121), Çığlık (120), Dal (120), Kurtulan (114), Ayna (112), Kışla (106), Bekle (106), Yanık (105), Kaptan (105), Başaran (104), Soluk (102), Kılavuz (102), Soylu (101), Kaçar (97), Yıldırım (96), Yılmaz (93), Gülüm (93), Konuk (92), Durmaz (87), Candan (86), Çınar (83), Önder (83), Âlâ (81), Ödünç (80), Okutan (79), Berber (79), Günaydın (74), Bozkurt (71), Dede (71), Ok (70), İpek (68), Kasap (67), Barut (66), Aksak (65), Akış (64), Safi (63), Kesici (60), Topal (58), Şafak (56), Emre (54), Irmak (54), Göçer (52), Bostan (51), İsen (51), Bulut (50), Uçar (48), Şahin (46), Dönmez (46), Köprülü (45), Özlü (45), Cevheri (45), Bilgin (41), Bülbül (39), Nazlı (38), Koç (38), Öğüt (37), Gazel (37), Yel (36), Avcı (35), Erenler (35), Biçer (34), Kahveci (33), Muş (33), Irgat (33), Kayan (33), Kartal (33), Korkmaz (32), Balta (31), Uca (31), Tunç (29), Torun (29), Uysal (29), Ceylan (27), Ergin (26), Bağcı (26), Yokuş (25), Ş (25), Susam (23), Kaçmaz (23), Bozkır (22), Yavuz (22), Çakar (22), Yeniçeri (21), Uslu (21), Soydan (20), Coşkun (20), Denizli (1), Çankırı (0), Adıyaman (0), Türk (0), Türkmen (0), Bingöl (0), Karaman (0), Ök (0)

Most frequent remaining `… Parti(si)` phrases (should be generic, not real parties): `Ana Muhalefet Partisi` (44), `İktidar Partisi` (13), `Baas Partisi` (8), `Demokrasi Partisi` (6), `Özgürlükler Partisi` (6), `İşçi Partisi` (5), `Yeşiller Partisi` (5), `Çin Komünist Partisi` (5), `Özgürlükler Hareketi Partisi` (4), `Sosyalist Parti` (3), `Komünist Parti` (3), `Komünist Partisi` (3), `Türkiye Komünist Partisi` (3), `Kürdistan Özgürlük Partisi` (3), `Almanya Sol Parti` (2), `Sosyalist Demokrasi Partisi` (2), `Halkçı Parti` (2), `Sosyal Demokrasi Partisi` (2), `Barış Partisi` (2), `Demokrat Türkiye Partisi` (2), `Arap Baas Partisi` (2), `Nazi Partisi` (2), `Kürdistan Sosyalist Partisi` (2), `Siyasi Parti` (2), `Halkların Partisi` (2)

## Examples

Rebuttal pairs found: 67,162; position-speech candidates: 72,977.

Pair relatedness (all pairs): 52,903 have a known topic on both sides, of which 17,245 share the topic; 1,041 pairs involve an off-agenda (`gündem dışı`) speech. Pairs with the same topic or a `Genel` side: 31,504. Pairs with different known topics rescued by word overlap (content-word Jaccard ≥ 0.0335, the median of same-topic pairs): 8,659; dropped: 26,999. Pairs kept: 40,163.

Dropped for > 2048 tokens with any candidate tokenizer: {'rebuttal': 5617, 'position': 0} (per tokenizer: {'qwen3.5-9b': 5617, 'gemma-4-12b': 1394, 'gemma-4-e4b': 1394}).

Pools after the token filter: {'train': {'rebuttal': 31178, 'position': 63810}, 'val': {'rebuttal': 1174, 'position': 3244}, 'test': {'rebuttal': 2194, 'position': 5923}}

| Split | Examples | Rebuttal | Position | Date range |
|---|---|---|---|---|
| train | 24,000 | 16,800 | 7,200 | 2011-07-04 – 2021-06-30 |
| val | 500 | 350 | 150 | 2021-07-06 – 2021-12-22 |
| test | 300 | 210 | 90 | 2022-01-04 – 2022-11-16 |

## Topic distribution (train)

| Topic | Turkish | Examples | Share |
|---|---|---|---|
| Civil Rights | Vatandaşlık Hakları | 3,600 | 15.0% |
| Law and Crime | Hukuk ve Suç | 3,563 | 14.8% |
| Government Operations | Hükümet İşleyişi | 2,257 | 9.4% |
| Macroeconomics | Makro Ekonomi | 1,796 | 7.5% |
| International Affairs | Dışişleri | 1,671 | 7.0% |
| Education | Eğitim | 1,278 | 5.3% |
| Agriculture | Tarım | 1,270 | 5.3% |
| Genel | Genel | 1,252 | 5.2% |
| Health | Sağlık | 1,208 | 5.0% |
| Labor | Çalışma | 1,162 | 4.8% |
| Defense | Savunma | 682 | 2.8% |
| Environment | Çevre | 637 | 2.7% |
| Housing | Barınma | 593 | 2.5% |
| Domestic Commerce | Yurtiçi Ticaret | 528 | 2.2% |
| Transportation | Ulaşım | 526 | 2.2% |
| Energy | Enerji | 515 | 2.1% |
| Public Lands | Kamu Arazileri | 400 | 1.7% |
| Immigration | Göç | 309 | 1.3% |
| Social Welfare | Sosyal Refah | 295 | 1.2% |
| Culture | Kültür | 193 | 0.8% |
| Technology | Teknoloji | 150 | 0.6% |
| Foreign Trade | Uluslararası Ticaret | 115 | 0.5% |

## Token length percentiles (train, full chat format)

| Tokenizer | p50 | p90 | p95 | p99 | max |
|---|---|---|---|---|---|
| qwen3.5-9b | 1136 | 1748 | 1946 | 2033 | 2048 |
| gemma-4-12b | 1064 | 1634 | 1821 | 1911 | 1982 |
| gemma-4-e4b | 1064 | 1634 | 1821 | 1911 | 1982 |

## Samples: rebuttal (shortened)

- **Topic:** Konu: Hükümet İşleyişi
  - **User:** Rakibin konuşması: Sayın Başkanım, konuşmacımız Cumhurbaşkanına ait olan bir sözü ifade etti orada. Siz o sözü arkadaşımızın söylediği şekilde bir değerlendirmeyle bir cevap veriyorsunuz. Bakın, hayır. Bakın, sizin yanlış anladığınız bir konu olduğunu ifade ediyorum. Tutanakları getirip bakarsanız, siz yanlış anladığınız bir konu üzerinden arkadaşımızı eleştiriyorsunuz. Şimdi, burası tabii milletin kürsüsü. Burada hakaret olmamak kaydıyla en sert eleştirilere herkes tahammül …
  - **Assistant:** Kimsenin sizin aynanıza ihtiyacı yok, siz aynayı kendinize bir tutun da görün kendinizi ne durumdasınız. Burada rejim değişikliğini dillerine pelesenk yapmışlar. Rejim değişikliği yok arkadaşlar. Türkiye Cumhuriyeti devleti bakidir, baki kalacaktır. Burada hükûmet etme sistemi tartışılıyor ve hükûmet etme sisteminin değişikliği söz konusudur. Ne demek? Bir tarafta parlamenter sistem, diğer tarafta cumhurbaşkanlığı sistemi; bunun millete gitmesi kadar doğal bir şey …
- **Topic:** Konu: Savunma
  - **User:** Rakibin konuşması: Sayın Başkan, öncelikle, zorunlu askerliğin olmadığı, vicdani ret hakkının tartışılabildiği bir zeminde konuşulamamasının bir eksiklik olduğunu düşünüyorum. Türkiye Barolar Birliği ile Türkiye Emekli Astsubaylar Derneğinin düzenlediği bir sempozyumda 2005-2015 arasında çatışmalarda yaşamını yitiren asker sayısının 818, aynı dönemde intihar sonucu yaşamını yitiren asker sayısının ise 934 kişi olduğu söyleniyor. Sorum şu: Son on yılda çatışmalarda yaşamını yitiren asker …
  - **Assistant:** Tarihimizde askerî varlığımız değişik süreçlerden geçmiştir. İki yüz yıl önce Yeniçeri Ocağının kapatılmasının ardından Asakir-i Mansure-i Muhammediyye ordusu kuruldu, askerlik ise çok az bir maaşla, kısa olmak üzere tam on iki yıl oldu. İmparatorluğun ilk üç asrında dünyanın en önemli askerî gücünü oluşturan Osmanlı ordusu 17'nci yüzyıldan itibaren değişen askerî sistemlere ayak uydurmak için imparatorluğun son üç yüz yılını ise …
- **Topic:** Konu: Vatandaşlık Hakları
  - **User:** Rakibin konuşması: Bugün değişikliğini tartıştığımız yasa tasarısının uygulaması üzerinden aslında bir yıl geçmiş olmasına rağmen hâlâ uygulamada aksaklıklar olduğu iddiasıyla değişiklik yapmaya çalışıyoruz. Yani 36 maddelik bir değişiklik bir yıl içinde hâlâ çözülememişse demek ki şu an yapılan tasarı da bir yıl sonra ya da daha kısa bir süre sonra yeni aksaklıklarla başka bir tasarı olarak önümüze gelecek bir konu …
  - **Assistant:** Biraz önce aldığımız bir habere göre, Erzurum Milletvekilimiz [KİŞİ]'in annesi rahmetli olmuş. Başsağlığı dileklerimizi iletiyoruz. Merhumeye Allah'tan rahmet diliyoruz. Yarın, 20 Temmuz Perşembe günü Erzurum Merkez Narmanlı Camisi'nde ikindi namazını müteakip cenaze defnedilecek. Tekrar, [KİŞİ] ve ailesine başsağlığı dileklerimizi iletiyoruz. Bu arada, [PARTİ]'ne mensup Divan üyesi [KİŞİ] bugün bir rahatsızlık geçirdi, aldığımız bilgiye göre, arkadaşlarımızın aldığı bilgiye göre stent takılmış. …

## Samples: position (shortened)

- **Topic:** Konu: Vatandaşlık Hakları
  - **User:** Konuşmanın girişi: Geçtiğimiz hafta Türkiye Büyük Millet Meclisinde, Genel Kurulda ülkemizin de geleceğini derinden etkileyecek Anayasa değişiklik önergesiyle ilgili 19 tane gizli oylama yaptık. Meclis İdare Amiri olarak ve bir hukukçu olarak, yaptığımız işlerin ne kadarının doğru olduğunu, neler yaptığımızı yüce heyetinizle paylaşmak istiyorum. Görev: Konuşmayı gerekçeli ve tutarlı biçimde sürdür.
  - **Assistant:** Bu sebeple bu grup önerisini verdik. Değerli arkadaşlarım, bir kere, gizlilikten anlaşılması gereken şeyi farklı anlamayı benim ne hukukçu mantığım ne de orta zekâlı bir insan olarak duruşum kabul etmiyor. Zaten dünyada da bunun herhangi bir örneği yok. Anayasa Terimleri Sözlüğü'nde gizlilik şöyle açıklanmış: "Hem oy kullanırken kimseye görülmeme hem de kullanılan oyu kimsenin görmemesi şeklinde gerçekleşir." demiş çok net, …
- **Topic:** Konu: Makro Ekonomi
  - **User:** Konuşmanın girişi: Değerli milletvekilleri, görüşmekte olduğumuz kanun teklifi Meclise 16 madde olarak gelmiştir. Gelir Vergisi Kanunu ile Bazı Kanunlarda Değişiklik Yapılmasına Dair Kanun Teklifi'nin adı bile Komisyonda değiştirilmiştir. Görev: Konuşmayı gerekçeli ve tutarlı biçimde sürdür.
  - **Assistant:** Yapılan ekleme ve çıkarmalar sonucunda 26 madde olarak Genel Kurula gelmiştir. Buradan anlaşılan, teklif aceleye getirilerek hazırlanmıştır. Komisyon tutanaklarını incelediğimizde teklif sahibinin toplantılara hiç katılmadığı anlaşılmaktadır. Komisyon üyelerinin sorularına teklif sahibi değil, Sayın Bakan cevap vermiştir. Bu hâliyle Genel Kurula gelen düzenleme, tasarı görünümlü teklif olarak kayıtlara geçmiştir. Kanun teklifi aralarında hiçbir bağlantı bulunmayan birden fazla kanunu ilgilendirmektedir. İlk geldiği …
- **Topic:** Konu: Makro Ekonomi
  - **User:** Konuşmanın girişi: Bu arada tabii ki, gece gündüz koşturan… Hakikaten gecemiz gündüzümüz yok. Görev: Konuşmayı gerekçeli ve tutarlı biçimde sürdür.
  - **Assistant:** 15 Temmuz ihanet girişiminde, burada, bu Meclisteyken, yüce Meclisteyken, bu Türkiye Büyük Millet Meclisi bombalanırken, içeri girerken, üzerimize binlerce kurşunla ateş edilirken o gece İstanbul'a gidecektik 23.50 uçağıyla ve ertesi gün de Başbakanımızın başkanlığında toplanıp pazartesi günü Bakanlar Kurulundan çıkarak Türkiye'de büyüme seferberliği, ihracat seferberliği için yeni kararlarımızı açıklayacaktık ve yine de açıkladık, yine de Türkiye on beş aydan bu …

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
- **Rebuttal relatedness (agreed after review)**: when both A and B have a known topic, it must be the same; pairs with a `Genel` side are kept. Before this rule only 33% of such pairs shared a topic. Fallback (agreed): same-topic pairs alone gave too few training rebuttals for the 70% share, so a pair with different topics is kept when its content-word overlap (Jaccard of lower-cased 6+ letter words) is at least the median overlap of same-topic pairs.
- **Rebuttal topic**: the topic of speech A, or of B when A is `Genel`.
- **Token filter**: an example is kept only if it fits 2,048 tokens with every candidate tokenizer (unsloth/Qwen3.5-9B, unsloth/gemma-4-12b-it, unsloth/gemma-4-E4B-it), so the data stays valid whichever model wins Step 3.
- **Topic labels** come from the corpus's own Turkish metadata (`-meta.tsv`); only `Sosyal refah` was re-cased.

## Licence

ParlaMint-TR 5.0 is distributed under CC BY 4.0. Cite: Erjavec, T. et al., ParlaMint 5.0, CLARIN.SI, http://hdl.handle.net/11356/2004. Changes: cleaning, anonymisation, deduplication, pairing into chat examples.
