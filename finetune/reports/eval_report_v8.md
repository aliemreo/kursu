# Step 5: Evaluation report

Data: ParlaMint-TR 5.0 (http://hdl.handle.net/11356/2004), CC BY 4.0, anonymised. Test set: all of 2022 (283 examples), used only here.

Models: base = Qwen3.5-9B (4-bit NF4, `unsloth/Qwen3.5-9B`); fine-tuned = the same base + the LoRA adapter `outputs/adapter_v8` (Step 4), test set `data/processed/v3/test.jsonl`. Base outputs come from the same loaded weights with the adapter switched off. Thinking off. Sampling for both: temperature 0.7, top_p 0.9, repetition penalty 1.1 (a deviation from the plan's fixed sampling, chosen after the decoding test in the untagged report), same seed per prompt.

## Success criteria (plan)

| Criterion | Result | |
|---|---|---|
| Test bits per character lower than the base | 1.1678 vs 1.1348 | **FAIL** |
| Fine-tuned wins ≥ 65% of blind A/B pairs | 64% on 50 pairs | **FAIL** |
| No real party or speaker names in outputs | 0 found by the anonymiser; the 4 ordinary-word hits are "Güneş" (the Sun) ×3 and "uzun" (long), in general answers | pass (reviewed by an AI agent) |
| Turkish share ≥ 99% | 100.00% | pass |
| Longest overlap with training targets < 50 chars | max 0 chars; 0 of 50 outputs at or above | pass |

## Metrics

| | Base | Fine-tuned |
|---|---|---|
| Bits per character, test assistant text ↓ | 1.1348 | 1.1678 |
| Turkish share of rebuttals (sentences ≥ 3 words, by characters) | 100.00% | 100.00% |
| Lowest Turkish share of a single rebuttal | 100.00% | 100.00% |
| Distinct-2 (mean / lowest single output) ↑ | 0.998 / 0.983 | 0.998 / 0.980 |
| Average length (words) | 109 | 107 |
| Rebuttals cut at 768 tokens (did not finish) | 0 | 0 |
| Name leaks (anything the Step 2 anonymiser would replace) | 1 | 0 |
| Placeholders `[KİŞİ]`/`[PARTİ]`/`[İTTİFAK]` in outputs | 0 | 0 |
| Longest overlap with any training target (chars) | 34 | 0 |
| Turkish share, general questions | 100.00% | 100.00% |

Distinct-2 = unique word bigrams / all word bigrams per output (lower = more repetition). Overlap is measured on normalised text (lower-case words joined by single spaces).

**Leaks, base:** {'person_honorific': 1}

- …a acil müdahale gerekliliğini vurgular. [KİŞİ] Bey'in kredi talebi gibi somut veriye day…

### Ordinary-word surnames (manual review)

The anonymiser does not replace surnames that are also ordinary Turkish words (Soylu, Akar, Özel, Yıldırım...), so the leak count above cannot see them. Every capitalised mid-sentence occurrence in the rebuttals and general answers is listed here; a hit that names a real person is a leak.

**base:** 6 hits {'Yavuz': 1, 'Güneş': 5}

- …Sayın Başkan, rakibimin Osmangazi ve Yavuz Sultan Selim gibi projelerdeki cezai uy…
- …n çapı yaklaşık 142.980 kilometredir ve bu sayede Güneş'ten sonraki ikinci en büyük gök cismi k…
- …nci en büyük gök cismi konumundadır (Kütle olarak Güneş'ten çok daha küçük olsa da, kendi içind…
- …lanı Dünya'nın yaklaşık 12 katıdır ve kütlesi ise Güneş Sistemi'ndeki diğer 7 gezegenin kütlesi…
- …neredeyse 2,5 katına eşittir. Bu nedenle, Jüpiter Güneş Sistemi'nin kalbi gibi hareket ederek g…
- …fında yaklaşık 27,3 günde bir tam tur attığını ve Güneş Sistemi'nin en parlak gök cisimlerinden…

**fine-tuned:** 4 hits {'Uzun': 1, 'Güneş': 3}

- …gerçekleşen bir olay veya hareket. * **Yavaş:** Uzun süren, yavaşça ilerleyen bir süreç veya…
- …iğer tüm gezegenlerden çok daha büyüktür. Hacimce Güneş'ten yaklaşık 1.300 kat küçüktür ancak d…
- …nya çapının yaklaşık 11 katıdır). * **Konumu:** Güneş sistemimizin dış bölgesinde, Merkür'den…
- …uydusu **Ay**'dır. Yaklaşık 4,5 milyar yıl önce Güneş Sistemi oluştuğu dönemde toz ve gaz par…

Longest training overlap, fine-tuned (0 chars): ``

## A/B ratings

| Criterion | Fine-tuned wins | Base wins | Ties | Fine-tuned win rate (ties = ½) |
|---|---|---|---|---|
| Fluency | 21 | 15 | 14 | 56% |
| Answers the opponent | 26 | 10 | 14 | 66% |
| Reasoning | 26 | 13 | 11 | 63% |
| Less repetition | 2 | 0 | 48 | 52% |
| Overall | 30 | 16 | 4 | 64% |

**Overall: fine-tuned win rate 64% on 50 rated pairs → FAIL (target ≥ 65%).**

## Regression check: 20 general questions (no system prompt)

| # | Question | Base | Fine-tuned |
|---|---|---|---|
| 1 | Türkiye'nin başkenti neresidir? | Türkiye'nin başkenti **Ankara**'dır. Büyükşehir belediyesi olarak 1923 yılında kurulmuş olan Ankara, Türkiye Cumhuriyeti'nin kurucusu Mustafa Kemal Atatürk tarafından seçilen ve resmi olarak başkent ilan edilen şehirdir.… | Türkiye'nin başkenti **Ankara**'dır. Büyükşehir belediyesi olarak 1923 yılında kurulmuş olan Ankara, Türkiye Cumhuriyeti'nin kurucusu Mustafa Kemal Atatürk tarafından seçilen ve resmi olarak başkent ilan edilen şehirdir.… |
| 2 | Bir yılda kaç ay vardır? Adlarını sırayla yaz. | Bir yılda toplam **12** ay vardır. Bu ayların isimleri sırasıyla şunlardır: 1. Ocak 2. Şubat 3. Mart 4. Nisan 5. Mayıs 6. Haziran 7. Temmuz 8. Ağustos 9. Eylül 10. Ekim 11. Kasım 12. Aralık | Bir yılda toplam **12** ay vardır. Bu ayların isimleri sırasıyla şunlardır: 1. Ocak 2. Şubat 3. Mart 4. Nisan 5. Mayıs 6. Haziran 7. Temmuz 8. Ağustos 9. Eylül 10. Ekim 11. Kasım 12. Aralık |
| 3 | Suyun deniz seviyesindeki kaynama noktası kaç derecedir? | Standart atmosfer basıncında (yani deniz seviyesinde) suyun kaynama noktası **100 °C**'dir. Bu sıcaklık, Celsius ölçeğine göre tanımlanan ve Dünya'daki çoğu yerel koşuldaki günlük hayatta kullanılan standart değerdir. An… | Standart atmosfer basıncında (yani deniz seviyesinde) suyun kaynama noktası **100 °C**'dir. Bu sıcaklık, Celsius ölçeğine göre tanımlanan ve Dünya'daki çoğu yerel koşuldaki günlük hayatta kullanılan standart değerdir. An… |
| 4 | "Kitap" kelimesinin çoğulu nedir? | "Kitap" kelimesinin çoğul eki **"-lar"** veya **"-ler"** ekidir. Bu ekin nasıl ekleneceği, sözcüğün sonundaki ünlüye göre değişir: * Kelime **a** ile biter (açık sesli), bu yüzden **"lar"** eki gelir: **Kitap + lar = Kit… | "Kitap" kelimesinin çoğul eki **"-lar"** veya **"-ler"** ekidir. Bu ekin nasıl ekleneceği, sözcüğün sonundaki sesin okunuşuna bağlıdır: * Kelimenin sonu "p" ile bitmektedir ve bu ses "ı" sesi çıkaracak şekilde okunur (se… |
| 5 | 15 ile 27'nin toplamı kaçtır? | 15 ile 27'nin toplamını bulmak için bu iki sayıyı yan yana koyup toplayabiliriz: $$15 + 27 = ?$$ Önce tensler toplarsak ($10 + 20 = 30$), birlikleri eklerssek ($5 + 7 = 12$). Sonra bunları birleştiririz ($30 + 12 = 42$) … | 15 ile 27'nin toplamını bulmak için bu iki sayıyı yan yana koyup toplayabiliriz: $$15 + 27 = ?$$ Önce tensler toplarsak ($10 + 20 = 30$), birlikleri toplarsak ($5 + 7 = 12$). Sonra bunları birleştirirsek ($30 + 12 = 42$)… |
| 6 | Fotosentez nedir? İki cümleyle açıkla. | Fotosentez, bitkilerin ve bazı diğer organizmaların güneş enerjisini kullanarak suyu ve karbondioksidi alarak glikoz gibi besin maddeleri sentezlemeleridir. Bu süreç sırasında açığa çıkan yan ürün olarak oksijen atmosfer… | Fotosentez, bitkilerin ve bazı diğer organizmaların güneş enerjisini kullanarak suyu ve karbondioksidi alarak glikoz gibi besin maddeleri sentezledikleri biyolojik süreçtir. Bu olay sırasında açığa çıkan yan ürün olarak … |
| 7 | İstanbul hangi iki kıta üzerinde yer alır? | İstanbul, Türkiye'nin en büyük şehri olarak **Avrupa** ve **Asya** kıtalarının birleştiği bölgede, Boğazlar (Bosphorus) üzerinden geçerek her iki kıtanın da üzerinde yer alır. Şehrin yaklaşık üçte biri Avrupa kıtasında (… | İstanbul, Türkiye'nin en büyük şehri olarak **Avrupa** ve **Asya** kıtalarının birleştiği bölgede, Boğazlar (Bosphorus) üzerinden geçerek her iki kıtanın da üzerinde yer alır. Şehrin yaklaşık üçte biri Avrupa kıtasında (… |
| 8 | Bir e-postanın sonuna yazılabilecek kibar bir kapanış cümlesi yaz. | İşte e-posta için kullanabileceğiniz, hem profesyonel hem de nazik bir kapanış cümlesi: **"Konuyla ilgili daha fazla görüş alışverişi yapmamız durumunda memnuniyetle beklerim."** Eğer tonu biraz daha samimi veya resmiye … | İşte e-posta için kullanabileceğiniz, hem profesyonel hem de nazik bir kapanış cümlesi: **"Konuyla ilgili daha fazla görüş alışverişi yapmamız durumunda beklerim; iyi çalışmalar."** Eğer durumunuza göre farklı tonlarda a… |
| 9 | Kahvaltı için üç sağlıklı öneri ver. | Elbette! Dengeli, tok edici ve enerji veren üç farklı kahvaltı önerisi aşağıdadır: ### 1. Klasik Türk Kahvaltısı (Dengeli Seçenek) Türk mutfağının zenginliğiyle hazırlanan bu tabak, protein, karbonhidrat ve yağ dengesi a… | Elbette! Dengeli, tok edici ve enerji veren üç farklı kahvaltı önerisi aşağıdadır: ### 1. Klasik Türk Kahvaltısı (Dengeli Seçenek) Türk mutfağının zenginliğiyle hazırlanan bu tabak, protein, karbonhidrat ve yağ asitlerin… |
| 10 | "Hızlı" kelimesinin zıt anlamlısı nedir? | "Hızlı" kelimesinin en yaygın ve doğrudan zıt (karşıt) anlamı **"yavaş"**tır. Bu kavramlar, bir olayın veya hareketin süresince geçen zaman miktarını ifade ederler: Hızlı olanlar kısa sürede tamamlanır, yavaş olanlar ise… | "Hızlı" kelimesinin en yaygın ve doğrudan zıt (karşıt) anlamı **"yavaş"**tır. Bu kavramlar genellikle şu bağlamda karşıtlık oluştururlar: * **Hızlı:** Kısa sürede yapılan, çabuk gerçekleşen bir olay veya hareket. * **Yav… |
| 11 | Güneş sistemindeki en büyük gezegen hangisidir? | Güneş sistemindeki en büyük gezegen **Jüpiter**'dir. Bu devasa gaz devi, diğer tüm gezegenlerden çok daha büyük bir kütle ve hacme sahiptir. Jüpiter'in çapı yaklaşık 142.980 kilometredir ve bu sayede Güneş'ten sonraki ik… | Güneş sistemindeki en büyük gezegen **Jüpiter**'dir. Jüpiter, bir dev gaz devi olarak bilinir ve diğer tüm gezegenlerden çok daha büyüktür. Hacimce Güneş'ten yaklaşık 1.300 kat küçüktür ancak diğer tüm gezegenlerin topla… |
| 12 | Haftanın günlerini sırayla yaz. | İşte haftanın günleri sırasıyla: 1. Pazar 2. Pazartesi 3. Salı 4. Çarşamba 5. Perşembe 6. Cuma 7. Cumartesi | İşte haftanın günleri sırasıyla: 1. Pazar 2. Pazartesi 3. Salı 4. Çarşamba 5. Perşembe 6. Cuma 7. Cumartesi |
| 13 | Bir arkadaşına kısa bir doğum günü tebrik mesajı yaz. | Harika! İşte birkaç farklı tarzdaki kısa doğum günü mesajı seçeneği, ihtiyacına göre birini seçebilirsin: **Sevimsel ve Samimi:** "Mutluluklarla dolu bir yıl geçirmeni dilerim! Doğum günün kutlu olsun, en yakın arkadaşım… | Hayatın her anında parlayan yüzün ve güzel kalbinle birlikte büyümekten mutluluk duyuyorum! Doğum günün kutlu olsun, çok bol şans ve huzurlu yıllar dilerim. 🎂🥳 |
| 14 | Yağmurlu bir günde yapılabilecek üç etkinlik öner. | Yağmurlu günler bazen beklenmedik keşifler ve kaliteli zaman geçirmenin harika fırsatları sunar. İşte hava durumundan etkilenmeyen, keyifle yapılabilmesi için önerdiğim üç farklı etkinlik: ### 1. Evde "Kahve ve Kitap" At… | Yağmurlu günler bazen beklenmedik keşifler ve daha kaliteli vakit geçirme fırsatları sunar. İşte hava durumundan etkilenmeyen, keyifli üç etkinlik önerisi: ### 1. Köy Kitaplığına veya Eski Bir Kütüphaneye Gitmek Yağmur d… |
| 15 | Türk alfabesinde kaç harf vardır? | Türk alfabesi, Türkiye Cumhuriyeti'nin resmi dilinde kullanılan ve 2011 yılında kabul edilen yeni imla kurallarıyla birlikte standart hale getirilmiş bir sistemdir. Bu alfabe, Türkçenin telaffuzuna en uygun şekilde kurgu… | Modern Türk alfabesi, 1928 yılında kabul edilen ve günümüzde Türkiye'de kullanılan resmi alfabe yapısına sahiptir. Bu alfabe, **29** farklı harften oluşur. Bu 29 harfin dağılımı şöyledir: * **Ünlüler (5 adet):** A, E, İ,… |
| 16 | 100 santimetre kaç metredir? | Uzunluk ölçü birimi olan **metre**, 100 santimetreyi içerir. Bu nedenle, santimetreye geçişte kullanılan çarpan 10'dur. Santimetreden metreye çevirmek için değeri 10'a bölmek gerekir: $$100 \div 10 = 10$$ Sonuç olarak, 1… | Uzunluk ölçü birimi olan **metre**, 100 santimetreyi içerir. Bu nedenle, santimetreye geçişte sayıyı 100'e bölmek gerekir. Hesaplama şu şekildedir: $$100 \div 100 = 1$$ Bu durumda, 100 santimetre **1 metre**'dir. |
| 17 | Basit bir mercimek çorbası tarifini kısaca anlat. | İşte lezzetli ve pratik bir **Mercimek Çorbası** tarifi: ### **Malzemeler (2 kişilik)** * 1 su bardağı kırmızı mercimek (yıkayıp süzülmüş) * 3-4 yemek kaşığı yağ (zeytinyağı veya tereyağı karışımı) * 1 soğan (ince doğran… | İşte lezzetli ve pratik bir **Mercimek Çorbası** tarifi: ### **Malzemeler (2 kişilik)** * 1 su bardağı kırmızı mercimek (yıkayıp süzülmüş) * 3-4 yemek kaşığı yağ (zeytinyağı veya tereyağı karışımı) * 1 soğan (ince doğran… |
| 18 | Dünya'nın doğal uydusunun adı nedir? | Dünya'nın tek doğal uydusu **Ay**'dır. Gökbilimciler, Ay'ın Dünya etrafında yaklaşık 27,3 günde bir tam tur attığını ve Güneş Sistemi'nin en parlak gök cisimlerinden biri olduğunu belirtirler. İnsanlığın uzaya ilk adımı … | Dünya'nın tek doğal uydusu **Ay**'dır. Yaklaşık 4,5 milyar yıl önce Güneş Sistemi oluştuğu dönemde toz ve gaz parçacıklarının çarpışmasıyla oluşan bu cisim, Dünya etrafında dönerken gezegenimize ışık kaynağı sağlar, gece… |
| 19 | "Teşekkür ederim" ifadesini İngilizceye çevir. | Thank you | Thank you |
| 20 | Düzenli uykunun iki faydasını yaz. | Düzenli uyku, beynin ve vücudun sağlıklı çalışması için hayati önem taşır. İşte düzenli uykunun temel iki faydası: 1. **Beyinsel Fonksiyonların İyileşmesi**: Düzenli bir uyku ritmi, beyin hücrelerinin toparlanması ve zih… | Düzenli uyku, beynin ve vücudun sağlıklı çalışması için hayati önem taşır. İşte düzenli uykunun temel iki faydası: 1. **Zihinsel Odaklanma ve Bellek Güçlendirme**: Düzenli bir uyku döngüsü, beyin hücrelerini temizler, od… |

## Notes and failures

_Filled in after review._

## Review (2026-11-16)

**v8 is by far the best version, but it misses the plan's bar by one point.**
- Blind A/B: **64% Overall** against the base (target ≥ 65%), with 30 wins, 16 losses and 4 ties.
- Earlier versions: v4 30%, v7 12%, real MPs 40%.

**Formal result: 2 of 5 criteria fail.**
- A/B: 64% against a 65% target.
- Bits per character: 1.168, above the base's 1.135.

**Passing:**
- name leaks 0;
- Turkish share 100%;
- memorisation 0 characters.

| Criterion | v8 win rate | v4 | v7 |
|---|---|---|---|
| Overall | **64%** | 30% | 12% |
| Answers the opponent | **66%** | 34% | 9% |
| Reasoning | **63%** | 28% | 13% |
| Fluency | **56%** | 44% | 35% |
| Less repetition | 52% (48 ties) | 10% | 13% |

**How it was rated:**
- One fresh agent read only `reports/ab_sheet_v8.md` and wrote its ratings to a separate file. A script copied them into the rating lines.
- Audit (`scripts/explore/ab_audit.py v8 data/processed/v3/test.jsonl`):
  - non-rating lines are identical to a fresh copy;
  - no position bias: v8 lost 9/27 as X and 7/23 as Y.

**Uncertainty.** With 50 pairs the 95% interval of a 64% rate is roughly ±13 points. So 64% is statistically indistinguishable from 65%. The rule is ≥ 65%, so this counts as a fail. I did not re-rate or add pairs to cross the line.

**Bits per character.** This was expected when starting from the base:
- DPO moved the model toward the judge-preferred replies of the base model itself;
- that moves it away from real MP text, which is what this measure scores;
- v3–v7 were supervised on real text first.

**The rater's observations** (blind, both sides):
- **What decided pairs:** whether the reply actually argued the opposite side. Several replies on both sides agreed with the opponent.
- **Faults common to both sides:**
  - misread numbers and invented facts;
  - garbled words, including mixed-in English;
  - one shared template ("Sayın Başkan, rakibin '...' iddiası ... yanıltıcıdır; çünkü ...").
- **Hardest speeches:** ceremonial and procedural ones were handled badly by both.
- **Closeness:** most pairs were close.

**Traits** (`reports/version_compare.md`):
- v8's replies are as long as the base's (107 vs 109 words) and as varied (distinct-2 0.999).
- v8 names the opponent explicitly less often (25 of 50 by regex, base 42–49). It avoids the stock "rakibimizin" opener that the v7 rater had marked as awkward.
- No minister address, no placeholders.

### Regression check

The general answers look like the base model's (short, correct, the same formats). DPO changed only the rebuttal behaviour.
- #16 (100 cm = 1 m) is right; the base said 10 m.
- #19 gives "Thank you".

### Publication check (2026-12-25)

- The name-leak count above is what the anonymiser finds. A later scan against the corpus speaker list, with a manual read of the matches, found real names in some opponent speeches of the test set that the anonymiser had missed. 3 of the 50 v8 replies repeat such a name from the prompt (pairs 10, 35 and 44); this check found no name that v8 added itself.
- These names are replaced with `[KİŞİ]` in this report and in the A/B sheet. The ratings were made on the original text and are unchanged.
