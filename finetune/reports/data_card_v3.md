# Data card v3: short argumentative replies

Data: ParlaMint-TR 5.0 (http://hdl.handle.net/11356/2004), CC BY 4.0, anonymised as in Step 2 (built from the v2 speech cache, `data/processed/v2/_cache/speeches.pkl`).

## Rule

- Pairs: A, then B within the next 3 kept speeches of the sitting, other side (Coalition/Opposition), other speaker.
- B excerpt: B's sentences after the salutation and any opening procedural or personal sentences (sataşma, söz istiyorum, 69'a göre, teşekkür, the chair...), up to 110 words at sentence boundaries, at least 40; stops at the next procedural sentence; at most 1 placeholder.
- A excerpt: the window of up to 5 sentences (130 words) of A sharing the most distinctive words (6+ letters, in at most 2% of speeches) with the B excerpt.
- Kept: at least 1 shared distinctive word and base-model judge P(yes) ≥ 0.95 (`scripts/explore/llm_pair_judge.py`).
- Validation of the rule on 120 blind-labelled training pairs (`reports/v3_labels.md`, labels by an AI agent): kept 24, of which 19 argue against A's excerpt (**precision 79%**), recall 56% of all 'yes' pairs. Word overlap alone peaked at 50%, reply cues at 59%.
- Prompt: the web UI chat prompt (`scripts/chat_prompt.py`), so training matches use.

## Counts

| Stage | Count |
|---|---|
| candidates | 46487 |
| judged | 15493 |
| judge_yes | 4657 |
| one_per_reply | 4121 |
| unique_replies | 4121 |

Final: train **3698**, validation **140**, test **283** (test = 2022 only, used only in Step 5).

Reply length (words) p10/p50/p90: 75/100/109; opponent excerpt: 48/81/118.

## Topics (train)

| Topic | Examples | Share |
|---|---|---|
| Vatandaşlık Hakları | 787 | 21.3% |
| Hukuk ve Suç | 656 | 17.7% |
| Hükümet İşleyişi | 329 | 8.9% |
| Makro Ekonomi | 245 | 6.6% |
| Dışişleri | 231 | 6.2% |
| Tarım | 180 | 4.9% |
| Sağlık | 177 | 4.8% |
| Çalışma | 166 | 4.5% |
| Eğitim | 157 | 4.2% |
| Barınma | 102 | 2.8% |
| Savunma | 100 | 2.7% |
| Çevre | 92 | 2.5% |
| Yurtiçi Ticaret | 83 | 2.2% |
| Enerji | 73 | 2.0% |
| Kamu Arazileri | 67 | 1.8% |
| Genel | 66 | 1.8% |
| Göç | 49 | 1.3% |
| Ulaşım | 47 | 1.3% |
| Sosyal Refah | 45 | 1.2% |
| Teknoloji | 19 | 0.5% |
| Uluslararası Ticaret | 17 | 0.5% |
| Kültür | 10 | 0.3% |

## Samples (train, short)

- **A:** Bakın, dinlemeye bile tahammül edemiyorsunuz; o zaman olmaz. Değerli arkadaşlar, önce başkasını suçlayacağınız yerde eski Sayın Genel Başkanınızın, bakın bu olay… Biraz önce konuştuğumuz olaylar yargıya intikal etti, yargılanacak ama Sayın Genel Başkanınızın yani [KİŞİ]'ın, daha önceki, büyük kongrede yaptığı bir konuşma var; hepiniz biliyorsunuz.…
  **B:** [KİŞİ], benim partimin eski genel başkanıyla, İstanbul belediye başkan adayımızın yedi sekiz sene önce olmuş konuşmasını dilinize dolayacağınıza… …bak, arka sırada oturan arkadaşlarınız var, neden orada oturuyorlar, sizin yanınızda oturmuyorlar bilmiyor musunuz? Hırsızlığa, yolsuzluğa, rüşvete karşı çıktılar, karşı çıktılar. Dediler ki: "Din ile iman ile…

- **A:** Efendimiz, bu gece yolculuğunda mülk âlemlerinin bitip melekût âlemlerinin başladığı Sidretülmünteha'ya kadar görülmesi gereken her şeyi gözleriyle görmüş ve Rabb'in huzuruna kabul edilmiştir. Değerli milletvekilleri, ne yazık ki, bu mukaddes geceyi [KİŞİ] âleminin ağır bir kriz yaşadığı, Müslüman coğrafyanın derin acılarla boğuşmak zorunda kaldığı günlerde…
  **B:** İktidarın tırlar dolusu silah yardımı yaptığı ve kamplarda besleyip büyüttüğü cihatçı terör örgütleri bugün artık ülkemizi hedef almış durumdadır. Yıllardır kendilerine IŞİD teröristlerinin barındığı binaları koruma görevi verilen Antep polisi, korunan bu militanlar tarafından vuruluyorsa sorumluluk iktidarındır. Aynı şekilde, Kilis günlerdir roketlerle vurulmakta ve bugüne…

- **A:** Öncelikle, pazar günü Anneler Günü olması hasebiyle bana hayatını feda etmiş canım annemin, ablalarımın ve 7/24 benle birlikte olan Leylacığımın ve tüm annelerimizin Anneler Günü'nü kutluyorum. [PARTİ]'nin grup önerisi aleyhinde söz almış bulunmaktayım. Türkiye'de son on dört yıl, engellilik alanında devrim sayılabilecek nitelikte adımların atıldığı…
  **B:** Değerli milletvekilleri, engellilerle ilgili çok söz söylüyoruz, bu konuda yasalar çıkarıyoruz, evraklar üzerinde yazılanlar çok, söylenilenler çok ama uygulama alanlarında bununla ilgili sorunlar da çok büyük. Aile ve Sosyal Politikalar Bakanının yanıtlaması istemiyle bir yazılı soru önergesi verdim: Yüzde 40 ve üzeri engelli vatandaşlarımızdan sosyal…


## Leak scan (after build)

`scripts/explore/leak_scan.py` on the v3 files (with the v2 speech cache): 1 party-name form ("Halkların Demokratik"), 1 speaker full name ("Abdullah Gül", once), 6 bare "Yıldırım" (ordinary word / other people), the rest 0. Same residue level as v2, since v3 is cut from the same anonymised speeches.
