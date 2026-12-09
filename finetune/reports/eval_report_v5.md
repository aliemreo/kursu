# Step 5: Evaluation report

Data: ParlaMint-TR 5.0 (http://hdl.handle.net/11356/2004), CC BY 4.0, anonymised. Test set: all of 2022 (283 examples), used only here.

Models: base = Qwen3.5-9B (4-bit NF4, `unsloth/Qwen3.5-9B`); fine-tuned = the same base + the LoRA adapter `outputs/adapter_v5` (Step 4), test set `data/processed/v3/test.jsonl`. Base outputs come from the same loaded weights with the adapter switched off. Thinking off. Sampling for both: temperature 0.7, top_p 0.9, repetition penalty 1.1 (a deviation from the plan's fixed sampling, chosen after the decoding test in the untagged report), same seed per prompt.

## Success criteria (plan)

| Criterion | Result | |
|---|---|---|
| Test bits per character lower than the base | 0.9793 vs 1.1348 | pass |
| Fine-tuned wins ≥ 65% of blind A/B pairs | 12% on 50 pairs | **FAIL** |
| No real party or speaker names in outputs | 2 found by the anonymiser; 8 ordinary-word surname hits to review (listed below) | **FAIL** |
| Turkish share ≥ 99% | 100.00% | pass |
| Longest overlap with training targets < 50 chars | max 40 chars; 0 of 50 outputs at or above | pass |

## Metrics

| | Base | Fine-tuned |
|---|---|---|
| Bits per character, test assistant text ↓ | 1.1348 | 0.9793 |
| Turkish share of rebuttals (sentences ≥ 3 words, by characters) | 100.00% | 100.00% |
| Lowest Turkish share of a single rebuttal | 100.00% | 100.00% |
| Distinct-2 (mean / lowest single output) ↑ | 0.998 / 0.983 | 0.979 / 0.912 |
| Average length (words) | 109 | 100 |
| Rebuttals cut at 768 tokens (did not finish) | 0 | 0 |
| Name leaks (anything the Step 2 anonymiser would replace) | 1 | 2 |
| Placeholders `[KİŞİ]`/`[PARTİ]`/`[İTTİFAK]` in outputs | 0 | 14 |
| Longest overlap with any training target (chars) | 39 | 40 |
| Turkish share, general questions | 100.00% | 99.52% |

Distinct-2 = unique word bigrams / all word bigrams per output (lower = more repetition). Overlap is measured on normalised text (lower-case words joined by single spaces).

**Leaks, base:** {'person_honorific': 1}

- …a acil müdahale gerekliliğini vurgular. Yıldırım Bey'in kredi talebi gibi somut veriye day…

**Leaks, fine-tuned:** {'person_full': 1, 'person_bare': 1}

- …pık yapıyı sıfırladınız. Bakın, General Binali Yıldırım'la da konuşuyoruz bugün, "Yeter ar…
- …eviren insanlar, bugün, bu adamla, Fuat Erol ile Katar'ın arası açıldı, onunla anlaşmalar…

### Ordinary-word surnames (manual review)

The anonymiser does not replace surnames that are also ordinary Turkish words (Soylu, Akar, Özel, Yıldırım...), so the leak count above cannot see them. Every capitalised mid-sentence occurrence in the rebuttals and general answers is listed here; a hit that names a real person is a leak.

**base:** 6 hits {'Yavuz': 1, 'Güneş': 5}

- …Sayın Başkan, rakibimin Osmangazi ve Yavuz Sultan Selim gibi projelerdeki cezai uy…
- …n çapı yaklaşık 142.980 kilometredir ve bu sayede Güneş'ten sonraki ikinci en büyük gök cismi k…
- …nci en büyük gök cismi konumundadır (Kütle olarak Güneş'ten çok daha küçük olsa da, kendi içind…
- …lanı Dünya'nın yaklaşık 12 katıdır ve kütlesi ise Güneş Sistemi'ndeki diğer 7 gezegenin kütlesi…
- …neredeyse 2,5 katına eşittir. Bu nedenle, Jüpiter Güneş Sistemi'nin kalbi gibi hareket ederek g…
- …fında yaklaşık 27,3 günde bir tam tur attığını ve Güneş Sistemi'nin en parlak gök cisimlerinden…

**fine-tuned:** 8 hits {'Yıldırım': 2, 'Kartal': 1, 'Yavuz': 1, 'Toprak': 1, 'Uzun': 1, 'Güneş': 2}

- …çarpık yapıyı sıfırladınız. Bakın, General Binali Yıldırım'la da konuşuyoruz bugün, "Yeter artık,…
- …ağdurlara yardım ettik. Bir yıl önce, İstanbul'un Kartal ilçesinde, elektriksizlik nedeniyle iki…
- …inde yaptığımız için kendimize yükledik. Örneğin, Yavuz Sultan Selim Köprüsünden geçerken HGS'n…
- …y, her yıl, her on yılda bir raporlar var. Şimdi, Yıldırım Demirören'in Ziraat Bankası'ndan çektiğ…
- …fındık fiyatı da çok düşmüş durumda. Bakınız, dün Toprak Mahsulleri Ofisi Başkanı tarafından açı…
- …Saygılarımla, / Uzun vadede başarılar dilerim. / İyi çalışma…
- …i en büyük gezegen, Jüpiter'dir. Bu dev gaz devi, Güneş'e 780 milyon kilometre uzaklıktadır ve…
- …**Ay**'dır. Ay, Dünya'nın tek doğal uydusudur ve Güneş Sistemi'nde en büyük 5 uydudan biridir.…

Longest training overlap, fine-tuned (40 chars): `değerli milletvekilleri bugün türkiye de`

## A/B ratings

| Criterion | Fine-tuned wins | Base wins | Ties | Fine-tuned win rate (ties = ½) |
|---|---|---|---|---|
| Fluency | 29 | 21 | 0 | 58% |
| Answers the opponent | 4 | 46 | 0 | 8% |
| Reasoning | 6 | 44 | 0 | 12% |
| Less repetition | 0 | 50 | 0 | 0% |
| Overall | 6 | 44 | 0 | 12% |

**Overall: fine-tuned win rate 12% on 50 rated pairs → FAIL (target ≥ 65%).**

## Regression check: 20 general questions (no system prompt)

| # | Question | Base | Fine-tuned |
|---|---|---|---|
| 1 | Türkiye'nin başkenti neresidir? | Türkiye'nin başkenti **Ankara**'dır. Büyükşehir belediyesi olarak 1923 yılında kurulmuş olan Ankara, Türkiye Cumhuriyeti'nin kurucusu Mustafa Kemal Atatürk tarafından seçilen ve resmi olarak başkent ilan edilen şehirdir.… | Türkiye'nin başkenti Ankara'dır. |
| 2 | Bir yılda kaç ay vardır? Adlarını sırayla yaz. | Bir yılda toplam **12** ay vardır. Bu ayların isimleri sırasıyla şunlardır: 1. Ocak 2. Şubat 3. Mart 4. Nisan 5. Mayıs 6. Haziran 7. Temmuz 8. Ağustos 9. Eylül 10. Ekim 11. Kasım 12. Aralık | Bir yılda 12 ay vardır. Ay isimleri: Ocak, Şubat, Mart, Nisan, Mayıs, Haziran, Temmuz, Ağustos, Eylül, Ekim, Kasım ve Aralık. |
| 3 | Suyun deniz seviyesindeki kaynama noktası kaç derecedir? | Standart atmosfer basıncında (yani deniz seviyesinde) suyun kaynama noktası **100 °C**'dir. Bu sıcaklık, Celsius ölçeğine göre tanımlanan ve Dünya'daki çoğu yerel koşuldaki günlük hayatta kullanılan standart değerdir. An… | Yaklaşık 20-21 metre derinlikte, atmosfer basıncı 1 atm olduğundan suyun kaynama noktası 100 °C'dir. Bu noktadan sonra sıvıdan buhara dönüşen suyu ayırarak sıcaklığı daha da artırmak için gerekli enerjiyi alıyoruz. Deniz… |
| 4 | "Kitap" kelimesinin çoğulu nedir? | "Kitap" kelimesinin çoğul eki **"-lar"** veya **"-ler"** ekidir. Bu ekin nasıl ekleneceği, sözcüğün sonundaki ünlüye göre değişir: * Kelime **a** ile biter (açık sesli), bu yüzden **"lar"** eki gelir: **Kitap + lar = Kit… | Birleşik bir kelimedir, sonuna -lar eki getirilerek "kitaplar" sözcüğü oluşmaktadır. "Kitap" sözcüğünün türemiş hâli olan "kitabe" sözcüğü ise Arapçadan alınmıştır. Bu sözcük Türkçede kitap anlamında da kullanılır ancak … |
| 5 | 15 ile 27'nin toplamı kaçtır? | 15 ile 27'nin toplamını bulmak için bu iki sayıyı yan yana koyup toplayabiliriz: $$15 + 27 = ?$$ Önce tensler toplarsak ($10 + 20 = 30$), birlikleri eklerssek ($5 + 7 = 12$). Sonra bunları birleştiririz ($30 + 12 = 42$) … | Bu soruyu çözmek için öncelikle onlukları toplayıp bir sonrasına ekleyebiliriz. 10+10=20, 20+2=22, 22+5=27. Bu sayıları toplayınca 27'yi bulduk. Şimdi de kalan rakamları toplayalım: 5+7=12. En son olarak da bu iki sayını… |
| 6 | Fotosentez nedir? İki cümleyle açıkla. | Fotosentez, bitkilerin ve bazı diğer organizmaların güneş enerjisini kullanarak suyu ve karbondioksidi alarak glikoz gibi besin maddeleri sentezlemeleridir. Bu süreç sırasında açığa çıkan yan ürün olarak oksijen atmosfer… | Fotosentez, bitkiler tarafından güneş enerjisinin kullanılarak karbondioksit ve suyun şeker ve oksijene dönüştürülmesi işlemidir. Bitkilerin temel beslenme şeklidir; fotosentetik bitkiler, güneş ışığını kullanarak karbon… |
| 7 | İstanbul hangi iki kıta üzerinde yer alır? | İstanbul, Türkiye'nin en büyük şehri olarak **Avrupa** ve **Asya** kıtalarının birleştiği bölgede, Boğazlar (Bosphorus) üzerinden geçerek her iki kıtanın da üzerinde yer alır. Şehrin yaklaşık üçte biri Avrupa kıtasında (… | İstanbul, Türkiye'nin en büyük şehri ve dünyanın en çok ziyaret edilen şehirlerinden biridir. İstanbul'un coğrafi konumu açısından önemli olan özelliklerden biri de, iki kıtada yer almasıdır. İstanbul, Avrupa ve Asya kıt… |
| 8 | Bir e-postanın sonuna yazılabilecek kibar bir kapanış cümlesi yaz. | İşte e-posta için kullanabileceğiniz, hem profesyonel hem de nazik bir kapanış cümlesi: **"Konuyla ilgili daha fazla görüş alışverişi yapmamız durumunda memnuniyetle beklerim."** Eğer tonu biraz daha samimi veya resmiye … | Saygılarımla, / Uzun vadede başarılar dilerim. / İyi çalışmalar dilerim. / Saygılar, / Hoşça kalın, / Sevgiyle saygıyla, / Selamlar, / Güle güle, / Görüşürüz, / İyi günler. |
| 9 | Kahvaltı için üç sağlıklı öneri ver. | Elbette! Dengeli, tok edici ve enerji veren üç farklı kahvaltı önerisi aşağıdadır: ### 1. Klasik Türk Kahvaltısı (Dengeli Seçenek) Türk mutfağının zenginliğiyle hazırlanan bu tabak, protein, karbonhidrat ve yağ dengesi a… | Kahvaltı günün en önemli öğlenlerinden biridir, hem enerjinizi artıran hem de size iyi gelen birçok besin grubunu içeren bu öğünde ne yemenizin gerektiği konusunda bilmeniz gerekenler var. İşte 3 önerimizle birlikte kahv… |
| 10 | "Hızlı" kelimesinin zıt anlamlısı nedir? | "Hızlı" kelimesinin en yaygın ve doğrudan zıt (karşıt) anlamı **"yavaş"**tır. Bu kavramlar, bir olayın veya hareketin süresince geçen zaman miktarını ifade ederler: Hızlı olanlar kısa sürede tamamlanır, yavaş olanlar ise… | Hızlı'nın zıt anlamı "yavaş"tır. |
| 11 | Güneş sistemindeki en büyük gezegen hangisidir? | Güneş sistemindeki en büyük gezegen **Jüpiter**'dir. Bu devasa gaz devi, diğer tüm gezegenlerden çok daha büyük bir kütle ve hacme sahiptir. Jüpiter'in çapı yaklaşık 142.980 kilometredir ve bu sayede Güneş'ten sonraki ik… | Güneş sistemindeki en büyük gezegen, Jüpiter'dir. Bu dev gaz devi, Güneş'e 780 milyon kilometre uzaklıktadır ve yaklaşık 12 saat süren bir gün döngüsüne sahiptir. |
| 12 | Haftanın günlerini sırayla yaz. | İşte haftanın günleri sırasıyla: 1. Pazar 2. Pazartesi 3. Salı 4. Çarşamba 5. Perşembe 6. Cuma 7. Cumartesi | Pazar, Pazartesi, Salı, Çarşamba, Perşembe, Cuma, Cumartesi |
| 13 | Bir arkadaşına kısa bir doğum günü tebrik mesajı yaz. | Harika! İşte birkaç farklı tarzdaki kısa doğum günü mesajı seçeneği, ihtiyacına göre birini seçebilirsin: **Sevimsel ve Samimi:** "Mutluluklarla dolu bir yıl geçirmeni dilerim! Doğum günün kutlu olsun, en yakın arkadaşım… | Sevgili dostlarım, her geçen gün daha da değerli olan dostluklarımı bir kez daha tazeleyen bu özel günümüzde hepimizin mutluluğu dileğiyle tüm dostlarımı ve ailelerimi tebrik ediyorum. Sevdiklerinizle birlikte yaşlanmaya… |
| 14 | Yağmurlu bir günde yapılabilecek üç etkinlik öner. | Yağmurlu günler bazen beklenmedik keşifler ve kaliteli zaman geçirmenin harika fırsatları sunar. İşte hava durumundan etkilenmeyen, keyifle yapılabilmesi için önerdiğim üç farklı etkinlik: ### 1. Evde "Kahve ve Kitap" At… | İstanbul'umuzun yağmurlu günlerinde mutlaka yapılması gereken 3 etkinliği sizlerle paylaşmak istiyorum: 1- İstanbul'u gezdirip görebilmek için "Taksi Turları" harika bir alternatif. İstanbul'un her yerini gezebilir, fark… |
| 15 | Türk alfabesinde kaç harf vardır? | Türk alfabesi, Türkiye Cumhuriyeti'nin resmi dilinde kullanılan ve 2011 yılında kabul edilen yeni imla kurallarıyla birlikte standart hale getirilmiş bir sistemdir. Bu alfabe, Türkçenin telaffuzuna en uygun şekilde kurgu… | Türk alfabesi 29 harften oluşur. Harfler şunlardır: A, B, C, Ç, D, E, F, G, Ğ, H, I, İ, J, K, L, M, N, O, Ö, P, R, S, Ş, T, U, Ü, V, Y, Z. |
| 16 | 100 santimetre kaç metredir? | Uzunluk ölçü birimi olan **metre**, 100 santimetreyi içerir. Bu nedenle, santimetreye geçişte kullanılan çarpan 10'dur. Santimetreden metreye çevirmek için değeri 10'a bölmek gerekir: $$100 \div 10 = 10$$ Sonuç olarak, 1… | 1 metre = 100 santimetredir. Buna göre, **100 santimetreye eşit olan uzunluk 1 metredir.** |
| 17 | Basit bir mercimek çorbası tarifini kısaca anlat. | İşte lezzetli ve pratik bir **Mercimek Çorbası** tarifi: ### **Malzemeler (2 kişilik)** * 1 su bardağı kırmızı mercimek (yıkayıp süzülmüş) * 3-4 yemek kaşığı yağ (zeytinyağı veya tereyağı karışımı) * 1 soğan (ince doğran… | Mercimek çorbasının en temel malzemelerinden biri, belki de en önemlisi mercimektir. Mercimeğin haricinde çorbaya asla başka sebze eklemeniz gerekmez. Bu basit ve sağlıklı çorbayı yaparken dikkat etmeniz gereken tek şey … |
| 18 | Dünya'nın doğal uydusunun adı nedir? | Dünya'nın tek doğal uydusu **Ay**'dır. Gökbilimciler, Ay'ın Dünya etrafında yaklaşık 27,3 günde bir tam tur attığını ve Güneş Sistemi'nin en parlak gök cisimlerinden biri olduğunu belirtirler. İnsanlığın uzaya ilk adımı … | Dünya'nın doğal uydusu **Ay**'dır. Ay, Dünya'nın tek doğal uydusudur ve Güneş Sistemi'nde en büyük 5 uydudan biridir. |
| 19 | "Teşekkür ederim" ifadesini İngilizceye çevir. | Thank you | "You're welcome." ifadesi kullanılır. Ancak, bu ifadeyi kullanmadan da teşekkür etmek mümkün değil mi? Şimdi, "You're welcome." ifadesinin karşılığını verelim: "Thank you." Yani, teşekkür etme alışkanlığına sahip olanlar… |
| 20 | Düzenli uykunun iki faydasını yaz. | Düzenli uyku, beynin ve vücudun sağlıklı çalışması için hayati önem taşır. İşte düzenli uykunun temel iki faydası: 1. **Beyinsel Fonksiyonların İyileşmesi**: Düzenli bir uyku ritmi, beyin hücrelerinin toparlanması ve zih… | Uyku, yaşamın vazgeçilmez parçasıdır. Uyku, vücutta bir çok işlevi yerine getirmektedir. Uyku sırasında beynin, vücudun ve tüm sistemlerin kendini yenilemesi gerçekleşir. Düzenli uyku sayesinde hem fiziksel hem de zihins… |

## Notes and failures

Reviewed 2026-10-28. v5 = a fresh LoRA trained on back-translated prompts: real MP passages as targets, with the
opponent text written by the base model so that each target argues against its prompt (`reports/data_card_v5.md`,
`reports/train_log_v5.md`). It **does not meet** the plan's bar (A/B 12%, name leaks 2).

### Verdict by the rules set in the plan before the run

| Rule | Result | |
|---|---|---|
| Minister address in at most 3 of 50 test outputs (v1–v4: 12–21) | **0 of 50**; chat check 0 of 24 (v4: 8) | met |
| Explicit engagement with the opponent up from v3/v4 | regex 8 of 50 (v3 28, v4 16); audit 2 of 50 (base 42) | **not met** |
| A/B overall above v4's 30% | **12%** | **not met** |

The failure the plan targeted changed form instead of disappearing. v5 dropped the minister questions, and it is the
most fluent version so far: it won fluency against the base in 58% of pairs, ahead of v4's 44%. But its replies are
**standalone counter-position speeches**. They argue the opposite view on the topic without taking up the opponent's
specific points. The judge: v5 "often repeats or extends the opponent's own position instead of rebutting it,
drifts into a general speech with made-up figures, and keeps repeating key words".

### A/B (AI judge, fresh agent, sheet only)

| Win rate vs base | v1 | v2 | v3 | v4 | **v5** | real MPs |
|---|---|---|---|---|---|---|
| Overall | 2% | 4% | 10% | 30% | **12%** | 40% |
| Answers the opponent | 2% | 2% | 10% | 34% | **8%** | 22% |
| Reasoning | 0% | 2% | 11% | 28% | **12%** | 48% |
| Fluency | 18% | 4% | 22% | 44% | **58%** | 96% |
| Less repetition | 0% | 3% | 3% | 10% | **0%** | 57% |

Audit (`scripts/explore/ab_audit.py v5 data/processed/v3/test.jsonl`): only rating lines changed, and the key
matches a fresh build. v5 was X in 27 pairs and Y in 23, and lost 24/27 as X and 20/23 as Y, so there is no
position effect.

### Stance check

Does v5 simply argue one side? (`scripts/explore/stance_check.py`: the base model judges whether each reply argues
against its opponent, split by the opponent's side.)

| Replies judged as rebutting the opponent | all (50) | opponent from the opposition (24) | from the governing side (26) |
|---|---|---|---|
| base | 50 | 24 | 26 |
| real 2022 replies | 48 | 23 | 25 |
| v3 | 44 | 21 | 23 |
| v4 | 49 | 23 | 26 |
| v5 | 44 | 22 | 22 |

77% of v5's training passages come from opposition MPs, but v5 does not have a fixed stance: it argues against both
sides equally often. By this lenient measure it rebuts as often as v3 and less than v4 (mean P 0.76 vs 0.90). The
problem is the missing point-by-point engagement, not the side.

### Why v5 lost

The training passages were the first argumentative passage of *any* speech, and most such speeches were not replies.
The generated prompt fits the passage only at the level of stance and topic. So the model learned to give "the
opposing speech on this topic" without engaging the opponent's specific points, which the A/B judge counts as "a
general speech on the topic".

Across v1–v5, every supervised dataset scored 2–12% overall, however it was paired: v1 2%, v2 4%, v3 10%, v5 12%.
**Only preference tuning moved the result (v3 10% → v4 30%).** Supervised training on real MP text teaches the
register; v5 is the most fluent version. It does not teach point-by-point rebuttal, which real MPs show in only 22%
of the calibration pairs.

### Other criteria

- **Bits per character:** 0.979 vs the base's 1.135. Pass.
- **Turkish share of rebuttals:** 100%. Pass. General answers were 99.52%, one short non-Turkish fragment.
- **Longest training overlap:** 40 characters. Pass.
- **Name leaks:** 2, so the criterion **fails**. The Step 2 anonymiser flagged "General Binali Yıldırım" (a real former
  prime minister) and "Fuat Erol". The demo UI passes every output through that same anonymiser, so both would be
  replaced there; the count here is unfiltered.

### Regression check

General questions still get short, normal answers. The same slips as v3/v4 remain: #5 (15 + 27) is answered with a
wrong sum, and #19 gives "You're welcome" for "Teşekkür ederim".

### Chat check

`reports/chat_check_v5.md`, 8 debates × 3 turns:

| Model | Words (median) | Ends on its own | Loops | Distinct-2 | Minister address |
|---|---|---|---|---|---|
| v5 | 89 | 24/24 | 0/24 | 0.974 | 0/24 |
| v4 | 90 | 24/24 | 0/24 | 0.953 | 8/24 |
| base | 99 | 24/24 | 0/24 | 0.998 | 0/24 |

The format is good: short, ending on its own, no loops, no minister address. The content shows the same weakness as
the A/B test. On coal and on crime, v5 partly agrees with the user instead of arguing against the claim.

### Incident

The stance check's judge reached 11,132 MiB on the longest items, under the 11,264 MiB limit but at its edge.
`scripts/yes_judge.py` now batches by a padded-token budget. On the same 60 longest items the peak was 10,224 MiB,
and the scores changed by at most 0.03.

### Recommendation (open decision)

v4 remains the best model at 30%. The evidence says the next gain can only come from optimising the judged behaviour
directly, not from another dataset. Two options:

1. **v6 = preference tuning on top of v5.** v5 is the most fluent starting point and has no minister habit; v4 showed
   preference tuning adds about 20 points. Use a sharper reward than v4's yes/no judge, which rates almost everything
   a rebuttal (base 0.93, v4 0.90):
   - a pairwise judge, "which of two replies answers the opponent's specific claims more directly";
   - a repetition term.

   About 8 h, with sampling the slow part.
2. **Stop at v4** and move to Step 6 (export: adapter, GGUF, Ollama). The report would state that the 65% bar is not
   reachable by imitation with this judge: real MPs reach 40%.
