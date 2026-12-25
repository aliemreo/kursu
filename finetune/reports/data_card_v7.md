# Data card v7: real, aligned rebuttals

Data: ParlaMint-TR 5.0 (http://hdl.handle.net/11356/2004), CC BY 4.0. Derived data: cleaned, structured and annotated.

Pipeline: `scripts/v7/` (plan in README.md, "v7 data pipeline"). Targets are real MP sentences; the only edits are generic phrases in place of names and the removal of crosstalk sentences. 2022 is not read. Stage reports: `reports/v7_s1_structure.md`, `v7_s2_candidates.md`, `v7_gold.md`, `v7_s4_pilot.md`, `v7_ceiling.md`.

## What the corpus contains (annotator, random sample of non-procedural speeches 2011-2021)

Share of words by sentence role, per slot, with mean speech quality and the share of speeches rated 4-5.

| Slot | Words | argument | frame | procedural | crosstalk | personal | reading | ceremony | questions | Quality | ≥ 4 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL | 685,905 | 87% | 3% | 2% | 1% | 1% | 1% | 3% | 2% | 3.50 | 58% |
| aleyhinde | 9,248 | 95% | 2% | 1% | 0% | 0% | 0% | 2% | 0% | 3.61 | 65% |
| arastirma | 3,392 | 93% | 4% | 1% | 0% | 1% | 0% | 0% | 1% | 3.62 | 67% |
| butce | 27,958 | 85% | 4% | 1% | 1% | 1% | 4% | 3% | 2% | 3.46 | 59% |
| grup_adina | 104,903 | 92% | 3% | 1% | 0% | 1% | 1% | 2% | 1% | 3.72 | 75% |
| grup_onerisi | 12,904 | 84% | 4% | 4% | 2% | 2% | 1% | 3% | 0% | 3.63 | 67% |
| gundem_disi | 28,597 | 83% | 5% | 0% | 0% | 1% | 1% | 10% | 1% | 3.65 | 67% |
| kanun | 20,821 | 90% | 4% | 4% | 0% | 0% | 1% | 1% | 0% | 3.62 | 67% |
| lehinde | 11,217 | 88% | 4% | 3% | 0% | 1% | 3% | 0% | 0% | 3.72 | 74% |
| onerge | 124,208 | 90% | 3% | 2% | 0% | 1% | 1% | 1% | 1% | 3.62 | 67% |
| oneri_aleyhinde | 29,058 | 92% | 3% | 1% | 0% | 1% | 0% | 2% | 0% | 3.73 | 74% |
| oneri_lehinde | 30,906 | 93% | 2% | 1% | 0% | 1% | 1% | 3% | 0% | 3.77 | 77% |
| sahsi_adina | 13,870 | 87% | 5% | 1% | 0% | 1% | 0% | 5% | 0% | 3.68 | 71% |
| satasma | 18,967 | 82% | 3% | 5% | 2% | 5% | 1% | 0% | 2% | 3.02 | 22% |
| soru_cevap | 6,571 | 67% | 4% | 5% | 0% | 2% | 1% | 1% | 20% | 3.51 | 57% |
| unlabelled | 233,024 | 84% | 4% | 2% | 1% | 2% | 1% | 5% | 3% | 3.45 | 55% |
| yerinden_60 | 10,261 | 79% | 4% | 7% | 3% | 1% | 0% | 6% | 1% | 3.34 | 45% |

## Counts

| Stage | Count |
|---|---|
| speeches_with_roles | 29196 |
| pairs_annotated | 84839 |
| pairs_direct | 13503 |
| drop:directness_or_empty_span | 6 |
| rebuttal_candidates | 6157 |
| pref_candidates | 2292 |
| drop:opp_too_short | 449 |
| drop:target_too_short | 2022 |
| drop:target_procedural_or_reading_inside | 1480 |
| drop:b_quality | 752 |
| drop:target_empty | 146 |
| drop:target_personal | 272 |
| position_candidates | 9948 |
| threshold_p_direct | 0.5 |
| S5 mention_absent_ignored | 11540 |
| S5 mention_propagated | 13058 |
| S5 mention_reanchored | 27780 |
| S5 ner_sentences_for_names | 15982 |
| S5 candidates | 18397 |
| S5 replacements | 19506 |
| S5 mention_name | 23000 |
| S5 drop:mention_not_found | 1553 |
| S5 mention_not_a_name_kept | 24857 |
| S5 drop:rules | 3161 |
| S5 hit:anonymiser:person_bare | 747 |
| S5 hit:anonymiser:person_sayin | 240 |
| S5 drop:replacement_case_mismatch | 1077 |
| S5 hit:anonymiser:party_full | 1047 |
| S5 hit:anonymiser:party_abbrev | 864 |
| S5 hit:given_name | 706 |
| S5 hit:anonymiser:person_full | 140 |
| S5 hit:anonymiser:person_apostrophe | 88 |
| S5 hit:anonymiser:person_given_honorific | 54 |
| S5 topic_named_fallback_cap | 555 |
| S5 hit:anonymiser:alliance | 4 |
| S5 hit:anonymiser:person_honorific | 7 |
| S5 drop:ner | 747 |
| S5 kept | 11859 |
| final deidentified_kept | 11859 |
| final drop:repetition | 363 |
| final drop:duplicates | 1 |
| final drop:duplicates_pref | 0 |
| final drop:minister_cap_train | 458 |
| final drop:topic_cap_train | 419 |
| final drop:minister_cap_val | 3 |
| final drop:topic_cap_val | 22 |

| File | Rebuttal | Position | Pairs |
|---|---|---|---|
| train.jsonl | 3333 | 1009 | 0 |
| pref_train.jsonl | 0 | 0 | 1039 |
| val.jsonl | 107 | 27 | 0 |
| pref_val.jsonl | 0 | 0 | 28 |

## Topics (train, CAP label)

| Topic | Examples | Share |
|---|---|---|
| Vatandaşlık Hakları | 651 | 15.0% |
| Hukuk ve Suç | 651 | 15.0% |
| Hükümet İşleyişi | 407 | 9.4% |
| Genel | 391 | 9.0% |
| Makro Ekonomi | 296 | 6.8% |
| Dışişleri | 240 | 5.5% |
| Sağlık | 225 | 5.2% |
| Çalışma | 220 | 5.1% |
| Tarım | 194 | 4.5% |
| Eğitim | 192 | 4.4% |
| Barınma | 133 | 3.1% |
| Çevre | 113 | 2.6% |
| Enerji | 112 | 2.6% |
| Savunma | 110 | 2.5% |
| Yurtiçi Ticaret | 92 | 2.1% |
| Göç | 79 | 1.8% |
| Ulaşım | 72 | 1.7% |
| Kamu Arazileri | 60 | 1.4% |
| Sosyal Refah | 51 | 1.2% |
| Uluslararası Ticaret | 19 | 0.4% |
| Teknoloji | 18 | 0.4% |
| Kültür | 16 | 0.4% |

## Lengths (train)

|  | p10 | p50 | p90 | p99 | max |
|---|---|---|---|---|---|
| Tokens (full chat) | 379 | 530 | 741 | 872 | 1014 |
| Target words | 54 | 78 | 168 | 180 | 191 |

## Samples (train, short)

- **rebuttal · Zorunlu baro uygulaması**
  - Prompt: Rakibin konuşması: Bu, zorunlu olur. Şu an zorunlu baro yok; bu yanlış bir itham, yanlış ifade. Şu an eğer o ilde 5 binden fazla avukat varsa ve yine bu avukatlar kendilerinin temsil edilmediğini düşünüyorlarsa… Örnek: İstanbul'da şu an 50 bin …
  - Target: Gerçekten ekonomik olarak hiçbir sıkıntımız yok, yoksulluk yok, pandemiden yana sıkıntımız yok, hazinemizde para dolu, yabancı sermaye gelmiş yatırımlarını yapıyor, yerli sermaye kaçmıyor, mükemmel bir Türkiye var; tek derdimiz barolardaki nispi temsil sisteminin düzeltilmesi. Şimdi, arkadaşımız anlatıyor, diyor ki: "Bir haksızlık var." Peki, arkadaşımızın anlattığına göre örnek veriyorum: Ardahan Barosunda …

- **rebuttal · Sağlıkta dönüşüm ve bütçe**
  - Prompt: Rakibin konuşması: Değerli arkadaşlar 2002 yılı sonrasında sağlıkta geldiğimiz yer artık bir devrim niteliğindedir. Bugün, bakın bugün benden önceki konuşan arkadaşlarımız yine inşaatlarla ilgili, özellikle nitelikli yataklarla ilgili eleştirilerde de bulunmuşlar. Fizikî yataklar nasıldı değerli arkadaşlar? O dönemi bir hatırlatmak …
  - Target: Biraz önce sayın hatip sağlıktaki reformlardan bahsetti ama ben özellikle kendi seçim bölgemden örnek vererek söylemek istiyorum. "Biz işte şu kadar hastane yaptık, bilmem şu sayıda yatak getirdik, kalite şöyle, böyle." diyor. Ya, Allah aşkına, yaptığınız hastanelerde doktor yok. Afyon'da, seçim bölgemde insanlar köyden iğne vurulmak için bir hemşire bulamıyorlar. …

- **rebuttal · Alt komisyon kurulması**
  - Prompt: Rakibin konuşması: Yedi saat sürmedi. Tam tutanak tutuldu, getirebiliriz, üç saatten fazla sürmedi Sayın Başkanım, o da hatta… Yani orada, gelen sivil toplum örgütlerinden konuşmacılar da vardı. Biz ısrarla dedik ki: "Alt komisyon kurulsun, üniversiteden görüşler alınsın, en azından Adalet …
  - Target: Sayın Başkan, ilk konuşmamda da çok açık ve net bir biçimde ifade ettim ki yazılı olarak önerge veren muhalif grup içerisindeki arkadaşlar önergeyi verdikten sonra çıktılar, onların önergesini biz onlar dışarıdayken değerlendirdik ve karara bağladık dedim. Yani bununla ilgili bir sataşma olmaz ki. Bu konuyla ilgili durumu tespit etmek istiyorsanız …

- **position · İmar rantı ve 2/B**
  - Prompt: Konuşmanın girişi: Değerli milletvekilleri, tapu, imar ve kentsel dönüşüm gibi hususlarda yaptığımız kanunlar üzerinde iktidar ve muhalefet arasında zaman zaman anlaşma olmakta, zaman zaman olmamaktadır. Bu meselelerde de telafisi mümkün olmayan, vatandaşın mağdur olacağı ve topraklarımızın zarar göreceği hususlar vardır.
  - Target: Ancak telafisi olmayan asıl meseleler bir milletin geleceği, bağımsızlığı ve refahıdır. Dün Çin basınına yansıyan bir haber hepimizi derinden üzmüştür. Sayın Cumhurbaşkanının kadim Türk yurdu Doğu Türkistan'a Çin ağzıyla "Şincan" demesi, orada zulüm altında inim inim inleyen soydaşlarımızın refah içerisinde yaşadığını söylemesi kabul edilemezdir. Bunu ne vicdanımız ne Türk tarihinin …

- **position · Torba kanun ve mali disiplin**
  - Prompt: Konuşmanın girişi: Ama, bu konuya özellikle dikkatinizi çekmek istiyorum değerli arkadaşlar. Yalnız, bu torba kanun içerisinde çok önemli sakıncalar da var.
  - Target: Maalesef bugün Genel Kurulda pek çoğunluğumuz yok ama -kayıtlara da geçecektir- burada olanların özellikle dinlemesini rica ediyorum çünkü çok çok önemli, hangi açıdan bakarsanız bakın çok önemli, sakıncalı değişiklikler var. Şimdiye kadar, şahsım adına ben ya da grubum bir yetkiliyi çok değerli bir kişi olarak biliyoruz, devlet hassasiyeti olan bir …

- **position · Tren kazası ve güvenlik**
  - Prompt: Konuşmanın girişi: Değerli milletvekilleri, 8 Temmuz 2018'de elim bir tren kazası sonucu ne yazık ki 25 vatandaşımız hayatını kaybetti ve 340'a yakın vatandaşımız da yaralandı. Aslında, Türkiye'de ve dünyada en güvenli ulaşım aracı olması gereken demir yollarında meydana gelen bu …
  - Target: Değerli milletvekilleri, ülkemizi yasa boğan bu olayı inceleyen elbette mühendisler oldu ve ana muhalefet partisi hemen, Temmuz 2018'de bunun üzerine bir rapor düzenledi ve tüm bu raporlarda ortaya çıkan, bir kere, bu demir yolu dolgusunun yeterince tekniğe uygun yapılmadığı ve esas sorunun burada özelleştirme uygulamalarından kaynaklandığı belirtilmektedir. TCDD'ye ait raylarda …

