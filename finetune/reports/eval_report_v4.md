# Step 5: Evaluation report

Data: ParlaMint-TR 5.0 (http://hdl.handle.net/11356/2004), CC BY 4.0, anonymised. Test set: all of 2022 (283 examples), used only here.

Models: base = Qwen3.5-9B (4-bit NF4, `unsloth/Qwen3.5-9B`); fine-tuned = the same base + the LoRA adapter `outputs/adapter_v4` (Step 4), test set `data/processed/v3/test.jsonl`. Base outputs come from the same loaded weights with the adapter switched off. Thinking off. Sampling for both: temperature 0.7, top_p 0.9, repetition penalty 1.1 (a deviation from the plan's fixed sampling, chosen after the decoding test in the untagged report), same seed per prompt.

## Success criteria (plan)

| Criterion | Result | |
|---|---|---|
| Test bits per character lower than the base | 0.9699 vs 1.1348 | pass |
| Fine-tuned wins ≥ 65% of blind A/B pairs | 30% on 50 pairs | **FAIL** |
| No real party or speaker names in outputs | 3 found by the anonymiser; 9 ordinary-word surname hits to review (listed below) | **FAIL** |
| Turkish share ≥ 99% | 100.00% | pass |
| Longest overlap with training targets < 50 chars | max 32 chars; 0 of 50 outputs at or above | pass |

## Metrics

| | Base | Fine-tuned |
|---|---|---|
| Bits per character, test assistant text ↓ | 1.1348 | 0.9699 |
| Turkish share of rebuttals (sentences ≥ 3 words, by characters) | 100.00% | 100.00% |
| Lowest Turkish share of a single rebuttal | 100.00% | 100.00% |
| Distinct-2 (mean / lowest single output) ↑ | 0.998 / 0.983 | 0.959 / 0.850 |
| Average length (words) | 109 | 92 |
| Rebuttals cut at 768 tokens (did not finish) | 0 | 0 |
| Name leaks (anything the Step 2 anonymiser would replace) | 1 | 3 |
| Placeholders `[KİŞİ]`/`[PARTİ]`/`[İTTİFAK]` in outputs | 0 | 13 |
| Longest overlap with any training target (chars) | 0 | 32 |
| Turkish share, general questions | 100.00% | 100.00% |

Distinct-2 = unique word bigrams / all word bigrams per output (lower = more repetition). Overlap is measured on normalised text (lower-case words joined by single spaces).

**Leaks, base:** {'person_honorific': 1}

- …a acil müdahale gerekliliğini vurgular. Yıldırım Bey'in kredi talebi gibi somut veriye day…

**Leaks, fine-tuned:** {'party_full': 1, 'party_abbrev': 2}

- …n eski Genel Başkanı, 1979'da kapatılan TİP'in eski genel başkanı Özal'ın oğlu Yıldırım Öz…

### Ordinary-word surnames (manual review)

The anonymiser does not replace surnames that are also ordinary Turkish words (Soylu, Akar, Özel, Yıldırım...), so the leak count above cannot see them. Every capitalised mid-sentence occurrence in the rebuttals and general answers is listed here; a hit that names a real person is a leak.

**base:** 6 hits {'Yavuz': 1, 'Güneş': 5}

- …Sayın Başkan, rakibimin Osmangazi ve Yavuz Sultan Selim gibi projelerdeki cezai uy…
- …n çapı yaklaşık 142.980 kilometredir ve bu sayede Güneş'ten sonraki ikinci en büyük gök cismi k…
- …nci en büyük gök cismi konumundadır (Kütle olarak Güneş'ten çok daha küçük olsa da, kendi içind…
- …lanı Dünya'nın yaklaşık 12 katıdır ve kütlesi ise Güneş Sistemi'ndeki diğer 7 gezegenin kütlesi…
- …neredeyse 2,5 katına eşittir. Bu nedenle, Jüpiter Güneş Sistemi'nin kalbi gibi hareket ederek g…
- …fında yaklaşık 27,3 günde bir tam tur attığını ve Güneş Sistemi'nin en parlak gök cisimlerinden…

**fine-tuned:** 9 hits {'Yıldırım': 4, 'Çetin': 1, 'Savaş': 1, 'Güler': 1, 'Güneş': 2}

- …kapatılan TİP'in eski genel başkanı Özal'ın oğlu Yıldırım Özal'dır. Daha sonra, 2002'de 30 Mart b…
- …î Selamet Partisi'nin Genel Başkanı Mustafa Kemal Çetin de yine bir kapatılmış partinin eski li…
- …elen partinin eski Genel Başkan Yardımcısı Mehmet Savaş, yine 1983'te kapatılan DSP'nin eski Ge…
- …runa atıf yapıyorsunuz. Sayıştay raporunda sadece Yıldırım Demirören'in Türkiye'deki tüm futbol ku…
- …irincisi bunu ayırt etmenizi istiyorum. İkincisi, Yıldırım Demirören'in Ziraat Bankası aracılığıyl…
- …10'undan Federasyon payını almıştır. Dolayısıyla Yıldırım Demirören'e verilen kredi Federasyondan…
- …n tekrar görüşmek dileğiyle. / Teşekkür ederim. / Güler yüzünüzle, saygılarımı sunarım. / İlgi…
- …indeki en büyük gezegen **Jüpiter**'tir. Jüpiter, Güneş'e uzaklığına göre 5. sırada yer alır ve…
- …lyon kilometre uzaklıktadır. Yüzölçümü itibarıyla Güneş Sistemi'nin en büyük gezegeni olan Jüpi…

Longest training overlap, fine-tuned (32 chars): `çok açık bir şekilde ifade etmek`

## A/B ratings

| Criterion | Fine-tuned wins | Base wins | Ties | Fine-tuned win rate (ties = ½) |
|---|---|---|---|---|
| Fluency | 22 | 28 | 0 | 44% |
| Answers the opponent | 17 | 33 | 0 | 34% |
| Reasoning | 14 | 36 | 0 | 28% |
| Less repetition | 1 | 41 | 8 | 10% |
| Overall | 15 | 35 | 0 | 30% |

**Overall: fine-tuned win rate 30% on 50 rated pairs → FAIL (target ≥ 65%).**

## Regression check: 20 general questions (no system prompt)

| # | Question | Base | Fine-tuned |
|---|---|---|---|
| 1 | Türkiye'nin başkenti neresidir? | Türkiye'nin başkenti **Ankara**'dır. Büyükşehir belediyesi olarak 1923 yılında kurulmuş olan Ankara, Türkiye Cumhuriyeti'nin kurucusu Mustafa Kemal Atatürk tarafından seçilen ve resmi olarak başkent ilan edilen şehirdir.… | Türkiye Cumhuriyeti'nin başkenti Ankara'dır. Ankara, Orta Anadolu'nun ortasında yer alır ve 1923'ten bu yana Türkiye Cumhuriyeti'nin başkentidir. |
| 2 | Bir yılda kaç ay vardır? Adlarını sırayla yaz. | Bir yılda toplam **12** ay vardır. Bu ayların isimleri sırasıyla şunlardır: 1. Ocak 2. Şubat 3. Mart 4. Nisan 5. Mayıs 6. Haziran 7. Temmuz 8. Ağustos 9. Eylül 10. Ekim 11. Kasım 12. Aralık | Bir yılda on iki ay vardır: Ocak, Şubat, Mart, Nisan, Mayıs, Haziran, Temmuz, Ağustos, Eylül, Ekim, Kasım ve Aralık. |
| 3 | Suyun deniz seviyesindeki kaynama noktası kaç derecedir? | Standart atmosfer basıncında (yani deniz seviyesinde) suyun kaynama noktası **100 °C**'dir. Bu sıcaklık, Celsius ölçeğine göre tanımlanan ve Dünya'daki çoğu yerel koşuldaki günlük hayatta kullanılan standart değerdir. An… | Yaklaşık 20-21 metre derinlikte, atmosfer basıncı 1 atm olduğundan suyun kaynama noktası 100 °C'dir. Bu noktadan sonra sıvıdan gaz fazına geçiş başlar ve buharlaşma gerçekleşir. Buharlaşmanın gerçekleşmesi için ortam sıc… |
| 4 | "Kitap" kelimesinin çoğulu nedir? | "Kitap" kelimesinin çoğul eki **"-lar"** veya **"-ler"** ekidir. Bu ekin nasıl ekleneceği, sözcüğün sonundaki ünlüye göre değişir: * Kelime **a** ile biter (açık sesli), bu yüzden **"lar"** eki gelir: **Kitap + lar = Kit… | Bir kelimenin çoğulunu bulmak için genellikle sonuna "lar/ler" eklenir. Ancak bu durum her zaman geçerli değildir, bazı kelimelerin özel kuralları vardır. Bu özel kurallara bakarak "kitap" kelimesinin çoğulunu da bulabil… |
| 5 | 15 ile 27'nin toplamı kaçtır? | 15 ile 27'nin toplamını bulmak için bu iki sayıyı yan yana koyup toplayabiliriz: $$15 + 27 = ?$$ Önce tensler toplarsak ($10 + 20 = 30$), birlikleri eklerssek ($5 + 7 = 12$). Sonra bunları birleştiririz ($30 + 12 = 42$) … | Bu işlemi yaparken bir yöntemimiz var, o da onluklara ayırmaktır. Örneğin: 10+10=20; 5+7=12; 20+12=32. Yani bu iki sayının toplamı **32'dir**. |
| 6 | Fotosentez nedir? İki cümleyle açıkla. | Fotosentez, bitkilerin ve bazı diğer organizmaların güneş enerjisini kullanarak suyu ve karbondioksidi alarak glikoz gibi besin maddeleri sentezlemeleridir. Bu süreç sırasında açığa çıkan yan ürün olarak oksijen atmosfer… | Fotosentez, bitkiler tarafından güneş enerjisi kullanılarak gerçekleştirilen, karbondioksitten organik moleküllerin sentezlenmesi olayıdır. Fotosentezde ışık enerjisi klorofil pigmentleri tarafından emilir ve bu enerji f… |
| 7 | İstanbul hangi iki kıta üzerinde yer alır? | İstanbul, Türkiye'nin en büyük şehri olarak **Avrupa** ve **Asya** kıtalarının birleştiği bölgede, Boğazlar (Bosphorus) üzerinden geçerek her iki kıtanın da üzerinde yer alır. Şehrin yaklaşık üçte biri Avrupa kıtasında (… | İstanbul, Türkiye'nin en büyük şehridir ve İstanbul Boğazı üzerindeki konumu nedeniyle Avrupa ve Asya'nın kesişme noktasında yer alır. Şehrin bir kısmı Marmara Denizi kıyısındaki Avrupa Yakası'nda bulunurken diğer kısmı … |
| 8 | Bir e-postanın sonuna yazılabilecek kibar bir kapanış cümlesi yaz. | İşte e-posta için kullanabileceğiniz, hem profesyonel hem de nazik bir kapanış cümlesi: **"Konuyla ilgili daha fazla görüş alışverişi yapmamız durumunda memnuniyetle beklerim."** Eğer tonu biraz daha samimi veya resmiye … | Saygılarımla. / Sayın [KİŞİ], bilgilerinize sunarım. / Bilginiz ve ilginize sunarım. / Kendilerine, bilgileri için teşekkür ederim. / Benzer işbirlikleri için tekrar görüşmek dileğiyle. / Teşekkür ederim. / Güler yüzünüz… |
| 9 | Kahvaltı için üç sağlıklı öneri ver. | Elbette! Dengeli, tok edici ve enerji veren üç farklı kahvaltı önerisi aşağıdadır: ### 1. Klasik Türk Kahvaltısı (Dengeli Seçenek) Türk mutfağının zenginliğiyle hazırlanan bu tabak, protein, karbonhidrat ve yağ dengesi a… | Elbette, sağlıklı kahvaltılarla ilgili size üç önerim var: Birincisi, yumurta ve peynirli zeytinli bir tabak; ikincisi, bal ve çörek otu ile susamdan yapılmış bir ekmekle birlikte salatalık ve domatesli; üçüncüsü de mısı… |
| 10 | "Hızlı" kelimesinin zıt anlamlısı nedir? | "Hızlı" kelimesinin en yaygın ve doğrudan zıt (karşıt) anlamı **"yavaş"**tır. Bu kavramlar, bir olayın veya hareketin süresince geçen zaman miktarını ifade ederler: Hızlı olanlar kısa sürede tamamlanır, yavaş olanlar ise… | "Hızlı" kelimesinin zıt anlamlısı **yavaş**tır. "Yavaş" kelimesi, bir şeyin hareket etme hızının az olduğu durumları ifade ederken; hızlı ise, bir şeyin hareket etme hızının çok fazla olduğu durumlarda kullanılır. |
| 11 | Güneş sistemindeki en büyük gezegen hangisidir? | Güneş sistemindeki en büyük gezegen **Jüpiter**'dir. Bu devasa gaz devi, diğer tüm gezegenlerden çok daha büyük bir kütle ve hacme sahiptir. Jüpiter'in çapı yaklaşık 142.980 kilometredir ve bu sayede Güneş'ten sonraki ik… | Güneş sistemindeki en büyük gezegen **Jüpiter**'tir. Jüpiter, Güneş'e uzaklığına göre 5. sırada yer alır ve yaklaşık olarak 78 milyon kilometre uzaklıktadır. Yüzölçümü itibarıyla Güneş Sistemi'nin en büyük gezegeni olan … |
| 12 | Haftanın günlerini sırayla yaz. | İşte haftanın günleri sırasıyla: 1. Pazar 2. Pazartesi 3. Salı 4. Çarşamba 5. Perşembe 6. Cuma 7. Cumartesi | Pazar, Pazartesi, Salı, Çarşamba, Perşembe, Cuma, Cumartesi |
| 13 | Bir arkadaşına kısa bir doğum günü tebrik mesajı yaz. | Harika! İşte birkaç farklı tarzdaki kısa doğum günü mesajı seçeneği, ihtiyacına göre birini seçebilirsin: **Sevimsel ve Samimi:** "Mutluluklarla dolu bir yıl geçirmeni dilerim! Doğum günün kutlu olsun, en yakın arkadaşım… | Sevgili [KİŞİ], doğum günün kutlu olsun! Hayatının her gününde mutluluklar, sağlık, huzur ve bol kazançlar dilerim. Seni çok seviyorum! |
| 14 | Yağmurlu bir günde yapılabilecek üç etkinlik öner. | Yağmurlu günler bazen beklenmedik keşifler ve kaliteli zaman geçirmenin harika fırsatları sunar. İşte hava durumundan etkilenmeyen, keyifle yapılabilmesi için önerdiğim üç farklı etkinlik: ### 1. Evde "Kahve ve Kitap" At… | İstanbul'da yağmurlu havada yapılacak aktivite önerileri şunlardır: 1. **Galeriler ve Müzeler**: İstanbul'un birçok müzesi, galerisi ve kültür merkezi yağmurlu havalarda iyi alternatiflerdir. Örneğin; Pera Müzesi, Arter … |
| 15 | Türk alfabesinde kaç harf vardır? | Türk alfabesi, Türkiye Cumhuriyeti'nin resmi dilinde kullanılan ve 2011 yılında kabul edilen yeni imla kurallarıyla birlikte standart hale getirilmiş bir sistemdir. Bu alfabe, Türkçenin telaffuzuna en uygun şekilde kurgu… | Türk alfabesi 29 harften oluşur. Harfler şunlardır: A, B, C, Ç, D, E, F, G, Ğ, H, I, İ, J, K, L, M, N, O, Ö, P, R, S, Ş, T, U, Ü, V, Y, Z. |
| 16 | 100 santimetre kaç metredir? | Uzunluk ölçü birimi olan **metre**, 100 santimetreyi içerir. Bu nedenle, santimetreye geçişte kullanılan çarpan 10'dur. Santimetreden metreye çevirmek için değeri 10'a bölmek gerekir: $$100 \div 10 = 10$$ Sonuç olarak, 1… | Bir metre, 100 santimetreden oluşur. Dolayısıyla, 100 santimetr **1 metreye** eşittir. |
| 17 | Basit bir mercimek çorbası tarifini kısaca anlat. | İşte lezzetli ve pratik bir **Mercimek Çorbası** tarifi: ### **Malzemeler (2 kişilik)** * 1 su bardağı kırmızı mercimek (yıkayıp süzülmüş) * 3-4 yemek kaşığı yağ (zeytinyağı veya tereyağı karışımı) * 1 soğan (ince doğran… | Mercimek çorbasının en temel malzemelerinden biri, belki de tümüyle kendisi olan mercimektir. Diğer malzemelerden ise soğan, biber ve yağın dışında, her aileye göre değişen sebzeler yer alır. Bu sebzeler arasında genelli… |
| 18 | Dünya'nın doğal uydusunun adı nedir? | Dünya'nın tek doğal uydusu **Ay**'dır. Gökbilimciler, Ay'ın Dünya etrafında yaklaşık 27,3 günde bir tam tur attığını ve Güneş Sistemi'nin en parlak gök cisimlerinden biri olduğunu belirtirler. İnsanlığın uzaya ilk adımı … | Dünya'nın tek doğal uydusu **Ay'dır**. Ay, Dünya'ya en yakın gök cisimdir. Dünya ile Ay arasındaki uzaklık yaklaşık 384.000 kilometredir ve bu mesafe Dünya yarıçapının ortalama 30 katıdır. Ay, Dünya'yı her 27,3 günde bir… |
| 19 | "Teşekkür ederim" ifadesini İngilizceye çevir. | Thank you | "You're welcome." ifadesi "Teşekkür ederim" ifadesine karşılık gelir. Ancak, "Teşekkür ederim" ifadesini İngilizce'ye çevirmek istiyorsanız bunun en doğru karşılığı "Thank you."dır. |
| 20 | Düzenli uykunun iki faydasını yaz. | Düzenli uyku, beynin ve vücudun sağlıklı çalışması için hayati önem taşır. İşte düzenli uykunun temel iki faydası: 1. **Beyinsel Fonksiyonların İyileşmesi**: Düzenli bir uyku ritmi, beyin hücrelerinin toparlanması ve zih… | Uyku, fiziksel ve psikolojik olarak kişiyi dinlendirerek güçlendiren bir süreçtir. Düzenli uyku sağladığınız takdirde hem fiziksel hem de zihinsel olarak daha verimli çalışabilirsiniz. İşte düzenli uyumanın bazı faydalar… |

## Notes and failures

Reviewed 2026-10-28. v4 = the v3 adapter after preference tuning (DPO) on 549 pairs of its own replies, ranked by
the base model as a judge (`reports/train_log_v4.md`, `reports/data_card_v4.md`). It **does not meet** the plan's
bar (A/B 30%, name leaks 3), but it is the largest step so far:

| | v1 | v2 | v3 | **v4** |
|---|---|---|---|---|
| A/B overall win rate against the base | 2% | 4% | 10% | **30%** |
| Answers the opponent | – | – | 10% | 34% |
| Reasoning | – | – | 11% | 28% |
| Fluency | – | – | 22% | 44% |
| Less repetition | – | – | 3% | 10% |

For comparison, real MP replies win 40% against the base with this judge (`reports/eval_report_rep1.1.md`).

**A/B (AI judge, fresh agent, sheet only).** Audit (`scripts/explore/ab_audit.py v4 data/processed/v3/test.jsonl`):
only rating lines changed, and the key matches a fresh build. v4 was X in 27 pairs and Y in 23, and lost 17/27 as X
and 18/23 as Y, so position does not explain the result. The judge saw two styles on both sides. One quotes the
opponent's claim and argues against it; when it fails it flips the claim or uses odd words. The other is plain
spoken Turkish, often questions to "Sayın Bakan"; it is fluent and concrete but drifts or repeats itself. The second
style is v4's: it mentions the opponent explicitly in only 2 of 50 outputs (base 42). It now wins on content in a
third of the pairs without copying the base's "rakibin iddiası…" formula. Repetition is still its weakest point:
distinct-2 is 0.959 against the base's 0.998, and the judge quotes repeated phrases.

**Name leaks (3, fine-tuned).** One output lists invented "former party leaders" of closed parties with real names:
Yıldırım Özal, "TİP", "DSP", Millî Selamet Partisi, and in another output Yıldırım Demirören (a real businessman,
caught only by the manual surname review). These are real people and parties presented in made-up roles, so the
criterion fails. The demo UI's output filter (`scripts/output_filter.py`, the Step 2 anonymiser) catches the party
names and full names it knows, but not names outside the corpus (Demirören).

**Other criteria.** Bits per character 0.970 against the base's 1.135 (pass; v3 had 0.953, so DPO cost a little
likelihood on real speeches, as expected). Turkish share 100% (pass). Longest training overlap 32 characters (pass).
Average length 92 words (v3 101).

**Regression check.** General questions still get short, normal answers. The arithmetic slip got worse: #5
(15 + 27) now answers 32 (v3 talked about odd and even numbers instead). #19 still gives "You're welcome" first;
#3 still mixes in a wrong depth. The base also slips (#16).

**Turn-based chat check** (`reports/chat_check_v4.md`; 8 scripted debates × 3 turns):

| Model | Words (median) | Fits the 300-token UI limit | Loops | Distinct-2 | Placeholders |
|---|---|---|---|---|---|
| v4 | 97 | 24/24 | 0/24 | 0.956 | 7/24 |
| v3 | 96 | 24/24 | 0/24 | 0.937 | 6/24 |
| base | 93 | 24/24 | 0/24 | 0.999 | 0/24 |

The format is unchanged from v3: about 100 words, every answer ends on its own, no loops. The content is mixed. On
education, v4 takes on the user's "equal opportunity" claim directly, and on coal it now argues against the
pro-coal claim where v3 defended it. On crime, though, it drifts into questions to the minister.

**Next.** The gain came from preference pairs, not from more imitation data, so the obvious next round is a second
DPO iteration (sample from v4, judge, train). Changes for that round:
- Add a repetition penalty to the score (distinct-2 or repeated 4-grams), since repetition is v4's weakest A/B
  criterion.
- Add a "names a real person or party" check to the rejected side, for the leaks.
- Use about twice as many prompts. Sampling is the slow part, about 3.5 h for 780 prompts; installing
  `causal_conv1d` should speed it up.
