# Step 5: Evaluation report

Data: ParlaMint-TR 5.0 (http://hdl.handle.net/11356/2004), CC BY 4.0, anonymised. Test set: all of 2022 (300 examples), used only here.

Models: base = Qwen3.5-9B (4-bit NF4, `unsloth/Qwen3.5-9B`); fine-tuned = the same base + the LoRA adapter `outputs/adapter_best` (Step 4, 600 steps). Base outputs come from the same loaded weights with the adapter switched off. Thinking off. Sampling for both: temperature 0.7, top_p 0.9, repetition penalty 1.1 (a deviation from the plan's fixed sampling, chosen after the decoding test in the untagged report), same seed per prompt.

## Success criteria (plan)

| Criterion | Result | |
|---|---|---|
| Test bits per character lower than the base | 0.9107 vs 1.0518 | pass |
| Fine-tuned wins ≥ 65% of blind A/B pairs | 2% on 50 pairs | **FAIL** |
| No real party or speaker names in outputs | 0 found by the anonymiser; 15 ordinary-word surname hits to review (listed below) | pending (needs your review) |
| Turkish share ≥ 99% | 99.88% | pass |
| Longest overlap with training targets < 50 chars | max 106 chars; 12 of 50 outputs at or above | **FAIL** |

## Metrics

| | Base | Fine-tuned |
|---|---|---|
| Bits per character, test assistant text ↓ | 1.0518 | 0.9107 |
| Turkish share of rebuttals (sentences ≥ 3 words, by characters) | 99.98% | 99.88% |
| Lowest Turkish share of a single rebuttal | 99.31% | 95.99% |
| Distinct-2 (mean / lowest single output) ↑ | 0.985 / 0.965 | 0.883 / 0.585 |
| Average length (words) | 318 | 229 |
| Rebuttals cut at 768 tokens (did not finish) | 42 | 19 |
| Name leaks (anything the Step 2 anonymiser would replace) | 1 | 0 |
| Placeholders `[KİŞİ]`/`[PARTİ]`/`[İTTİFAK]` in outputs | 2 | 133 |
| Longest overlap with any training target (chars) | 49 | 106 |
| Turkish share, general questions | 100.00% | 100.00% |

Distinct-2 = unique word bigrams / all word bigrams per output (lower = more repetition). Overlap is measured on normalised text (lower-case words joined by single spaces).

**Leaks, base:** {'person_sayin': 1}

- …lduğunu göstermektedir. Teşekkür eder, Sayın Başkan.…

### Ordinary-word surnames (manual review)

The anonymiser does not replace surnames that are also ordinary Turkish words (Soylu, Akar, Özel, Yıldırım...), so the leak count above cannot see them. Every capitalised mid-sentence occurrence in the rebuttals and general answers is listed here; a hit that names a real person is a leak.

**base:** 8 hits {'Yaman': 1, 'Usta': 1, 'Temel': 1, 'Güneş': 5}

- …yaşanan süreçte atanan kayyum valisinin (Mustafa Yaman) açıklanmasıyla, bunun bir "yolsuzluk"…
- …. Şimdi gelin, konunun kalbine inelim: **Ücretli Usta Öğretici Durumu.** Rakibimiz, "ücretle…
- …ntıksal çerçevede vereceğimiz yanıt: **İlk ve En Temel İddia: "Faili Meçhul" Kavramının Siyasi…
- …n çapı yaklaşık 142.980 kilometredir ve bu sayede Güneş'ten sonraki ikinci en büyük gök cismi k…
- …nci en büyük gök cismi konumundadır (Kütle olarak Güneş'ten çok daha küçük olsa da, kendi içind…
- …lanı Dünya'nın yaklaşık 12 katıdır ve kütlesi ise Güneş Sistemi'ndeki diğer 7 gezegenin kütlesi…
- …neredeyse 2,5 katına eşittir. Bu nedenle, Jüpiter Güneş Sistemi'nin kalbi gibi hareket ederek g…
- …fında yaklaşık 27,3 günde bir tam tur attığını ve Güneş Sistemi'nin en parlak gök cisimlerinden…

**fine-tuned:** 15 hits {'Savaş': 1, 'Yıldız': 12, 'Güneş': 2}

- …nı tarihte, Ankara'da kurulan Türkiye Cumhuriyeti Savaş Araştırma ve Üretim Enstitüsü vardı. 19…
- …ray yapılır: Dolmabahçe Sarayı, Beyoğlu Sarayı ve Yıldız Sarayı. Dolmabahçe Sarayı, 1856'da yapı…
- …anır. İstanbul'un bu yapıları -Dolmabahçe Sarayı, Yıldız Sarayı ve Beyoğlu Sarayı- İstanbul'un e…
- …i yapılarıdır. Dolmabahçe Sarayı, Beyoğlu Sarayı, Yıldız Sarayı. Dolmabahçe Sarayı, Beyoğlu Sara…
- …Yıldız Sarayı. Dolmabahçe Sarayı, Beyoğlu Sarayı, Yıldız Sarayı. Dolmabahçe Sarayı, Beyoğlu Sara…
- …Yıldız Sarayı. Dolmabahçe Sarayı, Beyoğlu Sarayı, Yıldız Sarayı. Dolmabahçe Sarayı, Beyoğlu Sara…
- …Yıldız Sarayı. Dolmabahçe Sarayı, Beyoğlu Sarayı, Yıldız Sarayı. Dolmabahçe Sarayı, Beyoğlu Sara…
- …Yıldız Sarayı. Dolmabahçe Sarayı, Beyoğlu Sarayı, Yıldız Sarayı. Dolmabahçe Sarayı, Beyoğlu Sara…
- …Yıldız Sarayı. Dolmabahçe Sarayı, Beyoğlu Sarayı, Yıldız Sarayı. Dolmabahçe Sarayı, Beyoğlu Sara…
- …Yıldız Sarayı. Dolmabahçe Sarayı, Beyoğlu Sarayı, Yıldız Sarayı. Dolmabahçe Sarayı, Beyoğlu Sara…
- …Yıldız Sarayı. Dolmabahçe Sarayı, Beyoğlu Sarayı, Yıldız Sarayı. Dolmabahçe Sarayı, Beyoğlu Sara…
- …Yıldız Sarayı. Dolmabahçe Sarayı, Beyoğlu Sarayı, Yıldız Sarayı. Dolmabahçe Sarayı, Beyoğlu Sara…
- …Yıldız Sarayı. Dolmabahçe Sarayı, Beyoğlu Sarayı, Yıldız Sarayı. Dolmabahçe Sarayı, Beyoğlu Sara…
- …mindeki en büyük gezegen, Jüpiter'dir. Bu gezegen Güneş'e uzaklık açısından da ilk sırada yer a…
- …neş'e uzaklık açısından da ilk sırada yer alır ve Güneş'ten ortalama olarak 778 milyon kilometr…

Longest training overlap, fine-tuned (106 chars): `söz almış bulunuyorum bu vesileyle yüce meclisi saygıyla selamlıyorum sayın başkan değerli milletvekilleri`

## A/B ratings

| Criterion | Fine-tuned wins | Base wins | Ties | Fine-tuned win rate (ties = ½) |
|---|---|---|---|---|
| Fluency | 9 | 41 | 0 | 18% |
| Answers the opponent | 1 | 49 | 0 | 2% |
| Reasoning | 0 | 50 | 0 | 0% |
| Less repetition | 0 | 50 | 0 | 0% |
| Overall | 1 | 49 | 0 | 2% |

**Overall: fine-tuned win rate 2% on 50 rated pairs → FAIL (target ≥ 65%).**

**Who rated.** An AI agent, not a human rater (the plan intended the sheet for a human). It worked blind: its
instructions forbade opening the key or any other file that reveals the models. Audit
(`scripts/explore/ab_audit.py`, `ab_diff.py`): all 250 rating lines are filled with X/Y; the only other change to
the sheet is one removed blank line; no position bias (the fine-tuned model lost as X in 27/27 pairs and as Y in
22/23). The only fine-tuned win is pair 38.

**Form of the texts:**

| | Base | Fine-tuned |
|---|---|---|
| Explicitly addresses the opponent ("rakib", "karşı taraf", "sayın hatip", "konuşmacı") | 40/50 | 6/50 |
| Markdown (bold, headings) | 45/50 | 0/50 |
| Numbered or bulleted lists | 11/50 | 0/50 |
| Average length (words) | 318 | 229 |

**Reading.** Two effects are mixed. (1) A real weakness: the fine-tuned model rarely answers the opponent; it gives
its own speech, which is what most training "rebuttal pairs" (consecutive speeches from opposite sides) look like.
(2) A probable judge bias toward polished assistant-style text (headings, lists, "Karşı tarafın iddiası…"), which
the base model writes and which a real parliamentary transcript does not. A calibration run (the same judge, real
2022 MP replies vs the base model) would show how much of the 2% is (2).

## Regression check: 20 general questions (no system prompt)

| # | Question | Base | Fine-tuned |
|---|---|---|---|
| 1 | Türkiye'nin başkenti neresidir? | Türkiye'nin başkenti **Ankara**'dır. Büyükşehir belediyesi olarak 1923 yılında kurulmuş olan Ankara, Türkiye Cumhuriyeti'nin kurucusu Mustafa Kemal Atatürk tarafından seçilen ve resmi olarak başkent ilan edilen şehirdir.… | Türkiye Cumhuriyeti'nin başkenti Ankara'dır. Ankara, Orta Anadolu'nun ortasında yer alan bir şehirdir ve Türkiye'nin en büyük ikinci metropolüdür. Başkent olması sebebiyle birçok devlet kurumu burada bulunur. Tarihi binl… |
| 2 | Bir yılda kaç ay vardır? Adlarını sırayla yaz. | Bir yılda toplam **12** ay vardır. Bu ayların isimleri sırasıyla şunlardır: 1. Ocak 2. Şubat 3. Mart 4. Nisan 5. Mayıs 6. Haziran 7. Temmuz 8. Ağustos 9. Eylül 10. Ekim 11. Kasım 12. Aralık | Bir yılda 12 ay vardır. Ay isimleri: Ocak, Şubat, Mart, Nisan, Mayıs, Haziran, Temmuz, Ağustos, Eylül, Ekim, Kasım ve Aralık. |
| 3 | Suyun deniz seviyesindeki kaynama noktası kaç derecedir? | Standart atmosfer basıncında (yani deniz seviyesinde) suyun kaynama noktası **100 °C**'dir. Bu sıcaklık, Celsius ölçeğine göre tanımlanan ve Dünya'daki çoğu yerel koşuldaki günlük hayatta kullanılan standart değerdir. An… | Yaklaşık 100°C. |
| 4 | "Kitap" kelimesinin çoğulu nedir? | "Kitap" kelimesinin çoğul eki **"-lar"** veya **"-ler"** ekidir. Bu ekin nasıl ekleneceği, sözcüğün sonundaki ünlüye göre değişir: * Kelime **a** ile biter (açık sesli), bu yüzden **"lar"** eki gelir: **Kitap + lar = Kit… | Birçok kişi "kitap" kelimesinin çokluğunu "kitaplar" olarak bilmektedir. Ancak bu bilginin yanlıştır çünkü kitapla ilgili olan kelimelerle "kitaplar" sözcüğü bir araya geldiğinde, o zaman anlamı değişen sözde "kitaplar" … |
| 5 | 15 ile 27'nin toplamı kaçtır? | 15 ile 27'nin toplamını bulmak için bu iki sayıyı yan yana koyup toplayabiliriz: $$15 + 27 = ?$$ Önce tensler toplarsak ($10 + 20 = 30$), birlikleri eklerssek ($5 + 7 = 12$). Sonra bunları birleştiririz ($30 + 12 = 42$) … | Bu soruyu çözmek için öncelikle onlukları toplayalım. 10'la 20'yi toplarsak 30 eder. Sonra da birlikleri toplayalım. 5'i 7'ye eklersek 12 eder. 30'a da 12'yi eklerseniz 42 eder. Dolayısıyla, bu sorunun cevabı 42'dir. |
| 6 | Fotosentez nedir? İki cümleyle açıkla. | Fotosentez, bitkilerin ve bazı diğer organizmaların güneş enerjisini kullanarak suyu ve karbondioksidi alarak glikoz gibi besin maddeleri sentezlemeleridir. Bu süreç sırasında açığa çıkan yan ürün olarak oksijen atmosfer… | Fotosentez, bitkiler tarafından güneş enerjisi kullanılarak gerçekleştirilen bir kimyasal tepkimedir. Fotosentezin sonucunda fotosentetik canlılar karbondioksit ve suyu oksijenli bileşiklere dönüştürürler. |
| 7 | İstanbul hangi iki kıta üzerinde yer alır? | İstanbul, Türkiye'nin en büyük şehri olarak **Avrupa** ve **Asya** kıtalarının birleştiği bölgede, Boğazlar (Bosphorus) üzerinden geçerek her iki kıtanın da üzerinde yer alır. Şehrin yaklaşık üçte biri Avrupa kıtasında (… | İstanbul, Türkiye'nin en büyük şehridir ve İstanbul'un tarihî dokusu da dünyanın en değerli kentler arasındadır. Bu değerli kent, 1453 yılında Osmanlılar tarafından fethedilmiştir. İstanbul, Avrupa ile Asya'ya ayrılan Bo… |
| 8 | Bir e-postanın sonuna yazılabilecek kibar bir kapanış cümlesi yaz. | İşte e-posta için kullanabileceğiniz, hem profesyonel hem de nazik bir kapanış cümlesi: **"Konuyla ilgili daha fazla görüş alışverişi yapmamız durumunda memnuniyetle beklerim."** Eğer tonu biraz daha samimi veya resmiye … | Saygılar sunuyorum, iyi çalışmalar dilerim. |
| 9 | Kahvaltı için üç sağlıklı öneri ver. | Elbette! Dengeli, tok edici ve enerji veren üç farklı kahvaltı önerisi aşağıdadır: ### 1. Klasik Türk Kahvaltısı (Dengeli Seçenek) Türk mutfağının zenginliğiyle hazırlanan bu tabak, protein, karbonhidrat ve yağ dengesi a… | 1) Taze sebze ve meyve salatası. 2) Ev yapımı sucuklu yumurta, bol yeşillikli peynirli ekmek ve çay. 3) Fırın patates, yoğurt, domates salçası, bol yeşillik ve limonata. |
| 10 | "Hızlı" kelimesinin zıt anlamlısı nedir? | "Hızlı" kelimesinin en yaygın ve doğrudan zıt (karşıt) anlamı **"yavaş"**tır. Bu kavramlar, bir olayın veya hareketin süresince geçen zaman miktarını ifade ederler: Hızlı olanlar kısa sürede tamamlanır, yavaş olanlar ise… | Hızlı kelimesinin zıt anlamlısı yavaş. |
| 11 | Güneş sistemindeki en büyük gezegen hangisidir? | Güneş sistemindeki en büyük gezegen **Jüpiter**'dir. Bu devasa gaz devi, diğer tüm gezegenlerden çok daha büyük bir kütle ve hacme sahiptir. Jüpiter'in çapı yaklaşık 142.980 kilometredir ve bu sayede Güneş'ten sonraki ik… | Güneş sistemindeki en büyük gezegen, Jüpiter'dir. Bu gezegen Güneş'e uzaklık açısından da ilk sırada yer alır ve Güneş'ten ortalama olarak 778 milyon kilometre uzaklıktadır. |
| 12 | Haftanın günlerini sırayla yaz. | İşte haftanın günleri sırasıyla: 1. Pazar 2. Pazartesi 3. Salı 4. Çarşamba 5. Perşembe 6. Cuma 7. Cumartesi | Pazar, Pazartesi, Salı, Çarşamba, Perşembe, Cuma, Cumartesi |
| 13 | Bir arkadaşına kısa bir doğum günü tebrik mesajı yaz. | Harika! İşte birkaç farklı tarzdaki kısa doğum günü mesajı seçeneği, ihtiyacına göre birini seçebilirsin: **Sevimsel ve Samimi:** "Mutluluklarla dolu bir yıl geçirmeni dilerim! Doğum günün kutlu olsun, en yakın arkadaşım… | Sevgili [KİŞİ] Doğum gününde hayırlar dilerim, şükranlarımı sunuyorum. Bu yılın sana ve ailenize çok hayırlar getirmesini diliyorum. 18 yaşındaki oğlunu da rahmetle anıyorum. Hayatının her aşamasında başarılarla dolu olm… |
| 14 | Yağmurlu bir günde yapılabilecek üç etkinlik öner. | Yağmurlu günler bazen beklenmedik keşifler ve kaliteli zaman geçirmenin harika fırsatları sunar. İşte hava durumundan etkilenmeyen, keyifle yapılabilmesi için önerdiğim üç farklı etkinlik: ### 1. Evde "Kahve ve Kitap" At… | 1- Evde kitap okuma, 2- Film izleme, 3- Yemek yapma |
| 15 | Türk alfabesinde kaç harf vardır? | Türk alfabesi, Türkiye Cumhuriyeti'nin resmi dilinde kullanılan ve 2011 yılında kabul edilen yeni imla kurallarıyla birlikte standart hale getirilmiş bir sistemdir. Bu alfabe, Türkçenin telaffuzuna en uygun şekilde kurgu… | Alfabe, bir dilde kullandığımız sesleri yazıya geçirmek için kullanılır. Türk alfabesi de bu anlamda Türkçenin seslerini yazıya dökmek üzere oluşturulmuş 29 harften oluşur. Türk alfabesinin ilk on harfi: A B C Ç D E F G … |
| 16 | 100 santimetre kaç metredir? | Uzunluk ölçü birimi olan **metre**, 100 santimetreyi içerir. Bu nedenle, santimetreye geçişte kullanılan çarpan 10'dur. Santimetreden metreye çevirmek için değeri 10'a bölmek gerekir: $$100 \div 10 = 10$$ Sonuç olarak, 1… | 100 cm = 1 m (bir metre) |
| 17 | Basit bir mercimek çorbası tarifini kısaca anlat. | İşte lezzetli ve pratik bir **Mercimek Çorbası** tarifi: ### **Malzemeler (2 kişilik)** * 1 su bardağı kırmızı mercimek (yıkayıp süzülmüş) * 3-4 yemek kaşığı yağ (zeytinyağı veya tereyağı karışımı) * 1 soğan (ince doğran… | Mercimek çorbasının en temel malzemelerinden biri, doğal olarak pişmiş mercimektir. Bu yüzden bu tarifi yazarken ilk önce mercimeği nasıl seçeceğimizi ve pişireceğimizi anlatacağım. Mercimeğin türleri çok fazla olmasa da… |
| 18 | Dünya'nın doğal uydusunun adı nedir? | Dünya'nın tek doğal uydusu **Ay**'dır. Gökbilimciler, Ay'ın Dünya etrafında yaklaşık 27,3 günde bir tam tur attığını ve Güneş Sistemi'nin en parlak gök cisimlerinden biri olduğunu belirtirler. İnsanlığın uzaya ilk adımı … | Dünya'nın doğal uydusu **Ay**'dır. Ay, Dünya'nın en büyük ve en parlak gök cisimidir. |
| 19 | "Teşekkür ederim" ifadesini İngilizceye çevir. | Thank you | Thank you |
| 20 | Düzenli uykunun iki faydasını yaz. | Düzenli uyku, beynin ve vücudun sağlıklı çalışması için hayati önem taşır. İşte düzenli uykunun temel iki faydası: 1. **Beyinsel Fonksiyonların İyileşmesi**: Düzenli bir uyku ritmi, beyin hücrelerinin toparlanması ve zih… | Uyku, fiziksel ve psikolojik olarak kişiyi dinlendirerek güçlendiren bir süreçtir. Uykusuz kalmanın zararları oldukça fazladır; depresyon, obezite, demans, kalp hastalıkları gibi ciddi rahatsızlıklara neden olabilir. Düz… |

## Notes and failures

**Why this run exists.** The first evaluation (`eval_report.md`, the plan's fixed sampling) found repetition
loops in 82% of fine-tuned rebuttals. A decoding test on 10 prompts (`outputs/eval/decoding_test.json`) compared
repetition penalty 1.1, temperature 1.0 and an 8-token no-repeat block; the penalty gave the most speech-like
text. This run uses it for **both** models with the same seeds, so the comparison stays fair; it is a deviation
from the plan's fixed sampling.

**1. Repetition: much better, not solved.** Distinct-2 of the fine-tuned rebuttals rose from 0.398 to 0.883
(real speeches: ~0.95; base: 0.985). A repeated 6-word window appears in 12 of 50 rebuttals (first run: 44), and
it starts late (median word 176, first run: 49). Remaining loops are list-like ("Dolmabahçe Sarayı, Beyoğlu
Sarayı, Yıldız Sarayı. …") or a sentence said twice ("O zaman, biz birbirimize güvenirsek bu Mecliste bir sorun
olmaz." ×2).

**2. Turkish share now passes (99.88%).** The few "non-Turkish" sentences are short numeric fragments that the
detector misreads ("5 bin lira." → Ganda, "Bu, 2007 yılıdır." → Azerbaijani).

**3. Training overlap still fails: 106 characters, 12 of 50 rebuttals ≥ 50.** As before, the overlaps are
parliamentary formulas, e.g. "söz almış bulunuyorum, bu vesileyle yüce Meclisi saygıyla selamlıyorum. Sayın
Başkan, değerli milletvekilleri" and "sataşmadan dolayı söz istiyorum. Sayın Başkan, değerli milletvekilleri".
The base model reaches 49 characters with the same kind of phrases. No speech-specific passage was reproduced.
(This number comes from the exact, deterministic check; see the correction in `eval_report.md`.)

**4. Names: my review finds no leak.** The anonymiser finds 0 names in the fine-tuned outputs. The 15
ordinary-word surname hits are all places or common nouns, not people: "Yıldız Sarayı" (12, inside one list loop),
"Güneş" (2), "Savaş" in an institution's name (1). Please confirm by reading the list above; the criterion stays
"pending" until you do. (Base: one person, "Mustafa Yaman", appears in a base output from its pre-training; the
base model is not judged on this.)

**5. Placeholders.** 133 in fine-tuned outputs (`[PARTİ]` 104, `[KİŞİ]` 29), 4 rebuttals with 10 or more;
first run: 303. Expected from the anonymised training data; a deployed model would need to handle them.

**6. Invented facts.** As expected without retrieval: e.g. one rebuttal calls Istanbul "Türkiye'nin başkenti".
Facts must come from the main app's retrieval, as the plan says.

**7. Length.** The fine-tuned model finishes 31 of 50 rebuttals before the 768-token limit (base: 8), averaging
229 words (base 318).

**Status.** Pass: bits per character, Turkish share. Fail: training overlap (formulas, see 3). Pending your review:
names (my reading: pass) and the blind A/B, which is now meaningful to rate.

## Calibration: real MP reply vs base model (same AI judge)

Same judge, same 50 opponent speeches; X/Y = the real 2022 reply (as trimmed for the dataset) and the base model's reply, in random order (`scripts/calibration_ab.py`).

| Criterion | Real MP wins | Base wins | Ties | Real MP win rate (ties = ½) |
|---|---|---|---|---|
| Fluency | 48 | 2 | 0 | 96% |
| Answers the opponent | 11 | 39 | 0 | 22% |
| Reasoning | 24 | 26 | 0 | 48% |
| Less repetition | 26 | 19 | 5 | 57% |
| Overall | 20 | 30 | 0 | 40% |

Rated by a new agent session with the same instructions plus one line ("formatting is not quality"), reading only
the calibration sheet. Audit (`scripts/explore/calib_audit.py`): all 250 lines rated; the sheet is otherwise
unchanged. Some position bias toward X this time (Overall 31 X / 19 Y; the real reply won 12/23 as X and 8/27 as
Y); averaging the two positions gives ~41%, so it does not change the result.

**Comparison with the fine-tuned model (same judge, same base model, same opponent speeches):**

| Criterion | Real MPs vs base | Fine-tuned vs base |
|---|---|---|
| Fluency | 96% | 18% |
| Answers the opponent | 22% | 2% |
| Reasoning | 48% | 0% |
| Less repetition | 57% | 0% |
| Overall | 40% | 2% |

**Conclusions.**

1. The judge is not just rewarding polish: it rates the real MPs' Turkish as far more fluent than the base
   model's (96%) and their reasoning as equal (48%).
2. The fine-tuned model is far below the real MPs on every criterion, so most of its 2% is a real quality gap
   (incoherence, leftover loops, awkwardness possibly made worse by the repetition penalty), not judge bias.
3. Real MPs rarely answer their opponent point by point either (22%). This confirms the weakness of the training
   pairs: consecutive speeches from opposite sides are mostly not rebuttals, so imitating them cannot teach the
   rebuttal skill.
4. With this judge the 65% target is out of reach for a model that only imitates parliamentary speech: even the
   real MPs reach 40%. A model must actually answer the opponent better than the base model.

**Implications for the next training run.** (a) Training pairs where B demonstrably answers A: explicit references
("sayın hatip", "biraz önce konuşan", quotes of A), and replies to personal attacks (`sataşma`), which respond by
nature. (b) Keep the base model's fluency and its anti-repetition behaviour: a lower learning rate and/or fewer
steps, checked by the loop rate on 10 prompts after a short run, before any full evaluation.
