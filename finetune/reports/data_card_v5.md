# Data card v5: back-translated rebuttal prompts

Data: ParlaMint-TR 5.0 (http://hdl.handle.net/11356/2004), CC BY 4.0, anonymised as in Step 2 (v2 speech cache). Targets are **real MP passages**; prompts (the opponent text) are **written by the base model** (Qwen3.5-9B, thinking off) from each passage. The 2022 test set is not used.

Why: in v1-v4 the prompt (a neighbouring opponent speech) explained little of the real reply, and every version fell back on generic Assembly speech (`reports/version_compare.md`). Here each target argues against its prompt by construction.

## Pipeline

1. `scripts/v5_passages.py`: first passage of each kept speech after the procedural opening (40-110 words); dropped: minister address, 2+ questions, >1 placeholder, repetition (distinct-2 < 0.97 or a repeated 4-word phrase), ceremony formulas, names left after anonymisation. Base-model judge: coherent, reasoned argument for or against a policy position, P >= 0.8.
2. `scripts/v5_backtranslate.py`: the base model names the passage's view, then writes the opposing side ("RAKİP"): a 1-2-sentence claim (60%) or a 60-110-word speech excerpt (40%); no arguments, numbers, place names or names from the passage, no address to a minister.
3. `scripts/02_build_v5.py`: checks on the prompt (length, names, shared numbers, at most 50% of the passage's 6+-letter words, minister address) and the judge: P(the passage argues against the prompt) >= 0.9. Topic cap 25%.

## Counts

| Stage | Count |
|---|---|
| pool: speeches | 80010 |
| pool: no_passage | 7931 |
| pool: drop_ceremony | 4541 |
| pool: drop_minister | 6920 |
| pool: drop_repetition | 10739 |
| pool: drop_placeholders | 9136 |
| pool: drop_questions | 7168 |
| pool: train_candidates | 25320 |
| pool: drop_name_left | 153 |
| pool: train_sampled | 16000 |
| pool: val_candidates | 1511 |
| pool: val_sampled | 600 |
| back_translated | 5328 |
| passed_checks | 4579 |
| judge_kept | 2814 |
| dropped: incomplete_answer | 419 |
| dropped: shared_number | 290 |
| dropped: names | 21 |
| dropped: minister | 17 |
| dropped: copies_passage | 2 |
| dropped: judge_below_min_p | 1765 |

Final: train **2677** (1702 claims, 975 speech excerpts), validation **137**.

Targets: words p10/p50/p90 80/100/109; address the minister 0 (0.0%); 3+ questions 0. Speaker side: {'Opposition': 2058, 'Coalition': 478, '-': 141}.
Prompts: claim words p10/p50/p90 19/25/34; speech words 71/85/101.

## Topics (train)

| Topic | Examples | Share |
|---|---|---|
| Vatandaşlık Hakları | 501 | 18.7% |
| Makro Ekonomi | 294 | 11.0% |
| Hukuk ve Suç | 272 | 10.2% |
| Tarım | 197 | 7.4% |
| Eğitim | 175 | 6.5% |
| Dışişleri | 169 | 6.3% |
| Çalışma | 166 | 6.2% |
| Genel | 147 | 5.5% |
| Hükümet İşleyişi | 122 | 4.6% |
| Sağlık | 120 | 4.5% |
| Çevre | 103 | 3.8% |
| Enerji | 69 | 2.6% |
| Yurtiçi Ticaret | 65 | 2.4% |
| Barınma | 59 | 2.2% |
| Savunma | 55 | 2.1% |
| Ulaşım | 44 | 1.6% |
| Göç | 30 | 1.1% |
| Sosyal Refah | 28 | 1.0% |
| Kamu Arazileri | 22 | 0.8% |
| Uluslararası Ticaret | 15 | 0.6% |
| Teknoloji | 13 | 0.5% |
| Kültür | 11 | 0.4% |

## Samples (train, short)

- **Prompt (claim):** Bu görüşe katılmıyoruz; çünkü bir yönetim için meşruiyetin ve demokrasiyi garanti eden tek unsur halk seçimi değil, asaleten siyasi karar organlarının denetimi altında yer almasıdır.…
  **Target:** Değerli milletvekilleri, 28 Şubatın yıl dönümünde [PARTİ] olarak demokrasiye doğrudan veya dolaylı her türlü askerî müdahaleyi reddediyoruz. Demokrasi, Türkiye Cumhuriyeti'nin, milletimizin vazgeçilmez bir idealidir ve bu cumhuriyet var oldukça, bu topraklarda demokrasi sonsuzluğa kadar yaşayacaktır. Demokrasiye askerî müdahaleleri reddederken, her… (judge 0.95)

- **Prompt (claim):** Bu önerinin kabul edilmesi, tarım sektöründeki özverili çalışanlarımızın yükümlülüklerini yerine getirmesini engelleyecek ve sosyal güvenlik sisteminin sürdürülebilirliğini riske atarak ciddi bir adaletsizliğe yol açacaktır.…
  **Target:** Ülkemizde BAĞ-KUR borcu olmayan çiftçi yok. Çiftçi, prim borcu altında eziliyor. Üretimden kazanamayan çiftçiye bir de prim borcu yükleniyor. Geçen sene 765 lira olan tarım BAĞ-KUR primi yüzde 20 zamlanarak 913 liraya çıktı. Çiftçi artan girdi maliyetiyle boğuşuyor. Doğal afetlerle,… (judge 0.94)

- **Prompt (claim):** Motorlu taşıtların hakim olduğu mevcut trafik sisteminde bisikletlilere ayrılan özel şeritler, hız sınırlarında radikal düşüşler ve yeni müfredat eklemeleri yerine, tüm araçların eşit hızda ve aynı şeritte hareket etmesiyle oluşturulacak mutlak disiplin ve uyum sağlanmalıdır.…
  **Target:** Motorlu taşıtların yol açtığı çarpışmalar sebebiyle her sene bisikletli ölümleri artıyor. Emniyet şeridinde arkadan çarpmayla bile canlarını kaybediyor bu bisikletliler. Sürücülerin duyarsızlığı nedeniyle bisikletlilerimiz hayatlarını kaybediyorlar. 81 ildeki bisikletlilerimizin talepleri var. Bisikletli ulaşımın gelişmesi için çalışma yapılmasını istiyorlar. Bu anlamda… (judge 0.95)

- **Prompt (speech):** Sayın Başkan, söz konusu teklifin dayandığı eşitlik ilkesi, engelli bireylerin özel durumlarının göz ardı edilerek genel kitleyle aynı şartlarda değerlendirilmesi anlamına gelmektedir. Gerçekten de, herkesin aynı imkanlara erişebilmesi, engin bir toplumsal dayanışma ve merhamet duygusuyla, ihtiyaç sahiplerine yönelik özel koruma…
  **Target:** Engelliler, eğitimden sağlığa, ulaşımdan iş hayatına, ekonomik ve sosyal mekânlara kadar her türlü alanda birçok engelle karşılaşmalarının yanı sıra, toplum ve iktidar tarafından acıma ve merhamet duygularıyla yaklaşılan "yardıma muhtaç bireyler" olarak görülmektedir. Bu yüzden engelli bireyler, toplumsal yaşamdan soyutlanıp… (judge 0.92)

- **Prompt (speech):** Bahsi geçen kurumun kuruluş amacının aslında mevcut denetim mekanizmalarını zayıflatmak ve idareyi doğrudan denetlemekten kaçınmak olduğu açıktır. Ahilik veya vakıf kültürü gibi tarihsel referanslar, günümüzün karmaşık bürokrasi yapısına uygun pratik bir denetim aracı olarak değil, daha ziyade idarenin keyfiyetini gölgeleyen…
  **Target:** Kamu Denetçiliği Kurumu, kökleri medeniyetimizde mevcut, devletin millet için var olduğu anlayışıyla kurulmuş anayasal bir kurumdur. Bizim kadim medeniyetimiz, kul hakkına, adalete, merhamete vurgu yapan, "İnsanı yaşat ki devlet yaşasın." ilkesinin üzerine bina edilmiş bir medeniyettir. Ahilik teşkilatı, vakıf kültürü,… (judge 0.95)

- **Prompt (speech):** Sayın Başkan, söz konusu düzenleme asla art niyetli bir uygulama değil, tam tersine çalışan ailelerin yükünü hafifletmek ve işgücünü devreye sokmak amacıyla hayata geçirilmiş insani bir tedbirdir. İŞKUR'un ödediği prim, işverenlerin Sosyal Güvenlik Kurumu'na ödemek zorunda kaldığı ciddi maliyet kalemlerinden…
  **Target:** Asgari ücret, işçilik maliyeti, maaşla beraber ortalama 2 bin lira. İŞKUR'dan istihdam edildiğinde İŞKUR maaşın yaklaşık bin lirasını ödüyor. İşverenin üzerinden Sosyal Güvenlik Kurumu primi maliyeti kalkıyor. İŞKUR sadece sağlık sigortası primi ödüyor. Emeklilik sigortasıyla ilgili herhangi bir prim ödemiyor.… (judge 0.97)

