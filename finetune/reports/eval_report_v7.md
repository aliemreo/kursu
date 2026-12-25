# Step 5: Evaluation report

Data: ParlaMint-TR 5.0 (http://hdl.handle.net/11356/2004), CC BY 4.0, anonymised. Test set: all of 2022 (283 examples), used only here.

Models: base = Qwen3.5-9B (4-bit NF4, `unsloth/Qwen3.5-9B`); fine-tuned = the same base + the LoRA adapter `outputs/adapter_v7` (Step 4), test set `data/processed/v3/test.jsonl`. Base outputs come from the same loaded weights with the adapter switched off. Thinking off. Sampling for both: temperature 0.7, top_p 0.9, repetition penalty 1.1 (a deviation from the plan's fixed sampling, chosen after the decoding test in the untagged report), same seed per prompt.

## Success criteria (plan)

| Criterion | Result | |
|---|---|---|
| Test bits per character lower than the base | 0.9759 vs 1.1348 | pass |
| Fine-tuned wins ≥ 65% of blind A/B pairs | 12% on 50 pairs | **FAIL** |
| No real party or speaker names in outputs | 0 found by the anonymiser; 1 ordinary-word surname hits to review (listed below) | pending (needs your review) |
| Turkish share ≥ 99% | 100.00% | pass |
| Longest overlap with training targets < 50 chars | max 46 chars; 0 of 50 outputs at or above | pass |

## Metrics

| | Base | Fine-tuned |
|---|---|---|
| Bits per character, test assistant text ↓ | 1.1348 | 0.9759 |
| Turkish share of rebuttals (sentences ≥ 3 words, by characters) | 100.00% | 100.00% |
| Lowest Turkish share of a single rebuttal | 100.00% | 100.00% |
| Distinct-2 (mean / lowest single output) ↑ | 0.998 / 0.983 | 0.959 / 0.820 |
| Average length (words) | 109 | 71 |
| Rebuttals cut at 768 tokens (did not finish) | 0 | 0 |
| Name leaks (anything the Step 2 anonymiser would replace) | 1 | 0 |
| Placeholders `[KİŞİ]`/`[PARTİ]`/`[İTTİFAK]` in outputs | 0 | 0 |
| Longest overlap with any training target (chars) | 34 | 46 |
| Turkish share, general questions | 100.00% | 99.78% |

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

**fine-tuned:** 1 hits {'Güneş': 1}

- …Jüpiter, Güneş sistemindeki en büyük gezegendir. Jüpit…

Longest training overlap, fine-tuned (46 chars): `sayın başkan değerli milletvekili arkadaşlarım`

## A/B ratings

| Criterion | Fine-tuned wins | Base wins | Ties | Fine-tuned win rate (ties = ½) |
|---|---|---|---|---|
| Fluency | 12 | 27 | 11 | 35% |
| Answers the opponent | 3 | 44 | 3 | 9% |
| Reasoning | 5 | 42 | 3 | 13% |
| Less repetition | 1 | 38 | 11 | 13% |
| Overall | 5 | 43 | 2 | 12% |

**Overall: fine-tuned win rate 12% on 50 rated pairs → FAIL (target ≥ 65%).**

## Regression check: 20 general questions (no system prompt)

| # | Question | Base | Fine-tuned |
|---|---|---|---|
| 1 | Türkiye'nin başkenti neresidir? | Türkiye'nin başkenti **Ankara**'dır. Büyükşehir belediyesi olarak 1923 yılında kurulmuş olan Ankara, Türkiye Cumhuriyeti'nin kurucusu Mustafa Kemal Atatürk tarafından seçilen ve resmi olarak başkent ilan edilen şehirdir.… | Türkiye Cumhuriyeti'nin başkenti Ankara'dır. Ankara, Orta Anadolu'nun ortasında yer alan bir şehirdir ve Türkiye'nin en büyük ikinci kenti olarak bilinmektedir. Başkent olmasıyla beraber Ankara aynı zamanda 2019 yılında … |
| 2 | Bir yılda kaç ay vardır? Adlarını sırayla yaz. | Bir yılda toplam **12** ay vardır. Bu ayların isimleri sırasıyla şunlardır: 1. Ocak 2. Şubat 3. Mart 4. Nisan 5. Mayıs 6. Haziran 7. Temmuz 8. Ağustos 9. Eylül 10. Ekim 11. Kasım 12. Aralık | 12 ay var. Sırasıyla: Ocak, Şubat, Mart, Nisan, Mayıs, Haziran, Temmuz, Ağustos, Eylül, Ekim, Kasım, Aralık. |
| 3 | Suyun deniz seviyesindeki kaynama noktası kaç derecedir? | Standart atmosfer basıncında (yani deniz seviyesinde) suyun kaynama noktası **100 °C**'dir. Bu sıcaklık, Celsius ölçeğine göre tanımlanan ve Dünya'daki çoğu yerel koşuldaki günlük hayatta kullanılan standart değerdir. An… | Yaklaşık 100°C. |
| 4 | "Kitap" kelimesinin çoğulu nedir? | "Kitap" kelimesinin çoğul eki **"-lar"** veya **"-ler"** ekidir. Bu ekin nasıl ekleneceği, sözcüğün sonundaki ünlüye göre değişir: * Kelime **a** ile biter (açık sesli), bu yüzden **"lar"** eki gelir: **Kitap + lar = Kit… | Kitap kelimesi birleşik kelimedir. Birleşik kelimelerin çoğulunu yaparken bu kelimelerden önceki fiil çekimi ve sıfatlar değişmez, sadece "kitap" kelimesinden sonra "-lar" eki getirilir. Örneğin: "Kitap okur." cümlesinde… |
| 5 | 15 ile 27'nin toplamı kaçtır? | 15 ile 27'nin toplamını bulmak için bu iki sayıyı yan yana koyup toplayabiliriz: $$15 + 27 = ?$$ Önce tensler toplarsak ($10 + 20 = 30$), birlikleri eklerssek ($5 + 7 = 12$). Sonra bunları birleştiririz ($30 + 12 = 42$) … | Öncelikle, bir soruyu cevaplamak için öncelikle "toplam" kelimesinin ne demek olduğunu bilmemiz gerekir. Toplama işlemi; iki veya daha fazla sayının bir araya getirilmesiyle ortaya çıkan matematiksel işlemdir. Bu durumda… |
| 6 | Fotosentez nedir? İki cümleyle açıkla. | Fotosentez, bitkilerin ve bazı diğer organizmaların güneş enerjisini kullanarak suyu ve karbondioksidi alarak glikoz gibi besin maddeleri sentezlemeleridir. Bu süreç sırasında açığa çıkan yan ürün olarak oksijen atmosfer… | Fotosentez, bitkiler tarafından güneş enerjisi kullanılarak gerçekleştirilen, karbondioksitten organik madde sentezlenmesi olayıdır. Fotosentez sonucunda bitkilerde besin maddeleri oluşur ve bu sırada açığa çıkan enerji … |
| 7 | İstanbul hangi iki kıta üzerinde yer alır? | İstanbul, Türkiye'nin en büyük şehri olarak **Avrupa** ve **Asya** kıtalarının birleştiği bölgede, Boğazlar (Bosphorus) üzerinden geçerek her iki kıtanın da üzerinde yer alır. Şehrin yaklaşık üçte biri Avrupa kıtasında (… | İstanbul, Türkiye'nin en büyük şehridir ve İstanbul Boğazı üzerindedir. Bu yüzden de İki kıtada yani Avrupa ve Asya üzerinde yer alır. |
| 8 | Bir e-postanın sonuna yazılabilecek kibar bir kapanış cümlesi yaz. | İşte e-posta için kullanabileceğiniz, hem profesyonel hem de nazik bir kapanış cümlesi: **"Konuyla ilgili daha fazla görüş alışverişi yapmamız durumunda memnuniyetle beklerim."** Eğer tonu biraz daha samimi veya resmiye … | Saygılar, sevgiler. |
| 9 | Kahvaltı için üç sağlıklı öneri ver. | Elbette! Dengeli, tok edici ve enerji veren üç farklı kahvaltı önerisi aşağıdadır: ### 1. Klasik Türk Kahvaltısı (Dengeli Seçenek) Türk mutfağının zenginliğiyle hazırlanan bu tabak, protein, karbonhidrat ve yağ dengesi a… | 1. Taze sebze ve meyve salatası, bol yeşillikli bir sebzeli omlet veya yumurtalı poğaça. Bol yeşil ve kırmızı domatesli biberli yeşillik salata. Yanında yulaf lapası. 2. Bol yeşillikli, tereyağsız, zeytinyağılı, bol peyn… |
| 10 | "Hızlı" kelimesinin zıt anlamlısı nedir? | "Hızlı" kelimesinin en yaygın ve doğrudan zıt (karşıt) anlamı **"yavaş"**tır. Bu kavramlar, bir olayın veya hareketin süresince geçen zaman miktarını ifade ederler: Hızlı olanlar kısa sürede tamamlanır, yavaş olanlar ise… | Yavaş. |
| 11 | Güneş sistemindeki en büyük gezegen hangisidir? | Güneş sistemindeki en büyük gezegen **Jüpiter**'dir. Bu devasa gaz devi, diğer tüm gezegenlerden çok daha büyük bir kütle ve hacme sahiptir. Jüpiter'in çapı yaklaşık 142.980 kilometredir ve bu sayede Güneş'ten sonraki ik… | Jüpiter, Güneş sistemindeki en büyük gezegendir. Jüpiter'in çapı 142.980 km'dir ve bu da Dünya'nın çapının yaklaşık 11 katıdır. Yüzey alanı ise 61,5 milyon km² civarındadır ve bu da Dünya yüzeyinin yaklaşık 12 katıdır. |
| 12 | Haftanın günlerini sırayla yaz. | İşte haftanın günleri sırasıyla: 1. Pazar 2. Pazartesi 3. Salı 4. Çarşamba 5. Perşembe 6. Cuma 7. Cumartesi | Pazar, Pazartesi, Salı, Çarşamba, Perşembe, Cuma, Cum |
| 13 | Bir arkadaşına kısa bir doğum günü tebrik mesajı yaz. | Harika! İşte birkaç farklı tarzdaki kısa doğum günü mesajı seçeneği, ihtiyacına göre birini seçebilirsin: **Sevimsel ve Samimi:** "Mutluluklarla dolu bir yıl geçirmeni dilerim! Doğum günün kutlu olsun, en yakın arkadaşım… | Sevgili dostum, doğum günün kutlu olsun. Güneş gibi parlayan yüreğine şükürler olsun, hep böyle olmasını temenni ediyorum. Seni çok seviyorum. Doğum günün kutlu olsun. Sevmek kolaydır ama sevilerek sevmek başka bir şeydi… |
| 14 | Yağmurlu bir günde yapılabilecek üç etkinlik öner. | Yağmurlu günler bazen beklenmedik keşifler ve kaliteli zaman geçirmenin harika fırsatları sunar. İşte hava durumundan etkilenmeyen, keyifle yapılabilmesi için önerdiğim üç farklı etkinlik: ### 1. Evde "Kahve ve Kitap" At… | 1- Evde kitap okuma, 2- Film izleme, 3- Yemek yapma |
| 15 | Türk alfabesinde kaç harf vardır? | Türk alfabesi, Türkiye Cumhuriyeti'nin resmi dilinde kullanılan ve 2011 yılında kabul edilen yeni imla kurallarıyla birlikte standart hale getirilmiş bir sistemdir. Bu alfabe, Türkçenin telaffuzuna en uygun şekilde kurgu… | 32 harften oluşmaktadır. Bunlardan 9 tanesi ağızdan gelen seslerdir ve bunlar Türkçenin kendisine özgü harflerdir. Bu harfler: ç, ğ, ı, ö, ş, ü, ı, z, s harfleridir. Diğer harfler ise başka dillerden alınmış harflerdir. … |
| 16 | 100 santimetre kaç metredir? | Uzunluk ölçü birimi olan **metre**, 100 santimetreyi içerir. Bu nedenle, santimetreye geçişte kullanılan çarpan 10'dur. Santimetreden metreye çevirmek için değeri 10'a bölmek gerekir: $$100 \div 10 = 10$$ Sonuç olarak, 1… | 100 cm = 1 m (bir metre) |
| 17 | Basit bir mercimek çorbası tarifini kısaca anlat. | İşte lezzetli ve pratik bir **Mercimek Çorbası** tarifi: ### **Malzemeler (2 kişilik)** * 1 su bardağı kırmızı mercimek (yıkayıp süzülmüş) * 3-4 yemek kaşığı yağ (zeytinyağı veya tereyağı karışımı) * 1 soğan (ince doğran… | Mercimek çorbasının en temel malzemelerinden biri, doğal olarak mercimektir. Mercimeğin yanı sıra diğer temel malzeme ise et ve soğan. Et parçalarını kaynatıp soğanları da rendelemeden önce tereyağıyla kavurarak karıştır… |
| 18 | Dünya'nın doğal uydusunun adı nedir? | Dünya'nın tek doğal uydusu **Ay**'dır. Gökbilimciler, Ay'ın Dünya etrafında yaklaşık 27,3 günde bir tam tur attığını ve Güneş Sistemi'nin en parlak gök cisimlerinden biri olduğunu belirtirler. İnsanlığın uzaya ilk adımı … | Dünyanın tek doğal uydusu Ay'dır. 1969 yılında ilk defa insan Ay'a ayak basmıştır. |
| 19 | "Teşekkür ederim" ifadesini İngilizceye çevir. | Thank you | Thank you |
| 20 | Düzenli uykunun iki faydasını yaz. | Düzenli uyku, beynin ve vücudun sağlıklı çalışması için hayati önem taşır. İşte düzenli uykunun temel iki faydası: 1. **Beyinsel Fonksiyonların İyileşmesi**: Düzenli bir uyku ritmi, beyin hücrelerinin toparlanması ve zih… | Uyku, fiziksel ve psikolojik olarak kişiyi dinlendirir, vücutta biriken toksinleri temizler. Uykusuz kalan insanlar dikkat dağınıklığına, anksiyeteye ve stresli durumlara daha yatkındır. Ayrıca, düzenli uyku hem cilt sağ… |

## Notes and failures

_Filled in after review._

## Review (2026-11-15)

**v7 does not meet the plan's bar: 12% Overall against the base (target ≥ 65%).** It ties v5 and is below v4 (30%). See `reports/version_compare.md`.

**Criteria:**

| Criterion | Result |
|---|---|
| Bits per character | pass: 0.976 vs 1.135 |
| Name leaks | pass: 0 |
| Placeholders in outputs | 0 |
| Turkish share | pass: 100% |
| Memorisation | pass: max overlap 46 chars, the stock salutation |
| A/B | **fail**: 12% Overall |

### A/B (AI judge, fresh agent, sheet only)

**How it was rated:**
- One fresh agent read only `reports/ab_sheet_v7.md` and wrote its ratings to a separate file. A script copied them into the sheet's rating lines.
- Audit (`scripts/explore/ab_audit.py v7 data/processed/v3/test.jsonl`):
  - non-rating lines are identical to a fresh copy of the sheet;
  - no position bias: the fine-tuned model lost 23/27 as X and 20/23 as Y.

**The rater's observations** (blind; "spoken style" turned out to be v7, "formal style" the base):
- **v7** (spoken style) writes natural parliamentary Turkish ("Sayın hatip biraz evvel … dedi").
- **v7 often:**
  - answers things the opponent never said: invented quotes, off-topic subjects;
  - takes the opponent's side;
  - stops mid-thought.
- **The base** (formal style) names the opponent's actual claims (numbers, articles, policy) and counters them point by point. It sometimes misquotes figures or invents words.
- **The deciding factor was being on topic, not style.**

**Reading 7 pairs** (samples not kept) shows the same pattern:
- v7 imitates the surface of a real floor reply: salutation, "sayın hatip … dedi", talk about the debate itself ("sataşma derken…"), a generic defence of the government's record.
- It does not reproduce the substance of a real reply.
- **Examples:**
  - Pair 02: a right-of-reply excerpt about the governing party's 19 years. v7 explains what "sataşma" means.
  - Pair 04: about the exchange-rate-protected deposit scheme. v7 says "we apply our economic policies" without naming the scheme.
  - Pair 05: the opponent's speech is about the economic crisis. v7 brings up an invented "KÖY ENVALENTİ PROJESİ".

**Not the cause:**
- **Prompt length and placeholders:** v7 won on longer excerpts with placeholders (5 wins: median 95 words, all with placeholders), not shorter ones.
- **Agreement words:** they appear in only 1 of 50 v7 outputs.

**What this means.** The S7 ceiling test showed that v7's *targets* beat the base 82% of the time on v7 validation prompts. The model trained on them reaches 12%.
- Supervised training on real replies taught the model the **style** of a responsive MP, not the **skill**: the specific counterargument in a real reply depends on knowledge and context the model does not have. So it quotes the opponent's form and invents the content.
- v3 and v5 failed the same way, so this is now confirmed with clean, aligned data. The data was not the only bottleneck.

**Caveat on prompts.** The test prompts are v3's: excerpts chosen by word overlap, not the aligned excerpts v7 was trained on. Two differences:
- the test excerpts are longer (median ~80 vs ~40 words);
- 110 of 283 test prompts contain placeholders.

A run on v7 validation prompts, with the base generations already in `outputs/v7_ceiling/gens.json`, would show whether the gap is the prompt distribution or the training. Not run yet.

### Regression check

General questions still get short, normal answers. Slips:
- #15: 32 letters instead of 29;
- #4: "kitap" called a compound word;
- #12: stops mid-word ("…Cuma, Cum").

\#5 (15 + 27 = 42) is now right; v3–v5 got it wrong. The base wrongly answers #16 (100 cm = 10 m); v7 gets it right.

### Publication check (2026-12-25)

- The name-leak count above is what the anonymiser finds. A later scan against the corpus speaker list, with a manual read of the matches, found real names in some opponent speeches of the test set that the anonymiser had missed. 1 of the 50 v7 reply repeats such a name from the prompt (pair 35); this check found no name that v7 added itself.
- These names are replaced with `[KİŞİ]` in this report and in the A/B sheet. The ratings were made on the original text and are unchanged.
