# Step 5: Evaluation report

Data: ParlaMint-TR 5.0 (http://hdl.handle.net/11356/2004), CC BY 4.0, anonymised. Test set: all of 2022 (300 examples), used only here.

Models: base = Qwen3.5-9B (4-bit NF4, `unsloth/Qwen3.5-9B`); fine-tuned = the same base + the LoRA adapter `outputs/adapter_v2` (Step 4), test set `data/processed/v2/test.jsonl`. Base outputs come from the same loaded weights with the adapter switched off. Thinking off. Sampling for both: temperature 0.7, top_p 0.9, repetition penalty 1.1 (a deviation from the plan's fixed sampling, chosen after the decoding test in the untagged report), same seed per prompt.

## Success criteria (plan)

| Criterion | Result | |
|---|---|---|
| Test bits per character lower than the base | 0.9819 vs 1.1274 | pass |
| Fine-tuned wins ≥ 65% of blind A/B pairs | 4% on 50 pairs | **FAIL** |
| No real party or speaker names in outputs | 1 found by the anonymiser; 1 ordinary-word surname hits to review (listed below) | **FAIL** |
| Turkish share ≥ 99% | 99.93% | pass |
| Longest overlap with training targets < 50 chars | max 66 chars; 8 of 50 outputs at or above | **FAIL** |

## Metrics

| | Base | Fine-tuned |
|---|---|---|
| Bits per character, test assistant text ↓ | 1.1274 | 0.9819 |
| Turkish share of rebuttals (sentences ≥ 3 words, by characters) | 100.00% | 99.93% |
| Lowest Turkish share of a single rebuttal | 100.00% | 98.14% |
| Distinct-2 (mean / lowest single output) ↑ | 0.981 / 0.930 | 0.891 / 0.537 |
| Average length (words) | 319 | 223 |
| Rebuttals cut at 768 tokens (did not finish) | 48 | 8 |
| Name leaks (anything the Step 2 anonymiser would replace) | 4 | 1 |
| Placeholders `[KİŞİ]`/`[PARTİ]`/`[İTTİFAK]` in outputs | 1 | 152 |
| Longest overlap with any training target (chars) | 64 | 66 |
| Turkish share, general questions | 100.00% | 99.28% |

Distinct-2 = unique word bigrams / all word bigrams per output (lower = more repetition). Overlap is measured on normalised text (lower-case words joined by single spaces).

**Leaks, base:** {'person_apostrophe': 1, 'alliance': 1, 'party_full': 1, 'party_abbrev': 1}

- …ümüzün; Murat Alyakut, Ertuğrul ve Enes Koç'un şehit olması manevi derin bir üzüntü ile ka…
- …vaların sonuçlandırmaları, bu eylemin **Cumhuriyet Halk Partisi (CHP)** yönetimi altında g…

**Leaks, fine-tuned:** {'person_sayin': 1}

- …sıralarında, [PARTİ] grup başkan vekili Sayın Cengiz Gündüz Hakkâri'nin il merkezinde yapı…

### Ordinary-word surnames (manual review)

The anonymiser does not replace surnames that are also ordinary Turkish words (Soylu, Akar, Özel, Yıldırım...), so the leak count above cannot see them. Every capitalised mid-sentence occurrence in the rebuttals and general answers is listed here; a hit that names a real person is a leak.

**base:** 12 hits {'Koç': 1, 'Genç': 2, 'Aslan': 1, 'Temelli': 1, 'Temel': 1, 'Kaynak': 1, 'Güneş': 5}

- …imizden üçümüzün; Murat Alyakut, Ertuğrul ve Enes Koç'un şehit olması manevi derin bir üzüntü…
- …l ihtiyaçlarını giderdik. * **Genç İşsizliği:** Genç işsizliği düşürmek için Van'a özel "Geç…
- …asyonlara Dayalı Yargılama** Konuşmacının, Yakup Aslan Hoca gibi spesifik şahıslara yönelik "e…
- …tlığı gidermeliyiz. **İkinci noktam: Aile Modeli Temelli Destekten Devlet Mekanizmasına Geçiş Ge…
- …r ışığında yeniden tartışacağım. **Birinci ve En Temel İddia: "Doğanın Talan Edilmesi ve Beton…
- …decek bir nesildir. **Birinci husus: İşsizlik ve Kaynak Yetersizliği İddiası** Rakip, genç işs…
- …. Ancak Osmanlı'nın son dönemlerinde (İstibdad ve Genç Osman sonrası) bu büyük imparatorluk, k…
- …n çapı yaklaşık 142.980 kilometredir ve bu sayede Güneş'ten sonraki ikinci en büyük gök cismi k…
- …nci en büyük gök cismi konumundadır (Kütle olarak Güneş'ten çok daha küçük olsa da, kendi içind…
- …lanı Dünya'nın yaklaşık 12 katıdır ve kütlesi ise Güneş Sistemi'ndeki diğer 7 gezegenin kütlesi…
- …neredeyse 2,5 katına eşittir. Bu nedenle, Jüpiter Güneş Sistemi'nin kalbi gibi hareket ederek g…
- …fında yaklaşık 27,3 günde bir tam tur attığını ve Güneş Sistemi'nin en parlak gök cisimlerinden…

**fine-tuned:** 1 hits {'Doğru': 1}

- …elen silahlı saldırıda 4 kişi hayatını kaybetti." Doğru ama bunlardan biri de Cumhurbaşkanı Kas…

Longest training overlap, fine-tuned (66 chars): `ilgili cevap vermek istiyorum sayın başkan değerli milletvekilleri`

## A/B ratings

| Criterion | Fine-tuned wins | Base wins | Ties | Fine-tuned win rate (ties = ½) |
|---|---|---|---|---|
| Fluency | 2 | 48 | 0 | 4% |
| Answers the opponent | 1 | 49 | 0 | 2% |
| Reasoning | 1 | 49 | 0 | 2% |
| Less repetition | 0 | 47 | 3 | 3% |
| Overall | 2 | 48 | 0 | 4% |

**Overall: fine-tuned win rate 4% on 50 rated pairs → FAIL (target ≥ 65%).**

## Regression check: 20 general questions (no system prompt)

| # | Question | Base | Fine-tuned |
|---|---|---|---|
| 1 | Türkiye'nin başkenti neresidir? | Türkiye'nin başkenti **Ankara**'dır. Büyükşehir belediyesi olarak 1923 yılında kurulmuş olan Ankara, Türkiye Cumhuriyeti'nin kurucusu Mustafa Kemal Atatürk tarafından seçilen ve resmi olarak başkent ilan edilen şehirdir.… | Türkiye'nin başkenti **Ankara**'dır. |
| 2 | Bir yılda kaç ay vardır? Adlarını sırayla yaz. | Bir yılda toplam **12** ay vardır. Bu ayların isimleri sırasıyla şunlardır: 1. Ocak 2. Şubat 3. Mart 4. Nisan 5. Mayıs 6. Haziran 7. Temmuz 8. Ağustos 9. Eylül 10. Ekim 11. Kasım 12. Aralık | Bir yılda 12 ay vardır. Ay isimleri şöyledir: Ocak, Şubat, Mart, Nisan, Mayıs, Haziran, Temmuz, Ağustos, Eylül, Ekim, Kasım ve Aralık. |
| 3 | Suyun deniz seviyesindeki kaynama noktası kaç derecedir? | Standart atmosfer basıncında (yani deniz seviyesinde) suyun kaynama noktası **100 °C**'dir. Bu sıcaklık, Celsius ölçeğine göre tanımlanan ve Dünya'daki çoğu yerel koşuldaki günlük hayatta kullanılan standart değerdir. An… | Yaklaşık 100°C. |
| 4 | "Kitap" kelimesinin çoğulu nedir? | "Kitap" kelimesinin çoğul eki **"-lar"** veya **"-ler"** ekidir. Bu ekin nasıl ekleneceği, sözcüğün sonundaki ünlüye göre değişir: * Kelime **a** ile biter (açık sesli), bu yüzden **"lar"** eki gelir: **Kitap + lar = Kit… | "Kitap" kelimesinin çoğulu **kitaplardır**. İngilizceyle karşılaştırıldığında: * Tekil (Singular): Kitap -> Book * Çoğul (Plural): Kitaplar -> Books |
| 5 | 15 ile 27'nin toplamı kaçtır? | 15 ile 27'nin toplamını bulmak için bu iki sayıyı yan yana koyup toplayabiliriz: $$15 + 27 = ?$$ Önce tensler toplarsak ($10 + 20 = 30$), birlikleri eklerssek ($5 + 7 = 12$). Sonra bunları birleştiririz ($30 + 12 = 42$) … | 15 ile 27'nin toplamını bulmak için sayıları yan yana koyup toplayabiliriz. Birler basamağındaki rakamları toplarsak: $5 + 7 = 12$. Onlar basamağındaki rakamları toplarsak: $10 + 20 = 30$. Sonuçta iki kısmı da toplayarak… |
| 6 | Fotosentez nedir? İki cümleyle açıkla. | Fotosentez, bitkilerin ve bazı diğer organizmaların güneş enerjisini kullanarak suyu ve karbondioksidi alarak glikoz gibi besin maddeleri sentezlemeleridir. Bu süreç sırasında açığa çıkan yan ürün olarak oksijen atmosfer… | Fotosentez, bitkiler ve bazı diğer canlılar tarafından güneş ışığının enerjisini kullanarak suyu ve karbondioksidi oksijene ve besinlere dönüştürme olayıdır. Bu süreçte fotosentetik pigmentler (klorofil) fotosentezi başl… |
| 7 | İstanbul hangi iki kıta üzerinde yer alır? | İstanbul, Türkiye'nin en büyük şehri olarak **Avrupa** ve **Asya** kıtalarının birleştiği bölgede, Boğazlar (Bosphorus) üzerinden geçerek her iki kıtanın da üzerinde yer alır. Şehrin yaklaşık üçte biri Avrupa kıtasında (… | İstanbul, Türkiye'nin en büyük şehri ve dünyanın en çok ziyaret edilen şehirlerinden biridir. Bu şehir, **Avrupa** ve **Asya** olmak üzere iki kıtanın kesişim noktasında konumlanmıştır. Şehrin Avrupa kısmı **Sarıyer**, *… |
| 8 | Bir e-postanın sonuna yazılabilecek kibar bir kapanış cümlesi yaz. | İşte e-posta için kullanabileceğiniz, hem profesyonel hem de nazik bir kapanış cümlesi: **"Konuyla ilgili daha fazla görüş alışverişi yapmamız durumunda memnuniyetle beklerim."** Eğer tonu biraz daha samimi veya resmiye … | Saygılar sunuyorum, iyi çalışmalar dilerim. |
| 9 | Kahvaltı için üç sağlıklı öneri ver. | Elbette! Dengeli, tok edici ve enerji veren üç farklı kahvaltı önerisi aşağıdadır: ### 1. Klasik Türk Kahvaltısı (Dengeli Seçenek) Türk mutfağının zenginliğiyle hazırlanan bu tabak, protein, karbonhidrat ve yağ dengesi a… | Elbette, işte size 3 farklı ve lezzetli kahvaltı önerisi: 1) Yumurta omletinin üzerine bolca soğan ekleyin ve kaşar peyniri ile servis edin. Yanına da bolca yeşillik koyun. 2) Bol sarımsaklı ve tereyağlı kızarmış patates… |
| 10 | "Hızlı" kelimesinin zıt anlamlısı nedir? | "Hızlı" kelimesinin en yaygın ve doğrudan zıt (karşıt) anlamı **"yavaş"**tır. Bu kavramlar, bir olayın veya hareketin süresince geçen zaman miktarını ifade ederler: Hızlı olanlar kısa sürede tamamlanır, yavaş olanlar ise… | "Hızlı" kelimesinin zıt anlamlısı **yavaş**dır. |
| 11 | Güneş sistemindeki en büyük gezegen hangisidir? | Güneş sistemindeki en büyük gezegen **Jüpiter**'dir. Bu devasa gaz devi, diğer tüm gezegenlerden çok daha büyük bir kütle ve hacme sahiptir. Jüpiter'in çapı yaklaşık 142.980 kilometredir ve bu sayede Güneş'ten sonraki ik… | Güneş sistemindeki en büyük gezegen **Jüpiter**'dir. Güneş'e uzaklığına göre 5. sıradadır ve 11 kat daha büyük olan Satürn'den sonra gelen ikinci büyük gezegendir. |
| 12 | Haftanın günlerini sırayla yaz. | İşte haftanın günleri sırasıyla: 1. Pazar 2. Pazartesi 3. Salı 4. Çarşamba 5. Perşembe 6. Cuma 7. Cumartesi | Pazar, Pazartesi, Salı, Çarşamba, Perşembe, Cuma, Cumartesi |
| 13 | Bir arkadaşına kısa bir doğum günü tebrik mesajı yaz. | Harika! İşte birkaç farklı tarzdaki kısa doğum günü mesajı seçeneği, ihtiyacına göre birini seçebilirsin: **Sevimsel ve Samimi:** "Mutluluklarla dolu bir yıl geçirmeni dilerim! Doğum günün kutlu olsun, en yakın arkadaşım… | Sevgili [Arkadaşının Adı], senin için çok güzel ve kıymetli günler dilerim, nice mutlu yıllar! |
| 14 | Yağmurlu bir günde yapılabilecek üç etkinlik öner. | Yağmurlu günler bazen beklenmedik keşifler ve kaliteli zaman geçirmenin harika fırsatları sunar. İşte hava durumundan etkilenmeyen, keyifle yapılabilmesi için önerdiğim üç farklı etkinlik: ### 1. Evde "Kahve ve Kitap" At… | Yağmurlu günlerde evde kalınmasına rağmen sıkılmamak için şunları yapabilirsiniz: 1) Evinizde kahve veya çay hazırlayıp sevdiklerinizle birlikte sohbet ederek, belki de biraz kitap okuyarak zamanınızı geçirebilirsiniz. 2… |
| 15 | Türk alfabesinde kaç harf vardır? | Türk alfabesi, Türkiye Cumhuriyeti'nin resmi dilinde kullanılan ve 2011 yılında kabul edilen yeni imla kurallarıyla birlikte standart hale getirilmiş bir sistemdir. Bu alfabe, Türkçenin telaffuzuna en uygun şekilde kurgu… | Türk alfabesi **29** harften oluşmaktadır. Bu harfler, Türk Dil Kurumu tarafından kabul edilen ve Türkiye'de resmi olarak kullanılan alfabe sistemidir. Harfler şunlardır: A, B, C, Ç, D, E, F, G, Ğ, H, I, İ, J, K, L, M, N… |
| 16 | 100 santimetre kaç metredir? | Uzunluk ölçü birimi olan **metre**, 100 santimetreyi içerir. Bu nedenle, santimetreye geçişte kullanılan çarpan 10'dur. Santimetreden metreye çevirmek için değeri 10'a bölmek gerekir: $$100 \div 10 = 10$$ Sonuç olarak, 1… | 100 santimetre **1 metre**'dir. Bu hesaplama şu şekilde yapılır: Bir metre 100 santimetreden oluşur, bu yüzden 100 santimetri 1'e böldüğümüzde 1 metre elde edilir (100 ÷ 100 = 1). |
| 17 | Basit bir mercimek çorbası tarifini kısaca anlat. | İşte lezzetli ve pratik bir **Mercimek Çorbası** tarifi: ### **Malzemeler (2 kişilik)** * 1 su bardağı kırmızı mercimek (yıkayıp süzülmüş) * 3-4 yemek kaşığı yağ (zeytinyağı veya tereyağı karışımı) * 1 soğan (ince doğran… | İşte basit ve lezzetli bir **Mercimek Çorbası** tarifi: ### Malzemeler (2-3 kişilik): * 1 su bardağı kuru mercimek * 4-5 yemek kaşığı pirinç veya bulgur (opsiyonel) * 1 soğan (orta boy) * 2 diş sarımsak * 2 yemek kaşığı … |
| 18 | Dünya'nın doğal uydusunun adı nedir? | Dünya'nın tek doğal uydusu **Ay**'dır. Gökbilimciler, Ay'ın Dünya etrafında yaklaşık 27,3 günde bir tam tur attığını ve Güneş Sistemi'nin en parlak gök cisimlerinden biri olduğunu belirtirler. İnsanlığın uzaya ilk adımı … | Dünya'nın tek doğal uydusu **Ay**'dır. |
| 19 | "Teşekkür ederim" ifadesini İngilizceye çevir. | Thank you | "You're welcome." |
| 20 | Düzenli uykunun iki faydasını yaz. | Düzenli uyku, beynin ve vücudun sağlıklı çalışması için hayati önem taşır. İşte düzenli uykunun temel iki faydası: 1. **Beyinsel Fonksiyonların İyileşmesi**: Düzenli bir uyku ritmi, beyin hücrelerinin toparlanması ve zih… | Düzenli uyku, beynin sağlıklı çalışması için çok önemlidir ve düzenli uyku alışkanlığıyla beyniniz daha iyi ve hızlı şekilde öğrenir. Ayrıca düzenli uyku sayesinde stresten uzak durabilir ve daha mutlu olursunuz. Düzenli… |

## Notes and failures

Reviewed 2026-10-24. The model **does not meet** the plan's bar: it predicts real 2022 replies better than the
base (bits per character 0.982 vs 1.127) but loses the blind A/B test 2–48.

**A/B (AI judge, fresh agent, sheet only).** Audit (`scripts/explore/ab_audit.py v2 data/processed/v2/test.jsonl`):
only rating lines changed; the fine-tuned model was X in 27 pairs and Y in 23 and lost 26/27 as X and 22/23 as Y, so
position bias does not explain the result. With the same judge, real MPs win 40% against the base model
(calibration in `reports/eval_report_rep1.1.md`); v1 won 2%, v2 4%. The fine-tuned texts carry no markdown (base: 46/50)
but mention the opponent explicitly in only 17/50 outputs (base: 40/50).

**Why v2 loses.** The v2 pairing rule (a reply cue in B's first 150 words) selects real replies, but many of them are
procedural or personal: of the 4,654 training rebuttals, 1,325 start with *sataşma* (a reply to a personal remark) and
642 with procedural phrases (*söz istiyorum*, *69'a göre*, *açıklama yapmak*). The model learned that register: 13 of 50
test outputs open with *sataşma*. It sounds like the floor of the Assembly but rarely argues against the opponent's
claims, and it often drifts into party talk ([PARTİ]/[KİŞİ] placeholders in 152 places).

**Name leak (1).** "Sayın Cengiz Gündüz" (flagged because *Cengiz* is a speaker's surname). *Cengiz Gündüz* is not a
speaker in the corpus and is probably invented; it cannot be ruled out as a real person, so it counts as a fail. The
demo UI now passes all output through the Step 2 anonymiser (`scripts/output_filter.py`); the numbers here are
unfiltered. The judge also flagged a real party and alliance name in pair 40: that text is the **base** model's
(base leaks above: party_full, alliance).

**Memorisation (8 over 50 chars).** All 8 spans are stock parliamentary formulas, e.g. "söz istiyorum sayın başkan
değerli milletvekilleri" (in 53 training targets) or "teşekkür ederim [kişi] sayın başkan değerli milletvekilleri"
(10 targets); the longest (66 chars) is "ilgili cevap vermek istiyorum sayın başkan değerli milletvekilleri"
(`scripts/explore/memo_spans.py v2 data/processed/v2/train.jsonl`). No content passage is reproduced; the base model
reaches 64 chars with a stock condolence formula. The criterion still fails as written.

**Turn-based chat check** (`scripts/chat_check.py`, `reports/chat_check_v2.md`; 8 scripted debates × 3 turns, the
UI's chat prompts, "speak briefly" instruction): v2 median 119 words, base 99; both end on their own (23/24, 24/24), no
loops. v2 seldom answers the user's point (it drifts into procedure and party talk); the base answers each point
directly. The UI chat limit of 180 tokens was too low for both (Turkish ≈ 2.3 tokens per word): raised to 300.

**Next (v3).** Short argumentative replies: B excerpts with the procedural/personal opening removed (40–110 words),
paired with the part of A they engage with, selected with a rule validated on blind labels
(`scripts/explore/v3_candidates.py`, `reports/v3_labels.md`).
