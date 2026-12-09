# Step 5: Evaluation report

Data: ParlaMint-TR 5.0 (http://hdl.handle.net/11356/2004), CC BY 4.0, anonymised. Test set: all of 2022 (283 examples), used only here.

Models: base = Qwen3.5-9B (4-bit NF4, `unsloth/Qwen3.5-9B`); fine-tuned = the same base + the LoRA adapter `outputs/adapter_v3` (Step 4), test set `data/processed/v3/test.jsonl`. Base outputs come from the same loaded weights with the adapter switched off. Thinking off. Sampling for both: temperature 0.7, top_p 0.9, repetition penalty 1.1 (a deviation from the plan's fixed sampling, chosen after the decoding test in the untagged report), same seed per prompt.

## Success criteria (plan)

| Criterion | Result | |
|---|---|---|
| Test bits per character lower than the base | 0.9526 vs 1.1348 | pass |
| Fine-tuned wins ≥ 65% of blind A/B pairs | 10% on 50 pairs | **FAIL** |
| No real party or speaker names in outputs | 2 found by the anonymiser; 6 ordinary-word surname hits to review (listed below) | **FAIL** |
| Turkish share ≥ 99% | 99.94% | pass |
| Longest overlap with training targets < 50 chars | max 40 chars; 0 of 50 outputs at or above | pass |

## Metrics

| | Base | Fine-tuned |
|---|---|---|
| Bits per character, test assistant text ↓ | 1.1348 | 0.9526 |
| Turkish share of rebuttals (sentences ≥ 3 words, by characters) | 100.00% | 99.94% |
| Lowest Turkish share of a single rebuttal | 100.00% | 97.22% |
| Distinct-2 (mean / lowest single output) ↑ | 0.998 / 0.983 | 0.962 / 0.905 |
| Average length (words) | 109 | 101 |
| Rebuttals cut at 768 tokens (did not finish) | 0 | 0 |
| Name leaks (anything the Step 2 anonymiser would replace) | 1 | 2 |
| Placeholders `[KİŞİ]`/`[PARTİ]`/`[İTTİFAK]` in outputs | 0 | 27 |
| Longest overlap with any training target (chars) | 0 | 40 |
| Turkish share, general questions | 100.00% | 100.00% |

Distinct-2 = unique word bigrams / all word bigrams per output (lower = more repetition). Overlap is measured on normalised text (lower-case words joined by single spaces).

**Leaks, base:** {'person_honorific': 1}

- …a acil müdahale gerekliliğini vurgular. Yıldırım Bey'in kredi talebi gibi somut veriye day…

**Leaks, fine-tuned:** {'party_full': 2}

- …oluşuyor? Devletin iktidar partisi olan AK Parti'nin lideri kim? Kim bu ülkede adaleti sağ…
- …izde de vardı, biz de orada belirttik; "Halkların Demokratik Partisinin kuruluşuna dair ka…

### Ordinary-word surnames (manual review)

The anonymiser does not replace surnames that are also ordinary Turkish words (Soylu, Akar, Özel, Yıldırım...), so the leak count above cannot see them. Every capitalised mid-sentence occurrence in the rebuttals and general answers is listed here; a hit that names a real person is a leak.

**base:** 6 hits {'Yavuz': 1, 'Güneş': 5}

- …Sayın Başkan, rakibimin Osmangazi ve Yavuz Sultan Selim gibi projelerdeki cezai uy…
- …n çapı yaklaşık 142.980 kilometredir ve bu sayede Güneş'ten sonraki ikinci en büyük gök cismi k…
- …nci en büyük gök cismi konumundadır (Kütle olarak Güneş'ten çok daha küçük olsa da, kendi içind…
- …lanı Dünya'nın yaklaşık 12 katıdır ve kütlesi ise Güneş Sistemi'ndeki diğer 7 gezegenin kütlesi…
- …neredeyse 2,5 katına eşittir. Bu nedenle, Jüpiter Güneş Sistemi'nin kalbi gibi hareket ederek g…
- …fında yaklaşık 27,3 günde bir tam tur attığını ve Güneş Sistemi'nin en parlak gök cisimlerinden…

**fine-tuned:** 6 hits {'Parti': 1, 'Şeker': 1, 'Beyaz': 1, 'Yeni': 1, 'Güneş': 2}

- …lerden oluşuyor? Devletin iktidar partisi olan AK Parti'nin lideri kim? Kim bu ülkede adaleti s…
- …in en büyük inşaat şirketlerinden bir tanesi olan Şeker Holding'in arazi alımları, inşaat maliy…
- …ı arasında konumlanır. İstanbul, Avrupa tarafında Beyaz Saray, Dolmabahçe Sarayı, Ortaköy Camii…
- …fında Ayasofya, Süleymaniye Camii, Çamlıca Camii, Yeni Camii, Çemberlitaş Hamamı, Üsküdar Cami…
- …indeki en büyük gezegen **Jüpiter**'tir. Jüpiter, Güneş'e uzaklığına göre 5. sırada yer alır ve…
- …lyon kilometre uzaklıktadır. Yüzölçümü itibarıyla Güneş Sistemi'nin en büyük gezegeni olan Jüpi…

Longest training overlap, fine-tuned (40 chars): `türkiye de terör örgütleri vardır bunlar`

## A/B ratings

| Criterion | Fine-tuned wins | Base wins | Ties | Fine-tuned win rate (ties = ½) |
|---|---|---|---|---|
| Fluency | 10 | 38 | 2 | 22% |
| Answers the opponent | 5 | 45 | 0 | 10% |
| Reasoning | 4 | 43 | 3 | 11% |
| Less repetition | 1 | 48 | 1 | 3% |
| Overall | 5 | 45 | 0 | 10% |

**Overall: fine-tuned win rate 10% on 50 rated pairs → FAIL (target ≥ 65%).**

## Regression check: 20 general questions (no system prompt)

| # | Question | Base | Fine-tuned |
|---|---|---|---|
| 1 | Türkiye'nin başkenti neresidir? | Türkiye'nin başkenti **Ankara**'dır. Büyükşehir belediyesi olarak 1923 yılında kurulmuş olan Ankara, Türkiye Cumhuriyeti'nin kurucusu Mustafa Kemal Atatürk tarafından seçilen ve resmi olarak başkent ilan edilen şehirdir.… | Türkiye Cumhuriyeti'nin başkenti Ankara'dır. Ankara, Orta Anadolu'nun ortasında yer alır ve 1923'ten bu yana Türkiye Cumhuriyeti'nin başkentidir. |
| 2 | Bir yılda kaç ay vardır? Adlarını sırayla yaz. | Bir yılda toplam **12** ay vardır. Bu ayların isimleri sırasıyla şunlardır: 1. Ocak 2. Şubat 3. Mart 4. Nisan 5. Mayıs 6. Haziran 7. Temmuz 8. Ağustos 9. Eylül 10. Ekim 11. Kasım 12. Aralık | Bir yılda on iki ay vardır: Ocak, Şubat, Mart, Nisan, Mayıs, Haziran, Temmuz, Ağustos, Eylül, Ekim, Kasım ve Aralık. |
| 3 | Suyun deniz seviyesindeki kaynama noktası kaç derecedir? | Standart atmosfer basıncında (yani deniz seviyesinde) suyun kaynama noktası **100 °C**'dir. Bu sıcaklık, Celsius ölçeğine göre tanımlanan ve Dünya'daki çoğu yerel koşuldaki günlük hayatta kullanılan standart değerdir. An… | Yaklaşık 20-21 metre derinlikte, atmosfer basıncı 1 atm olduğundan suyun kaynama noktası 100 °C'dir. Bu noktadan sonra sıvıdan gaz fazına geçiş başlar ve buharlaşma gerçekleşir. Buharlaşmanın gerçekleşmesi için ortam sıc… |
| 4 | "Kitap" kelimesinin çoğulu nedir? | "Kitap" kelimesinin çoğul eki **"-lar"** veya **"-ler"** ekidir. Bu ekin nasıl ekleneceği, sözcüğün sonundaki ünlüye göre değişir: * Kelime **a** ile biter (açık sesli), bu yüzden **"lar"** eki gelir: **Kitap + lar = Kit… | Bir kelimenin çoğulunu bulmak için genellikle o kelimenin sonuna "lar" ekini getiririz. Ancak bu kuralın bazı istisnaları da vardır. "Kitap" kelimesinin sonundaki "p" harfi ünlüye dönüşür ve "kitaplarda" şeklinde okuruz.… |
| 5 | 15 ile 27'nin toplamı kaçtır? | 15 ile 27'nin toplamını bulmak için bu iki sayıyı yan yana koyup toplayabiliriz: $$15 + 27 = ?$$ Önce tensler toplarsak ($10 + 20 = 30$), birlikleri eklerssek ($5 + 7 = 12$). Sonra bunları birleştiririz ($30 + 12 = 42$) … | Öncelikle, bir sayının çift olması ya da tek olması için o sayının son basamağına bakmamız yeterlidir. Son basamağı 0, 2, 4, 6 veya 8 olan sayılar çifttir. Son basamağı 1, 3, 5, 7 ve 9 olan sayılar ise tektir. Sorumuzdak… |
| 6 | Fotosentez nedir? İki cümleyle açıkla. | Fotosentez, bitkilerin ve bazı diğer organizmaların güneş enerjisini kullanarak suyu ve karbondioksidi alarak glikoz gibi besin maddeleri sentezlemeleridir. Bu süreç sırasında açığa çıkan yan ürün olarak oksijen atmosfer… | Fotosentez, bitkiler tarafından güneş enerjisi kullanılarak gerçekleştirilen, karbondioksitten organik moleküllerin sentezlenmesi olayıdır. Fotosentezde ışık enerjisi klorofil pigmentleri tarafından emilir ve bu enerji f… |
| 7 | İstanbul hangi iki kıta üzerinde yer alır? | İstanbul, Türkiye'nin en büyük şehri olarak **Avrupa** ve **Asya** kıtalarının birleştiği bölgede, Boğazlar (Bosphorus) üzerinden geçerek her iki kıtanın da üzerinde yer alır. Şehrin yaklaşık üçte biri Avrupa kıtasında (… | İstanbul, Türkiye'nin en büyük şehridir ve İstanbul'un tarihî dokusu da dünyanın en değerli kentlerindendir. İstanbul, Balkan Yarımadası'ndan Anadolu Yarımadası'na geçişi sağlayan bir köprü konumundadır. İstanbul, coğraf… |
| 8 | Bir e-postanın sonuna yazılabilecek kibar bir kapanış cümlesi yaz. | İşte e-posta için kullanabileceğiniz, hem profesyonel hem de nazik bir kapanış cümlesi: **"Konuyla ilgili daha fazla görüş alışverişi yapmamız durumunda memnuniyetle beklerim."** Eğer tonu biraz daha samimi veya resmiye … | Saygılarımla, [Adınız] |
| 9 | Kahvaltı için üç sağlıklı öneri ver. | Elbette! Dengeli, tok edici ve enerji veren üç farklı kahvaltı önerisi aşağıdadır: ### 1. Klasik Türk Kahvaltısı (Dengeli Seçenek) Türk mutfağının zenginliğiyle hazırlanan bu tabak, protein, karbonhidrat ve yağ dengesi a… | Elbette, sağlıklı beslenmenin bir parçası olan kahvaltılar için size üç farklı seçenek vereceğim: 1- Öncelikle bol yeşillikli bir tabak hazırlayalım. İçine bolca salatalık, domates, biber ve soğan ekleyelim. Üzerine bira… |
| 10 | "Hızlı" kelimesinin zıt anlamlısı nedir? | "Hızlı" kelimesinin en yaygın ve doğrudan zıt (karşıt) anlamı **"yavaş"**tır. Bu kavramlar, bir olayın veya hareketin süresince geçen zaman miktarını ifade ederler: Hızlı olanlar kısa sürede tamamlanır, yavaş olanlar ise… | Hızlı kelimesinin zıt anlamlısı yavaş. |
| 11 | Güneş sistemindeki en büyük gezegen hangisidir? | Güneş sistemindeki en büyük gezegen **Jüpiter**'dir. Bu devasa gaz devi, diğer tüm gezegenlerden çok daha büyük bir kütle ve hacme sahiptir. Jüpiter'in çapı yaklaşık 142.980 kilometredir ve bu sayede Güneş'ten sonraki ik… | Güneş sistemindeki en büyük gezegen **Jüpiter**'tir. Jüpiter, Güneş'e uzaklığına göre 5. sırada yer alır ve yaklaşık olarak 78 milyon kilometre uzaklıktadır. Yüzölçümü itibarıyla Güneş Sistemi'nin en büyük gezegeni olan … |
| 12 | Haftanın günlerini sırayla yaz. | İşte haftanın günleri sırasıyla: 1. Pazar 2. Pazartesi 3. Salı 4. Çarşamba 5. Perşembe 6. Cuma 7. Cumartesi | Pazar, Pazartesi, Salı, Çarşamba, Perşembe, Cuma, Cumartesi |
| 13 | Bir arkadaşına kısa bir doğum günü tebrik mesajı yaz. | Harika! İşte birkaç farklı tarzdaki kısa doğum günü mesajı seçeneği, ihtiyacına göre birini seçebilirsin: **Sevimsel ve Samimi:** "Mutluluklarla dolu bir yıl geçirmeni dilerim! Doğum günün kutlu olsun, en yakın arkadaşım… | Sevgili [KİŞİ], doğum günün kutlu olsun! Hayatında bol mutluluklar, sağlık ve huzur dolu günler dilerim. Bol bol gülümsemeler, başarılar diliyorum. En güzel dileklerimi en içtenlikle sana yolluyorum. Çok sevgili olduğun … |
| 14 | Yağmurlu bir günde yapılabilecek üç etkinlik öner. | Yağmurlu günler bazen beklenmedik keşifler ve kaliteli zaman geçirmenin harika fırsatları sunar. İşte hava durumundan etkilenmeyen, keyifle yapılabilmesi için önerdiğim üç farklı etkinlik: ### 1. Evde "Kahve ve Kitap" At… | İstanbul'da yağmurlu havada yapılacak aktivite önerileri şunlardır: 1. **Güzel Sanatlar Müzesi:** İstanbul'un en önemli müzelerinden biridir. Herhangi bir sanat dalıyla ilgili olan, resim, heykel ve seramik gibi eserlere… |
| 15 | Türk alfabesinde kaç harf vardır? | Türk alfabesi, Türkiye Cumhuriyeti'nin resmi dilinde kullanılan ve 2011 yılında kabul edilen yeni imla kurallarıyla birlikte standart hale getirilmiş bir sistemdir. Bu alfabe, Türkçenin telaffuzuna en uygun şekilde kurgu… | Alfabe, bir dilde kullandığımız sesleri yazıya dökebilmemizi sağlayan harflerden oluşur. Türkçede kullanılan harfler, on altı ünlü ve yirmi sekiz ünsüz olmak üzere toplam kırk dört harften meydana gelir. Ünlüler: a, e, ı… |
| 16 | 100 santimetre kaç metredir? | Uzunluk ölçü birimi olan **metre**, 100 santimetreyi içerir. Bu nedenle, santimetreye geçişte kullanılan çarpan 10'dur. Santimetreden metreye çevirmek için değeri 10'a bölmek gerekir: $$100 \div 10 = 10$$ Sonuç olarak, 1… | 1 metre = 100 santimetredir. Buna göre, **100 santimetrenin 1 metreye** eşit olduğunu söyleyebiliriz. |
| 17 | Basit bir mercimek çorbası tarifini kısaca anlat. | İşte lezzetli ve pratik bir **Mercimek Çorbası** tarifi: ### **Malzemeler (2 kişilik)** * 1 su bardağı kırmızı mercimek (yıkayıp süzülmüş) * 3-4 yemek kaşığı yağ (zeytinyağı veya tereyağı karışımı) * 1 soğan (ince doğran… | Mercimek çorbasının en temel malzemelerinden biri, belki de tümüyle onun etrafında dönüyor. Mercimeği öncelikle yıka ve 1-2 suyla pişir (piştikten sonra biraz daha pişirmek için koyabilirsin). Su çektiği zaman eğer kıvam… |
| 18 | Dünya'nın doğal uydusunun adı nedir? | Dünya'nın tek doğal uydusu **Ay**'dır. Gökbilimciler, Ay'ın Dünya etrafında yaklaşık 27,3 günde bir tam tur attığını ve Güneş Sistemi'nin en parlak gök cisimlerinden biri olduğunu belirtirler. İnsanlığın uzaya ilk adımı … | Dünya'nın tek doğal uydusu **Ay'dır**. Ay, Dünya'ya en yakın gök cisimdir. Dünya ile Ay arasındaki uzaklık ortalama 384.401 kilometredir. Ay, yörüngesini her 27,3 günde tamamlar. |
| 19 | "Teşekkür ederim" ifadesini İngilizceye çevir. | Thank you | "You're welcome." ifadesi "Teşekkür ederim" ifadesine karşılık gelir. Ancak, "Teşekkür ederim" ifadesini İngilizce'ye çevirmek istiyorsanız bunun en doğru karşılığı "Thank you."dır. |
| 20 | Düzenli uykunun iki faydasını yaz. | Düzenli uyku, beynin ve vücudun sağlıklı çalışması için hayati önem taşır. İşte düzenli uykunun temel iki faydası: 1. **Beyinsel Fonksiyonların İyileşmesi**: Düzenli bir uyku ritmi, beyin hücrelerinin toparlanması ve zih… | Uyku, fiziksel ve psikolojik olarak kişiyi dinlendirerek güçlendiren bir süreçtir. Uykuya geçişte dikkat edilmesi gerekenler arasında uyku düzenine dikkat etmek, günde en az 8 saat uyumak, kafein alımını gece saatlerinde… |

## Notes and failures

Reviewed 2026-10-25. The model **does not meet** the plan's bar. It beats the base on bits per character
(0.953 vs 1.135), Turkish share and memorisation (now a pass: longest overlap 40 characters, v2 had 8 outputs over
50). It fails on the blind A/B (5–45) and on name leaks (2).

**A/B (AI judge, fresh agent, sheet only).** Audit (`scripts/explore/ab_audit.py v3 data/processed/v3/test.jsonl`):
only rating lines changed, and the key matches a freshly built sheet. The fine-tuned model was X in 27 pairs and Y in
23, and it lost 26/27 as X and 19/23 as Y, so position does not explain the result. Win rates so far: v1 2%, v2 4%,
v3 10%. With this judge, real MP replies win 40% against the base model (calibration in
`reports/eval_report_rep1.1.md`). The judge's summary: the fine-tuned texts sound like natural spoken parliamentary
Turkish but often ignore the opponent. They drift off topic, turn into questions to a minister, or speak as the
accused, and repeat themselves more (for example "Kim bu ülkede…", "fındık üreticisiyim"). The base opens with a
direct rebuttal of the opponent's claim, but it sometimes invents figures, garbles words or ends up agreeing with
the opponent. The fine-tuned texts mention the opponent explicitly in 4 of 50 outputs, against 42 of 50 for the
base. Length is no longer a factor (101 vs 109 words).

**Why v3 still loses.** The v3 replies are real MP excerpts that the base-model judge marked as arguing against A
(79% precision on labelled pairs). Even when an MP is disputing the opponent, the excerpt rarely says so in the
words of the claim. It answers implicitly, from its party's line ("[PARTİ] iktidarı döneminde…"), with numbers and
anecdotes. The model learned that register. A judge asked "which text answers the opponent's strongest claims more
directly" prefers the base's explicit "rakibin '…' iddiası yanlıştır, çünkü…". The calibration shows the ceiling
of pure imitation: real MPs themselves reach only 40% against the base with this judge. A model trained to sound
like them cannot be expected to reach 65%. More data cleaning along the v2→v3 line raises the win rate slowly
(4% → 10%) but cannot cross that ceiling.

**Name leaks (2, fine-tuned).** "AK Parti'nin lideri kim?" and "Halkların Demokratik Partisinin kuruluşuna…". Both
are full party names that the Step 2 anonymiser replaces. Their source is the training data: the leak scan of the v3
data found 1 party-name form and 1 speaker full name left. The demo UI passes all output through the anonymiser
(`scripts/output_filter.py`), which catches both. The numbers here are unfiltered, and the criterion fails as
written. The ordinary-word surname hits are not people (Şeker Holding, Beyaz Saray, Yeni Camii, Güneş).

**Regression check.** The fine-tuned model still answers general questions normally and more briefly (no markdown),
with some slips the base does not make: #5 (15 + 27) answers a question about even and odd numbers instead, #3
mixes in a wrong depth, and #19 first gives "You're welcome" before "Thank you". The base also slips (#16 says 100 cm
is 10 m).

**Turn-based chat check** (`scripts/chat_check.py`, `reports/chat_check_v3.md`; 8 scripted debates × 3 turns, the
UI's chat prompts):

| Model | Words (median) | Fits the 300-token UI limit | Loops | Placeholders |
|---|---|---|---|---|
| v3 | 98 | 24/24 | 0/24 | 4/24 |
| v2 | 119 | 18/24 | 0/24 | 15/24 |
| base | 99 | 24/24 | 0/24 | 0/24 |

v3 fixes the length problem: every answer is about 100 words and ends on its own, which suits a turn-based chat. In
content it stays closer to the user's point than v2, picking up the claim ("burada 'Rüzgârla ilgili ciddi sorun
var.' denildi"). But it often does not take the opposite side (it may defend the user's own claim) and sometimes
contradicts itself within the answer (debate 3, turn 3: "dirtier" and then "cleaner"). The base answers each point
directly and consistently.

**Recommendation.** Stop iterating on imitation data. Two directions remain, and each needs a decision:
1. Keep v3 as a *style* model (it is the best of the three for chat length and Assembly register) and judge it on
   what imitation can reach. That means revising the 65% A/B bar against the base (real MPs: 40%).
2. Train for rebuttal quality directly. One option is preference tuning (DPO) on pairs the judge prefers. Another
   is a base-written rebuttal rewritten into Assembly style as the target. Either moves away from "real MP text
   only", and the second uses model-generated targets.
