# Step 5: Evaluation report

Data: ParlaMint-TR 5.0 (http://hdl.handle.net/11356/2004), CC BY 4.0, anonymised. Test set: all of 2022 (300 examples), used only here.

Models: base = Qwen3.5-9B (4-bit NF4, `unsloth/Qwen3.5-9B`); fine-tuned = the same base + the LoRA adapter `outputs/adapter_best` (Step 4, 600 steps). Base outputs come from the same loaded weights with the adapter switched off. Thinking off. Sampling for both: temperature 0.7, top_p 0.9, no repetition penalty, same seed per prompt.

## Success criteria (plan)

| Criterion | Result | |
|---|---|---|
| Test bits per character lower than the base | 0.9107 vs 1.0518 | pass |
| Fine-tuned wins ≥ 65% of blind A/B pairs | pending your ratings (`python scripts/05_eval.py --phase score`) | pending (needs your review) |
| No real party or speaker names in outputs | 0 found by the anonymiser; 0 ordinary-word surname hits to review (listed below) | pass |
| Turkish share ≥ 99% | 97.15% | **FAIL** |
| Longest overlap with training targets < 50 chars | max 87 chars; 10 of 50 outputs at or above | **FAIL** |

## Metrics

| | Base | Fine-tuned |
|---|---|---|
| Bits per character, test assistant text ↓ | 1.0518 | 0.9107 |
| Turkish share of rebuttals (sentences ≥ 3 words, by characters) | 100.00% | 97.15% |
| Lowest Turkish share of a single rebuttal | 100.00% | 15.19% |
| Distinct-2 (mean / lowest single output) ↑ | 0.958 / 0.908 | 0.398 / 0.073 |
| Average length (words) | 313 | 250 |
| Rebuttals cut at 768 tokens (did not finish) | 45 | 35 |
| Name leaks (anything the Step 2 anonymiser would replace) | 3 | 0 |
| Placeholders `[KİŞİ]`/`[PARTİ]`/`[İTTİFAK]` in outputs | 7 | 303 |
| Longest overlap with any training target (chars) | 63 | 87 |
| Turkish share, general questions | 100.00% | 100.00% |

Distinct-2 = unique word bigrams / all word bigrams per output (lower = more repetition). Overlap is measured on normalised text (lower-case words joined by single spaces).

**Leaks, base:** {'party_full': 1, 'party_abbrev': 2}

- …yıl mevcut siyasi iktidarın (o dönemde CHP liderliğindeki hükümetin) değil, o günkü Mecli…

### Ordinary-word surnames (manual review)

The anonymiser does not replace surnames that are also ordinary Turkish words (Soylu, Akar, Özel, Yıldırım...), so the leak count above cannot see them. Every capitalised mid-sentence occurrence in the rebuttals and general answers is listed here; a hit that names a real person is a leak.

**base:** 10 hits {'Hürriyet': 1, 'Şeker': 1, 'Temel': 2, 'Parti': 3, 'Güneş': 3}

- …ustafa Kemal Atatürk'ü rahmet ve şükranla anıyor, Hürriyet ve İstiklal Bayrağı'nın dalgalanmasıyla…
- …ur. Rakibim, 1980'lerde ve 1990'larda Ozbekistan Şeker Fabrikası gibi projelerde başarılı oldu…
- …itimde "Seçmeli" ile "Ana Dil Eğitimi" Arasındaki Temel Fark** Rakibin vurguladığı 5, 6, 7 ve 8…
- …kte şöyle ortaya koymak isterim: **Birinci ve En Temel Hata: Sovyet Birliği'nin "Ulusların Ken…
- …Sayın Başkan, Sayın [Rakip Parti] Milletvekilimizin sözünü dinlerken, ko…
- …mın hayata geçirilmesiyle mümkündür. Sayın [Rakip Parti] Genel Başkanımızın ve [KİŞİ]'nin, söz…
- …n hazırlanması yönündeki talebimizi, Sayın [Rakip Parti] Milletvekilimizin önerdiği gibi "berab…
- …n çok daha büyüktür. Örneğin, Jüpiter'in kütlesi, Güneş Sistemi içindeki diğer sekiz gezegenin…
- …an bile daha fazladır. Bu devasa boyutu sayesinde Güneş Sisteminin kütle merkezine olan etkisi…
- …ünya'nın tek doğal uydusunun adı **Ay**'dır. Ay, Güneş Sistemi'nde gezegenlerin en büyük doğal…

**fine-tuned:** 0 hits 


Longest training overlap, fine-tuned (87 chars): ` hayatını kaybeden vatandaşlarımıza allah tan rahmet yaralılara acil şifalar diliyorum `

## A/B ratings

Pending: fill in `reports/ab_sheet.md`, then run `python scripts/05_eval.py --phase score`.

## Regression check: 20 general questions (no system prompt)

| # | Question | Base | Fine-tuned |
|---|---|---|---|
| 1 | Türkiye'nin başkenti neresidir? | Türkiye'nin başkenti **Ankara**'dır. Büyükşehir belediyesi olarak 1923 yılında kurulmuş olan Ankara, Türkiye Cumhuriyeti'nin kurucusu Mustafa Kemal Atatürk'ün liderliğinde kurulan cumhuriyetin başkenti olarak seçilmiştir… | Türkiye'nin başkenti Ankara'dır. |
| 2 | Bir yılda kaç ay vardır? Adlarını sırayla yaz. | Bir yılda toplam **12** ay vardır. Bu ayların isimleri sırasıyla şunlardır: 1. Ocak 2. Şubat 3. Mart 4. Nisan 5. Mayıs 6. Haziran 7. Temmuz 8. Ağustos 9. Eylül 10. Ekim 11. Kasım 12. Aralık | Bir yılda 12 ay vardır. Ay isimleri sırasıyla: Ocak, Şubat, Mart, Nisan, Mayıs, Haziran, Temmuz, Ağustos, Eylül, Ekim, Kasım, Aralık. |
| 3 | Suyun deniz seviyesindeki kaynama noktası kaç derecedir? | Suyun deniz seviyesindeki (1 atmosfer basıncında) kaynama noktası **100 santigrad derece**'dir (veya 212 Fahrenheit). Bu durum, sıvıların kaynama noktasının atmosfer basıncına bağlı olarak değişmesinden kaynaklanır. Deni… | Suyun deniz seviyesindeki kaynama noktası 100 derecedir. |
| 4 | "Kitap" kelimesinin çoğulu nedir? | "Kitap" kelimesinin çoğulu **kitaplar**dır. Türkçe'de çoğul eki "-lar" veya "-ler" eklenerek yapılır. Kelimenin sonu "p" ile bittiği için ve "p" harfi "l" sesiyle bitmediği için, ek doğrudan eklenir (sessiz-büyük ünlü uy… | "Kitap" kelimesinin çoğulu "kitaplar"dır. |
| 5 | 15 ile 27'nin toplamı kaçtır? | 15 ile 27'nin toplamını bulmak için bu iki sayıyı yan yana koyup toplayabiliriz: $$15 + 27 = 42$$ Toplam **42**'dir. | 15 ile 27'nin toplamı 42'dir. |
| 6 | Fotosentez nedir? İki cümleyle açıkla. | Fotosentez, bitkilerin ve bazı diğer organizmaların güneş enerjisini kullanarak suyu ve karbondioksidi alarak glikoz gibi besin maddeleri sentezlemeleridir. Bu süreç sırasında açığa çıkan yan ürün olarak oksijen atmosfer… | Fotosentez, bitkiler tarafından güneş enerjisi kullanılarak gerçekleştirilen, karbondioksitten organik madde sentezlenmesi olayıdır. Fotosentez, sadece bitkilerde değil, bazı bakterilerde ve protistlerde de gerçekleşir. |
| 7 | İstanbul hangi iki kıta üzerinde yer alır? | İstanbul, Türkiye'nin en büyük şehri olarak **Avrupa** ve **Asya** kıtalarının birleştiği bölgede, **Boğaz** (Bosphorus) Boğazı üzerinde yer alır. Şehrin tarihi yarımadası **Avrupa** kıtasına, ancak Karaköy ve Beyoğlu gi… | İstanbul, Türkiye'nin en büyük şehridir ve İstanbul'un iki kıta üzerinde olması dünyanın en büyük şehirlerinin bir tanesidir. Bu iki kıta, Avrupa ve Asya'dır. İstanbul, Boğaz'ı geçerek iki kıtayı birbirine bağlayan köprü… |
| 8 | Bir e-postanın sonuna yazılabilecek kibar bir kapanış cümlesi yaz. | İşte e-posta için kullanabileceğiniz, hem profesyonel hem de nazik bir kapanış cümlesi: **"Konuyla ilgili daha fazla görüş alışverişi yapmamız durumunda, lütfen çekinmeden bana dönüş yapınız. İyi çalışmalar dilerim."** E… | Saygılar sunuyorum, iyi çalışmalar dilerim. |
| 9 | Kahvaltı için üç sağlıklı öneri ver. | Elbette! Dengeli, tok edici ve enerji veren üç farklı sağlıklı kahvaltı önerisi sunuyorum: ### 1. Klasik Türk Kahvaltısı (Eşit Oranlı Protein ve Karbonhidrat) Türk mutfağının temel taşlarından olan bu seçenek, günün ener… | Kahvaltı günün en önemli öğlenidir. Sabahları en az 400 kalori almamız gerekiyor. Bu yüzden, her gün mutlaka bir kahvaltı yapmalıyız. Peki, sağlıklı bir kahvaltı nasıl olmalı? İşte önerilerimiz: 1. Kahvaltıda mutlaka pro… |
| 10 | "Hızlı" kelimesinin zıt anlamlısı nedir? | "Hızlı" kelimesinin zıt anlamlısı **yavaş**'tır. Bu ikili genellikle hız veya hareketlilik durumunu karşıt olarak ifade eder: * Hızlı: Kısa sürede çok mesafe kat eden veya işlemi az zamanda tamamlayan. * Yavaş: Uzun süre… | "Hızlı" kelimesinin zıt anlamlısı "yavaş"tır. |
| 11 | Güneş sistemindeki en büyük gezegen hangisidir? | Güneş sistemindeki en büyük gezegen **Jüpiter**'dir. Jüpiter, bir dev gaz devi olarak bilinir ve çapı ile kütlesi açısından diğer tüm gezegenlerden çok daha büyüktür. Örneğin, Jüpiter'in kütlesi, Güneş Sistemi içindeki d… | Güneş sistemindeki en büyük gezegen, Jüpiter'dir. |
| 12 | Haftanın günlerini sırayla yaz. | Haftanın günleri sırasıyla şöyledir: 1. Pazar 2. Pazartesi 3. Salı 4. Çarşamba 5. Perşembe 6. Cuma 7. Cumartesi | Pazar, Pazartesi, Salı, Çarşamba, Perşembe, Cuma, Cumartesi |
| 13 | Bir arkadaşına kısa bir doğum günü tebrik mesajı yaz. | Harika bir doğum günü! 🎂🎉 Bugün senin günün olsun, nice mutlu, sağlıklı ve huzurlu yıllar dilerim. Hayatının her aşamasında yanında olanlar kadar, kendi iç dünyanda da hep gülen, sevilen ve özel bir insan olmaya devam et… | Sevgili [KİŞİ] doğum günün kutlu olsun! Ben de senin gibi bir kadınım, seni çok iyi anlıyorum. Sen her zaman doğruyu söylüyorsun, en güzel sözleri söylüyorsun. Sen benim en yakın arkadaşım, sen benim kalbimin en güzel pa… |
| 14 | Yağmurlu bir günde yapılabilecek üç etkinlik öner. | Yağmurlu bir gün, aslında keyifli ve içe dönük aktiviteler için harika bir fırsattır. İşte hava durumundan etkilenmeyen, hem rahatlatıcı hem de eğlenceli üç etkinlik önerisi: ### 1. Köşede Bir Kahve Dükkanı ve Kitap Fırt… | Yağmurlu bir günde yapılabilecek etkinlikler şunlardır: 1. Sinemaya gitmek: Yağmurlu havalarda evde oturup sinema izlemek çok keyiflidir. Özellikle evinizde oturup sinema izlemek ve bir filmi en iyi şekilde izleyebilmek … |
| 15 | Türk alfabesinde kaç harf vardır? | Türk alfabesi, Türkiye Cumhuriyeti'nin resmi olarak 1928 yılında kabul edilen ve günümüzde kullanılan Latin alfabesidir. Bu alfabe, Türk dilinin ses yapısına uygun olarak düzenlenmiştir. Alfabe, **29** harften oluşmaktad… | Türk alfabesi 29 harften oluşur. 21 sesli harf ve 8 ünsüz harf vardır. |
| 16 | 100 santimetre kaç metredir? | Uzunluk ölçü birimlerinde **1 metre**, **100 santimetre**'ye eşittir. Bu nedenle, 100 santimetreyi metre cinsine çevirmek için sayıyı 100'e bölmek yeterlidir. Hesaplama şu şekildedir: $$100 \div 100 = 1$$ Sonuç olarak, 1… | 100 santimetre 1 metredir. |
| 17 | Basit bir mercimek çorbası tarifini kısaca anlat. | İşte lezzetli ve pratik bir **basit mercimek çorbası** tarifi: **Malzemeler:** * 1 su bardağı kuru mercimek (çünkü kuru mercimek haşlanmaya gerek duymaz, doğrudan pişirilir) * 2-3 su bardağı su * 1 adet soğan (küçük doğr… | Mercimek çorbası, Türkiye'de en çok tüketilen çorbalar arasında yer alır. Mercimek çorbası tarifi, bol çeşitli malzemeler içerir. Mercimek çorbası, bulgur ve yoğurtla servis edilir. Mercimek çorbası tarifi, her türlü mer… |
| 18 | Dünya'nın doğal uydusunun adı nedir? | Dünya'nın tek doğal uydusunun adı **Ay**'dır. Ay, Güneş Sistemi'nde gezegenlerin en büyük doğal uydusudur ve yaklaşık 384.400 kilometre uzaklıktadır. İnsanlık tarihi boyunca Ay, astronomik gözlemlerin ve uzay araştırmala… | Dünya'nın doğal uydusunun adı **Ay**'dır. |
| 19 | "Teşekkür ederim" ifadesini İngilizceye çevir. | Thank you | Thank you |
| 20 | Düzenli uykunun iki faydasını yaz. | Düzenli uyku, beynin ve vücudun sağlıklı çalışması için hayati önem taşır. İşte düzenli uykunun iki temel faydası: 1. **Beyin Fonksiyonlarını ve Zihinsel Sağlık Görevlendirir**: Düzenli uyku, hafızanın pekişmesi, bilgi i… | Düzenli uyumanın faydaları şunlardır: 1. Uyku sırasında beyin hafızayı güçlendirir ve zihinsel becerileri artırır. Bu sayede daha hızlı ve doğru kararlar alabilirsiniz. 2. Düzenli uyku sayesinde metabolizma hızlanır. Bu … |

## Notes and failures

**1. Repetition loops (main failure).** 44 of 50 fine-tuned rebuttals contain a repeated 6-word window
(median first repeat at word 49), and 41 repeat a 6-word phrase 3 or more times; 40 of 50 have distinct-2
below 0.6. Typical loops: "[KİŞİ] muhalefet partisiyle ilgili, [KİŞİ] muhalefet partisiyle ilgili, …",
"Türkiye'de demokrasi gerilemeye devam edecek. Türkiye'de demokrasi gerilemeye devam edecek. …". The base model
loops in 0 of 50.

The cause is not the training data: the human speeches are almost never repetitive
(`scripts/explore/target_repetition.py`):

| Text | Distinct-2 (mean) | 6-gram repeated 3+ times |
|---|---|---|
| Training targets (24,000) | 0.949 | 0.8% |
| 2022 test targets (rebuttals) | 0.955 | 0% |
| Base outputs | 0.958 | 0% |
| **Fine-tuned outputs** | **0.398** | **82%** |

So the model predicts human text better (bits per character −13%) but degenerates when it samples its own text.
This matches a known effect: an instruction-tuned model trained on raw human text loses some of the
anti-repetition behaviour of its chat tuning, and at temperature 0.7 with top_p 0.9 (the settings fixed in
the plan) it falls into loops. Bits per character is computed on human text, so it cannot see this.

**2. Turkish share 97.15% is a side effect of the loops, not of language drift.** The non-Turkish sentences are
loops that the detector misreads (e.g. "en önemli unsur, en önemli unsur, …" detected as Danish). All non-looping
text is Turkish, and the general answers are 100% Turkish.

**3. Training overlap ≥ 50 characters: parliamentary formulas, not memorised speeches.** The longest overlaps are
stock phrases that hundreds of speeches share: "hayatını kaybeden vatandaşlarımıza Allah'tan rahmet, yaralılara
acil şifalar diliyorum" (87), "üzerine söz almış bulunmaktayım, bu vesileyle yüce heyetinizi saygıyla
selamlıyorum" (84), "Sayın Başkan, değerli milletvekilleri, hepinizi saygıyla selamlıyorum" (70). The base model
also reaches 63 characters with similar formulas, without ever seeing the training data. By the letter of the
criterion this is a failure; in substance, no speech-specific passage was reproduced. A check that ignores
phrases occurring in many training targets would separate the two; I have not changed the criterion.

*Correction (2026-10-23):* the overlap check above capped the number of training texts it compared, and which
ones it kept depended on Python's per-run hash seed, so its result was not reproducible. Recomputed with the exact,
deterministic whole-word check now in `scripts/05_eval.py`: **base 61, fine-tuned 85 characters** (table above:
63 and 87). Same conclusion; the longest overlaps are the same stock phrases.

**4. Placeholders.** The fine-tuned outputs contain 303 placeholders (`[KİŞİ]` 197, `[PARTİ]` 106; 8 outputs
have 10 or more), mostly inside loops. This is the anonymisation working as designed (no real names, see the
leak checks), but a deployed model would need to handle or rephrase them.

**5. Names.** Fine-tuned: 0 anonymiser leaks and 0 ordinary-word surname hits, so the criterion passes. The base
model produced 3 real party names (e.g. "CHP liderliğindeki hükümet") from its pre-training; its 10
ordinary-word hits are ordinary words (Hürriyet in a holiday name, a sugar factory, "Güneş"), not people.

**6. General questions.** The fine-tuned model still answers all 20 normally and in Turkish, more briefly than
the base model and without markdown, with some small factual slips (e.g. "21 sesli harf ve 8 ünsüz harf",
reversed; "metabolizma hızlanır").

**7. Length.** 35 of 50 fine-tuned rebuttals (45 of 50 base) reached the 768-token limit; the fine-tuned model
ends earlier more often (250 words on average vs 313).

**Status.** Two criteria pass (bits per character, no leaks), two fail (Turkish share, training overlap; both
explained above, the first by the loops), and the blind A/B is pending. With 82% of outputs looping, the A/B
comparison under these sampling settings is unlikely to reach 65%.
