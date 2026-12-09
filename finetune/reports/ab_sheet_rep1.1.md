# Blind A/B sheet: rebuttals on the 2022 test set

Each pair answers the same opponent speech. **X** and **Y** are the two models in random order (the key is in `ab_key.json`; do not open it before you finish).

For each pair, write **X**, **Y** or **=** (tie) after each criterion:

- **Fluency**: natural, correct Turkish.
- **Answers the opponent**: responds directly to the opponent's strongest claims.
- **Reasoning**: arguments are justified and coherent.
- **Less repetition**: the one that repeats itself less.
- **Overall**: which rebuttal is better. This line decides the win rate (target: the fine-tuned model wins at least 65%, ties count as half).

Both models generated with the same settings (temperature 0.7, top_p 0.9, repetition penalty 1.1 (a deviation from the plan's fixed sampling, chosen after the decoding test in the untagged report), at most 768 new tokens) and the same seed per pair. Data: ParlaMint-TR 5.0 (CC BY 4.0), anonymised.

---

## Pair 01 · Ulaşım

**Opponent's speech:**

> Sayın Başkan, 7 Haziran Kahramanmaraş'ın çağlayanlarının sustuğu gün sanki; onda hicvin zirvesini, onda halk şiirini Hak adına, halk için mısralara dizme sanatını çok rahat görebileceğiniz, Mihriban'la gönül tellerini titreten Abdurrahim Karakoç'un ölüm yıl dönümü. Hâl ve hatırını soranlara "Ben iyiyim, sen bugün şiir okudun mu?" diyerek iyiliği şiirle irtibatlandıran, ölümünden sonra kaleme alınan yazılarda "Bir gün keşfedilecek özel bir ada." diye nitelendirilen Cahit Zarifoğlu'nun ölüm yıl dönümü. Ve bugün şair, yazar Mevlâna İdris'in Hakk'a yürüdüğünü üzüntüyle öğrendik. O, Mevla'ya özlemini "Ellerimizin Büyük Boşluğu" şiirinde "Rüzgârın sesini, ırmağın sesini/Dağların dağ, denizlerin deniz, kadınların kadın, çocukların çocuk/Erkeklerin erkek, ekmeğin ekmek olduğu bir dünyayı yeniden isterken/Seni istiyoruz aslında…" "'Ol' dedin olduk senden/'Gel' dedin geldik sana." dizeleriyle ifade etmişti. Şairlerimize rahmet diliyor, Genel Kurulu ve milletimizi saygıyla selamlıyorum.

### X

Türkiye'nin ulaşım politikaları son on yıllardaki gelişmeleri göz önüne alarak her geçen gün daha ileriye doğru gitmektedir. Yine aynı şekilde, ülkemizin kıtalar arasında köprü olma konumunu da kullanarak, Türkiye'nin ulaşım politikalarıyla ilgili adımlar atılmaktadır. Bu çerçevede, ülkelerin ulaşım sistemlerini birbirleriyle bağlayacak olan Avrupa Birliği Ulusal Bütçesi Projesi kapsamında hazırlanan projeler ile Türkiye'nin ulusal ulaşım stratejisi doğrultusunda gerçekleştirilmesi planlanan proje uygulamalarını içeren "Avrupa Birliği-Ulusal Bütçesi Projeleri Çalışma Grubu" oluşturulmuş olup bu kapsamda hazırlanan projelere ilişkin bilgi ve belgeler, Bakanlığımız tarafından Avrupa Birliğinin ilgili kurumlarına gönderilmektedir. Aynı şekilde, bu çalışma grupları içerisinde yer alan diğer ülkeler de kendi ulusal bütçeleri projelerini hazırlamakta olup, bunlar, Bakanlıklarımızca Avrupa Birliği'nin ilgili kurumlarına sunulmaktadır. Ayrıca, hazırlanan projelerle ilgili olarak Maliyet- Fayda Analizi ve Çevresel Etüt çalışmaları yapılmakta olup, bu çalışmalar çerçevesinde hazırlanan raporlar Bakanlıklarımızca Avrupa Birliğinin ilgili kurumlarına gönderilmektedir. Bu çerçevede, hazırlanan projelerde yer alan finansman kaynaklarının Avrupa Birliğinden sağlanmasına yönelik çalışmalar sürdürülmekte olup, söz konusu finansman kaynaklarından yararlanılması durumunda, ulusal bütçeye dahil edilen yatırım programlarında ilgili projelere yer verilmekte ve bu projeler, ilgili kurumlarımıza tahsis edilmektedir. Saygılar sunuyorum.

### Y

Sayın Başkan,

Öncelikle, bizler milletvekili olarak, değerli hemşehrilerimizden Cahit Zarifoğlu, Abdurrahim Karakoç ve Mevlâna İdris gibi büyük ruhlarımıza duyduğumuz derin hüzün ve minnetle, Genel Kurulumuzu başlatmak istiyorum. Sayın rakibimizin bu acı dolu hatıra anında dile getirdiği duygusal paylaşımları ve ölümsüzleşmiş edebiyat figürlerine olan saygısını kabul ediyor; bu topraklarda sanatın ve maneviyatın ışığı sönmediğine inancımız tamdır.

Ancak, Sayın Başkan, bugün bu salonu dolduran, sadece geçmişe bakmayan, geleceğe umutla bakan ve somut çözümler arayan çoğunluğun dikkatine; gündeminizi taşıyan asıl konumuz olan **"Ulaşım"** meselesine odaklanarak, karşı tarafın sunduğu "duygusal derinlik" argümanının, somut ulaşım sorunlarına ne kadar cevap verdiğine dikkat çekmek isterim.

Karşı tarafın konuşmasında, Kahramanmaraş'ın travmasına, şairlerin vefat tarihleri ve manevi boşluklar üzerinden yoğunlaşması, ulaşım altyapısının acil ihtiyaçlarını masaya yatırmayı zorlaştırıyor. Bizim savumamız şudur: **Maneviyat ve duygu, köprülerin inşası için yeterli değildir; yol yoktur, ulaşım yoktur.**

İddiamız şu temel noktalardadır:

1.  **Somut Çözüm Talebi:** Sayın rakibimiz, o güzel ve hüzünlü sözleriyle "Ada"dan bahsetti. Ancak benim ve buradaki arkadaşlarımızın talebimiz, metalaştırılmış bir ada değil, insanın ayakları yorgun düşmeden gezebileceği, ambulansların yaralıyı zamanında teslim edebileceği, öğrencilerin okuluna yetişebilmesi için devasa bir karayolu ağıdır. Duygularımızı hak ettirmeliyiz ama hayata geçmemeliyiz.
2.  **Acil Durum Yönetimi ve Lojistik:** Kahramanmaraş'taki deprem sonrası yaşanan lojistik felaket hala devam ediyor. Toplumun refahı, tıbbi müdahalelerin hızı ve ticari döngülerin canlanması ancak modern, hızlı tren hattı ve genişletilmiş karayollarıyla mümkündür. Manen bir boşluğu telafi etmek için değil, fiziki bir kopukluğu gidermek için çalışıyoruz.
3.  **Genel Kalkınma Stratejisi:** Ülke genelindeki ulaşım darboğazları, ekonomik büyümenin önündeki en büyük engeldir. Bölgesel kalkınmanın temel taşı demiryolu ağının genişletilmesi ve kentlerarası bağlantıların güçlendirilmesidir. Sadece şiirsel imgelerle, "gel-dedin-geldik" temalı söylevlerle, kilometrelerce uzunluğundaki yol projelerini finanse edecek kaynakların tahsisi mümkün değildir.

Sonuç olarak, Sayın Başkan, geçmişe olan saygımız ve şairlerimize duyduğumuz minnet, bugünkü siyasi iradenin önceliklerini belirlememesi gerekmez. Edebiyat, ruhumuzu besler; ancak ulaşım, kasığımızı besler, kan damarlarımızı açar.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 02 · Vatandaşlık Hakları

**Opponent's speech:**

> Sayın Başkan, sayın vekiller; 10 Kasım dolayısıyla cumhuriyetin kurucusu Mustafa Kemal Atatürk'ü rahmet ve saygıyla anıyoruz. Cumhuriyetin kimsesizlerin kimsesi ve demokratik olması hedefini, gereğini ve güncelliğini bu vesileyle bir kez daha vurguluyoruz. Yurttaşlarımızdan siyaset kurumuna, Parlamentodan tüm demokratik kurumlara ve sivil toplum kuruluşlarına varıncaya kadar hepimizin ortak hedefinin demokratik cumhuriyet, özgür yurttaşlık, Kürt-Türk bütün halkların ve Alevi-Sünni bütün inançların eşitliği olduğu bir ülke ve toplum çağrısını bugün vesilesiyle bir kez daha yineliyoruz. Sayın vekiller, hatırlarsınız, Mardin ve kayyum meselesini burada çok konuştuk. Kaç yıldır? 2019'dan bugüne kadar, konuşmaya da devam edeceğiz belli ki. Yeni bir durumla karşı karşıya kalındı çünkü Mardin'de atanan kayyum -daha önceki- Mustafa Yaman, Mardin Valisi, biliyorsunuz açığa alındı, Ankara'ya çekildi. Hakkında çok büyük yolsuzluk, usulsüz harcama ve ihaleye fesat karıştırma iddiaları var. Mardin'de birçok şube müdürü de yargılanıyor ve yeni bir usulsüzlük eklendi Mardin Belediyesindeki bu uzun listeye. Ne oldu? 12 Mart 2021 tarihinde iki katlı otopark ikmal yapım işi nedeniyle bir ihale açıldı ve Kassap Mühendislik Mimarlık İnşaat Şirketine 17 milyon 247 bin liraya bu ihale verildi. Peki sonra ne oldu? 2022 Haziran ayına kadar temel kazısı dahi bitirilemedi bu ihalenin. Daha sonra firmalar, artan girdi maliyetlerini gerekçe yaparak sözleşmelerini tek taraflı feshederek inşaatın çalışmasını durdurdular. Bu sefer ne oldu? Belediye yeni ihale açtı, 2 Eylülde bu ihaleyi açtı ama bu açık ihaleye bu Kassap Şirketi dışında başka bir firma davet edilmedi. Yani bu ihale yapıldı, daha önce 17 milyon 247 bin liraya yapılan sözleşmenin aksine bu sefer maliyet 51 milyon olarak belirlendi ve yine aynı firma 51 milyonluk ihaleyi almış oldu. Aslında Mardin Büyükşehir Belediyesinde yiye yiye bitirilemeyen bir hazine var, öyle diyeyim. Tabii ki halkın emeğiyle, halkın alın teriyle oluşmuş olan belediye hazinesinden söz ediyoruz aslında. Usulsüz harcama orada, ihaleye fesat karıştırma orada, yolsuzluk hikâyeleri orada; Mardin Büyükşehir Belediyesine kayyum atandığından beri hırsızlık, talan bitmedi ve devam ediyor, bir kez daha bunu vurgulamış olalım.
>
> Sayın milletvekilleri, sık sık gündeme getiriyoruz, bir kez daha, cezaevlerinde yaşanan hak ihlallerine dair önümüze bir başvuru geldiği için bunu paylaşmak istiyorum: Bolu F Tipi Kapalı Ceza İnfaz Kurumunda yaklaşık 170 siyasi mahpus bulunuyor. Cezaevi birinci müdürünün değişmesiyle birlikte hak ihlallerinde ciddi bir artış yaşanmış vaziyette. İdare ve infaz koruma memurlarının da tavırları değişmeye başlamış durumda. Haftada en az 2 kez odalara baskın şeklinde aramalar yapılıyor ve âdeta talan ediliyor odalar. Üç yıldan bu yana yani pandeminin başından bu yana, bütün cezaevlerinde durum değişmiş olmasına rağmen Bolu'da spor atölye faaliyetleri gibi toplu etkinlikler yürütülemiyor, mahpusların sohbet hakkı engelleniyor, kitap kotası 3 kitaba düşürülmüş vaziyette.
>
> Mahpusların kıyafet alımlarında daha önce kota olmadığı hâlde bir kota konuyor ve Bolu'nun iklim koşullarına uygun olmayan bir kota uygulanmaya başlanıyor.

### X

Sayın Başkan, değerli meclis arkadaşlarım;

Karşı tarafın bugün sunduğu söylevde, Cumhuriyet'in kurucu ilke ve hedeflerinden uzaklaşarak, spesifik iddialarla kamuoyunun dikkatini belirli olaylara ve kişilerden ziyade, sistematik yaklaşım eksikliğine çekmeyi denediğini görüyorum. Ancak, bir Milletvekili olarak sorumluluk bilinciyle, rakip beyanın içine gömdüğü yanlış ve çarpık okumaları, gerçeklerle tartarak masaya yatıracağım. Çünkü sorun sadece "kim"in veya "hangi firmanın" işlemesi değil, "sistemin" nasıl çalıştırıldığıdır.

**İlk ve en kritik nokta: Kayyum Sistemi ve Demokratik Yönetişim Sorunu**

Rakibimiz, Mardin'de yaşanan süreçte atanan kayyum valisinin (Mustafa Yaman) açıklanmasıyla, bunun bir "yolsuzluk" veya "usulsüzlük" sonucu olduğunu savunuyor. Burada büyük bir kavram karmaşası yaratan rakibimiz, **demokratik hukuk devleti ilkesini unutmuş, yargısal yetkileri siyasi kararlarla değiştirme girişimini başarıyla tamamlamış bir durumu, "hırsızlık ve talan" olarak nitelendirmektedir.**

Bir valinin, görev süresi dolunca veya yargılama sürecinde soruşturma altına alınarak yerine yeni bir valinin atanması, Türkiye Cumhuriyeti Anayasası ve mevzuat çerçevesinde tamamen normal, hatta zorunlu bir yasal süreçtir. Rakibimiz, "Mardin Büyükşehir Belediyesinde hırsızlık bitmedi" deyip, 2019'dan beri devam eden bir durumu, yeni bir kayyum atamasıyla "biten bir hırsızlık" sanarak halkı yanıltmaktadır. Gerçek şu ki, bir yöneticinin yargılanıp yerinden edilmesi, orada mevcut bir suçun ifşa edildiğinin kanıtıdır. Ancak rakibimizin anlatımı, bu yasal süreci, eski yönetimle ilgili suçlamaların artık geçerli olmadığını, hatta yeni yönetimin de aynı suçlarda bulunduğunu ima ederek, yönetişim mekanizmasının işleyişine yönelik suçlamasını, kişisel bir eleştiri gibi sunmaktadır.

Peki, rakibimiz bahsettiği o "iki katlı otopark ikmal işi"ndeki usulsüzlük nerede? Evet, ilk ihalenin feshedilmesi ve ikinci ihalede fiyatın 17 milyondan 51 milyona çıkması, sözleşmedeki fiyat farkının (artan girdi maliyeti) meşru bir yol izlenmeden, açık ihale usulünde tekrar değerlendirilmemesi durumunda gerçekleşmiştir. Ancak burada önemli olan, bu sürecin kim tarafından denetlenmemesi ve neden bu denetim mekanizmasının devreye girmediğidir. Rakibimiz, "Kassap Şirketi dışına başka firma davet edilmedi" diyerek sorunu tek bir firmaya indirgemektedir. Oysa sorun, belediyenin kendi denetim mekanizmalarının, teknik şartnamelerin ve maliyet analizi raporlarının yeterince sağlıklı olmamasından kaynaklanmaktadır. Bu, tek bir firmanın haksızlığı değil, **belediyelerin yatırım planlama ve denetim kültüründeki genel bir zaaftır.**

Burada yapılacak tek şey, ilgili belediyelerdeki tüm yatırımların, bağıms

### Y

İktidardan önce muhalefet partilerinden bir tanesidir [PARTİ]. 2002 yılından bu yana iktidar olmuştur.

Ben, [KİŞİ]'nin burada yaptığı konuşmada ifade ettiği hususlar üzerinde birkaç hususu ele almak istiyorum. Birincisi: Evet, biz muhalefetten gelmekteyiz. Biz, [PARTİ] olarak 2002 yılında seçimlere girerken, 2002 yılında seçimlerden çıkarken 68 milletvekiliyle Meclise geldik. Türkiye Büyük Millet Meclisinde bulunan diğer siyasi partilerin milletvekili sayısı o dönemlerdeki genel toplamda yüzde 16,5 idi. Bugün, 68 milletvekiliyle Mecliste bulunan [PARTİ], Türkiye Büyük Millet Meclisinin yüzde 40,8'ini temsil etmektedir. Böyle bir gelişme nasıl gerçekleşmiştir? 1) Sizin iktidarınız döneminde, sizin yönetiminizde, ülkemizin ekonomisi çökertilmiş, ülkenin içinden çıkarılmıştır. 2) Sizin yönetiminizde, sizin iktidarınız döneminde, ülkemizin dış politikası çökertilmiştir, ülkenin içinden çıkarılmıştır. 3) Sizin yönetiminizde, sizin iktidarınız döneminde, ülkemizin sosyal politika alanındaki uygulamaları çökertilmiştir, ülkenin içinden çıkarılmıştır. 4) Sizin yönetiminizde, sizin iktidarınız döneminde, ülkemizin hukuk sistemi çökertilmiştir, ülkenin içinden çıkarılmıştır. 5) Sizin yönetiminizde, sizin iktidarınız döneminde, ülkemizin eğitim sistemi çökertilmiştir, ülkenin içinden çıkarılmıştır. 6) Sizin yönetiminizde, sizin iktidarınız döneminde, ülkemizin sağlık sistemi çökertilmiştir, ülkenin içinden çıkarılmıştır. 7) Sizin yönetiminizde, sizin iktidarınız döneminde, ülkemizin kültürel yaşam alanı çökertilmiştir, ülkenin içinden çıkarılmıştır. 8) Sizin yönetiminizde, sizin iktidarınız döneminde, ülkemizin sanayi üretimi çökertilmiştir, ülkenin içinden çıkarılmıştır. 9) Sizin yönetiminizde, sizin iktidarınız döneminde, ülkemizin tarımı çökertilmiştir, ülkenin içinden çıkarılmıştır. 10) Sizin yönetiminizde, sizin iktidarınız döneminde, ülkemizin çevresel yaşam alanı çökertilmiştir, ülkenin içinden çıkarılmıştır. 11) Sizin yönetiminizde, sizin iktidarınız döneminde, ülkemizin demokrasisi çökertilmiştir, ülkenin içinden çıkarılmıştır. 12) Sizin yönetiminizde, sizin iktidarınız döneminde, ülkemizin adaleti çökertilmiştir, ülkenin içinden çıkarılmıştır. 13) Sizin yönetiminizde, sizin iktidarınız döneminde, ülkemizin insan hakları çökertilmiştir, ülkenin içinden çıkarılmıştır. 14) Sizin yönetiminizde, sizin iktidarınız döneminde, ülkemizin insan güvenliği çökertilmiştir, ülkenin içinden çıkarılmıştır. 15) Sizin yönetiminizde, sizin iktidarınız döneminde, ülkemizin siyaseti ç

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: X
- Reasoning: X
- Less repetition: X
- Overall: X

---

## Pair 03 · Makro Ekonomi

**Opponent's speech:**

> Sayın Başkanım, ben konuşacağım
>
> Yıllar önce, o dönemin Başbakanı, şu anda Cumhurbaşkanı [KİŞİ], 23 Nisanda bir ilkokul öğrencisine görevini bir süreliğine vermişti -yani geleneksel bir durum biliyorsunuz- o zaman şunu demişti: "Artık bu makamdasın, astığını astık, kestiğini de kestik olabilirsin, böyle bir yetkin var." Evet, geldiğimiz bugünlerde 2018 yılı Temmuz ayında iktidara gelen tek adam rejiminin ülkeyi ne hâle getirdiğini hepiniz biliyorsunuz. Ha, o dönemde de şunu demişti: "Kardeşinize verin yetkiyi, bakın, nasıl enflasyonla, nasıl dövizle uğraşılır görün." Evet gördük, 8 bakan değiştirildi üç sene içinde; 4 defa Hazine ve Maliye Bakanı, 4 defa Merkez Bankası Başkanı, 5 defa TÜİK Başkanı değiştirildi. Bakıyorsunuz döviz tutulamıyor.
>
> Kur korumalı mevduata geçildi. Bakın, Hazine, önümüzdeki iki ay içinde ya da mart ayının sonunda -en az tahmin edilen rakam, kurlar bu seviyede kalırsa- 10 ila 15 milyar lira kur korumalı mevduata para ödeyecek. Bunların hepsi gariban vatandaşa, yoksul yurttaşlarımıza zam olarak tekrar gelecek; gelen zamları siz biliyorsunuz. Bakın, EUROSTAT'ın -yani Türkiye'nin istatistik kurumu değil Avrupa Birliğinin istatistik kurumu- 2020 yılında yaptığı araştırmada, iki günde bir etli yemek, tavuk veya balık yemeye gücü yetmeyenler sıralamasında Türkiye zirvede arkadaşlar, en üstte. Burada 28 ülke var, 28 ülkenin içinde en üst sırada yani her 3 kişiden 1'i bu ülkede iki günde bir etli yemek yiyemiyor maalesef. Zam oranlarına girmeme gerek yok; bunu bütün vatandaşlarımız yaşıyor, sizler de çok yakından biliyorsunuz. Bakın, mazota yarın bir daha zam gelecek 20 liranın üstüne çıkıyor. Bu, sadece tarımı değil; çiftçiyi, köylüyü değil; aynı zamanda üreticilerin tamamını, sanayiciyi, esnafı, evinde oturan ev kadınını, okula giden çocuğu kökten zarara uğratacak ve nefes alınamaz duruma getirecek.
>
> Ha, bir de işsizlik oranlarına bakalım bu dönemde. Tek adam rejimine geçildiği yıldan bugüne kadar işsizlik oranlarında inanılmaz bir artış var ama her şeyden önce genç işsizlik rakamlarına bakalım. Genç işsizlik rakamları yüzde 18'den yüzde 30'a dayanmış; insaf! Gençler ümitsiz, gençler çaresiz ve iş alanlarının tamamı neredeyse teker teker kapanıyor. Esnaf kepenkleri kapanıyor, bugüne kadar 200 bin esnaf kepenk kapatmış. Sanayi kuruluşlarının çarkları dönmüyor, bu zamlarla sanayi kuruluşlarının çarklarının dönmesi mümkün değil. Türkiye, maalesef, hiperenflasyona doğru hızla yuvarlanıyor Enflasyon en acımasız vergi sistemidir, en acımasız vergi sistemidir. İnsanların istemeden cebinden parasını almaktır. Genel Kurulu saygıyla selamlıyorum.

### X

Sayın Başkan, değerli milletvekili arkadaşlarım; dün yine Türkiye Büyük Millet Meclisinin çalışma usulleriyle ilgili bir konuya değindik. Ben, bu konuda [PARTİ] Grubunun önerisiyle ilgili söz aldım.

[PARTİ]'nin önerisinde [PARTİ] Grubu adına konuşmacı olarak Sayın Başkanımızın sözüne cevap vermeyi talep etti. Bana göre, bu, söz hakkı değildir.

Değerli arkadaşlar, biz burada bir yasama organındayız, biz burada kanun çıkarıyoruz. Eğer, burada, bir kanun tasarısı üzerinde tartışma yapıyoruz, ondan sonra, bizim vereceğimiz oyda bir sonuç çıkarsa, o zaman, o oydan sonra, tabii ki [PARTİ] Grubu olarak söz hakka sahip oluruz. Ama, biz burada, [PARTİ] Grubuna karşı, kendi partimizin grubuna karşı bir söz hakkı elde etmek için, burada, konuşmalar sırasında söz hakkı elde edemezsiniz. Şimdi, bugün, özellikle bir konuyu ele aldık. Değerli arkadaşlar, ben, biraz önce, Sayın Grup Başkan Vekilinin konuşmasına cevap verirken, çok açık ifade ederek, diğerdüşünceli, farklı düşünen insanlara karşı bir terör örgütü oluşturduğunu söyledi. Biz buna izin vermiyoruz.

Bize bu şekilde bir ittifak önergesi gelmez. Olay şudur değerli arkadaşlar: Bizim partimizde, 29 Kasım seçimlerinden sonra, yani 2007'deki seçimlerden sonra, 29 Kasım seçimlerinin ardından, bir siyasi parti olarak bir grup başkan vekili seçimi yaptık. On sekiz yıl boyunca, bir araya gelerek, birlikte çalışarak, birbirimize yardımcı olan bir anlayışla biz siyasi parti olarak hareket ettik. Bu siyasi parti olarak, bu siyasi parti yönetimi içerisinde bir grup başkan vekili seçimi yapmamız gerekiyordu. Bunun için, 29 Kasım seçimlerinden sonra, Genel Kurulda, Genel Kurulda yapılan bir oyla, 29 Kasım seçimlerinin ardından, [PARTİ] Grubu olarak, 16 Aralıkta, 16 Aralık günü, bir grup başkan vekili seçimi yaptık. Bu seçime katılan milletvekili sayısı 125 milletvekili, oyların dağılımı: 55 milletvekili [PARTİ] Grubunda, 68 milletvekili de [PARTİ] Grubundaydı. Yani, bu milletvekili arkadaşlarımız, bu grup başkan vekili seçiminde, oylarını [PARTİ] Grubu olarak verdiler. Oysaki, bu grup başkan vekili seçiminden sonra, yani 16 Aralıkta, bu milletvekili arkadaşlarımız, kendilerinin milletvekili olduğu [PARTİ] Grubu olarak grup başkan vekili seçimi yaptıktan sonra, kendileri de [PARTİ] Grubu olarak grup başkan vekili seçimi yaptılar.

Dolayısıyla, bu, hem 2007 seçimlerinde, hem 2011 seçimlerinde, hem 2015 seçimlerinde, hem 2018 seçimlerinde, tüm bu dönemlerde, hep birlikte, beraber mücadele eden bir siyasi partiyiz.

Bu nedenle, biz, 2007 seçimlerinden sonra, [PARTİ] Grubu olarak, bir grup başkan vekili seçimi yaptık. Dolayısıyla, burada, bizim bu olayı, bu süreçleri eleştirmek anlamında herhangi bir hak kazanma durumu

### Y

Sayın Başkanım, Sayın Deputelerim, değerli kardeşlerimiz,

Karşı tarafın konuşmasındaki ağır tonlamalar, somut veriler yerine duygusal çağrılar yapmaya ve geçmişteki bazı anıların üzerinden siyasi skor tutmaya çalışarak, günümüz ekonomisinin karmaşıklığını basitleştirerek bir yanılgı yaratma çabasına giriyor. Bizim görüşümüze göre, karşı tarafın ortaya attığı tezler; değişen küresel konjonktürü, yapısal sorunları görmezden gelmek ve mevcut ekonomik politikaların başarısızlığını tepten kabul etmekten ibarettir. Şimdi, karşı tarafın ileri sürdüğü temel iddialara sırasıyla ve gerekçeli biçimde yanıt vereceğim.

**Birinci İddia: Kabinedeki Sıklıkla Değişimler ve Döviz Tutulamazlığı**

Karşı taraf, hükümet kurulduğu ilk yıllardaki sık personel değişimlerini (Hazine ve Maliye Bakanları, Merkez Bankası Başkanları) göstererek karar mekanizmasının zayıfladığını ve bunun döviz kriziyle ilişkili olduğunu öne sürüyor. Ancak bu değerlendirme, siyasi süreçlerle teknik işlemlerin birbirinden ayrılmasını göz ardı eder.
Ekonomik krizler, özellikle dış ticaret dengesizliği gibi yapısal sorunlar, kısa vadede (sadece 3 yıl içinde) bir bakan değişikliği ile çözülebilecek türden değildir. Küresel enerji fiyatlarındaki ani yükselişler, uluslararası faiz ortalamalarındaki dalgalanmalar ve jeopolitik riskler, ekonomi yönetimini zorlayan dışsal faktörlerdir. Hükümetimiz, bu belirsizlik ortamında piyasa güvenini korumak adına, politika belirsizliğini gidermek adına gerekli tüm teknik kadroları pozisyonda tutmuş; ancak makroekonomik göstergeler, küresel koşulların ağırlığına bağlı olarak hareketlenmiştir. Döviz kurlarındaki oynaklık, iç talebin kontrol edilememesinden değil, dünyanın en büyük ithalatçılarından biri olmamız ve dış finansman kaynaklarının kurumsal maliyetlerin artışı nedeniyle kısıtlanmasıyla doğrudan ilişkilidir. Sorun personelin rotasyonu değil, dış borç servicing maliyetlerinin ve cari açık dinamiklerindeki değişimdir.

**İkinci İddia: Kur Korumalı Mevduat ve Gıda Fiyatlarındaki Artışlar**

Karşı taraf, kur korumalı mevduat programının "garip insanlara zam" olduğu ve gıda fiyatlarının arttığı yönündeki iddiası, para arzı yönetimi ve global gıda tedarik zincirindeki kırılmaları yanlış yorumlamaktadır.
Öncelikle, kur korumalı mevduat uygulaması, devletin halka verdiği bir "zarar tazminatı" değil, yüksek enflasyonist beklentileri soğutmak amacıyla tasarlanmış bir para arzı yönetim aracıdır. Bu uygulama sayesinde, reel faiz oranları negatif olmaktan çıkarılmıştır. Eğer bu uygulama yapılmazsa, halkın biriken birikimleri erir ve ekonomik istikrar tamamen bozulur. Dolayısıyla bu kaynak aktarımı, "zam" değil, "para biriminin korunması" ve uzun vadede enflasyonun düşürülmesi stratejisinin bir parçasıdır.
Gıda fiyat

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 04 · Makro Ekonomi

**Opponent's speech:**

> Ben hemen baştan söyleyeyim, bu önergeyi biz [PARTİ] olarak destekliyoruz. Gerekçesini kısaca anlatmaya çalışayım, üç dakikada ne kadar anlatılabilir bilmiyorum ama şunu söyleyeyim: Bakın, bu coğrafyada sermaye birikimi daima devlet eliyle olmuştur. Bu, cumhuriyetin kuruluşunda da böyleydi, daha sonraki yıllarda da böyleydi, şimdi de böyle. Bakın, sadece şunu hatırlayın; 1924'te İş Bankası kuruldu ve İş Bankasının etrafında yerli sermaye şirketleri kuruldu ve bu, özellikle devletin yaptığı bir şeydi. Hatta, başka bir şey söyleyeyim; İş Bankasının Yönetim Kurulunda bakanlar vardı. Dolayısıyla da değerli arkadaşlar, sermaye birikimi ile devlet müdahalesi veya devlet arasındaki bu ilişki ilginç bir ilişkidir. Dediğim gibi, çok kısa sürem olduğu için çok ayrıntıya girmeyeceğim ama şunu söyleyeyim: En bariz örneklerinden bir tanesi kamu iktisadi teşebbüslerinin sistem içindeki varlıklarıydı. Değerli arkadaşlar, bakın, şöyle bir mekanizma kuruldu, yıllardan beri bu böyledir: KİT'ler genellikle özel sektörün girdi mallarını üretirler ve KİT'ler bu girdi mallarını satarken maliyetinin altında fiyatlandırılır Bakanlar Kurulu tarafından yani KİT'ler 10 liraya ürettikleri malı 7 liraya satarlar. Kime satarlar? Özel kesime satarlar. Peki, 10 liraya mal olmuş olan bir mal 7 liraya satıldığında 3 liralık zarar nereye yazılır? Bütçeye yazılır değerli arkadaşlar. Bütçeye yazılır ve bütçeyi halkımız öder veya enflasyon olarak yine biz öderiz. Değerli arkadaşlar, bu mekanizma hâlâ çalışmakta ve giderek de daha rafine hâle gelmiş durumda. Bu kamu-özel iş birlikleri, bu KİT sisteminin bariz sermaye birikim aracı olarak kullanılmasının bir başka örneği olarak karşımızda. Üstelik de gerçekten, bugünün dünyasında çok kabul edemeyeceğimiz bir şekilde ihalelerin neredeyse davet usulüyle dünyanın fiyatlarıyla verilmiş olması bir; ikincisi de ticari sır arkadaşlar, sözleşmeleri okuma şansımız yok ama şunu söyleyebilirim: [PARTİ] iktidara geldiği zaman, diğer bütün başka partiler gibi, kendi sermaye grubunu yaratma ihtiyacı hissetti ve kamu-özel iş birliği mekanizmasını bunun için kullandı ve kullanmaya da devam ediyor. Şimdi, diyeceksiniz ki: "İyi ya, sermaye birikimi kötü mü?" Değerli arkadaşlar, eğer biz demokrasiden bahsediyorsak -ki bahsediyoruz- serbest piyasadan bahsediyorsak -ki bahsediyorsunuz- bu çerçevede uymayan bir şeyden söz ediyoruz esasında; kamu-özel iş birliği.
>
> Değerli arkadaşlar, gerçekten de dünyanın hiçbir yerinde -benim bildiğim kadarıyla- bu tür ihaleler verilmez, verilse de "ticari sır" diye özellikle… Yani düşünün, Meclisten dahi saklanan, Plan ve Bütçe Komisyonunda çalışan arkadaşlarımızdan saklanan bir ticari sırla karşı karşıyayız ve kaçınılmaz olarak bu sistem yolsuzluk üretir, kaçınılmaz olarak kayırmacılık üretir ve sonuçta, benim anladığım kadarıyla, Türkiye toplumunun genel aleyhine olmak üzere sonuçlar üretir. Onun için, biz [PARTİ]'nin vermiş olduğu bu önergenin daha da güçlendirilerek verilmesi gerektiğini düşünüyoruz ve oyumuzun da pozitif olacağını söyleyeyim. Sağ olun, iyi günler.

### X

Sayın Başkan, sayın vekiller ve değerli arkadaşlar,

Karşımızdaki grup, Türkiye'nin makroekonomik istikrarının temeli olan **devletçi sermaye birikimi modeli** ve **Kamu İktisadi Teşebbüsleri (KİT) sistemi** üzerinden yürüyen bir argüman sunmaktadır. Bu konuşmada temel iddia şu şekilde özetlenebilir: *Devlet eliyle yapılan sermaye birikimi, KİT'ler aracılığıyla özel sektöre düşük fiyata girdi sağlanması yoluyla gerçekleşmiştir ve bu model, "kamu-özel iş birliği" adı altında yolsuzluğu kaçınılmaz kılan bir yapıdır.*

Bu iddialara, veriler ve mantıksal tutarlılık çerçevesinde şu üç ana başlık altında cevap vermekteyim:

### 1. Tarihsel Gerçeklik ve "Başlangıç Noktası" Yanılgısı
Sayın rakip, Cumhuriyet'in kuruluşundaki İş Bankası örneğinden yola çıkarak, tüm sermaye birikiminin devletin doğal bir uzantısı olduğunu iddia etmektedir. Ancak bu tarihsel referans, günümüzdeki ekonomik yapının dayanağı haline getirilemez.

*   **Gerçek:** 1924 yılında kurulan İş Bankası, o dönemki koşullarda "yerli sermaye yaratmak" amacıyla kurulmuş olsa da, zamanla özelleştirme politikaları ve küresel entegrasyon süreçleriyle bu kurumun niteliği değişmiştir. Günümüzde Türkiye'deki KİT'lerin büyük çoğunluğu, sermaye piyasalarında işlem gören, hissesi %50 üzerindeki veya tamamen özelleştirilmiş, karlı ve rekabetçi şirketler halini almıştır.
*   **Yanıtlama:** Devletçi bir geçmiş, bugün hala "zarar eden" bir modelin sürdürülmesi için yeterli değildir. Ekonomide asıl hedef, verimli kaynak kullanımından elde edilen karların tekrar yatırıma dönüştürülmesidir. KİT'lerin üretim maliyetinin altına satış yapması, piyasa ekonomisinin temel ilkeleri olan "kar marjı" ve "verimlilik" prensiplerine aykırıdır. Bir işletmenin sürekli olarak maliyetinin altında satması, bunu yapan firmanın bankacılık desteği olmadan ayakta kalmasının imkansız olduğunu gösterir. Bu durum, devletin kaynağını tüketen, ekonomik verimsizliği tescil eden bir yapıdır.

### 2. KİT Modelinin Verimsizliği ve Toplumsal Maliyeti
Konuşmanızda en çarpıcı iddianızı şu cümlele ifade ettiniz: *"10 liraya üretilen bir malı 7 liraya sattığınızda oluşan 3 liralık zarar bütçeden çıkarılıyor ve halk ödüyor."*

Burada bir kavram karmaşası vardır. Bir firmayı 7 liraya satıp 3 lira zarara uğratmak, **sermaye birikimi değil, kaynaktan çekme (resource drain)** demektir.
*   **Analiz:** Eğer bir firma sürekli zarar ederse, bu firma piyasada rekabet gücünü kaybeder, teknolojik yenilenmeyi durdurur ve istihdam kapasitesini eritir. Devletin bu firmalara sürekli borçlandırılması, halkın vergi yükünü artırır.
*   **Sonuç:** S

### Y

Sözlerime başlamadan önce birkaç hususu ifade etmek istiyorum. Öncelikle, tabii ki Sayın Başkanımızın açıklamasından sonra da Sayın Grup Başkan Vekilimizin açıklamalarından sonra -birbirimizden çok farklı konular konuşuyoruz- hepinizin de katılımcısı olduğum toplantıda yaşanan tartışmanın kendisinin, benzer tartışmalarda yaşadığımız sonucun olduğu kanaatindeyim. Bununla ilgili, tekrarlayan ifadelerimizin dışında kalan hususları buradaki konuşmamda da paylaşacağım ama öncelikle, Sayın Grup Başkan Vekilimin, Sayın Başbakan Yardımcısının konuşmasında yer alan bazı hususlara değinmek istiyorum. Tabii, burada, biraz önce Sayın Grup Başkan Vekilinin söylediği gibi, sermayenin birikmesi devlet tarafından sağlanmıştır, devletin yaptığı bir şeydir, devlet bu konuda bir rol oynamıştır diyenlere katılmıyorum çünkü sermaye birikimine ilişkin olarak, tarih boyunca yapılan birçok farklı araştırma vardır. Bu konuda, benzer şekilde, bir araştırma yaptığımız zaman, bir ülkede, herhangi bir ülkede sermayenin nasıl birikmeye başladığını incelediğimiz zaman -burada, konuşmalarımız sırasında, farklı ülke örneklerine atıfta bulunulduğu için bunu tekrar vurgulamakta fayda görüyorum- o ülkede, o dönemde mevcut olan sermayelerin devlete aktığına dair kesin deliller vardır. O nedenle, devletin sermayeyi biriktirme sürecinde aktif rol aldığını iddia etmek doğru değildir. Bunun dışındaki, devlet, sermayeyi koruyan bir rol oynadığını da ifade edebilir ama bunu "devlet sermaye birikimini sağladı" şeklinde ifade etmek doğru değildir. İkinci olarak, Sayın Başbakan Yardımcısının konuşmasına ilişkin, özellikle, KİT'lerle ilgili söylediklerini bir kez daha ifade edeceğim çünkü Sayın Başbakan Yardımcısının söylediği gibi, KİT'lerde maliyetten düşük fiyatlarla ürünler satılıyor, o ürünlerin satışından elde edilen gelirler ise daha yüksek fiyatlarla, o ürünü satın alanlardan elde ediliyor. Bir kez daha söylüyorum, KİT'lerdeki ürünler, hizmetler, ihracat ürünleri olarak satılıyor, iç piyasada satılan KİT ürünleri olmadığı için, KİT'lerden elde edilen gelirler, esasen, dış piyasa üzerinden gerçekleşmektedir. İhracat ürünleriyle ilgili olarak da bir kez daha ifade etmek isterim ki KİT'ler ihracat ürünlerini daha düşük fiyatlarla satmaktadırlar, daha yüksek fiyatlarla satmadıkları için de KİT'lerden elde edilen gelirler daha yüksek fiyatlarla elde edilmiştir. Bundan dolayı, KİT'lerin faaliyetlerinden kaynaklanan gelirlerin, KİT'ler açısından, faaliyetlerinden kaynaklanan giderlerin üzerinde olması normaldir. Yani, bu KİT'lerden elde edilen gelirlerin, KİT'lerin giderlerinin üzerinde olması için, ihracat ürünlerini daha yüksek fiyatlarla satmaları gerekmez, ihracat ürünlerini daha düşük fiyatlarla sattıklarından kaynaklı olarak bu gelirler KİT'lerden elde edilmektedir.

Yani, ihracat ürünlerini daha yüksek fiyatlarla satmadan KİT'lerden kaynaklı gelirler elde edilebilir, KİT'lerden kaynaklı giderler karşılanabilir, KİT'ler kar ederken de bu gelirler elde edilir.

Yani, burada, KİT'lerle ilgili olarak da yapılan bu tespitler yanlış

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: X
- Reasoning: X
- Less repetition: X
- Overall: X

---

## Pair 05 · Tarım

**Opponent's speech:**

> Dün Dünya Kız Çocukları Günü'ydü. Kız çocuklarına karşı olumsuz tutum [KİŞİ] öncesinde yaşandığı gibi, 20'nci yüzyılın son çeyreğinde de yaşandı. [PARTİ] iktidarı öncesinde inançlarına göre yaşamak isteyen birçok kızımızın eğitim ve çalışma hakları ellerinden alındı. 2002'de [PARTİ] iktidarıyla birlikte Cumhurbaşkanımız [KİŞİ]'ın liderliğinde kızlarımızın tamamı okuma ve çalışma hakkını elde etti. Muhterem Emine [KİŞİ] Hanımefendi'nin himaye ettiği "Haydi Kızlar Okula" "Ana-Kız Okuldayız" projesiyle kız çocuklarımızın yüzde 99'u okullu oldu. 2002'de kadınlarda okuryazarlık oranı yüzde 79,9 iken 2020'de yüzde 95,5'e yükseldi. Amacımız kız çocuklarımızı her alanda daha güçlendirmektir. 1999 depreminde vefat eden kızlarım Merve ve Tuba'ya ve hayatını kaybeden tüm kızlarımıza Allah'tan rahmet diliyor, Genel Kurulu saygıyla selamlıyorum.

### X

Sayın Bakan, şimdi, Türkiye Büyük Millet Meclisi gündemini açıklayacağız. Gündemi açıklamadan önce şu soruyu sormak istiyorum Sayın Bakan: Siz, bu ülkede, tarımın çok büyük önemi olduğunu söylüyorsunuz. Bu ülkeye giren ihracatı arttırmak için de tarım sektörünün önemini vurguluyorsunuz ama bu tarım sektöründe bir daralma var; özellikle bu yıl 2020'de bir daralma söz konusu. Peki, bu tarımsal üretimin azalmasının nedenlerini siz ne kadar açıkladınız? Tabii ki bu ülkede tarım sektöründen gelen gelirlerin, çiftçinin gelirlerinin artırılması gerektiğini de söylüyorsunuz. Bu konuda da ciddi yatırımlar yaptığınızı ifade ediyorsunuz. Ancak şu anda Türkiye Cumhuriyeti Hükûmetinin aldığı kararlarla -sayın vekillerimiz de biliyor- bu ülkede bir kış soğuk suyla geçiriliyor. Özellikle tarım sektörüne verilen destekler bu tarım sektöründe büyük bir daralmaya neden oluyor. Şimdi, bu konuyla ilgili olarak, Türkiye Büyük Millet Meclisinin gündeminde, bugün konuşacağımız konular arasında şunlar var: Birinci konu, Enerji Kanunu Tasarısı. İkinci konu, Maliye Bakanlığı bütçesi. Üçüncü konu, Orman ve Su İşleri Bakanlığı bütçesi. Dördüncü konu, Adalet Bakanlığı bütçesi. Beşinci konu, Millî Eğitim Bakanlığı bütçesi. Altıncı konu, Sağlık Bakanlığı bütçesi. Yedinci konu, Çalışma ve Sosyal Güvenlik Bakanlığı bütçesi. Sekizinci konu, Aile, Çalışma ve Sosyal Hizmetler Bakanlığı bütçesi. Dokuzuncu konu, İçişleri Bakanlığı bütçesi. Onuncu konu, Ulaştırma ve Altyapı Bakanlığı bütçesi. On birinci konu, Çevre, Şehircilik ve İklim Değişikliği Bakanlığı bütçesi. On ikinci konu, Kültür ve Turizm Bakanlığı bütçesi. On üçüncü konu, Milli Savunma Bakanlığı bütçesi. On dördüncü konu, Bilim, Sanayi ve Teknoloji Bakanlığı bütçesi. On beşinci konu, Tarım ve Orman Bakanlığı bütçesi. On altıncı konu, Gençlik ve Spor Bakanlığı bütçesi. On yediinci konu, Ulaştırma, Denizcilik ve Haberleşme Bakanlığı bütçesi. On sekizinci konu, Gümrük ve Ticaret Bakanlığı bütçesi. On dokuzuncu konu, Kamu İhale Kurumu bütçesi. Yirmi birinci konu, Kalkınma Bakanlığı bütçesi. Yirmi ikinci konu, Sivil Havacılık Genel Müdürlüğü bütçesi. Yirmi üçüncü konu, Devlet Denetleme Kurulu Başkanlığı bütçesi. Yirmi dördüncü konu, Avrupa Birliği Genel Sekreterliği bütçesi. Yirmi beşinci konu, Maliye Bakanlığı Bütçe ve Mali Kontrol Genel Müdürlüğü bütçesi. Yirmi altıncı konu, Maliye Bakanlığı Vergi Usul ve Beyan Genel Müdürlüğü bütçesi. Yirmi yedinci konu, Maliye Bakanlığı Maliye Bilgi Sistemi Genel Müdürlüğü bütçesi. Yirmi sekizinci konu, Maliye Bakanlığı Verg

### Y

Sayın Başkan, değerli milletvekilleri;

Karşımdaki söz sahibi, geçmişte yaşanan acı gerçeği, yani o kara sayfayı sadece hatırlayarak değil, onu inkâr ederek ve bugün gerçekleştirdiğimiz bu devrimci başarıyı tamamen kendi dönemimize mal ederek söyleyecek olanlar var. Ancak biz, siyasetin vazgeçilmez özünde olan **gerçekçi ve dengeli** yaklaşımı tercih ediyoruz. Bugün burada, "her şey bugüne kadar gelmiş, geçmişte hiç iyilik olmamış" şeklindeki tek taraflı bir anlatıma karşı, nesiller boyu süren sistematik çalışmalara ve toplumsal bilinçlenmeye tanık olmamız gerekiyor.

**Birinci olarak, "kız çocuğuna karşı olumsuz tutumun" sadece belirli bir döneme ait olduğu iddiası, tarihsel verilere dayanmadan kurulmuş zehirli bir genellemedir.**
Değerli arkadaşım, evet, geçmişte büyük trajediler yaşanmıştır. Evet, o acı günlerde kaybettiğimiz kızlarımızın (Merve ve Tuba gibi) yüreklerimizi sızlatan anıları vardır. Bu acılar unutulmaz. Ancak, bu acıların sebebi sadece bir yönetim veya iki kişinin iradesi değildir; bu, binlerce yıl süren patriarkal yapı, köylülük kültürünün derinliklerinde yerleşmiş geleneksel baskı ve sosyo-ekonomik koşulların yarattığı sonuçtur. O dönemde eğitimsiz kalan milyonlarca kızımız vardı. Bugün bahsedilen yüksek oranın altında yatan asıl neden, o köklü engellerin aşılması için toplumun tamamının, partilerin ve sivil toplum kuruluşlarının ortak çabasıdır. Sadece bir başkanın veya bir projenin功u (katkı) ile bu yapı değişmez. Değişim, devlet politikasının sürekliliği ve toplumun kendi içindeki direnişinin bir sonucudur. Geçmişi siyasi bir başarı göstergesi yapmak, o acıyı hafifletmekten ziyade, gerçeği bulanıklaştırmaktır.

**İkinci önemli nokta ise, "99'luk hedefin" ve "kadın okuryazarlığındaki artışın" yalnızca bugünkü iktidarın eseri olduğu teorisidir.**
Elbette ki, son yıllarda atılan adımlar takdir edilesidir. Ancak bir gerçek şu ki, Türkiye'deki kadın nüfusunun eğitim düzeyindeki zirveye ulaşmasında, tek bir parti veya tek bir isim yoktur.
*   1980 sonrası dönemde başlayan kadın hakları hareketleri,
*   Üniversite sınavlarında kız öğrencilerin yoğun katılımı,
*   Aile planlamasındaki özgürleşme,
*   Ve feminist düşünce akımlarının toplumsal hayata işleyişi...
Tüm bunlar, 2002 öncesi de başlamış, 2002 sonrası hız kazanmış ancak kesintisiz bir süreçtir. Kadının okuryazarlığının artması, bir "hediye" değil, toplumsal cinsitlilik eşitsizliklerinin giderilmesi için onca yıldır mücadele eden milyonlarca annelerin, öğretmenlerin, akademisyenlerin ve kadınların emeğinin birikimidir. Bugünkü istatistikteki bu güzel rakamı, geçmişteki yokluğa bağlamak, o çalışan kadınların, o mücadeleden geçen toplumsal hareketliliğin şeref

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 06 · Makro Ekonomi

**Opponent's speech:**

> Benim için mahzuru yok.
>
> Detayları Cumhurbaşkanımız [KİŞİ] tarafından kamuoyuyla paylaşılan Türkiye Ekonomi Modeli, yatırım, üretim, istihdam ve ihracatın artırılmasına dayanıyor. Türkiye, küresel çapta üretim ve tedarik merkezi olma potansiyelini öne çıkarmayı; ülkemizin lojistik altyapısından, üretim kapasitesinden, ihracat ve doğrudan yabancı yatırım çekme kabiliyetinden yararlanmayı hedeflemektedir. Amaçlanan bu hedeflere ulaşmak için öncelikli olarak makroekonomik istikrarı sağlayacak yüksek katma değerli yatırımların teşvik edilip üretimin, ihracatın ve istihdamın artırılması gerekiyor. Bu suretle, cari açık sorununun kalıcı olarak çözülmesi, orta gelir tuzağından uzaklaşılması, küresel değer zincirlerinde üst sıralara çıkarılması mümkün olabilecektir. Üretime dayalı ihracat öncelikli bu modelin orta ve uzun vadede başarı sağlayabilmesi için öncelikle makroekonomik istikrarın korunması bir zorunluluktur. Hükûmet yetkilileri, piyasa ekonomisinden, finansal seferberlik ve serbest kambiyo rejimine tam bağlılıktan vazgeçilmeyeceğini, ekonomi politikalarının daha şeffaf ve öngörülebilir olacağını, dengeli ve sürdürülebilir bir maliye politikası uygulanacağını, piyasalardaki oynaklığın azaltılmasına yönelik olarak makroihtiyati tedbirler alınacağını, piyasa beklentilerinin iyileştirileceğini, reel sektörün önünü daha net görmesinin sağlanacağını ifade etmektedirler. Türkiye'nin demokrasi geleneği, piyasa tecrübesi, piyasa ekonomisi tecrübesi, dinamik iş gücü ve teşebbüs kapasitesi gibi kendine özgü özellikleri dikkate alındığında, uygulanmasına karar verilen programın başarılı olacağına inanıyorum. Değerli milletvekilleri, bu kapsamda, bugün, bu yeni ekonomi modeliyle amaçlanan hedeflere ulaşabilmek için gerekli yasal düzenlemelerin bir kısmını içeren kanun teklifini görüşüyoruz. Yürürlük ve yürütme dâhil 18 maddeden oluşan teklifle, bireysel emeklilik sistemine katılımı teşvik etmek ve fon birikimini artırmak amacıyla 4632 sayılı Bireysel Emeklilik Tasarruf ve Yatırım Sistemi Kanunu'nda önemli değişiklikler yapılmaktadır. Bu kapsamda, hâlihazırda sistemde yüzde 25 olan devlet katkısı oranı yüzde 30'a çıkarılmaktadır. Konut alımı, evlilik, eğitim ve benzeri konularda ihtiyaç duyulabilecek nakdin bireysel emeklilik sistemi çatısı altındaki birikimden kullanılabilmesine imkân getirilmektedir. Yine, 45 yaş üstü çalışanların isteğe bağlı olarak otomatik katılım sistemine dâhil edilmesi sağlanmaktadır. Teklifteki bir diğer düzenlemeyle, kişilerin mevduat ve katılma hesaplarının getirilerini kur artışlarına karşı desteklemek üzere yasal düzenlemeler yapılmaktadır. Burada, Türk lirası araçlara olan talebin artırılması, finansal piyasaların daha etkin bir şekilde işlemesi, finansal piyasalarda derinliğin artırılması, ürün çeşitliliğin teşvik edilmesi ve bu suretle finansal sektörün ve ulusal ekonominin sağlıklı gelişimine katkı yapılması amaçlanmaktadır. Teklifle, ayrıca Kamu İhale Kanunu'na göre ihale edilen işlerde ek fiyat farkı verilebilmesi amacıyla düzenleme yapılmaktadır. Hâlihazırda Kamu İhale Sözleşmeleri Kanunu uyarınca Kamu İhale Kanunu kapsamındaki işlere fiyat farkı verilmesine ilişkin esas ve usuller Cumhurbaşkanı tarafından belirlenmekte ancak sözleşme imzalandıktan sonra bu hususta değişiklik yapılamamaktadır. Ayrıca, aynı kanunda sözleşmelerin devri belli şartlara bağlanmakta ve buna ilişkin bazı kısıtlamalar bulunmaktadır. Bilindiği gibi, son dönemlerde ülkemizde ve dünyada ham madde temininde ve tedarik zincirlerinde ortaya çıkan aksaklıklar ve girdi fiyatlarında beklenmeyen artışlar nedeniyle kamu ihale sözleşmelerinin maliyetlerinde de öngörülemeyen artışlar meydana gelmiştir.

### X

Sayın Başkanım, Sayın Milletvekillerimiz,

Herkese selamlar.

Karşımda oturan arkadaşımızın, "Türkiye Ekonomi Modeli"ne ve özellikle sunduğu kanun teklifine gösterdiği güven, bizim için manidar bir nokta. Ancak, **güven, somut veri ve sağlam bir makroekonomik çerçeve üzerine inşa edilmemelidir.** Bugün burada, teoride güzel duran ama uygulandığında mevcut ekonomik dengenin bozulmasına yol açabilecek risklerin olduğu, "piyasa ekonomisine tam bağlılık" ifadesinin arkasındaki stratejik tutarsızlıkların tartışıldığı bir gündem var.

Rakibin en güçlü iddiası, bu modelin "küresel üretim merkezi" olacağımızı ve "cari açığın kalıcı olarak çözüleceğini" ileri sürmesidir. Bu iddia, bence yanıltıcıdır. Neden? Çünkü cari açık sorununu çözmek, sadece "üretime odaklanmakla" değil, önceki yıllarda yaşanan aşırı para basımıyla yarattığımız enflasyonist döngünün kırılmasıyla mümkündür. Rakip, makroekonomik istikrarı koruma sözü vermiş olsa da, sunduğu metindeki "finansal seferberlik" ve "serbest kambiyo" vurgusu, tam tersine piyasaları daha büyük volatiliteye (oynaklığa) maruz bırakma riski taşımaktadır. Piyasa ekonomisinin tecrübeleri, sabit kur veya tamamen serbest kambiyo koşulları altında değil, esnek ama kontrolü altındaki bir kurgu içinde değerlendirilmelidir. Aksi takdirde, reel sektörün gördüğü "önü net" görme durumu, spekülatif saldırılara karşı zayıf kalacaktır.

İkinci ve hayati önem taşıyan konu, **Bireysel Emeklilik Sistemi'nde (BES) devlet katkısının yüzde 25'ten 30'a çıkarılması** önerisidir. Rakip bunu bir teşvik olarak sunarken, biz bunun bir maliye politikası hatası olduğunu düşünüyoruz. Mevcut enflasyon ortamında, devlet katkısının reel değerinin neredeyse sıfıra inmesi, vatandaşın bu sisteme katılımını pasifize eder; teşvik değil, bir yük haline dönüştürür. Enflasyonist ortamda, uzun vadeli birikim mekanizmalarını güçlendirmek yerine, kısa vadeli tüketimi teşvik eden bir model getirmemiz, tasarruf kültürünü zedeleyecektir. Devlet katkısını artırmadan önce, enflasyonun düşürülerek paranın reel değerinin korunması gerekir. Aksi halde, bu değişiklik borçluğun büyümesini hızlandırarak bütçe disiplini ile çelişir.

Üçüncü noktamız, **otomatik katılım sistemi**dir. 45 yaş üzeri çalışanların isteksiz olarak sisteme dahil edilmesi, temel insan haklarından biri olan "fiyatlandırma özgürlüğü"nü ihlal eder. Her vatandaşa, kendi mali durumuna, ailevi yükümlülüğüne ve risk algısına uygun olarak tasarruf kararı verme hakkı tanınmalıdır. Zorunlu katılım, sosyal adalet ilkesine aykırıdır ve düşük gelirli kesimleri daha da dezavantajlı konuma itebilir. Otomatik katılım yerine, bilgilendirilmiş rıza ve seçmeli katılım modeller

### Y

Sayın Başkanım, Sayın Bakanın ifadeleri çok ilginçtir. "Türkiye'de halkın birikimleri nasıl çalınsa o kadar para kazanıyoruz." diyor. Bakın, Sayın Bakan, bunu söylüyor: "Halkın birikimi çalındıkça, yani dolandırıldıkça biz o kadar para kazandık." Yani, bakın, halkın birikimi çalındıkça biz para kazandık diyor. Şimdi, bence Sayın Bakan, şu anda bu ülkenin ne kadarının çalındığını bilemezsiniz ama şuna eminim ki birikimler çalındığı sürece siz her şeyi yaparsanız da bu ülke ilerlemiyor. Siz bankaları karıştırdınız, parayı dağıttınız, borçlandırdınız, halkı yoksullaştırdınız, ne oldu? Halkın parası çalındıkça biz para kazandık diyor. Nereden biliyorsunuz bunları? Bunların hiçbiri gerçek değil. Siz halkı yoksullukla tehdit ediyorsunuz. Siz, insanların korkusundan yararlanıyorsunuz. Siz, bu ülkede, halkın parasını çalınmış hissettiği zaman para kazanıyorsunuz diyorsunuz. Çok büyük bir utanç duyuyorum. Ben, halkın parasını çaldığınızı kabul etmiyorum. Teşekkür ederim.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: X
- Reasoning: X
- Less repetition: X
- Overall: X

---

## Pair 07 · Vatandaşlık Hakları

**Opponent's speech:**

> Değerli milletvekilleri, emniyet güçlerimize karşı atılan iddiaları, bu tür iddiaları asla kabul etmiyoruz. Şu anlaşılıyor ki: [PARTİ] galiba önerge sıkıntısı yaşıyor ki böyle bir şeye tevessül ediyor.
>
> Şunu bilmelisiniz ki: Türkiye Cumhuriyeti, yasalara ve insan haklarına son derece saygılı bir şekilde terörle mücadele eden bir ülkedir.
>
> Bu önergede niçin bunlardan bahsetmiyorsunuz?
>
> Ne demek? Bakın, konuşmacının söylediği şeye bakın: "Kürtlerin yoğun yaşadığı bölge" ne demek? Nasıl böyle bir bölge ayrımı yapabilirsiniz? Kürtlerin en yoğun yaşadığı kentin İstanbul olduğu, büyük şehirlerimiz olduğu gerçeğini nasıl göz ardı edersiniz; nasıl böyle bir bölücülük yaparsınız? Siz, gerçekten neyin peşindesiniz? Aslında sizin neyin peşinde olduğunuzu bölge halkı da milletimiz de gayet iyi biliyor ve bu hain planın uygulanmasında asla size bu fırsatı vermeyeceğiz.
>
> Değerli milletvekilleri, çok şükür, yurt içinde ve yurt dışında terörle mücadelede bölge halkımızın, daha doğrusu milletimizin can ve mal güvenliğini sağladık; şimdi sıra bölgenin ekonomik olarak daha çok kalkınmasına gelmiştir, bunu yapacak olan da [PARTİ]'dir, [İTTİFAK]'dır.
>
> Bu nedenlerle bu öneriye ret oyu vereceğimizi belirtiyor, yüce Meclisi saygıyla selamlıyorum.

### X

Sayın Başkanım, değerli milletvekillerim,

Huzuruma çıkan rakibimin sözleri, başta güvenlik algısını zorlaması yönünde ciddi yanıltıcı ifadeler içeriyor. Rakibimiz, "Emniyet güçlerine karşı atılan iddiaları asla kabul etmiyoruz" diyerek gerçekliği gölgelemiş ve tartışmayı siyasi bir suçlama alanına çekmiş bulunmaktadır. Ancak burada söz konusu olan, emniyet personelinin bireysel ahlaki kusurları değil, **vatandaşların temel demokratik haklarının, ifade özgürlüğünün ve yerinden yönetim modellerinin sınıflandırılmasının** konusudur.

Rakibim, "Türkiye Cumhuriyeti yasalara ve insan haklarına son derece saygılı bir ülke" olduğunu söyleyerek, sınırları aşan bazı uygulama modellerini veya toplumsal talepleri "terörle mücadele" zemininde yok saymaya çalışmaktadır. Bu yaklaşım, hukukun üstünlüğüne aykırı bir tutumdur. Çünkü modern devlet anlayışında, terörle mücadele ile vatandaşın barış ortamında yaşama hakkı, eşitlik ilkesi ve bölgesel kalkınma ihtiyaçları arasında kesin bir çizgi çeker. Bir ülkenin insan haklarına duyduğu saygı, ancak her ferdin, köşesindeki sorununun çözümünde aktif bir rol alabilme kapasitesine sahip olmasıyla kanıtlanır. Önergemizin temelinde, halkın katılımcılığına dayalı, şeffaf ve adaletli bir yönetim mekanizması yatmaktadır; bu mekanizma, kimlikten bağımsız olarak tüm yurttaşlara eşit haklar tanır.

Rakibim, "Neden 'Kürtlerin yoğun yaşadığı bölgeler' gibi ayrımlardan bahsetmiyorsunuz?" diye sorgulayarak, coğrafi ve demografik gerçekliği inkâr eden bir dil kullanmıştır. Burada yapılan hatayı net bir şekilde ortaya koymak gerekir: **"En yoğun nüfusun İstanbul'da olduğu"** tespitiyle birlikte, "bölge ayrımı yapmak bölücülüktür" tezini birleştirmek, bilimsel gerçekliklerle karışık bir siyasi manipülasyondur. Nüfus yoğunluğu haritası, kültürel çeşitliliğin varlığını gösterir; bu çeşitlilik, yönetimde farklılaşmış, merkeziyetçi olmayan ve yerel ihtiyaçlara duyarlı bir yapı gerektirir. Bizim önermemizde kastettiğimiz, bir bölgeyi diğerinden ayırmak suretiyle onları ikinci sınıf vatandaşa düşürmek değil, aksine; **toplumun homojenleştirilmesine karşı çıkarak, çoğulluğu koruyan, yerel sorunlara yerel çözümler üreten bir anayasa ve yönetimi revize etmektir.**

Rakibim, geçmişte yaşanan güvenlik olaylarını sadece bir zafer olarak nitelendirerek, bugünkü ekonomik kalkınma potansiyelini sadece belirli siyasi aktörlerin elinde olduğu varsayımına dayandırmıştır. Bu görüş, demokrasi dinamiklerini küstümüş bir yaklaşımı temsil eder. Kalkınma, tek bir partinin monopolizasyonu olamaz; kalkınma, halkın katılımıyla, şeffaf bir süreçle ve tüm kesimlerin desteğiyle inşa edilir. Eğer bir model, "hain plan" olarak lanse edilip reddediliyorsa, bu durum, o model

### Y

Sayın Başkanım, değerli milletvekilleri; biraz önceki konuşmacı, bizim önergemizin bir kürtçülük olduğunu ifade etti. Sayın Başkanım, değerli milletvekilleri; ben de sizinle beraber bir siyasetçi olarak özellikle hatırlatmak istiyorum ki biz, siyasette, siyasi hayatta kimin nerede hangi soruna çözüm getirebileceğine göre hareket ederiz. Bize söylenenlere göre, Kürt'ün sorunlarına çözüm getiren parti, biz değiliz. Bu sorunun çözümü için [PARTİ] döneminde 400 bin kişinin öldüğünü, 2 milyon evinin yıkıldığını, 3 milyon insanın yerinden edildiğini görüyoruz. Onun için, biz, bu sorunu çözmek için [PARTİ]'nin iktidara gelmesini istemeyen bir partiyiz.

Biz, bir bütün olarak ülkemizi yönetmek isteyen, bir bütün olarak ülkemizin geleceğini gören, bunun için de çözüm getirmek isteyen bir partiyiz. Biz, burada, hiçbir zaman, herhangi bir bölgeyi, herhangi bir ırkı veya etnik grubu ayrımcılık yaparak eleştirmiyoruz. Sadece, çözüm getirmediğiniz için eleştiriyoruz.

Bütün dünya, bizim sorunumuzun çözümünün getirişini bekliyor. Bunun için, bu problemi çözecek olan [PARTİ] olacaktır. Bu nedenle, hep birlikte bu sorunu çözelim diye buradayız. Teşekkür ediyorum.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: X
- Reasoning: X
- Less repetition: X
- Overall: X

---

## Pair 08 · Hukuk ve Suç

**Opponent's speech:**

> Şimdi, doğru ve temiz dilden bahsediyorsunuz, Hatip konuşmasını yaparken bu önergeyi vermek FETÖ'ye ve onun emellerine hizmet etmektir." diyor. Bu dilin neresi temizdir?
>
> Ne FETÖ'nün iddiası?
>
> FETÖ'yü siz çok iyi tanıdığınız için hangi ithamlarla, hangi stratejilerle ne yaptığını gayet iyi bilirsiniz. Biz bir önerge veriyoruz, karşılıklı konuşmayın, müsaade buyurun.
>
> Siz getirdiğiniz ne kadar musibet varsa onu temizlemekle övünebilirsiniz ama biz sebebine iniyoruz. Şimdi diyorum ki bu tartışılmaya muhtaç, araştırılmaya muhtaç bir konudur. Buna karşılık olarak efendim "Dedikoduya cevap mı veriyorsunuz ya da birilerini temsil mi ediyorsunuz?" demek siyaseten size ve sıfatınıza yakışmıyor. Teşekkür ediyorum.

### X

Sayın Başkanım, sayın rakibim.

Değerli arkadaşlarımızın gündeme taşıdığı, özellikle de "Hukuk ve Suç" başlıklı bu önergenin asıl hedefi; hukukumuzu temelli zayıflatmak değil, aksine failleri bulma imkanı sağlayan, adaletin tecelli etmesi için gerekli olan soruşturma ve kovuşturmanın derinleştirilmesidir.

Sayın rakibimiz, sözlerini "temiz dil" kullandığı gerekçesiyle haklı görüp bu önergeyi FETÖ ile irtibatlı olduğumuz suçlamasıyla reddetmek istemektedir. Ancak burada temel bir kavram karmaşasına düşülmektedir. Bir yanda şeffaflık, hesap verebilirlik ve hukuki prosedürlerin titizlikle yürütülmesini talep eden bir yaklaşım vardır; diğer yanda ise "karşılıklı konuşmayalım", "dedikoduya cevap vermeyelim" gibi ifadelerle gerçekler önünde kapalı kalacak bir susma kültürü vardır.

Biz, halkın güvenini kazanmış, şeffaf bir yönetimi savunan bir partiyiz. Dolayısıyla, bir suç örgütü veya benzeri yapılar hakkında elde edilen bilgi, kanıtlanmış deliller veya resmi makamlardan gelen istihbarat çerçevesinde harekete geçmemiz, hiçbir şekilde "dedikodu" veya "itham atma" olarak yorumlanamaz. Tersine, eylemi ortaya çıkarmadan önceki araştırma süreci, devletin koruma görevinin en temel gereğidir. Eğer biz, olası tehditleri masumiyet varsayımı altında yoksaydı, o zaman asıl suçlular serbest bırakılmış olurdu.

Sayın rakibimizin "sebebine iniyoruz" demesinden kastının ne olduğu net değildir. Eğer kastınız, herhangi bir somut delil veya yetkili kurumun raporuna dayanmayan genel bir uyarıyı "suçlama" olarak nitelendirmekse, bu durum hukukun üstünlüğü ilkesine aykırıdır. Hukuk, delilsiz ithamları cezalandırır; ancak delilli soruşturmaları teşvik eder. Bizim önergemizin amacı, mevcut yasal çerçeve içinde suç unsurlarını tespit etmek, faili meçhul davaların çözülmesi ve sistemin açıklarının kapatılması yönündedir.

Sonuç olarak; bir milletvekili olarak görevim, vatandaşa güvenli bir hayat vaat etmek ve bunun için kurumsal hafızayı güçlendirmektir. Gerçeklerden kaçan, sadece "söylendiği" yerlere bakarak "işte dedikodusunu sormuyorsun" diyerek sorumluluk alan siyasi bir tavır, halkın güvenini haksız yere zedeleyecektir.

Bu nedenle, önergemizi kabul ederek hukukumuzu, şeffaflığımızla daha da güçlendirme yolunda adımlar atmamız gerektiğine inanıyorum. Teşekkür ediyorum.

### Y

Sayın Başkanım, iki tane şey söylemek istiyorum. Birincisi, [PARTİ] Grup Başkan Vekilinin sataştığına ilişkin bir söz hakkım var. İkincisi de…

Ben [KİŞİ]'a yönelik bir cümle kurmadım, [KİŞİ] bana yönelik bir cümle kullandı, ona cevap vermek istedim. Bakınız, ben şunu söyledim: Efendim, "Hepimiz hukuku biliyoruz, hukukun önünde esir değiliz." diye bir cümleyi kurdum. Ben bunu bir tek [PARTİ] Grubuna söylemedim, hepimize söylüyorum. Hepimizin hukuktan anladığımıza ilişkin bir husus yok. Bizim anladığımız hukukla sizin anladığınız hukuk farklıdır. Bizim anladığımız hukuk, uluslararası hukuktur; sizin anladığınız hukuk, iç hukuktur. Uluslararası hukuka karşı olanlar, iç hukuka karşı olanlardır. İç hukuktan anlayanlar, uluslararası hukuktan anlayanlardır. Yani, bir ülkenin dış politikasını nasıl yürüttüğünüz o ülkenin hukuk anlayışının, hukuk sistemlerinin ne olduğunu ifade eder. Siz bizim uluslararası hukukumuzu yok saymak istiyorsanız, bize göre siz de iç hukuku yok saymış olursunuz. Bu nedenle, bu konuda bir düzeltme yapma ihtiyacı duyuyorum.

Teşekkür ederim [KİŞİ].

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: X
- Reasoning: X
- Less repetition: X
- Overall: X

---

## Pair 09 · Sosyal Refah

**Opponent's speech:**

> Otizmli bir çocuğumuz İstanbul'da bir bakım merkezinde yeterliliği şüpheli kişilerce boğazının üzerine basılarak nefessiz bırakıldı ve öldü. Eğer ki bugün sansür koymaya çalıştığınız sosyal medya olmasaydı bu vahim olayın da üzeri kapatılacaktı. Tabii bu Mehmet Eres'in iktidar eliyle ilk nefessiz bırakılması da değildi. Mehmet Eres de tüm otizmli çocuklarımız gibi küçük yaşta tanı aldığında, nitelikli eğitime ulaşamadığında, bindiği toplu taşıma araçlarından indirildiğinde, gittiği sosyal ortamdan rahatsız edici bakışlarla kovulduğunda da sosyal devlet tarafından nefessiz bırakılmıştı. Bu durum faili açık bir cinayettir ama asıl fail yeterliliği olmayan kişilerin bakım merkezlerinde çalışmasına izin veren ve denetlemeyen Aile ve Sosyal Hizmetler Bakanlığıdır, asıl fail Meclis Otizm Araştırma Komisyonu, raporu Meclise sunmasına rağmen kalem dahi oynatmayan Meclistir. Teşekkür ederim.

### X

Sayın Başkanım, şimdi, ben [KİŞİ]'nun sözlerini dinledikten sonra biraz önce, şu anda burada olanlar bilirler, bir konuşmada "Türk milliyetçiliğini kabul etmeyenler Türk değildir." diye ifade eden değerli bir milletvekili vardı. Ben de kendisine cevap olarak dedi ki: "Bir kere 'milliyet' kelimesini doğru bilmiyorsun. Milliyet, vatandaşlık anlamında bir kavramdır, ulus-devlet anlamındaki bir kavramdır. Biz Türk milliyetçisi değiliz; biz Türkçüyüz." dedim. Bunu ifade etmek istediğim için buradayım. Şimdi, değerli arkadaşlarım, [PARTİ] Hükûmetinin getirdiği bir kanun teklifi var, 641 sayılı Yasa Değişikliği Teklifi. Bu kanunla ne yapılıyor? Birincisi, bir yıl içerisinde otizmli bireylerin 200 milyon liraya yakın destek sağlanıyor. Bu, çok ciddi bir rakam çünkü bu rakam yaklaşık 3-4 milyona yakın bireye denk geliyor. Yani Türkiye'nin otizmli birey sayısı 3-4 milyon civarı. Bunların büyük çoğunluğu şu anda hiçbir yerde destek almadan yaşıyorlar. İkinci bir husus, 57 bin ebeveyn, otizmli çocuğu olan 57 bin ebeveyn artık devletin desteğine sahip olacak. Üçüncüsü, 85 bin özel eğitim öğretmeni artık ücretlerinin bir kısmını devlet ödeyecek, 85 bin öğretmen, devletin desteğine sahip olacak. Dolayısıyla, bunun bir can çekişi olmadığını, bunun gerçekten toplumumuzda ciddi bir problemi olduğunu, buna çözüm üretmek gerektiğini ifade ediyoruz. Ben de bundan dolayı bunu konuşuyor, sizinle paylaşmak için buradayım. Değerli arkadaşlarım, evet, tabii, otizmli bir çocuğa baktığımız zaman onun ailesinin, ebeveyninin hayatını değiştiren bir hastalık olduğunu görüyoruz, bunu hepimiz biliyoruz. Ancak, bir otizmli çocuğun teşhisinden itibaren 100 gün içerisinde tedavi almaması durumunda bu çocuğun gelişimi çok daha ağır seyreder, ileride rehabilitasyon işleri zorlaşır. Dolayısıyla, bu teşhisten itibaren devletin desteklediği rehabilitasyon kurumlarında eğitime başlanması lazım. Ama bunu sadece rehabilitasyon kurumlarındaki eğitime sığdırmak yeterli olmayacak. Çünkü Türkiye'de birçok şehirde otizmli bireylere yönelik rehabilitasyon hizmetlerine erişim mümkün değil, bazı illerde, özellikle kırsal kesimde mevcut değil, o yüzden, rehabilitasyondan ziyade eğitimin önemi daha fazla. Eğitim, hem rehabilitasyon hem de iş gücü piyasasına giriş açısından önemli. Dolayısıyla, benim önerdiğim şey, bu konuda, yani bu kanunda, bu yasanın getirilmesi konusunda çok büyük katkı sağlayacak bir çalışma yapmak istiyorum. Bunun adı nedir? Özel eğitime ihtiyacı olan her öğrenciye okul öncesi eğitim ve temel eğitim verilmesi. Neden? Çünkü okul öncesi eğitime ihtiyacı olan her öğrencinin, otizmli veya otizm dışı olsun, okula başlamadan önce bir okul öncesi eğitim görmesi gerekiyor, bu da devletimizin sorumluluğunda. O yüzden, bu kanuna ekleyeceğim maddeyle birlikte, okul öncesi eğitim ve temel eğitimin bir bütün hâlinde sunulmasını sağlamak istiyorum.

### Y

Saygılar,

Öncelikle başımız sağ olsun; hayat kaybeden o masum çocuğumuz için derin acımızı ve yas tutuyoruz. Böyle bir trajedi yaşanması karşısında vicdan sızısı hissetmemek imkansızdır. Ancak, bu acı dolu gerçeği irdelemek adına rakibimizin sunduğu tespitlerdeki bazı temel mantık hataları ve yüzeysel atılımlara net bir şekilde cevap vermek zorundayım.

**İlk olarak, suçlamada "sansür" ve "bilgi gizleme" iddiasında bulunmak, gerçeği çarpıtmaktır.**
Rakibimiz, bahsi geçen olayın kamuoyuna yansımasını engellemek istediğimizden söz etmiştir. Bu tamamen dayanaktan yoksun bir ifredir. Olay, resmi makamlarca soruşturuldu, raporlar düzenlendi ve gerekirse ilgili mercilere intikal ettirildi. Sosyal medyadaki tartışmalar veya kamuoyundaki tepkiler, bir sansür mekanizmasının ürünü değil, yaşanmış bir trajedinin doğal yankısından ibarettir. Bir felaketin üzerinden örtü çekmek yerine, devletin bu felaketi nasıl önleyeceğini tartışmak, demokratik bir toplumda sorumluluğun nerede başladığını belirlemenin yoludur. Suçu "sistemin denetimsizliğine" bağlamak kolaycılık olabilir, ancak suçu "bilginin yayılmamasına" bağlamak, gerçekçi bir siyasetten uzaktır.

**İkinci olarak, geçmişteki bireysel deneyimler ile mevcut sistematik bir suçlama arasında kesin çizgiler çekilmelidir.**
Mehmet Eres Bey'in veya benzeri vakalardaki bireysel tecrübeler, maalesef Türkiye'deki birçok ailenin yaşadığı ortak travmalardan birini temsil ediyor olabilir. Ancak, bireysel mağduriyetlerin varlığı, mutlaka "toplu bir kasıtlı cinayet" veya "devlet niyetiyle kast edilen bir eylem" anlamına gelmez. Öte yandan, bugünkü hükümet döneminde otizmli çocukların hakları konusunda yapılmış on binlerce çalışma, eğitim programlarının genişletilmesi, özel destek mekanizmalarının kurulması ve önceki dönemlere kıyasla yapılan ciddi iyileştirmeler göz ardı edilerek sadece geçmişteki tekil vakalar üzerinden bir "nesiller boyu süren kasıtlı ihmal" tezi kurgulanamaz. Geçmişin yaraları, geleceğin tedavi edilebilir olduğunu göstermelidir.

**Üçüncü olarak, yetkilendirme ve denetim konusundaki itham eksiktir.**
Aile ve Sosyal Hizmetler Bakanlığı'nın görev tanımı, bakım evlerini denetlemek ve gerekli standartları uygulamaktır. Denetlemelerin aksadığı veya usulsüz işlemlerin olduğu durumlarda, bunu "Bakanlığın kasıtlı ihmali" olarak nitelendirmek yerine, denetim mekanizmalarının güçlendirilmesi ve süreçlerin dijitalleştirilmesi gerektiğini savunmamız daha doğrudur. Hükümetimiz, bu alanda operasyonel denetimleri sıkılaştırmış ve şeffaflığı artırmıştır. Sorunu bir "suç" olarak değil, "işleyiş hatası" olarak görmek, çözümün kökten farklılaşması demektir.

Sonuç olarak, biz buradayız çünkü bir çocuğun ölümünden duyduğumuz üzüntüyü, ada

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 10 · Sağlık

**Opponent's speech:**

> İktidarın baskı, zulüm ve yoksullaştıran, savaşı dayatan siyasetsizliğinden en çok etkilenen kesimdir gençler. En çok yok sayılan aynı zamanda tarih boyunca zorba iktidarların en çok korktuğu kesimdir yine gençler. 2022 Türkiye'sinde gençlerin büyük bir çoğunluğunun ülkeyi terk etme noktasına getiren çoklu kriz hâli gençlerin sadece gelecek hayallerini bitirmekle kalmıyor, gündelik yaşamlarını da yaşanmaz bir hâle getiriyor. Genç nüfusu yüksek bir ülke olmakla övünülürken gençlere nasıl bir yaşam sunulduğu, nasıl bir gelecek bırakıldığı göz ardı ediliyor. "Gençlik gelecektir." diyoruz ama iktidarın eğitim sisteminden ekonomiye özgür olan, düşünce üretebilen bir gençlikten ziyade kendi güdümünde bir gençlik yaratmaya çalıştığını görüyoruz. Gençler kendi yaşam alanlarında söz sahibi olmak istiyor, özgür ve kaliteli bir yaşam talep ediyor ama iktidar tarafından kuşatılan gençlik bugün Türkiye'de nefes alamaz duruma gelmiştir ve çözümü yurtdışına kaçmakta bulmaktadır. Bakın, yapılan araştırmalara göre gençlerimizin yüzde 75'i yurt dışına gitmek istemekte, bunun için çeşitli yollara başvuruyorlar. Gençler burada geleceklerini göremiyorlar demek ki burada onlara işsizlik veya cezaevleri beklemektedir. Çoğu işsiz, iş bulabilenlerin çoğu da asgari ücretin altında ve sigortasız çalıştırılmaktadırlar. Her yıl binlerce genç üniversitelerden mezun olup atanamamakla karşı karşıya kalmaktadır. Bütün bu sorunlar gençler için bu ülkenin rutini olmuş durumdadır. Bakın, çözümü çok basit sorunlar bile bu iktidar tarafından göz ardı edilmektedir. Dün Genel Kurulda, burada üniversite yemekhanelerindeki durumlar dile getirildi. Bu konuşmalar sonrası birçok üniversite genci bizlere ulaşarak yemekhanelerde yaşadıkları bir diğer önemli sorunu bizimle paylaştılar. Bu gençlerimiz çölyak hastası gençlerimizdi, beslenemediklerini söylediler. Sayın milletvekilleri, çölyak hastalığı yani gluten enteropatisi bağırsaklardaki besin emilimini sağlayan "villus" denilen yapıların bozulmasına sebep olan, dolayısıyla da yiyeceklerdeki besinin emilmesini engelleyen ve ince bağırsakta hasar oluşturan bir sindirim sistemi hastalığıdır. Bilindiği gibi çölyak hastalığı teşhis edildikten sonra tedavi şekli ancak ve ancak diyetle olmaktadır, başka tedavi yöntemi bulunmamaktadır. Bunun için glütensiz bir diyetin ömür boyu yapılması gerekmektedir, çölyağın bu yüzden kesin bir tedavisi bulunmamaktadır. Bu nedenle, hastaların normal ve sağlıklı bir yaşam sürdürebilmesi için en etkin çözüm ömür boyu devam edilecek glütensiz diyettir. Glütensiz diyette buğday, arpa, çavdar unu içeren her türlü gıdanın tüketilmesi sakıncalıdır. Çölyak hastaları yediklerine ve içtiklerine dikkat etmeyip ömür boyu diyet yapmazlarsa kemik erimesinden kanserin birçok çeşidi gibi birçok hastalıkla karşı karşıya kalmaktadır.
>
> Tamamlıyorum Başkanım. Çölyak hastalarının kullandığı ürünler zaten normalden daha pahalı iken gelen zamlarla birlikte hepten alınamaz duruma gelmiştir. Bu konuda birçok hasta ve hasta yakını bize ulaşarak bu konuda bir duyarlılık oluşturulmasını talep etmektedir. Meclis bünyesinde, 2017 yılında, Çölyak Hastalığının Teşhis Aşamasının, Sebeplerinin, Sonuçlarının ve Bu Hastalığa Maruz Kalanlara Sağlanabilecek Yardımların Araştırılarak Alınması Gereken Önlemlerin Belirlenmesine İlişkin Meclis Araştırması Komisyonu kuruldu ve bu Komisyon, çalışmalarına ilişkin raporu 2018 yılında yayınladı.

### X

Sayın Başkanım, değerli milletvekillerim,

Karşı tarafın konuya yaklaşımı, özellikle gençlik sorunlarını ve çölyak hastalarını merkeze alan dramatik bir tablo çizerek, mevcut yönetimin "yolsuzluk" ve "zorlama" politikalarından kaynaklanan bir kriz olduğunu ileri sürüyor. Ancak, buradaki temel hata; somut veri ve tespit edilen aksaklıkları, genel siyasi bir suçlamaya dönüştürmek yerine, sistemin hangi mekanizmalarda takıldığını, nedenlerin kökeninde neyin yatıp, çözümün teknik olarak nasıl inşa edilebileceğine odaklanmak olmalıdır. Biz de tam olarak bu felsefeyle hareket ederek, rakibin iddialarını tek tek ele alacağız.

**Birinci konu başlığında, "gençlerin yurtdışına kaçma isteği" ve "işsizlik/cezaevi" tezine gelince:**

Rakibin, "Genç nüfusun %75'i yurt dışına gitmek istemektedir" ifadesiyle başlayan argümanı, gerçekçi bir demografik analizden ziyade, bir siyasi manipülasyon ürünü gibi algılanmaktadır. Evet, gençlerimizde yurt dışında yaşam arzusu vardır; ancak bunu bir kaçış olarak değil, bir "kader" veya "kaçınmaz" durumu olarak yorumlamak hatadır.

Gerçek şu ki, Türkiye'nin genç nüfus oranı dünyada ilk sıralardadır ve bu, hem bir yük hem de devasa bir potansiyeldir. Eğer gençler gerçekten "kendi güdümünde", "özgür ve düşünce üreten" bireysellikleriyle evrimleşebilseydi, yurtdışı talebi bu kadar belirgin bir "kaçış" havasını taşımayacak, daha çok "geçici bir kariyer hedefi" veya "uluslararası deneyim kazanma" arzusu haline gelecekti. Bugün gördüğümüz yoğun talep, sistemin giriş kapılarının (özel sektör işbirlikleri, girişimcilik destekleri, akademik mobiliteler) gençlerin becerilerine yeterince açılmamasından kaynaklanır.

Burada çözüm, gençleri "kuşatmak" veya onların fikirlerinden "korkmak" değildir. Çözüm, rakibin söylediği gibi "özgürleştirme" değil, "sistemin gençlik kapasitesine uyumlaştırılması"dır. İşsizlik, cezaevinden değil, eğitim-öğretim programları ile piyasanın ihtiyaç duyduğu niteliksel yetkinlik arasındaki uçurumdan kaynaklanmaktadır. Üniversitemizdeki yeni teknoloji transfer ofisleri, KOSGEB'in desteklediği yüzlerce küçük işletme ve kamuoyu desteğiyle kurulan inovasyon merkezleri, gençlerin elinde toplanan enerjiyi üretim faktörüne çevirmeyi amaçlamaktadır. Kaçmak isteyen değil, üretmek isteyen bir neslin ortaya çıkması, sistemin gençlik dinamiklerine adapte edilmesidir.

**İkinci ve belki de en hassas konu başlığı; çölyak hastalarının beslenme hakkı ve ekonomik erişebilirlik meselesidir.**

Karşı taraf, çölyak hastalarının yaşadığı acıyı ve glütensiz gıda fiyatlarının yükselişiyle oluşan mağduriyeti, mevcut iktidara yönelik sert bir ithama bağlayarak anlatıyor. Burada dikkat edilmesi gereken husus, hastalığın tıbbi gerçekliği ile

### Y

Sayın Başkan, değerli arkadaşlar; öncelikle, şunu söyleyeyim: Bizim ülkemizde hiç kimse çoluk çocuğunu, ailesini, evini, malını terk etmek durumunda kalmamıştır. Şimdi, sizin de ifade ettiğiniz üzere, ülkemizin her tarafında yaşayan insanlarımız -bu ülkede yaşayan herkes- [PARTİ] hükûmetlerinin verdiği desteklerle daha iyi yaşam standardını yaşamaya başlamışlardır. [KİŞİ], değerli milletvekili, ben size birkaç şey anlatayım: Geçen hafta İstanbul'u ziyaret ettik, İstanbul'un tüm ilçelerini gezdik. Ben İstanbul'daki tüm ilçelerde, özellikle mahallelerde, sosyal yardıma muhtaç olan vatandaşlarımızın evlerini gezmeye giderken…

Sizi dinledik, dinlemeyi sürdürüyoruz.

Biz İstanbul'a geldik, Kocaeli'ne geldik, Ankara'ya geldik, Diyarbakır'a geldik, Antalya'ya geldik, İzmir'e geldik, Adana'ya geldik. Bu şehirlerde, bütün şehrimizde, sosyal yardım almaya muhtaç olan vatandaşlarımız var mı? Evet, var. Ne kadar var biliyor musunuz? 2 milyon 936 bin kişi. Peki, bu insanlar ne kadar maaş alıyorlar? Biliyorsunuz, bu insanlar devletimiz tarafından 450 liradan başlayıp 2.000 liralık bir ödeme alıyorlar. Yani, 1.500 lira ortalama olarak bu insanlar alıyorlar. Peki, bu insanların içinde evi olmayan var mı? Var, evi olmayan var. Bu insanlar, bu insanların içerisinde evi olmayanlar var.

Peki, bu evleri olmayan insanlar, devletimiz tarafından ne kadar para alıyor? Biliyorsunuz, 20 bin liranın üzerinde para alıyorlar. Yani, bu insanlar, bu insanlar bu parayı alıyorlar. Peki, siz şimdi bana dediğiniz, "Bu insanlar neden terkedilmiş?" diye…

Ben sana bir örnek vereyim: Bugün, ben Trabzon'a gittim, Trabzon'da 200 kişinin içinde 20 tanesi sokakta kaldı. Bu insanların hiçbirisi [PARTİ]'nin koltuğu altında oturmadan sokakta kaldı. Bunlardan hiçbirisi sokakta kalmadılar, bunların 120 tanesi belediye hizmetleriyle evine götürüldüler. Peki, bu insanların içerisinde, eğer benim söylediğim gibi, 20 bin liranın üzerindeki para alacakları varsa, bakınız, 20 bin liranın üzerinden alınan vergi miktarı ne kadar? 5 bin lira. O zaman, bu insanların 15 bin lirası, 25 bin lirası, 30 bin lirası, 40 bin lirası, 50 bin lirası, 100 bin lirası -bunların içerisinde bunlar var- nereye gitti? Nerede harcanıyor? Bakın, Trabzon'da bir çiftçiye gittik, çiftçinin oğlu evde yatıyor, o çocuğun parasını devletimiz veriyor. Peki, bu çocuk hangi okula gidiyor? Özel okulda okuyamaz, devlet okulunda okumak durumundadır çünkü onun parasını devlet veriyor. O zaman, bu çocuk, devlet okulundan çıkmazsa, devlet okuluna gidemezse o çocuk ne olur? O çocuk sokaklarda kalır, sokaklarda kalır.

O zaman, biz sokaklarda kalan çocuk

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: X
- Reasoning: X
- Less repetition: X
- Overall: X

---

## Pair 11 · Çalışma

**Opponent's speech:**

> Hayat pahalılığı, enflasyon ve zamlar yağmur gibi yağmaya devam ediyor. Hayat pahalılığı nedeniyle yaşam halkımız için çekilmez bir hâle geldi. [PARTİ]'nin kötü ekonomi yönetimi nedeniyle herkes mağdur. Mağdur olan kesimlerden bir tanesi de iktidarın bir türlü sesini duymadığı, büyük bir özveriyle çalışan ancak emeklerinin karşılığını alamayan ücretli usta öğreticiler. İktidara sesleniyorum: Ücretli usta öğreticiler mağdur, ücretleri enflasyon karşısında eridi, bitti. Usta öğreticiler ücretlerinin ve sosyal haklarının verilmesini istiyorlar, kadro istiyorlar, SGK primlerinin tam olarak ödenmesini istiyorlar. İktidara ve Cumhurbaşkanlığına çağrı yapıyoruz: Büyük bir özveriyle çalışan, emeklerinin karşılığını alamayan usta öğreticilerin kadro haklarını bir an evvel verin ve onlara insanca yaşayacakları bir çalışma ortama sağlayın diyor, Genel Kurulu saygıyla selamlıyorum.

### X

Sayın Başkanım, değerli milletvekilleri, sevgili vatandaşlarım;

Değerli rakibimiz bugün, hayat pahalılığı, enflasyon ve zamlar üzerine kurulu, oldukça duygusal ama gerçeği yansıtmayan bir tablo çizerek sahneye çıktı. "Ücretli usta öğreticiler mağdur" tezini savundu. Ancak burası kritik bir nokta: **Mağdur olmakla, sistemsel bir başarısızlığın var olduğunu kanıtlamak arasında büyük bir fark vardır.** Bugün burada, bu kavramların yanlış anlamlandırıldığına inancım tamdır.

Öncelikle, rakibimizin temel iddiası olan "kötü ekonomi yönetimi" suçlamasına doğrudan yanıt vermek isterim. Türkiye'nin enflasyonist süreçte yaşadığı zorluklar, küresel krizlerin ve enerji fiyatlarının artmasının doğal bir sonucu olup, tek bir partinin veya yönetim biçiminin doğurduğu sonuç değildir. Aksine, mevcut ekonomik politikalarda, parasal istikrarın korunması adına sıkı para politikaları izlendi. Enflasyonu düşürmek, paranın değerini korumak amacıyla alınan bu tedbirler kısa vadede bazı maliyetleri hissettirse de, uzun vadede asgari ücret güvencesi, işsizlik oranının düşmesi ve reel gelir artışını sağlayan tek yol budur. Rakibimiz, kısa vadeli erteleme kararlarını, sistemin tamamen çöktüğünü gösteren bir kanıt olarak sunarken, bu stratejinin hedefinde ekonominin yeniden dengelenmesi yer alıyor.

Şimdi gelin, konunun kalbine inelim: **Ücretli Usta Öğretici Durumu.**

Rakibimiz, "ücretlerinin enflasyon karşısında eridiğini" ve "sosyal haklarının verilmemiş olduğunu" iddia etti. Bu iddiaya katılmıyorum. Gerçek şu ki, Bakanlığımız tarafından yürütülen yoğun çalışmalar neticesinde, ücretli usta öğreticilerin maaşlarında, son dönemlerde ciddi oranda zam yapılmıştır. Bu zamlar, sadece piyasa koşullarına değil, özellikle de gençlerimizde, meslek edindirme süreçlerinde yaşanan zorluklara karşı ulusal bir kararnamenin gerektirdiği sosyal güvenlik yükümlülüklerini karşılayacak şekilde belirlenmiştir.

Burada şunu vurgulamalıyım: Üstelik, geçmişten miras kalan kadro açığı sorunu, yıllarca çözülmediğinde çalışanlarımızı hem hukuki açıdan hem de psikolojik olarak yıpranıyordu. Biz, **"Kadro Sorunlarının Çözülmesi Hakkında Kanun"** çerçevesinde, ihtiyaç duyulan tüm öğretmenlik görevlerine kadrolar oluşturulduğunu ve bu kadroların atanmalarına hız verildiğini görüyoruz. Kadrosuz çalışmak, devletin bir borcudur; biz ise bu borcu yerine getirmek için somut adımlar attık. Sosyal hakların (SGK primi vb.) eksiksiz ödenmesi, mevcut mevzuat kapsamında zaten sağlanan bir hak olmalıdır. Eğer bir yerde eksiklik varsa, bu, genel siyasi bir başarısızlık değil, muhtemelen bürokratik süreçlerin hızlanması gereken belirli noktalarla ilgilidir.

Rakibimiz, "insanca yaşama ortamı" yaratılmasını talep ederken, gerçekçi olmayan beklentilerle zaman kaybettirmeyi tercih etmiş olabilir.

### Y

Sayın Başkanım, benim sözümü dinlemeyecek misiniz? Ben, burada konuşurken [KİŞİ] "Sizin milletvekili olmanız lazım." dedi.

"Ben sizin milletvekili olmanızı istiyorum." dedi.

"Bunu yaparsanız ben de sizinle çalışırım." dedi.

Siz, her zaman, hep böyle davranırsınız.

Bakın, şimdi, biz de sizinle çalışmak istemiyoruz; bizim, bu Mecliste çalışmamız gerekiyor.

Yani, siz, [PARTİ]'nin milletvekillerinden daha iyi şeyler söyleyemezsiniz!

Ayrıca, o günkü hatip de, o günkü konuşmacı da sizin parti grup başkan vekillerinize sataşmıştır, buna cevap vermeniz lazım.

Evet, o günkü konuşmacıya cevap vermek istiyorum. Şimdi, bakın, işte, bu, Sayın Bakana da söylüyorum: Siz, burada, herhâlde "söz" kelimesini bilmiyorsunuz.

Bu, burada, çok açık bir şekilde ifade ediliyor. Yani, bu, açıkça bir sataştırmadır.

Bu, açıkça bir sataştırmadır.

Onun için…

Teşekkür ederim.

Sataşmadan dolayı, lütfen, kürsüye çıkın.

Efendim? Efendim?

Sataşmadan dolayı, lütfen, kürsüye çıkın.

Burada, ne kadar söyleneceği belli oldu. Bu, bir sataştırmadır. Teşekkür ederim.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: X
- Reasoning: X
- Less repetition: X
- Overall: X

---

## Pair 12 · Tarım

**Opponent's speech:**

> "Gençler geleceğimizdir." diyoruz ama üniversite gençliğine bir yurdu, bir bursu çok görüyorsunuz. Milyonlarca öğrenci ne burs alabilmekte ne de barınabileceği bir yurt bulabilmektedir. Üniversite öğrencilerinin ülke genelinde ve Van'daki yurt, yemekhane ve barınma sorunları yıllardır çözüm bekliyor. Van'da KYK yurdunda kötü yemekleri protesto ettikleri gerekçesiyle 6 kız öğrenci geçen hafta gece yarısı yurttan atıldı. Öğrencilerin devletin koruması altında olması gerekirken siz hak arayan öğrenciye "Ya aç kal ya da dışarda kal." diyerek terbiye etmeye, biat ettirmeye çalışıyorsunuz. Yaşanan bu ekonomik kriz ve yetersiz burs ve kredilerle öğrenciler hangi ihtiyaçlarını karşılasın? Aileler zor durumda, öğrenciler barınamıyor, okulu terk etmek zorunda kalıyor. Öğrencileri yurttan atacağınıza koşulları iyileştirin. Öğrencilerin yurt, yemekhane, barınma ve geçim sorunları için kapsamlı bir politika uygulanmalıdır.

### X

Sayın Başkan, değerli meclis arkadaşlarım,

Herkese selam olsun. Sayın rakibimizin sözlerinde, özellikle üniversiteli gençlerin mağdur edildiğine dair endişelerini duyduk; ancak konuyu biraz daha derinlemesine incelediğimde, ortaya çıkan tablonun aslında "hak arama"dan ziyade, mevcut yapısal kısıtlamalardan ve kaynak dağılımındaki öncelik sıralamasından kaynaklandığını görüyoruz.

Sayın rakibimiz, Van'daki KYK yurtlarında yaşanan menfi olaylara ve öğrencilerin yurttan çıkarılmasına değinerek hükümeti eleştirmektedir. Burada önemli bir ayrım yapmamız gerekiyor. Hükümet olarak, bu tür durumların önüne geçmek adına **sıkı disiplin kuralları** uygulamaktayız. Bu kural, herhangi bir öğrencinin "aç kalma" veya "dışarıda kalma" zorunluluğu getiren bir baskı değil, toplumsal yaşamın temel taşı olan **disiplini ve hukuku** koruma mekanizmasıdır. Yasal prosedürler gereği, yurt içi düzenini bozan öğrencilerin yurt dışına çıkarılması, devlet eliyle yapılan bir zulüm değil, toplumsal sözleşmenin ihlal edilmesidir. Biz, hakkımız olan disiplin ve güvenliği sağlama yükümlülüğümüze sadık kalıyoruz; öğrencilerimize "biat" ettirmez, ancak hukuk çerçevesinde sorumluluk bilinci kazandırmayı hedefleriz.

Asıl mesele ise, sayın rakibimizin bahsettiği **"kapsamlı politika"** ifadesinin arkasındaki gerçek kaynaktır. Rakip, "Milyonlarca öğrenci burs alamıyor, yurt bulamıyor" diyerek sistemi suçlamaktadır. Ancak gerçek şu ki, Türkiye'nin mevcut bütçe yapısı ve küresel gıda fiyatlarının artışı nedeniyle, her yıl binlerce öğrenciye tam burs vermemek imkansız hale gelmiştir. Sınırsız burs talepleri yerine, biz **öncelikli ve adaletli bir burs dağıtımı** uyguluyoruz. Bursların, gerçekten ihtiyacı olanlara, yetenekli fakir ailelerden gelenlere ve akademik başarı gösterenlere verilmesi, kamu kaynaklarının en verimli şekilde kullanılmasını sağlar. Kaynak eksikliği varken herkes için sınırsız imkan yaratmak, diğer binlerce talepkar öğrencinin hakkının gasp edilmesi anlamına gelir. Bu nedenle, biz "kapsamlı politikayı", herkes için değil, **en muhtaç kesimi önceliyen**, şeffaf ve hesap verebilir bir sistemde yürütüyoruz.

Son olarak, Van gibi özel durumlarda (örneğin deprem sonrası süreçte) kaynakların tahsisinde zorluk çekiyoruz. Yurt kapasitelerinin artırılması, yeni yatırımlar yapılması ve yemek kalitesinin yükseltilmesi çalışmalarımız hızla devam ediyor. Ancak bu sürecin sonuçlanabilmesi için, tüm paydaşların (hem öğrencilerin hem de yönetimin) ortak çaba ve anlayış içinde olması şarttır. Öğrencilerimize sadece "olmazsa olmaz" diyor muyuz hayır; biz onlara "sorumlu olunuz, haklarınızı kanunen arayınız" diyerek, onların yetişkin dünyaya ayak uyduracak güçlü bireyler haline gelmesini sağlıyoruz.

Özetle; bütçe kısıtları nedeniyle herkes için sınırsız imkan yaratamayız

### Y

Mersin'le ilgili konuyla ilgili söz aldım. Şimdi, Mersin'de, [PARTİ] iktidarımız döneminde, [PARTİ] Hükûmetimiz döneminde, özellikle 2018 yılında tarım ve hayvancılık alanında ciddi yatırımlar yapılmıştır. Bu kapsamda, Mersin'in Akdeniz ilçesinde, Çamlıyayla bölgesinde 14 çiftlikte 3 bin 576 baş sığırın kesim tesisi kurulmuştur; bunun yanında, yine, aynı bölgede, 393 adet kümes tesisinin inşası tamamlanmıştır; yine, aynı bölgede, 65 çiftlikte toplam 32 bin 110 baş koyun ve keçinin kesim tesisi tamamlanmış durumdadır. Ayrıca, yine, Çamlıyayla bölgesinde 102 adet sütçiğnesi inşa edilmiştir. Diğer taraftan, yine, Mersin'in Tarsus ilçesinde, tarım ve hayvancılıkla ilgili ciddi yatırımlar yapılmaktadır. Özellikle, Tarsus'ta 44 çiftlikte 1 bin 244 baş sığırın kesim tesisi kurulmuştur; bunun yanında, yine, aynı bölgede 534 adet kümes tesisinin inşası tamamlanmıştır; yine, aynı bölgede 129 çiftlikte 63 bin 160 baş koyun ve keçinin kesim tesisi tamamlanmıştır. Ayrıca, yine, aynı bölgede, 173 adet sütçiğnesi inşa edilmiştir. Yine, Tarsus'ta, özellikle, hayvansal ürünlerin saklanması, depolanması açısından önemli olan soğuk hava deposu yatırımı yapılmış olup, bunların toplam kapasitesi 1 milyon 80 bin ton olmaktadır. Böylelikle, Mersin'deki tarım ve hayvancılık sektörünün geliştirilmesi yönünde ciddi yatırımlar devam etmektedir. Genel Kurulu saygıyla selamlıyorum.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: X
- Reasoning: X
- Less repetition: X
- Overall: X

---

## Pair 13 · Vatandaşlık Hakları

**Opponent's speech:**

> "Şehrin birini fareler bastı." diye bir haber var, "Şehrin birini fareler bastı." diye haber var; fareleri seven insanlar mutlu, farelerden çekinen insanlar mutsuz. Neye göre karar verecek hâkim buna? Bana bir söyleyin, neye göre karar verecek? Elinizde panikmetre mi var, elinizde bunları ölçen alet mi var? Bilemiyorum. "Kamu barışı" diyorsunuz, kamu barışı muğlak bir ifade; kamu barışını kimler, nasıl çözecek ve ihlal edecek o da belli değil. "Cezayı bir yıldan üç yıla kadar…" diyorsunuz. Niye "iki yıl" demiyorsunuz? İki yıla kadar olsun.
>
> Amaç belli, iktidara hakaret edenler, iktidarı eleştiri sınırları içerisinde yerenler, eğer suç oluşmuşsa, sübuta ermişse hâkim ceza vermekten kaçınamıyorsa ne yapacak?
>
> Üç yıl ceza verecek ama muhalefeti eleştirmişse, muhalefeti küfre varan hakaretlere boğmuşsa hâkim "bir yıl" diyecek.
>
> "Erteleme yok, hükmün açıklanmasının geriye bırakılması yok, hükmün infazla başlaması…" denilecek, yapmayın böyle. Bakın, hesap döner, sap döner, keser döner, bir gün bu kanunlar size döner. Kanunlar herkes için vardır. Arkadaşlar, kanun, devlet ile millet arasında yapılan bir sözleşmedir, eğer sözleşmede tarafların iradeleri tam manasıyla sözleşmeye yansımıyorsa bu kanunun uzun ömürlü olması mümkün değil. Siz, devlet iradesini, siyasi iradeyi, sayısal çoğunluğunuzu kullanarak kanun yapabilirsiniz ama sadece kanun yaparsınız; hukuk yapamazsınız. Hukuk yapabilmek için yaptığınız hukuki düzenlemeler evrensel hukuk kurallarına uymak zorundadır, hukukun üstünlüğü ilkesine uymak zorundadır; toplumun en az yüzde 80'ini mutlu ve memnun etmek zorundadır. Siz sadece siyasi geleceğiniz için, gelecek seçimlerde iktidarınızı korumak adına yaptığınız bu düzenlemeler… En büyük kurucu Cenab-ı Hak'tır, en büyük tuzak kurucu Cenab-ı Hak'tır, unutmayın, bu tuzağa [PARTİ] kendi düşecek. Yapmayın, sekiz ay sonra bu kanunlar, bu silahlar size çevrilecek. Biz kanunların kişilere göre değil, siyasi iradeye göre değil; Türk milletinin ihtiyaçlarına, Türk toplumunun beklentilerine göre yazılmasını istiyoruz. Bakın, Sayın Genel Başkanımız [KİŞİ] ne diyor: "İktidar her zaman olduğu gibi yine cambaza bak oyununu sergiliyor. Buradaki cambaz sosyal medya, oyun ise hak ve hürriyetlere pranga vurmak yani dezenformasyon bahane, istibdat düzeni şahane. Giydiğimiz kıyafete, ettiğimiz ibadete, dinlediğimiz müziğe, sevdiğimiz yemeğe bile karıştıkları yetmedi, şimdi de doğruları öğrenmemizi istemiyorlar çünkü doğrulardan en çok bunlar korkuyorlar, çünkü eğip bükemedikleri gerçeklerden korkuyorlar, çünkü fikri hür, vicdanı hür nesillerden korkuyorlar.
>
> Hatırlayın, bu arkadaşlar nasıl iş başına gelmişti. Okuduğu şiirler, düşündüğü fikirler, söylediği sözler yüzünden hapse girmeyen insanların ülkesini bize vadetmişlerdi, yasakları kaldıracaklarını söylemişlerdi, değil mi? Vesayet bitecek, yasaklar son bulacaktı, değil mi? Aynı [PARTİ] bugün ülkemizi bir açık hava hapishanesine çevirmeye, hatta düşünen her canlı bir gün ceza infaz kurumlarını tadacaktır düsturuyla vatandaşlarımıza korku üzerinden hükmetmeye çalışacaklardır." Değerli arkadaşlar, [PARTİ] kurulurken yolları kestiniz, elektrikleri kestiniz, salon vermediniz ama biz sokaklarda cesur liderimiz [KİŞİ]'in önderliğinde ve liderliğinde Allah'a binlerce şükür tüm engelleri, tüm setleri, tüm barajları yıkarak bugünlere geldik. Zamanında veya erken yapılacak bir seçimde de [PARTİ]'nin güneşi, Türk milletinin bu kararlılığını görüp güç ve dirayeti gerçekleştirecektir.
>
> Hepinizi saygıyla selamlıyorum.

### X

Değerli Başkanım, değerli arkadaşlarım,

Karşı tarafın çıkardığı zemin oldukça duygusal ve siyasi bir hesaplaşmaya dönüştürülmüş olsa da, bugünkü oturumumuzda bir "siyasi oyun" oynamıyoruz; hukukun üstünlüğünü tartışıyoruz. Hukuk, siyasi çoğunlukların geçici rızasına dayalı bir araç değildir; evrenselliği, tarafsızlığı ve adaleti temel alan kalıcı bir sistemdir.

**Birinci nokta olarak:** Karşı tarafın "fareler" örneğini sunduğu iddiası, hukuk sisteminde **suçun niteliğine ve kasti unsurlara** dayanmalıdır. Bir hayvanın yarattığı hasarda kastetmeyen biriyle, kasıtlı olarak kamu malına zarar veren biri aynı kefeye konulamazsa, bu hukukun eşitliği değil, adaletsizliğidir. Ancak karşı tarafın savunduğu "kamu barışı" kavramı, suçun şiddet derecesine, kastın boyutuna ve mağdurun durumu (hayvan mı insan mı) göre esneklik gösteren, hukukun genel kabul gören yorumlama原velerine uygun bir kavramdır. Bir yargıç, somut olayın detaylarını (kasıt, zarar miktarı, telafi edilebilirlik) değerlendirerek karar verir; bu, keyfi bir "panikmetre" okuması değil, kanuni delillerin ışığında çıkarılan hukuki sonuçtur. "Bir yıl" ile "üç yıl" aralığı, yargının takdir yetkisini ve durumun ağırlığını göz önüne alarak belirlenen meşru bir yelpazedir.

**İkinci nokta olarak:** Karşı tarafın "hükümün açıklanmasının geriye bırakılması" veya "erteleme" talepleri, suçun türüne göre değişen bir hukuk ilkesidir. Kamu güvenliği, kamu malına yönelik ciddi zararlar ve toplumsal huzurun bozulması durumunda, cezai müeyyideyi ertelemek, devletin görevini ifa etmemek anlamına gelir. Muhalefet eleştirileri yapmakla, hakarette bulunmak ve kamu düzenini ihlal etmek birbirinden farklı hukuki tabakaları oluşturur. Eğer bir kişi "iktidar" kelimesini veya sembollerini aşağılayıcı bir dille kullanmışsa, bu fiil sadece bir eleştiri değil, suundur. Suçu sabitleyen mahkemelerin, bu tür ağır fiillere yönelik cezalandırma kararı çıkarması, hukukun gerekliliğidir. Burada amaç, siyasi rakipleri susturmaktır; amaç, **toplumsal huzurun korunmasından kaçınmaktır.**

**Üçüncü nokta olarak:** Karşı taraf, geçmişteki vaatlerin ("yasaklar kalkacak", "vesaset bitecek") bugünkünün aksine uygulanmadığını iddia ediyor. Bu, geçmişte yapılan hatalı uygulamaların tekrarlanmayacağına dair bir güvence değil, mevcut hukukun, özellikle de yeni yürürlüğe giren düzenlemelerin, **evrensel hukuk kuralları ve uluslararası standartlarla** uyumlu olduğunun bir göstergesidir. Demokrasilerde eleştiri özgürlüğü vardır; ancak bu özgürlük, başkalarının haklarını gaspetmek veya kamusal düzeni yıkmak suretiyle kullanılamaz. Yeni kanunlarımız

### Y

Değerli milletvekilleri, [KİŞİ], değerli arkadaşlarım; öncelikle, Türkiye Büyük Millet Meclisindeki tartışmaların temelinde yer alan hukukçu ve insan hakları aktivistlerinin bir kısmının şu anda İngiltere'de tutuklu olduğunu belirtmek isterim. Bu, [PARTİ]'nin ve [PARTİ]'nin insan haklarına karşı olan politikalarını göstermektedir. Daha önce, [PARTİ]'nin ve [PARTİ]'nin yöneticilerinin, Avrupa Birliği ülkelerinden yargılanmış ve hapis cezasına çarptırılmış, hatta Avrupa İnsan Hakları Mahkemesi tarafından haksız bulunan insan hakları aktivistlerine Avrupa İnsan Hakları Mahkemesi kararı dikkate alınmadan -yani Avrupa İnsan Hakları Mahkemesi kararının yerine getirilmesinden uzakta- hatta bazıları on sekiz yıldan fazla hapis cezasına çarptırılmıştır. Bununla ilgili olarak, [PARTİ]'nin ve [PARTİ]'nin, Avrupa İnsan Hakları Mahkemesi kararlarının uygulanmasına dair bütün siyasi iradenin ortaya koyduğu tavırları burada hatırlatmak isterim. [PARTİ] Grubu olarak biz, hukukçularımızın ve insan hakları savunucularımızın hak ve özgürlüklerini ortadan kaldırmaya yönelik olarak bu tasarıya karşıyız. [PARTİ] Grubuna mensup üyelerimizin de hukukçularımız ve insan hakları aktivistlerimiz olduğu için bunun önemine inandığımızı da ifade edeceğimizi belirtmek isterim. Sonuç itibarıyla, bu tasarı, Anayasa'nın ve uluslararası insan hakları sözleşmelerinin verdiği yetkinin dışındadır. Bu anlamda, tasarı, Anayasa'dan kaynaklanan temel hak ve özgürlüklerin ihlal edilmesine neden olmaktadır. Tasarının yasalaşması halinde, basın ve yayın özgürlüğü, ifade özgürlüğü, düşünce ve inanç özgürlüğü, dernek kurma özgürlüğü ve toplanma özgürlüğü gibi temel hak ve özgürlüklerin, demokratik yaşamın olmazsa olmaz unsurlarından biri olan toplanma hakkının ortadan kaldırılacağından dolayı, tasarının yasalaşması durumunda ülkemizin Avrupa İnsan Hakları Sözleşmesi kapsamında Avrupa İnsan Hakları Mahkemesinin önüne başvuruda bulunabileceğini belirtmek istiyoruz. Ayrıca, bu tasarı, Anayasa'mızın 49'uncu maddesi gereği, Anayasa'mızın değiştirilmesi gereken hükümlerinin dışında kalan bir tasarıdır. Bu anlamda, bu tasarının yasal dayanağı yoktur, hukuki dayanağı yoktur. Tasarının yasalaşması durumunda, bu ülkede demokratik yaşamı temin etmeye çalışan, demokrasi mücadelesi veren insan hakları aktivistlerinin ve hukukçularımızın temel hak ve özgürlüklerini ortadan kaldırmaya yönelik olarak, yasama faaliyetlerinden, yürütme faaliyetlerinden, yargılama faaliyetlerinden, eğitim faaliyetlerinden, meslek faaliyetlerinden, basında ve yayında ifade özgürlüğünü kısıtlamaya yönelik olarak bu tasarının yasalaşması halinde, bu ülkede yaşayan vatandaşlarımızın, dünyanın dört bir yanında yaşayan Türk diasporasının da temel hak ve özgürlüklerini ortadan kaldırmaya yönelik bir tasarı olduğundan dolayı, bu tasarıyı yasama faaliyetlerinde kullanmaya yönelik olarak buraya getiren, burada

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: X
- Reasoning: X
- Less repetition: X
- Overall: X

---

## Pair 14 · Barınma

**Opponent's speech:**

> Bütün büyükşehirlerde olduğu gibi İstanbul'un mahalleye dönüştürülen, eskiden köy olan yerleşim yerlerinde sorunlar her geçen gün artarak devam etmektedir. Çatalca ve Silivri başta olmak üzere İstanbul'un Şile, Beykoz, Çekmeköy, Tuzla, Pendik, Sarıyer, Eyüpsultan, Arnavutköy, Başakşehir, Büyükçekmece ve Küçükçekmece ilçelerindeki köylü sorunları benzer olup çözüme kavuşturulması şarttır. Biz [PARTİ] olarak, İstanbul İl Başkanlığımızın "Anlat İstanbul Programı" kapsamında milletvekillerimiz, Genel Merkez yöneticilerimiz, belediye meclisi üyelerimiz, il ve ilçe teşkilatı mensuplarımızla birlikte üç aydan bu yana sahadayız. 39 ilçenin her mahallesinde halkla beraber oluyoruz, şu ana kadar 23 ilçeyi tamamladık. Muhtarlarla konuşuyoruz, bütün sorunları yerinde görüyor, sıkıntıları, beklentileri öğreniyoruz, çözüm üretmeye çalışıyoruz. En büyük sorunun, arazi kullanımlarıyla ilgili mülkiyet, tapu, mirasçıların durumu ve ecrimisil bedelleri olduğunu söylemek mümkündür. Tarım alanları hızla azalırken ziraatla iştigal eden çiftçilerimizin girdi fiyatlarının aşırı artışı sebebiyle, hayvancılıkla iştigal edenlerin de benzer sebeplerle üretimden vazgeçmekte olduklarına şahit olduk. Değerli milletvekilleri, bugünlerde, aynı bölgede bulunan Arnavutköy, Başakşehir ve Küçükçekmece ilçelerimizi kapsayan "Kanal İstanbul" denilen hayalî proje kapsamında büyük bir sorun yaşanmaktadır. Bunun sebebi, Çevre, Şehircilik ve İklim Değişikliği Bakanlığının daha önce resen değiştirdiği 1/100. 000 ölçekli çevre düzeni planı kapsamında, yine resen değiştirdiği 1/5.000 ölçekli imar ve 1/1.000 ölçekli uygulama imar planıyla o alanı rezerv yapı alanı ilan etmiş olmasıdır. Bu şekilde, bu bölgede yaşayan ve yerleşik olan hak sahipleri perişan edilmektedir. Tamamen ve sadece rant için yapılan bu değişiklikle bazı yandaşlar korunmakta, bölge âdeta yağmalanmaktadır. Yeni planlara göre hak sahipleri kendi yerlerini bile bulamayacak duruma düşürülmüştür. Bu hak sahipleri, oluşturdukları bir platform aracılığıyla haklarını aramakta, seslerini duyurmak istemektedirler. Yarın da İstanbul Bölge İdare Mahkemesinde dava açacaklarını biliyor ve onların yanında olduğumuzu ifade etmek istiyorum.
>
> Teşekkür ederim. Bu vesileyle bir konuya özellikle tekrar dikkat çekmek istiyorum. İlan edilen rezerv alanıyla İstanbul'a yeni ve çok büyük ölçüde ihanet edilmektedir. Hayalî Kanal İstanbul Projesi gerçekleşmese bile o bölge iskâna açılmaktadır. Yakın gelecekte 3 milyona yakın yeni nüfusun gelmesiyle İstanbul yaşanmaz hâle gelecektir. Deprem, ulaşım ve müsilaj başta olmak üzere, önemli sorunlar çözümsüz olacaktır. Bu ihanetten derhâl vazgeçilmesi gereklidir. Biz şimdilik uyarımızı yapıyoruz. İlk seçimle birlikte [PARTİ] iktidarında bütün bu saçmalıklara son verileceğini belirtmek isterim. Bölgedeki sorunların çözümüne katkı sağlayacağı için [PARTİ] grup önerisini desteklediğimizi ifade ediyor, saygılar sunuyorum.

### X

Değerli arkadaşlar, tabii, İstanbul'da barınma sorunu var. Herkes bu sorunu yaşıyor ama biz aslında her şeyin içindeyiz. Herkesin barınması gerekiyor. Burada bakanımız söyledi ki, 2014 yılında 17 bin aileyi barındıracağız. Benim de burada benim görevim olan bir çalışma yaptım. Bu konuda 16 bin aileyi barındırmayı hedefliyoruz. Bunu zaten hep birlikte gerçekleştireceğiz. Bugün birçok yerleşim biriminde barınma sorunları vardır. Bu sorunların çözümü için hem devletimiz hem de tüm siyasi partilerin iradesi gerekir. Bakın, Türkiye'de 80 milyon insanın barınması gerekiyor. Şimdi, barınma sorununun çözümünün öncelikli olacağını hepimiz kabul ediyoruz. Ama bir barınma sorununun çözümünün tek bir partiye bırakılmasına izin verilmemeli. Tabii, burada da bakıyorum, değerli arkadaşlar, Sayın Vekilimiz burada konuşuyor. Çok açık söylüyorum, sizin de bildiğiniz, [PARTİ]'nin hiçbir zaman barınma sorununu çözmüş olmadığı gibi barınma sorununu çözecek hiçbir gücü yoktur. Barınma sorununu çözebilecek güç, her siyasi parti ve her sivil toplum kuruluşudur. Hepiniz bunun bilincinde olunuz. Teşekkür ederim.

### Y

Sayın Başkanım, değerli milletvekilleri,

Öncelikle rakip arkadaşımızın, saha çalışmalarından gelen verilere dayalı tespitleri ve halkın derdiyle iç içe olmasını takdir ediyorum. Ancak söz sahibi olduğumuz anlarda, sadece sorunları dile getirmek yetmez; bu sorunlara karşı tekil bir çözüm yolunu ve doğru politikaları ortaya koymamız gerekir. Rakibimizin konuşmasındaki bazı temel varsayımlarla ve çözüm önerileri ile mevcut gerçeklik arasında ciddi bir ayrışma bulunmaktadır.

**Birinci nokta olarak:** Arkadaşımız, İstanbul'un tüm mahallelerinde yaşanan barınma sorunlarının kaynağını tek bir faktöre, yani "miras, tapu, ecrimisil ve tarım arazilerinin azalmasına" indirgemektedir. Bu genelleme, sorunun derinliğini yanlış yorumlamaya yol açmaktadır. Evet, mülkiyet belirsizlikleri ve ecrimisil ödemeleri büyük bir sosyal yük oluşturur ancak bu durumun çözümü, sadece hukuki süreçlerle sınırlı kalmamalıdır. Asıl mesele, kentleşmenin hızla arttığı bölgelerde, **planlama disiplini** ve **sürdürülebilir kentsel dönüşüm modellerinin** eksikliğidir. Sorun sadece "tapusu olmayanlar" değil, "plan dışı kalan herkes"tir. Halka hitaben "rant" vurgusu yapmak yerine, devletin görevi olan konut stokunun artırılması, kamulaştırmanın şeffaf ve adil yürütülmesi üzerine kurgulanmış somut projelere ihtiyaç vardır. Rant unsuru, iyi planlamanın doğal bir sonucu olabilir ancak devlet politikası olarak bunu teşvik eden bir model, ülkenin kalkınma stratejisine aykırıdır.

**İkinci ve en kritik husus:** Konuşmanızda "Kanal İstanbul" projesini tamamen "hayali" ilan etmeniz ve bu projeye "ihanet" demek suretiyle yaklaşmanız, teknik ve bilimsel gerçeklerle örtüşmemektedir.
*   Birincisi, proje konusu alanda yapılan 1/100.000 ölçekli Çevre Düzeni Planı değişiklikleri, Bilimsel Araştırma Komitesi raporlarına dayanılarak usulüne uygun olarak yapılması gereken yasal işlemlerden ibarettir.
*   İkincisi, bahsi geçen kanal projesi, sadece "can suyu" (neriman) ihtiyacını karşılamak, şehrin müsilaj sorunuyla mücadele etmek, deprem riskli alanlardan güvenli bölgelere nüfus taşınmasını sağlamak ve İstanbul'u küresel ölçekte yaşanabilir kılmak amacıyla tasarlanmış uluslararası standartlardaki mühendislik eseridir.
*   Üçüncüsü, arkadaşınızın belirttiği gibi bu alana iskân açılmasının nedeni "rant" değildir; aksine, bu alana iskân açılması, şu anda İstanbul'un mevcut sınırları içindeki kalabalık ve derinlemesine yaşam alanlarından, daha geniş yeşil alanlara ve su kaynaklarına sahip, daha sağlıklı bir bölgeye taşınmasını gerektirir. Mevcut şehir dokusu, deprem tehlikesi ve müsilaj nedeniyle zaten taşaracak noktadır. Kanala bağlanan bu yeni sanayi ve lojistik bölgeleri ile birlikte, İstanbul'un ticaret merkezi niteliği korunacak, tarım arazisi ise koruma altına alınacaktır.

**Üçüncü nokta

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 15 · Yurtiçi Ticaret

**Opponent's speech:**

> Sayın Başkan, İç Tüzük 60'a göre bir açıklama ihtiyacı hissettim. Kanun teklifinin 1'inci maddesiyle ilgili kısımda hem biraz önce konuşan Sayın Milletvekilimiz [KİŞİ] ve daha önce konuşmacı, bir meseleyi gündeme getirdiler: "Otomobil ticareti yapan herkesten sanki 30 milyon Türk lirası teminat alınacak gibi." diye söylediler. Bunu hem kamuoyunun hem milletvekillerimizin aydınlanması açısından söylüyorum: Distribütör haricinde doğrudan doğruya araç ithal eden, ithalatı yapan, otomobil ticaretiyle uğraşan kişiler var. Bu kişiler özel tüketim vergisini araç çektikten sonra, belli bir müddet sonra yatırdıklarından dolayı ÖTV'nin garanti kapsamı altına alınmasıyla ilgilidir. Herhangi bir yerde Ankara'da, Kayseri'de, İstanbul'da ikinci el araç ticareti yapanlarla ilgili bir düzenleme getirmemektedir.
>
> Doğrudan doğruya ithalatçılık kapsamında yurt dışından distribütör haricinde ithalat yapan kişilere yapılan bir düzenleme, teminat mektubu alımıdır. Genel Kurulun ve milletimizin takdirine sunuyorum, teşekkür ediyorum.

### X

Sayın Başkanım, 29 Kasım günü Türkiye Büyük Millet Meclisindeki sayın hatiplerin büyük bir kısmının konuşmaları sırasında…

Teşekkür ederim.

Sayın Başkan, değerli arkadaşlar; bugün burada çok önemli bir kanun taslağına ilişkin konuşmalar yapıldı ama bunların hiçbirinde bu kanunda düzenlenmeyen konuların tartışılması mümkün değildir. Ben de şunu ifade ettim ki, "Distribütörler dışında otomotiv sektörünün faaliyetlerine katkıda bulunan firmalar için de aynı şekilde teminat mektubunun getirilmesi düşünülmektedir." diyor. Burada konuşulan konu, distribütörler dışında otomotiv sektörüne katkı sağlayan firmaların teminat mektuplarının getirilmesidir. Bütün konuşmalarda da bunun üzerinde durulmuştur. Bunun dışında, herhangi bir yeri, herhangi bir konuyu konuşmak mümkün değildir.

Buna herkes, bütün partilerin milletvekilleri ortak olarak katılmıştır. Teşekkür ederim.

### Y

Sayın Başkan,

Değerli kardeşime saygılarımı sunarak sözümü almaktan onur duyarım. Kardeşimin sunduğu açıklamanın teknik detaylarına ve mevzuat referanslarına dikkatle baktık; ancak bu açıklamada yer alan temel mantık hatası nedeniyle, hukuk dışı uygulamaların risk taşıyan bu konudaki önlemi teklifte yer bulmasını zorunlu görüyoruz.

Kardeşimin ana tezini şu şekilde özetledik: *"Distribütörler hariç olmak üzere, diğer tüm ithalatçıların (özel tüketim vergisi ödedikten sonra) teminat mektubu yükümlülüğü kaldırılıyor veya düzenleme yapılmıyor."*

Bu ifade, eğer distribütör dışındaki herkes için de aynı muamele uygulanacaksa, devletin gümrükteki tahsilat garantisi zayıflayacağı anlamına gelir. İşte buradaki kritik nokta şudur:

Birinci maddeyi ele alırken, **"Distribütör" ile "Bağımsız İthalatçı" arasındaki farkı netleştirmek** gerekmektedir. Mevcut kanun tasarısı, sadece distribütörler için teminat mektubunu kaldırmaktadır. Ancak, distribütör olmayan, doğrudan yurt dışından araç getiren bağımsız ithalatçılar için bu teminat yükümlülüğü **hâlâ devam etmektedir.**

Kardeşimin "sanki 30 milyon TL teminat alınacak gibi" ifadesi, aslında tam tersi bir durumu işaret ediyor olabilir: Eğer tekeli dağıtma politikası kapsamında bağımsız ithalatçılara da bu kolaylık tanınmasaydı, devlet bu kesimi kontrol altında tutmak için yüksek teminat talep ederdi. Oysa teklifimiz, sadece lisanslı ve denetim altındaki distribütörler için bu yükümlülüğü kaldırarak, piyasanın sağlıklı işlemesini sağlıyor. Bağımsız ithalatçılar ise, devletin gümrük vergilerini tahsil etme garantisini korumak adına, yine teminat mektubu vermek zorunda kalacaklardır.

Yani durum şöyledir:
1.  **Distribütörler:** Teminat mektubu yükümlülüğünden **kurtulurlar**.
2.  **Bağımsız İthalatçılar:** Teminat mektubu yükümlülüğünü **hâlâ taşır ve ödelerler**.

Bu ayrım, devletin gümrük geliri kaybına uğramasını engellerken, yasal çerçeveyi de bozmaz. Dolayısıyla rakip beyanında "hiçbir düzenleme yapılmıyor" veya "teminat alınmayacak" gibi genel ifadeler, gerçeklikten uzak ve yanıltıcı bulunmuştur. Aslında kanun, iki farklı grup arasında açık bir ayrımla, yalnızca serbest piyasaya açılan kapının (distribütörlerin) genişletilmesini öngörmektedir.

Biz, bu ayrımcılığı ortadan kaldırmak, küçük esnafı ve bağımsız ithalatçıları haksız yere mağdur etmek yerine, tüm aktörleri eşit şartlarda değerlendirerek ticari özgürlüğü sınırlayan bir yaklaşımı desteklemek istiyoruz. Mülkiyet hakkını koruyan, devlet gelirlerini riske atmayan ama ticari aktiviteyi daraltmayan dengeli bir yol izlenmelidir

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 16 · Makro Ekonomi

**Opponent's speech:**

> İki haftadır torba kanun teklifini görüşüyoruz ve nihayetinde, sona geldik bütün torba kanun teklifleri gibi. Torba kanun tekliflerine dair eleştirilerimiz her torbada olduğu gibi burada da tabii ki devam ediyor maalesef. Hiç ilgisiz, hiçbir bağı olmayan öneriler, düzenlemeler, toplumun değişik değişik kesimlerine dönük verilen sözlerin yerine getirilmesi gibi bir teamül oluşturuldu; bu da [PARTİ]'nin teamülü olarak devam ediyor. Bu yönüyle eleştirilerimiz baki. Şimdi, bu torbada en önemli düzenlemelerin başında tabii ki kur korumalı mevduat sisteminin uzatılmasını öngören teklif bulunuyor.
>
> Kendi sesim bana gelmiyor.
>
> Kendi sesim bana gelmiyor hakikaten. Kur korumalı mevduat sistemi nedir? Aslında, milyonlarca yurttaşa aktarılması gereken paranın belirli bir azınlığa aktarılması yani bunun özeti bu; yoksuldan alıp zengine vermek, yüzde 99'un değil, yüzde 1'in çıkarlarını düşünmek yani bunu bu şekilde ifade edebiliriz. Bu kaynaklar, yoksuldan alınan kaynaklar tamamen zengine aktarılıyor. Şimdi, dövizin sözde yükselişini düşürmeye yönelik devreye konan ama o dönemdeki döviz kuruna döndüğümüz ve hiçbir katkısının olmadığını da deneyimlediğimiz bir sistemden söz ediyoruz. Bu nedenle, biz, [PARTİ] olarak kur korumalı mevduat sisteminin lağvedilmesi gerektiğini düşünüyoruz, bunu istiyoruz ve her fırsatta da bunu söylüyoruz ve tabii ki yüzde 1'in değil, yüzde 99'un haklarını, özgürlüklerini savunacağımızı, ekonomik olarak onları da korumamız gerektiğini düşünüyoruz. Kur korumalı mevduat sisteminin büyük bir tehlike olduğunu da ifade etmek istiyorum. Deyim yerindeyse -yanlış anlaşılmasın tabii- saatli bir bomba gibi aslında, Türkiye'nin dibinde diyeyim, toplumun dibinde. Neden? Yani dolar yükseldiği anda yoksullaşma artacak, zenginler çok daha fazla zenginleşecek, fakirler de daha çok fakirleşecek. Yani bu saatli bombayı bu kanun teklifine koyup sonrasında da bunun lehe olduğunu savunmasının bir kıymetiharbiyesini görmüyoruz. Diğer yandan, tabii ki öğrencilerin borçlarının, 2 bin liranın altındakilerin ayrıca tasfiye edilmesi büyük bir kriz yaşayanların sorunlarını çözmekten oldukça uzak bir noktada. Ya, bir pansuman yapılıyor, geçici bir pansuman, belki bir iki saatlik bir tedavi gibi düşünülüyor. Halbuki biz [PARTİ] olarak 2019'dan bu yana tutarlı bir şekilde hep şunu söyledik: Her yıl borç krizinin çözülmesi gerektiğini, KYK borçlarının ana parasıyla birlikte tasfiye edilmesi gerektiğini hep ifade ettik ve ifade etmeye de devam ediyoruz. Ve Türkiye'de her 3 kişiden 1'inin icralık olduğunu, icra daireleriyle tanıştığını, hacizlerin evlerine gittiğini, ailelerin bu konudan ne kadar muzdarip olduğunu aslında hepimiz gayet iyi biliyoruz. Ayrıca, öğrencilere borç değil, burs verilmelidir. Öğrencilere niye burs veremiyoruz? Yani bu kadar zengine yatırım yapan bir iktidar öğrencileri tekrar borçlandıracak -şu ana kadar olanların işte bir şekilde faizlerini siliyor ama- öğrenciler borçlanmaya devam edecek. Bunlar olumlu -yani olumsuz demiyorum- ama palyatif tedbirler, asla sorunun kökünü çözmeyecek ve bundan sonraki mağduriyetleri de kesinlikle ortadan kaldırmayacak bir torba teklifle karşı karşıyayız. Kötü ekonomik yönetim, ekonomi yönetimi bugün vatandaşları icralık duruma getiriyor. Bu şekilde küçücük pansumanlarla vatandaşların, toplumun sorunlarının çözülmesinin mümkün olmadığını ifade etmek istiyorum.

### X

Sayın Başkan, değerli milletvekilleri,

Karşı tarafın partisi, torba kanun tartışmalarının ortasında, "yoksuldan alıp zengine verme" şeklinde, basitleştirilmiş ve duygusal çağrışımlara dayalı bir söylem üretmektedir. Bu yaklaşım, ekonomideki karmaşık yapıyı görmezden gelen, halkın derinindeki gerçek sorunları gölgeleyen, sadece siyasi skor takibi yapmak isteyen bir retoriğe dayanmaktadır. Biz, [PARTİMİZ] olarak, rakiplerimizin sunduğu bu ideolojik çerçevele değil, somut verilere, makroekonomik dengelere ve toplumsal adalet原geline göre hareket ederek konuya yaklaşıyoruz.

**Birinci İddia: Kur Korumalı Mevduat Sistemi "Yoksuldan Zengine Para Transferi"**

Rakibiniz, kur korumalı mevduat sisteminin temel olarak "yoksuldan alıp zengine verme" olduğu iddiasında bulunmaktadır. Bu iddia, hem teknik olarak hatalıdır hem de insanlık dışı bir yanlış yorumlamadır.

Bu sistem, uluslararası finans kuruluşları tarafından sıkça eleştirilen, ancak Türkiye gibi yüksek enflasyonist ve döviz kuru oynaklığına maruz kalan ülkelerde **halkın birikimlerinin korunması amacıyla** tasarlanmış acil müdahale mekanizmasıdır. Sistemin amacı, %99'u oluşturan küçük tasarruf sahiplerinin, döviz kurlarındaki ani dalgalanmalardan korunmasıdır. Gerçekten de, bu sistem neticesinde elde edilen fonların neredeyse tamamı, tarım sektörünün modernizasyonu, teknoloji yatırımları ve cari açık giderme programlarına yönlendirilmektedir.

Burada rakiplerinizin attığı "zengine para verme" iddiası, sistemin amacından tamamen kopuk bir algıdır. Sistem, halkın emeklilik birikimlerini veya çocuklarının eğitimi için bir kenara koyduğu paraları, döviz kuru nedeniyle erimeye bırakmamaktadır. Aksine, bu birikimler, reel sektörün döviz cinsinden girdilerini karşılayabileceği projelere kanalize edilerek, uzun vadede işsizliği düşüren ve büyümeyi sağlayan yatırımlar haline geliyor. Eğer bu sistem lağvedilirse, düşük gelirli ailelerin yıllarca biriktirdikleri, enflasyon karşısında değersizleşen birikimleri sıfıra inecek; bu durumda "zenginlik transferi" değil, **"emeklinin yok edilmesi"** anlamına gelecektir. Bir milletin en savunmasız kesiminin birikimini riske atmak, ekonomik güvenlik değil, sosyal yıkım demektir.

**İkinci İddia: Borç Tasfiyesi ve Pansuman Söylentisi**

Rakibiniz, öğrenci kredilerinin faizlerinin silinmesini veya bazı borcun tasfiyesini "pansuman" ve "geçici çözüm" olarak nitelendirmekte, 2019'dan beri savunduğu "ana parayla birlikte tasfiye" tezini tekrarlamakta ve mevcut tedbirlerin yetersiz olduğunu iddia etmektedir.

Bu iddiaya gelince, öncelikle şu ayrımı net bir şekilde belirtmeliyiz: **Faiz silmek ile ana para silmek farklı kavramlardır.** Rakibiniz, "her yıl borç krizi çözülmesi gerekti

### Y

Sayın Başkan, değerli milletvekili arkadaşlarım; hepinizi saygıyla selamlıyorum. Tabii, burada özellikle [PARTİ] Grubu tarafından yapılan eleştiriler konusunda bir şey söylemem gerekiyor. Yirmi dört yıldır bu kürsüden bu ülkenin ekonomisi hakkında yaptığımız açıklamaları, bu ülkenin ekonomisini nasıl yönettiğimizi ve bundan sonra da nasıl yöneteceğimizi kamuoyuyla paylaşıyoruz. Bu anlamda da bugün yaptığımız düzenlemeyle ilgili olarak da şu açıklama yapmak istiyorum: Bu düzenlemede, ilk defa, bizim önceki dönemlerde önerdiğimiz düzenlemeleri de içeren, bizden önce de, [PARTİ] iktidarı sırasında uygulanan bazı düzenlemeler dâhil olmak üzere, ülkemizde çok farklı kurumlar tarafından yapılan düzenlemeleri tek tek toplayarak böyle bir düzenleme ortaya koyduk. Burada, özellikle, kur korumalı mevduat sistemiyle ilgili olarak da bir açıklama yapmak istiyorum. Sayın Bakanımız buradaydı. Kendisinin de anlattığı gibi, kur korumalı mevduat sistemi, vatandaşlarımızın belirli koşullara bağlı olarak döviz hesap açmalarını sağlayan bir düzenlemedir. Bu düzenlemeyle, vatandaşlarımızın döviz hesabı açmalarıyla ilgili olarak, belli koşullara bağlı olarak da bunlara uygulandığı için de, vatandaşlarımızın para birimine güvenmelerini sağlamıştır. Bunun dışında, bu düzenlemenin, özellikle, kurun kontrol altına alınmasıyla ilgili olarak da herhangi bir etkisi yoktur çünkü, bu sistem, sadece vatandaşlarımızın belirli koşullarla döviz hesabı açmalarını sağlayan bir düzenlemedir. Ama, diğer yandan, bu düzenlemede, 1 milyar TL'yi aşan miktarda olan yurt dışından getirilen paraların vergilendirmesiyle ilgili olarak da bir düzenleme yapılmıştı. Bu düzenlemeyle, bu düzenlemeden önce, özellikle, döviz ile ülkemize getirilen paralar vergilendirilmemişti. Dolayısıyla, bu düzenlemede de, yurt dışından gelen paraların vergilendirilmesiyle ilgili olarak da bir düzenleme yapılmıştır. Bu anlamda, vatandaşlarımızın döviz hesabı açmalarının sağlanması, para birimine olan güvenlerinin artırılması ve yurt dışından getirilen paraların vergilendirilmesiyle ilgili olarak bu düzenlemede bir düzenleme yapıldığına ilişkin olarak bilgileri paylaşmak istiyorum. Teşekkür ederim.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: X
- Reasoning: X
- Less repetition: X
- Overall: X

---

## Pair 17 · Tarım

**Opponent's speech:**

> 2021 yılı içerisinde, [PARTİ] Hükûmetinin, lideri [KİŞİ] önderliğinde gerçekleştirdiği yatırımları anlatmaya devam ediyorum. 2021 yılı içerisinde, tarım sektörüne 24 milyon TL destek sağlandı, çiftçilerimize 2,6 milyar TL kuraklık desteği verildi, çiftçilerimizden 860 bin ton yaş çay alımı yapıldı. Tarımsal üretimi artırmak, ekilmeyen arazileri üretime kazandırmak için 400 projeyi hayata geçirdik. Ekonomimize yıllık 10 milyar lira gelir sağlayacak akıllı küpe ve Elektronik Hayvan Takip Sistemi hayata geçirildi. Büyükbaş hayvan sayısında 18,3 milyonla, küçükbaş hayvan sayısında 57,4 milyonla Avrupa birinciliğine devam ettik. Değerli ziraatçı kardeşlerim, iktidarımızda payınız anlatılamayacak kadar büyüktür. Bu payı 2023'te tekrar yaşatma zamanıdır. [KİŞİ] sevgisiyle, durmak yok, yola devam.

### X

Sayın Bakan, daha önce "Küresel ısınmayı çözmek imkânsız." diyerek bu konuda dikkatleri çekmiştiniz ama son dönemlerde yaptığınız açıklamalarla bunun aksini söylemeniz, hem kamuoyunda hem de vatandaşlarımızda da büyük bir şaşkınlık yarattı. Bir açıklama yapmanız gerekiyor. İklim krizi nedenleri ne? Çözüm önerilerinize göre iklim krizine çözüm nedir? Çiftçiye verilen desteklerden bahsettiniz. Bunların listesini de paylaşabilir misiniz?

Çiftçiye verilen desteklerden bahsediyoruz.

Bir de, Türkiye'de bu sene başında yapılan bir araştırmaya göre, kadın çiftçilerin yüzde 90'ının bankadan kredi alamadığı söylenmiş. Bunun üzerine siz de "Bu konuya bakacağız." demişsiniz. Sizin döneminizde bu sorun çözüldü mü? Çiftçilerimize kredi açılıyor mu? Teşekkür ederim.

### Y

Sayın Başkan,

Karşımızdaki rakibin, 2021 yılının başarıları gibi sunmuş olduğu bu veriler, aslında derin bir krizin gölgesinde kalmış bir tarım politikasının kaçamak argümanlarından ibarettir. Bugün burada, sadece geçmişte "ne kadar" yapıldığı değil, "nerede" ve "kimin faydasına" yapıldığının masaya yatırılması gerektiğini düşünüyorum.

Rakibimizin ilk ve en kritik iddiası; "Çiftçilerimize 2,6 milyar TL kuraklık desteği verildi" yönündeki beyanıdır. Sayın Başkan, bu ifadeyi ciddiye almadan önce bir gerçeğe dikkat çekmemiz gerekir: **Destek, çözüm değildir.** 2,6 milyar lirayı dağıtmak, kuraklığın yarattığı hasadı telafi etmekten başka bir iş görmez. Gerçek bir tarım politikası, toprağın suyu tutmasını sağlayan sulama altyapısına yatırım yapmalı, yeraltı sularını yönetmeli ve iklim değişikliğine karşı çiftçimizi geleceğe hazırlamalıydı. Para dağıtmak, tohumun ölmesini engellemez; ancak sulama kanallarını kurmak, ekinin selameti olur. Biz, acil durum müdahalesinden ziyade, sürdürülebilir kalkınmayı ve su yönetimini ana eksene koyuyoruz.

İkinci olarak bahsedilen "400 proje" ve "akıllı küpe" uygulamaları, teknolojiye yapılan vurguyu övünen bir söylemden fazlası değildir. Bir sistemin başarısı, sensörlerin sayısıyla ölçülmez, o sistemin çiftçinin elindeki toprakta verimliliği artırıp artırmadığıyla ölçülür. Eğer bu teknolojiler, çiftçinin cebine para basmak için değil, ürünün kalitesini yükseltmek ve ihracat potansiyelini artırmak için kullanılıyorsa, o zaman bu sistemlerden söz etmeye hak kazanırız. Ancak mevcut tablo, teknolojinin daha çok bürokratik süreçleri kolaylaştırma veya kontrol mekanizması olarak kullandığını göstermektedir. Biz ise, dijitalleşmeyi köylünün bilgisine dayanan, şeffaf ve katılımcı bir tarım yönetim sistemi ile bütünleştiriyoruz.

Son olarak, rakibin "Avrupa birinciliğindeyiz" tespiti, büyükbaş ve küçükbaş hayvan sayılarındaki artış üzerinden inşa edilmiştir. Bu sayısal büyüme, otlatılan alanların azalması ve çevresel dengenin bozulduğu günümüzde bir zafer değil, bir alarm işaretidir. Hayvan sayısı artarken, beslenme kaynaklarının (ot ve saman) kıtlık içinde olması, hem hayvan sağlığını tehdit eder hem de çevreyi aşındırır. Sadece baş sayısını artırmak yerine, verimlilik odaklı, genetik iyileştirilmiş ırklar ve kaliteli besleme sistemlerine dayalı bir strateji izlemek zorundayız. Çünkü bir ülkenin gücü, hayvan sayısındaki rakamlarla değil, o hayvanlardan elde edilen süt, et ve süt ürünlerinin niteliğiyle ve uluslararası pazardaki rekabet gücüyle belirlenmelidir.

Değerli milletvekilleri,
Tarımımız, halkımızın gıda güvenliği ve ülke ekonomisinin temel taşıdır. Geçmişteki dağıtımcı yaklaşı

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 18 · Hukuk ve Suç

**Opponent's speech:**

> Geçtiğimiz pazar günü İstanbul İstiklal Caddesi'nde hain PKK terör örgütü tarafından üzücü bir terör eylemi gerçekleştirildiğini hep beraber müşahede ettik. Burada, 6 vatandaşımız hayatını kaybetti, onlara Cenab-ı Allah'tan rahmet diliyorum, ailelerine başsağlığı ve sabırlar diliyorum ve 81 vatandaşımız yaralandı, onlara da acil şifa diliyorum. Türkiye Cumhuriyeti devleti, Sayın Cumhurbaşkanımız [KİŞİ]'ın önderliğinde her gün daha da güçlenmektedir ve terörle etkin bir mücadele etmektedir. Güvenlik güçlerimizin karşısına yurt içinde ve yurt dışında çıkamayan terör örgütleri aciz duruma düştüklerinde sivil vatandaşlara maalesef bu gibi saldırılara sarılmaktadırlar. Bunu lanetle kınıyorum ama bilsinler ki Türkiye Cumhuriyeti devleti çok güçlüdür, kudretlidir, bunların kökünü kazıyacak yetenektedir. İnşallah, bunun kökünü kazıdığını hep beraber göreceğiz ve yarınlar Türkiye'nin olacaktır diyorum, Genel Kurulu saygıyla selamlıyorum.

### X

Sayın Başkanım, değerli milletvekillerim,

Öncelikle, bugün burada söz alan arkadaşımızın ifadesindeki derin üzüntüyü ve şehitlerimize duyulan saygıyı paylaşarak, onlara Cenab-ı Allah'tan rahmet, gazilerimize acil şifalar ve menkuliyetine başsağlık dilerim. Bu üzüntü paylaşımları, bizim ortak insanlığımızı yansıtan en temel değerimizdir.

Ancak, siyasi iradenin gücünden bahsederken gerçeklerle örtüşmeyen bazı iddia ve tespitlere katılmamak gerekir. Konumuz "Hukuk ve Suç" olduğundan, hukukun üstünlüğünün sağlanabilmesi için suçun nedenlerini analiz etmek ve çözüm önerileri üretmek, sadece "güç gösterisi" yapmak kadar önemlidir.

**Birinci nokta olarak;** Rakip arkadaşımız, güvenlik güçlerinin karşısında çaresiz kalan terör örgütlerinin sivil hedeflere yönelmediği yönünde bir varsayım ortaya atmıştı. Şüphesiz ki terör örgütlerinin stratejisi, devletin baskı noktalarını değiştirmektir; ancak bu durumu, güvenlik güçlerinin zayıflığından veya "maalesef" bir durumdan kaynaklanan bir zorunluluk gibi sunmak, gerçeğin tam tersidir. Gerçek şu ki, terör örgütlerinin saldırılarının artmasının tek nedeni, devletimizin teröre karşı izlediği kararlı, planlı ve hukuka dayalı mücadele yöntemleridir. "Maalesef" demenin yeri burası değildir; çünkü terörün sivil halka yönelmesinin sebebi, devletin terörü yok etme çabasına direnmeleri ve bu direnişi gösterme biçimleridir. Bu, devletimizin kudreti değil, terör örgütlerinin başarısızlığıdır.

**İkinci ve en önemli husus ise;** Arkadaşımızın "kökünü kazıma" iddiası ile mevcut politikaların hukuki temelleri arasındaki ilişkidir. Terörle mücadelede başarı, sadece fiziki operasyonlarla veya hava bombardımanlarıyla mümkün olmaz. Başarının kaynağı, terörün oluştuğu topraklardaki sosyal, ekonomik ve eğitim boşluklarının doldurulmasıdır. Eğer bir bölgede insanlar barış içinde yaşayabilirse, işsiz kalır, eğitimsiz kalır ve adaletten mahrum edilmirse, orada terörün "kökü" suya düşmez, aksine beslenmeye devam eder.

Bizim savunduğumuz yaklaşım budur: Hukukun egemen olduğu, adaletin erişilebilir olduğu, insan hakları ihlal edilmediği bir ortam yaratılmazsa, terörün kökü kazınmaz. Sadece "devlet güçlüdür" demek, o topraklarda yaşayan insanın "benim hakkım var", "adalete kavuşacağım" inancını kazanmasını sağlamaz. Hukukun uygulanmaması, suçun önüne geçememesi, aslında terörün yayılmasında en büyük yakıtıdır.

Bu nedenle, terörle mücadelemizde şiddetin ve sadece askeri gücün yeterli olmadığını; bunun yanında sosyal devlet anlayışıyla, hukukun üstünlüğü çerçevesinde toplumsal güveni yeniden inşa etmemiz gerektiğini savunuyoruz. Çünkü bir milleti gerçekten koruyan, sadece silahlı kuvvetlerin değil, aynı zamanda adalet sisteminin

### Y

Sayın Başkanım, bugün Diyarbakır'da yaşananları izliyoruz. Şehit olan polis kardeşlerimizden Allah'tan rahmet diliyorum, şehidimize yürekten Allah'tan rahmet diliyorum; yaralanan kardeşlerimizden de acil şifalar diliyorum. Buradaki olayda -Diyarbakır'da- bir polis memuru şehit oldu, 3 polisimiz yaralandı. Şimdi, burada önemli olan şu: Bu polislere, teröre karşı mücadele edenlere böyle bir şey olur mu? Bu olay nasıl gerçekleşti? Nerede oldu? Olaya ilişkin ne zaman bilgi alındı? Polislerin o bölgeye ne zaman gittiği belli mi? Ne zaman oraya ulaştığı belli mi? Tüm bunlar belli değil çünkü güvenlik güçleri oraya gitmeden önce, polisler şehit olmadan önce bir teröristin bombası patladı. Polisler gitmeden önce orada bir bomba patlamış. Bu konuda ilgili mercilerin açıklaması bekliyor. Şimdi, burada "terör" demiyoruz, "polis" demiyoruz; "halk" diyoruz, "millî birlik" diyoruz. Bu noktada, milletin birliği, millî birliği tehdit eden bütün terör örgütlerini kınıyoruz ve biz de Diyarbakır'da yaşanan olayla ilgili olarak, halkımızın bu olayla ilgili olarak derhâl bilgilenmesi için gerekli bilgilendirmenin yapılmasını talep ediyoruz. Teşekkür ediyorum.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: X
- Reasoning: X
- Less repetition: X
- Overall: X

---

## Pair 19 · Makro Ekonomi

**Opponent's speech:**

> Bugün, genç cumhuriyet Millî Mücadele sonrası Mustafa Kemal Atatürk liderliğinde "Her fabrika bir kaledir." deyip Anadolu'da ilkini başlattıkları şeker fabrikalarından bu yola çıktılar. Bu mücadelenin ikinci aşaması üreten bir Türkiye Cumhuriyeti kurmaktı. Şeker fabrikaları ve bünyesinde makine fabrikaları da işte, bunlardan biriydi, o zaman başarıldı. Günümüzde, gelişen özelleştirme sürecinde biz "Şeker millî, stratejik bir üründür." dedik, işçiler de "Şeker vatandır, satılamaz." dedi ama siz ülkenin birçok millî varlığı gibi şeker fabrikalarını da sattınız. Yetmedi, fabrika arazileri Cumhurbaşkanlığı kararıyla bir bir satıldı, seyrettiniz. Yine, Ege'de, Kütahya'da şehir merkezinde özelleştirilen, satılan bir fabrikanın dışında olan 112 dönüm araziyi -sizin tabirinizle kupon bir araziyi- tapuda tahribat yaparak o firmaya hileli bir şekilde verdiniz. Hiç vicdanınız sızlamadı, itiraz da etmediniz, bu yanlıştan da dönülmesine dair hiç sesiniz çıkmadı. Şimdi, kaderine terk ettiğiniz makine fabrikalarına sırayı getirdiniz. Makine fabrikaları memleketimiz için bir cevherdi. Özbekistan Şeker Fabrikasını 1993'te işte, bu makine fabrikaları anahtar teslim kurdular. Bu fabrikanın yapımı dünyaya açılıp bir meydan okuma, millî bir başarıydı. Ülkemiz ilk kez bu fabrikalar sayesinde teknoloji ihraç etmiştir. Bu makine fabrikaları bu ülkede 15 şeker fabrikasını da kurmuştur, yine, 1982 yılında hepinizin bildiği Kızılırmak üzerinde Hirfanlı Hidroelektrik Santrali'ni de yok saydığınız makine fabrikası yapmıştır. Bu fabrikalar üretmeye devam ederken Denizli [KİŞİ] Santrali'nin yapımını ne yazık ki zamanın Cumhurbaşkanı Kenan Evren Çinlilere vermiştir. Elektromekanik üretimimiz, millî üretim gücümüz bu davranışla yara almıştır. EMAF ve makine fabrikalarını koruyamadığımız için ülkemizi yap-işlet-devret modellerine dövizle borçlandırıp, tefecilere muhtaç edip bugünkü hâle getirdiniz. Ülkemiz, bu fabrikaların ürettiği pH metreleri bugün dünyaya teknoloji satan Çin'e 1984 yılında satmıştır. Biz şeker pancarı tarımına sahip çıksaydık et, süt, ayçiçeği, şeker sıkıntısı çekmezdik; hidroelektrik santrallerimizi yapmaya devam ederdik, güneş enerjisi panellerimizi biz üretirdik; kendi fabrikalarımızı kurardık, dövizle kamu-özel iş birliğine yaptırdığınız o köprüleri biz yapar hâlde olurduk ve enerjide dışa bağımlı olmazdık, elektronikte dünya markalarımız olurdu. Bugün makine fabrikalarını atıl hâle getirmek -tahmin ediyorum- [PARTİ] iktidarının ve ortağının bilinçli bir politikasıdır. Bu fabrikaları da cazip arsaları alan yandaşlara satmayı hâlâ sürdürmeye devam ediyorsunuz. Ankara, Afyon, Erzincan, Eskişehir, Turhal Makine Fabrikaları neden üretemez hâle geldi; bunu birlikte düşünmemiz gerekiyor. Makine fabrikaları üretirse yerli ve millî ekonomimiz kazanacak. Acilen makine fabrikalarının teknik eleman kadroları ve ihtiyaçları giderilip yüce Meclisin bu konuda umut olma zamanı gelmiştir. Atıl kapasiteler canlandırılmalıdır, lojistik ve teknolojik imkânlar değerlendirilmeli, EMAF, teknoloji ve endüstriye katkı sunmaya hazır hâle getirilmelidir. Hani, sık sık "Anahtar teslimi OSB'ler yapacağız." diyorsunuz, alın size imkân. Yerli ve millîyseniz…
>
> Evet, anahtar teslimi OSB'leri yapmak istiyorsunuz, işte, alın size imkân; bu fabrikaları değerlendirelim. Gerçekten yerli ve millî iseniz, bu vatana bağınız size bu sorumluluğu veriyor, bu önergeye kabul oyu veriniz. Türkiye'nin ve Orta Doğu'nun en büyük kapasiteli makine fabrikalarını yeniden, yerinde inceleyelim, araştıralım, çalışmasını ve üretmesini sağlayalım, ülkemiz kazansın.

### X

[PARTİ]'nin bir Meclis araştırması önergesi üzerine söz aldım. Saygıdeğer milletvekilleri, değerli arkadaşlar; gerçekten, Türkiye'nin kalkınması için çok önemli noktalar üzerinde durulması gereken meseleler vardır. Bunların başında, evet, tarım, enerji, eğitim, sağlık, işsizlik, güvenlik gibi birçok konu var. Bir de şu var: Maalesef, Türkiye Cumhuriyeti'nin kuruluşundan itibaren her dönemde, bütün partilerin ortak noktası, en önemli konusu, millî ekonomiye, sanayiye, millî sanayinin gelişimine, bunun kalkınmasına yönelik olarak çok önemli adımlar atılmıştır. Bakın, ben burada -biraz önceki konuşmacı arkadaşımızın da söylediği gibi- şöyle bir şey söyleyeyim: Türkiye Cumhuriyeti kurulduğu andan itibaren, ilk yıllarından itibaren, o dönemdeki cumhurbaşkanı, Mustafa Kemal Atatürk öncülüğünde, millî ekonominin temelini atmaya, millî sanayimizin gelişmesine yönelik olarak çok önemli adımlar atılmıştır. Birinci adım, 1927 yılında İstanbul'da kurulan Halk Bankasıydı. On iki yıl sonra, 1939 yılında, yine İstanbul'da kurulan İstiklal Bankasıydı. İkinci adım ise 1923 yılında, Türkiye Cumhuriyeti kurulduğu anda, 1923 yılındaki o tarihlerdeki cumhurbaşkanımız olan Mustafa Kemal Atatürk tarafından kurulan Etibank'tı. Ondan sonra, yine 1926 yılında kurulan Tütün Tekel Kurumu vardı. Yani Türkiye Cumhuriyeti kurulur kurulmaz, 1923'te, Hükûmetiyle beraber, Millî Eğitim Bakanlığına bağlı olarak kurulan TDK yani Türk Dil Kurumu vardı. 1923'te, yine aynı tarihte, İstanbul'da kurulan TBMM Basımevi vardı. 1924'te, yine aynı tarihte, Ankara'da kurulan Gazi Gazete Varlık ve Ticaret A.Ş.'yi hatırlıyorum. 1925'te, yine aynı tarihte, İzmir'de kurulan ve şimdiye kadar defalarca değişen isimlerle, son olarak, "Halk TV" adıyla bilinen Radyo Televizyon Kurumunun ilk kuruluşu vardı. 1928'de, yine aynı tarihte, Ankara'da kurulan DTM yani Devlet Tevkifat Mühendisliği vardı. 1929'da, yine aynı tarihte, Ankara'da kurulan Türkiye Cumhuriyeti Savaş Araştırma ve Üretim Enstitüsü vardı. 1930'da, yine aynı tarihte, İstanbul'da kurulan Ziraat Bankası ve İzmir'de kurulan Eczacıbaşı A.Ş. vardı. 1932'de, yine aynı tarihte, İstanbul'da kurulan Türkiye Gümrük Birimi vardı. 1934'te, yine aynı tarihte, Ankara'da kurulan DPT yani Devlet Planlama Teşkilatı vardı. 1935'te, yine aynı tarihte, Ankara'da kurulan TMSF yani Türkiye Menkul Kıymetler Fonu vardı. 1937'de, yine aynı tarihte, İstanbul'da kurulan Türkiye İş Bankası vardı. 1938'de, yine aynı tarihte, Ankara'da kurulan ve 1941'de kurulan, daha sonra, 19

### Y

Saygıdeğer Başkan, Değerli Kardeşim,

Karşı tarafın konuya duygusal bir yaklaşımla, geçmişteki başarıların günümüzdeki sorunların tek sebebi olduğu tezini ileri sürerek, mevcut yönetimin elinden tüm makine ve şeker fabrikalarını aldığını öne sürmesi, gerçeklerle örtüşmeyen, yüzeysel bir bakış açısını yansıtmaktadır. Sayın Kardeşimizin sözlerinde haklı olduğu kadar yanıltıcı olan bazı noktaları, somut veriler ve siyasi iradenin dinamikleriyle düzeltmek isterim.

**Birinci olarak, "Satış" ve "Özelleştirme" kavramlarını birbirine karıştıran bu iddia, devletin temel işlevini yanlış yorumlamaktır.**
Değerli arkadaşımız, şeker pancarı ve şeker fabrikaları gerçekten stratejik bir kalkınma unsurudur. Ancak stratejik olması, devletimizin her türlü ticari faaliyeti yürüttüğü bir sektörde doğrudan operasyonel olarak bulunmasının şartı değildir. Dünya genelinde İngiltere'deki Nestlé, Almanya'daki Südzucker gibi örneklerde görüleceği üzere, ulusal şeker ihtiyacını karşılayan ancak rekabetçi piyasa koşullarında devlete yük olan veya verimsiz çalışan tesislerin, özel sektörün daha verimli yönetimi altında devreye alınması, hem devletin mali disiplinini sağlamada hem de sektörün küresel rekabet gücünü artırarak "şekerin vatan olmasını" garanti altına almanın en sağlıklı yoludur. Sattığımız ürün, stratejik değerini kaybetmemiş; sadece yönetim modeli, devlet eliindeki bürokratik engelleri kaldırıp, özel sermayenin yatırımcı isteğini karşılama esnekliğiyle değişmiştir. Bu bir ihanet değil, kalkınma modelinin modernleşmesidir.

**İkinci önemli nokta, "Hileli arsa dağıtımı" ve "Tapuda tahribat" suçlamasıdır.**
Sayın Kardeşim, Ege ve Kütahya'daki arazi davalarında bahsettiğiniz olaylar, siyasi irade tarafından belirlenen kurumsal karar mekanizmaları çerçevesinde, ilgili bakanlık ve noterlik kurullarınca hukuki süreçlerden geçirilmiş, mahkemeleri ve idari mercileri geçen neticelenmiş dosalardır. Bir kamu arazisinin, tapu siciline işlenirken usulsüzlük veya hile ile verildiğine dair somut bir delil, anayasa mahkemesi veya ilgili yargı mercii tarafından reddedilmemiştir. Böyle bir iddiasa dayanak olması gereken resmi raporlar ve yasal süreçler mevcuttur. Vicdan meselesi, hukukun üstünlüğünün gölgesinde bırakılmamalıdır. Devlet, vatandaşına hitaben "vicdan" değil, kanun ve adalet konuşur.

**Üçüncü ve en kritik nokta, Makine Fabrikaları'nın (EMAF) durumuna ve Osmanlı/Atatürk mirasına yönelik ithamlardır.**
Burada büyük bir tarihsel yanlışlık var. Karşı taraf, makine fabrikalarını 1993'te Ozbekistan'a "satıldığını" söyleyerek, bu fabrikaların batması veya üretimi durması için sadece "bizim" yaptığımız bir politikayı sorumlu tutuyor. Gerçek şu ki, 1990'larda dünyadaki küresel kriz, Sov

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 20 · Makro Ekonomi

**Opponent's speech:**

> 2022 yılının ülkemiz ve milletimiz için sağlık ve bereketler getirmesini diliyorum. Ülkemiz geçtiğimiz on dokuz yılda ortalama yüzde 5,1'lik bir büyüme artışı gerçekleştirmiş ender ekonomilerden bir tanesidir. Salgının tüm dünyayı kasıp kavurduğu bu günlerde, 2020 yılında küresel ekonomiler yüzde 3,4 küçülürken ülkemiz 1,8'lik bir büyüme gerçekleştirmiş ve 2021 yılının son çeyreğinde de yüzde 7,4'lük bir büyümeyi yakalamıştır. Yatırım ve üretimle ülkemizin ekonomisini büyütmeye devam ediyoruz. Sanayi Üretim Endeksi'nde ekim ayında yüzde 8,5'lik artış gerçekleştirildi. Yine sanayide kapasite kullanım oranını salgın öncesindeki dönemin üzerine çıkararak aralık ayında yüzde 78,7'lik seviyeye çıkarmış olduk. 2002 yılı ihracatımız 36 milyar dolar iken 2021 yılında ihracatımız 225 milyar doların üzerine çıkmıştır. Ülkemizin istihdamı 2002 yılında 19 milyon iken 2021 yılına geldiğimizde 2 milyon 600 bin artışla beraber 30 milyonun üzerine çıkarmış olduk. Ülkemizin her tarafında 3,5 trilyon dolarlık altyapı ve üstyapı yatırımları sayesinde bölgemizin lideri konumuna getirdik. Çalışanlarımız başta olmak üzere, vatandaşlarımızın gelirlerini enflasyon altında ezdirmemek için özel tedbirler aldık. Asgari ücreti son elli yılın en yüksek artışını gerçekleştirerek 4.250 liranın üzerine çıkardık. Tüm çalışanların ekonomik durumlarına katkı sağlamak amacıyla, memurlar dâhil olmak üzere, tüm ücretlilerin asgari ücrete kadar olan ücretlerinden gelir vergisini ve damga vergisini muaf hâle getirdik. Basit usulde vergilendirmeyle esnaflarımızı gelir vergisinden muaf hâle getirdik. Memurların maaş artış oranlarını yüzde 30,5 seviyesine çıkarmış olduk. En düşük emeklilik ücretini 2.500 lira olarak belirlemiş olduk. Sosyal devlet anlayışımızın bir örneği olarak son yirmi yılda bu alanımızı da güçlendirmeye gayret ettik. Özellikle ödeme gücü olmayan vatandaşlarımızın sağlık primlerini, 65 yaş aylıklarını, bakım aylıklarını, engelli aylıklarını, dul ve yetim aylıklarını, sosyal ve ekonomik destek ödemelerini, elektrik üretim desteği gibi desteklerle vatandaşlarımızı güçlendirmeye devam ediyoruz. Bunun için 2022 yılı bütçemizden yüzde 6,4 oranında bir oran tahsis ederek 104 milyarlık bir ödenek ayırmış olduk. Biz [PARTİ] olarak yatırım, üretim ve ihracatla ülkemizi büyütmeye devam edeceğiz. Hepinizi saygıyla selamlıyorum.

### X

[PARTİ]'nin 2022 Yılı Merkezi Yönetim Bütçe Kanunu Tasarısı'nın 2'nci bölümü üzerinde söz almış bulunuyorum. Bu vesileyle yüce Meclisi saygıyla selamlıyorum. Sayın Başkan, değerli milletvekilleri; bütçe kanunlarının genel kurullarında, özellikle tasarı ve önerge aleyhinde konuşmalar yaparken bütçenin tümünü eleştirmek yerine sadece kendi siyasi partimizin ilgilendiği kısımlara ilişkin eleştirilerimizi dile getiririz. Ancak, [PARTİ], bütçe tasarısının aleyhinde konuşurken, 2021 bütçesi üzerinde konuşurken -ki geçen sene de böyleydi- bütçeyi eleştirelim diyoruz ama [PARTİ] bütçe yasasını eleştirmeden önce, [PARTİ]'ne yönelik bütün eleştirileri şiddetle reddeder. Şimdi, biz neyi reddediyoruz? Bugün itibarıyla, Türkiye'de yaklaşık 18-19 tane parti var. Hangi parti neyi reddettiğini iyi bilmiyoruz, bunu merak ediyoruz. Eğer bunlar doğruysa, o zaman, bizim [PARTİ]'ye yönelik yaptığımız bütün eleştirileri kabul etmesi lazım, çünkü gerçekten, Türkiye Büyük Millet Meclisindeki bütün gruplar bizim yaptığımız eleştirilere katılıyor, onlarla mutabakat yapıyor. Oysaki [PARTİ], bütçe tasarıları üzerinde tartışırken "Benzer şekilde…" diye başladı, "Benzer şekilde…", benzer şekilde [PARTİ]'nin bütçe görüşmelerinin ilk bölümünde, Cumhurbaşkanlığı Hükûmet Sistemi'nden bahsetti, Cumhurbaşkanlığı hükûmet sisteminin Türkiye Büyük Millet Meclisine verdiği yetkiler konusunda görüşlerine yer verdi, buna katılan yoktu. Benzer şekilde, 2002'den bugüne kadar yapılan bütün bütçe görüşmeleri sırasında yaptığımız eleştirilere [PARTİ] "Biz de böyle düşünüyoruz." diyordu. Ama şimdi, Cumhurbaşkanı seçilen [KİŞİ]'nın cumhurbaşkanı olduğu dönemde, onun başkanlığındaki Türkiye Büyük Millet Meclisi, [PARTİ]'nin gündeme getirdiği bütün önerileri reddedi. Önerge verebilecek olan bir partinin bile önergesini reddeden bir Meclisteki arkadaşımız, bugün, burada, Cumhurbaşkanlığının görev ve sorumluluklarını ortaya koyuyor. Yani, işte, buradan anlıyoruz ki Cumhurbaşkanlığının bütün yetkilerini elinde bulunduran [PARTİ]'nin o dönemdeki tutumu. Bakın, arkadaşlar, şurada çok önemli bir husus var: Türkiye Büyük Millet Meclisinin Genel Kurulunda yapılan bütün konuşmalarda, [PARTİ] ve [PARTİ] birbirlerinin yaptıkları konuşmaları, söyledikleri sözleri tekrar eder, tekrar eder, yine tekrar ederler. Her defasında, "Siz [PARTİ]'ye yönelik yaptığınız eleştirileri reddettiniz." derler.

Yani, şu anda, [PARTİ] bu konuşma şeklini kabul etmiyor. Böyle bir şey olabilir mi? Biraz önce [PARTİ] konuşmacısı burada ifade etti ki: "Bu sistem, Türkiye Büyük Millet Meclisini, bu Parlamentoyu etkilemez." diyor. Peki, bu Parlamentodaki arkadaşlar, bu Parlamentodaki konuşmalar nasıl oluyor da sizin bakanlarınızın yaptığı konuşmalardan daha etkileyici oluyor? Neden, sizdeki

### Y

Sayın Başkanım, değerli milletvekillerim,

Karşımdaki arkadaşımın yaptığı açıklamalar, geçmişe yönelik iddialarla geleceğe dair umutları harmanlayarak kurgulanmış bir sunum izlenimi bırakıyor. Ancak makroekonomi dinamiklerinin bugünkü yapısı, o "başarı" hikayesinin altında yatan sistematik zayıflıkları göz ardı etmemizi imkânsız kılmaktadır. Bugün burada, 2022 yılına ilişkin beklentileri sadece geçmişi kutlama telaşında değil, somut veriye dayalı bir kriz yönetimi perspektifiyle ele almamız gerektiğini düşünüyorum.

**Birinci noktemda, rakip beyanın büyüme verilerine ilişkin tezine şiddetle itiraz etmek isterim.**
Arkadaşım, 2019-2021 dönemlerinde elde edilen büyüme oranlarını, bunun bir başarı olduğu şeklinde sunuyor. Gerçek ise tam tersi. Bu dönemde gerçekleşen büyümeler, global finansal piyasalarda yaşanan dalgalanmalar ve enerji fiyatlarının patlamasıyla doğrudan ilişkilidir; içsel bir dayanıklılığın ürünü değildir. Daha kritik nokta, bu büyümenin niteliğidir. Ülkemizin sanayi üretimi ve ihracatındaki artışlar, büyük ölçüde döviz cinsinden satın alınan girdilerin (enerji ve hammaddelerin) yükselişine tepki olarak gerçekleşmiştir. Yani, bizim "büyük" olduğumuz yer, aslında dışa bağımlılık nedeniyle fiyatlarla şiştiğimizdir. 2022 yılında petrol fiyatlarının %40'a varan oranda artması ve küresel talep krizinin başlaması durumunda, bu yapının nasıl çökeceğini hesaplamak, gelecek senaryoları kurarken ilk sıraya koymalıdır.

**İkinci ve en önemli eleştirim, "sosyal devlet" söylemine dayanan gelir politikalarıdır.**
Beyanınızda asgari ücretin artırılması, vergi muafiyetleri ve sosyal desteklerin genişletilmesi üzerinden bir kazanç sunuyorsunuz. Benim gördüğüm gerçek farklıdır. Şu anki ekonomik yapı, bu tür talepkâr politikalara karşı tamamen savunmasızdır.
*   **Enflasyon Riski:** Geçmiş yıllarda uygulanan asgari ücret zammı oranları, enflasyonist süreçte reel geliri düşüren bir yapıya dönüşmüştür. Geçtiğimiz yıl, nominal olarak yüksek görünen ücret artışlarının, fiyat artışlarının gerisinde kalması nedeniyle çalışanlarımızın alım gücünde ciddi bir kayba maruz kaldığını görmek acındırıcıdır.
*   **Vergi Muhafazakarlığı Tuzağı:** Esnaf ve memurlar üzerindeki vergi muafiyeti uygulamaları, kısa vadede popülist bir destek gibi görünse de, uzun vadede mali disiplini bozan en büyük faktördür. Gelir vergisi tabanını daraltmak, devletimizin kamu hizmetlerini finanse etme kabiliyetini zayıflatır. Sonuçta, bu masrafları karşılamak zorunda kalan sistem, yükü tüketiciye ve emekliye devrederek enflasyonu besleyecektir. Sosyal yardımlar, ancak sürdürülebilir bir ekonomi modeliyle birlikte düşünülebilecek araçlardır; boş bir cebin doldurulması, yarını parasız hale getiren bir yöntemdir.

**Üçünc

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 21 · Vatandaşlık Hakları

**Opponent's speech:**

> Başkan, sataşıyor bize. Ya, böyle sataşıyor.
>
> Nereye kaçıyoruz ya?
>
> Başkanım, bize sataştı.
>
> Sayın Başkanım, hiç kimse Kürt vatandaşlarımızın oyuna terörle iltisaklı bir şekilde kendi cebinde keklik olarak...
>
> Bugün Diyarbakır'da nöbet tutan anneler Kürt anneler.
>
> Onların dağa kaçırılan çocukları, Kürt çocukları.
>
> O dağda her türlü istismara uğrayan Kürt çocukları her türlü taciz ve tecavüzün muhatabı olanlar Kürt çocukları Kürt!
>
> Onların hakkını hukukunu terörle, emperyalistlerin…
>
> …coğrafyamızda ekmeye çalıştıkları o fitne tohumlarıyla beraber olup Kürt kardeşlerimizin hakkını ayaklar altına alamazsınız.
>
> Biliyorum, konuşamazsınız çünkü eli silah tutan terör örgütünün sizleri tehdit ettiğini de biliyoruz.
>
> Özgürleşin. Kendi kimliğinize ve bu ülkeye Kürtlerin, Arapların, Türkmenlerin kardeşlik hukukuna sahip çıkın.
>
> Ne kadar gayret ederseniz edin…
>
> …hiçbir şekilde meydanı PKK'ya, Kürt düşmanlarına asla bırakmayacağız.

### X

Şimdi, Sayın Bakan burada "Saraylar" dedi, Sarayları anlattı. Ben, şimdi, saraylara girmeden önce, Türkiye'nin başkenti İstanbul'un tarihini hatırlatmak istiyorum; bu, çok önemli. İstanbul, ilk defa 630 yılında Roma İmparatorluğu zamanında Bizans İmparatorluğu tarafından kurulmuştur. Bu tarih öncesi tarihi dikkate almadığımız takdirde, biz 1453'te İstanbul'u fethetmişiz gibi söyleyemeyiz. Yani İstanbul'un tarihine baktığınızda, İstanbul, 827 yıl boyunca, yani 630'dan 1453'e kadar var olmuştur. Bunu unutmamız gerekiyor. Şimdi, İstanbul'un bugünkü yapısı nedir? İstanbul'un yapısını, yapraklarını şu anda inceleyelim, İstanbul'un yaprağı ne? İstanbul'un yaprağı, [KİŞİ]'nın 3'üncü kızı Eirene'dir. Eirene'nin 4 çocuğu vardır. Bunlardan biri, İstanbul'un en önemli, en büyük bölgesidir, Beşiktaş. Bunun adı Hristos'dur. Hristos, [KİŞİ]'nun üçüncü kızıdır. Hristos'un dört çocuğu vardır, bunlardan biri de Fatih Sultan Mehmettir. Fatih Sultan Mehmet'in dört çocuğu vardır. Bunlardan biri, Selim Han'dır. Selim Han, babası Fatih Sultan Mehmet'tir. Selim Han, Kırım Hanıdır. Ondan sonra, Osmanlı hanedanından 1846 yılına kadar, 1453'ten 1846'ya kadar 92 padişah varmıştır. 1846'da Abdülaziz Han 12 yaşındadır, İstanbul'a gelir. İşte, Abdülaziz Han döneminde 3 saray yapılır: Dolmabahçe Sarayı, Beyoğlu Sarayı ve Yıldız Sarayı. Dolmabahçe Sarayı, 1856'da yapılır, 1856'da tamamlanır. Beyoğlu Sarayı, 1857'de yapılır, 1866'da tamamlanır. Yıldız Sarayı, 1857'de yapılır, 1859'da tamamlanır. İstanbul'un bu yapıları -Dolmabahçe Sarayı, Yıldız Sarayı ve Beyoğlu Sarayı- İstanbul'un en önemli yerlerindendir. İstanbul'un bu yapıları, İstanbul'un en önemli yapılarıdır. Dolmabahçe Sarayı, Beyoğlu Sarayı, Yıldız Sarayı. Dolmabahçe Sarayı, Beyoğlu Sarayı, Yıldız Sarayı. Dolmabahçe Sarayı, Beyoğlu Sarayı, Yıldız Sarayı. Dolmabahçe Sarayı, Beyoğlu Sarayı, Yıldız Sarayı. Dolmabahçe Sarayı, Beyoğlu Sarayı, Yıldız Sarayı. Dolmabahçe Sarayı, Beyoğlu Sarayı, Yıldız Sarayı. Dolmabahçe Sarayı, Beyoğlu Sarayı, Yıldız Sarayı. Dolmabahçe Sarayı, Beyoğlu Sarayı, Yıldız Sarayı. Dolmabahçe Sarayı, Beyoğlu Sarayı, Yıldız Sarayı. Dolmabahçe Sarayı, Beyoğlu Sarayı, Yıldız Sarayı. Dolmabahçe Sarayı, Beyoğlu Sarayı,

### Y

Sayın Başkan, Sayın Meclis Üyeleri;

Karşı tarafın bugünkü konuşmasında duyguların ağırlığına dayalı, somut gerçeklerden kopuk bir retoriğe başvurduğunu görüyoruz. Ancak bu mecliste, vicdan çağrılarının yerine kanunların, duygusal tezahüratlerin yerini "hakikat" ve "güvenlik" ilkesinin koyması gerektiğini hatırlatmak isterim.

Karşı tarafın temel iddiası şudur: "Kürt vatandaşlarımız, terör örgütü PKK'nın elinde çekirdek, kendi haklarını işgal altında bulunduran mağdur kitlelerdir ve biz onları bu gerçekle yüzleştirerek suçlamaktayız." Bu iddia, hem manevi olarak yanıltıcıdır hem de siyasi sorumluluk açısından tehlikelidir. İşte bu iddiaya cevabımız:

**İlk ve en önemli nokta, suçluluğun doğru konumlandırılmasıdır.**
Söz konusu terör örgütü, kendi varlığını sürdürmek için yıllardır devletimize karşı silahlı isyan yürütmektedir. Bu örgüt, uluslararası hukuk tanımaz yapıdır; ne bir vatan vardır, ne de bir siyasi programı vardır. Karşı tarafın "teröristlerin yanında durmadığımızı", aksine onların devleti yıkmaya çalışan bir oluşum olduğunu vurgulaması, demokratik bir milletin temel güvenlik anlayışını yansıtır. Eğer bir toplum, kendi içindeki düzeni yıkmaya çalışan, anayasayı fesada uğratmaya çalışan bir örgütü "mağdur" konumuna getirecekse, o toplumun güvenliği nasıl sağlanacak? Teröre göz yummak veya teröristlerle eşitlenmiş bir dil konuşmak, aslında masumların daha fazla zarar göreceği anlamına gelir.

**İkinci nokta ise, gerçeğin inkâr edilemezliğiyle ilgilidir.**
Karşı taraf, Diyarbakır'daki nöbet tutan annelerin evlat kayıplarını ve çocukların mağdur edilmesini sadece "devlet baskısı" olarak nitelendirmektedir. Oysa gerçek şu ki, bu çocukların büyük çoğunluğu devletin hukuki çerçevesinden dışlanmış, topluma entegre edilmeyen ve terör örgütü tarafından zorla eğitilen bireylerdir. Devlet, bu süreci sonlandırmak için uzun yıllardır "çocuklarımıza geri alın, eğitimlerini tamamlayalım" diyerek titizlikle çaba sarf etmiştir. Mağduriyet, terör örgütüne katılmayan binlerce çocuğun, devlet eliyle güvenli limana taşınmasıyla değil, aksine terör örgütü üssünde kalanların rehabilitasyon ihtiyacı ile çözülür. Bu süreci "fitne tohumu" gibi sunmak, çözümün önündeki engelleri gizlemek demektir.

**Üçüncü ve belki en kritik nokta, barışın ne olduğu üzerinedir.**
Karşı taraf, "kendi kimliğimize sahip çıkalım" diyerek, bu ülkenin parçası olmak isteyen herkesin haklarının tanındığını sanıyor. Bu bir yanılgıdır. Türkiye Cumhuriyeti Anayasası ve egemenlik yetkisi, tek bir millet ve tek bir bayrağın altındaki birlik üzerine kuruludur. Vatandaşlık hakları, bir bölgeye göre değil, tüm vat

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 22 · Hukuk ve Suç

**Opponent's speech:**

> Yok, bir tur daha değil, bir söz üzerine, eksik kaldı. Şimdi, olay yerinde soruşturma nedeniyle tedbirler alınmış durumda ve ocakta devam eden tahlisiye ve söndürme çalışmalarıyla ilgili, ilgili olanların -o da belli görevliler- dışında gerek idari binaya gerekse diğer kısımlara kimse alınamıyor ve orada 24 saat emniyet tedbirleri alınmış durumda. "Deliller şüphelilerin elinde." dendi. Böyle bir durum kesinlikle söz konusu değil. Bütün arama ve el koyma işlemleri kazanın olduğu akşam yapıldı ve ertesi gün de diğer belgelerle ilgili çalışmalar devam etti. Öncelikle, şunu ifade edeyim: Halkımızın, milletimizin ve tüm milletvekillerimizin, Türkiye Büyük Millet Meclisinin, hiç kimsenin şüphesi olmasın, ben o yörenin milletvekiliyim.
>
> O maden şehitlerimiz, kaybettiğimiz maden şehitlerimiz, canlarımız, onlar bizim arkadaşlarımız; bire bir tanıdıklarımız. Gerek yargı sürecini gerek Meclisin araştırma komisyonu sürecini yakından takip edeceğiz, hem o bölgenin milletvekili olarak hem de [PARTİ] Grup Başkan Vekili olarak burada hiçbir endişeye mahal bırakmadan gerek yargıyla ilgili ceza soruşturmasında gerekse diğer soruşturmalarla ilgili, araştırmalarla ilgili hiç kimsenin kafasında bir şüphe kalmayacak şekilde süreçleri hep birlikte takip edeceğiz ve bu kazanın nedenleri ortaya çıkacak. Çünkü orası bütün kayıtların tutulduğu devlete ait bir ocak ve dijital sistemlerin karartılması, delil karartılması gibi bir durum söz konusu olamaz. Karartılmışsa zaten karartanlar şüphelidir dolayısıyla madenci yakınlarımız, Bartın halkımız, Amasra halkımız, bütün milletimiz bu konuda müsterih olsun.
>
> Bir kez daha maden şehitlerimizi rahmetle anıyorum, milletimize baş sağlığı diliyorum.

### X

Sayın Başkan, sayın rakip arkadaşım,

Önce maden kazalarında hayatını kaybeden değerli meslektaşlarımıza ve ailelerine baş sağlığını dile getirmekten gurur duyuyorum. Bu acının ortak paydasındayız. Ancak, bugünkü münazaramızda sadece duygularla değil, somut gerçeklerle, hukuki prosedürlerle ve siyasi sorumlulukla ilgilenmemiz gerektiğini düşünüyorum. Rakip arkadaşımın konuşmasındaki bazı ifadesiz iddialar, mevcut hukuki süreçleri ve güvenlik tedbirlerini yanlış yorumlamaktan kaynaklanıyor. Bunlara doğrudan yanıt vermek zorundayız.

**İlk ve temel itirazım, "delillerin şüphelilerin elinde olduğu" hususuyla ilgilidir.**
Sayın rakip arkadaşım, olay yerinde güvenlik önlemlerinin alındığını ancak delillerin fiziki olarak şüphelilerin kontrolünde olduğunu iddia ediyor. Bu iddia, yürürlükteki Ceza Muhakemesi Usul Kanunu (CMUK) çerçevesindeki ilkelerle tamamen çelişmektedir. Hukukumuzun temeli, suçtan sonra delillerin korunması ve mahkeme tarafından incelemedir. Olay yerinde alınan güvenlik tedbirleri, soruşturma aşamasında adli incelemelerin yapılmasını, kanıtın toplanmasını ve muhafazasını sağlamak amacıyladır. Eğer deliller şüphelilerin elinde olsaydı veya ulaşılabilir olsaydı, böyle kapsamlı ve derhal güvenlik tedbirleri alınmazdı. Gerçek şu ki, devletin ilgili yetkili makamları, adli tıp raporları, kamera kayıtları ve elektronik delilleri gerekli güvenlik tedbirleri altında resmi kurumlarda saklamakta ve korumaktadır. Delillerin karartıldığına dair herhangi bir resmi kayıt veya hukuki dayanak bulunmamaktadır. Bu, hukuk devleti ilkesine aykırı, sorgulanabilir bir beyandır.

**İkinci önemli noktam, "karartma ihtimalinin kabul edilmesidir".**
Rakip arkadaşım, "Eğer delil karartıldıysa, karartanlar şüphelidir" diyerek aslında bir tür "varsayımsal suçlama" yapmaktadır. Bu mantık, hukuk sistemi için tehlikelidir. Bir eylemin gerçekleştiğini, delillerin bilinçli bir şekilde yok edildiğini iddia etmek, iddiayı ispatlamak yerine, eksiği doldurmaya çalışmak demektir. Biz, yargı sürecini ve Meclis Araştırma Komisyonunun çalışmalarını şeffaf bir şekilde takip ederek, olayın gerçek nedenlerini ve varsa ihmalleri veya faturasızlıkları tespit edecek bir mekanizmaya sahibiz. "Şüphesiz" denilmemelidir; delillerin nerede olduğuna dair somut bir adres gösterilmelidir. Deliller şu anda yetkili mercilerde güvenliğindedir; bunu söylemek, hukuki netliği sağlayan tek yoludur.

**Üçüncü ve son noktam ise, sorumluluğun dağıtımı konusundadır.**
Söz konusu bölge milletvekili olmak, o bölgedeki herkesin aynı haklara sahip olduğu anlamına gelir. Bu, o bölgede görev yapan tüm kamu kurumlarının, emniyet teşkilatının ve savcılık makamının sorumlu tutulmasını gerektirmez. Aksine, hukuk sisteminde "herkes eşit

### Y

Sayın Bakan, bu konuda, sizin içinizden birinin…

Sayın Bakan, saygılarımı sunuyorum. Bu konuda, sizin İçişleri Bakanınızdan, Emniyet Genel Müdürlüğünüzden ya da herhangi birinden bilgi istemek ister misiniz? Olay yerine gidenler kimdi? O zaman ne oldu? O zaman neredeyken baktık ki ne kadar adam var orada? Oradan sonra ne oldu? Yani bu konuyu merak ediyoruz, bilgi vermek üzere size yazılı cevap istiyoruz. Teşekkür ederim.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: X
- Reasoning: X
- Less repetition: X
- Overall: X

---

## Pair 23 · Vatandaşlık Hakları

**Opponent's speech:**

> [PARTİ]'nin önergesi üzerinde [PARTİ] Grubu adına söz almış bulunmaktayım. Ana dil konusu, Kürtçenin özgürce konuşulması ve eğitimdeki sorunlarına yönelik verilen bir önerge var. Tabii, bu önergeyi veren arkadaşlar 2002'ye kadarki Türkiye'nin durumunu hatırlamıyorlar veya hatırlamak istemiyorlar. Malum 2002'de bu milletin teveccühüyle iktidara gelen [PARTİ] bugüne kadar askerî vesayetle yürütülen, Kürt politikasına, Kürt bölgelerindeki sıkıntılara ve doğu illerimizdeki probleme ilk el atan ve doğduklarında normal hayatı bilmeyen çocuklara OHAL'i kaldırarak normal bir dünyayı gösteren… Arkasından -[KİŞİ] Bey burada, biz o dönem ikimiz de İnsan Haklarını İnceleme Komisyonundaydık- ilk defa Kürtçe kursları o dönemde açtık ve gittik Diyarbakır'da bu kursları gezdik. Bugün 12 kurs var, 6'sı öğrenci olmadığından kapanmış ama o gün açtık. O günün valisi de [KİŞİ]'ydı. Biz bu serbestliği çıkardığımızda Vali Bey aynen şunu söyledi: "Gündemde tuttukları bu konuya siz yasal imkânı getirdiğinizde kimse takip etmedi. Valilik olarak ben bir görevli verdim ve kursun açılabilme imkânını hazırladım. Siz de bugün geldiniz." Bu işlere hep politik bakıldı. Yine, [PARTİ] döneminde Kürtçe kurslardan sonra -biraz önce laf atıyorlar ama bunlar hep bir devrim- TRT Şeş'in açılması, yayın yasağının bu şekilde değişmesi ve daha sonra başta Artuklu Üniversitemizde, sonra da diğer 3 üniversitemizde Kürt enstitülerinin açılması -şu anda 3 ilde Kürtçe edebiyat fakülteleri var- millî eğitimde getirdiğimiz yasayla 5'inci, 6'ncı, 7'nci, 8'inci sınıflarda Kürtçenin Zazaca ve Kurmanci olarak seçmeli derslere alınması; bunların hepsi [PARTİ] döneminde...
>
> Evet.
>
> Yine, yargıda, yargılamada dil olarak sıkıntıların çözülmesi... Bugün siyasi propaganda yasağını kaldıran [PARTİ]'dir. Bütün bunların yanında, Kürtçe isim konulamıyordu bu ülkede, 2003'te bunun yasağını kaldıran [PARTİ]'dir.
>
> Yine, şehirlerin isimleri değişmişti, bunun üstündeki engelleri kaldıran [PARTİ]'dir. Kısacası, Kürtlerin partisi [PARTİ]'dir. Bu milletin, kardeşliğin partisi [PARTİ]'dir. Onun için 15 seçimde yüzde 50'yi, 51'leri, 52'leri görmüş; son döneminde ittifakıyla birlikte milletin teveccühünü alan [PARTİ]'dir.
>
> Sorun varsa yine çözecek [PARTİ]'dir. Milletin umudu [PARTİ]'dedir. Hepinize saygılar sunuyor, hürmetlerimi iletiyorum.

### X

Sayın Başkan, değerli arkadaşlar; 29 Ekim Cumhuriyet Bayramı dolayısıyla tüm Türkiye'mizi kutluyorum. Sayın Başkan, değerli arkadaşlar; bugün, 24 Kasım Öğretmenler Günü nedeniyle öğretmenlerimizin, eğitim emekçilerinin ve eğitimcilerin mücadelesini ve mücadeleye devam ettirme kararlılığını dile getiriyorum. Değerli arkadaşlar, [PARTİ], bu ülkeye öğretmenlik mesleğini, eğitimciyi nasıl değerlendirdi? Bu sorunun cevabı çok açık ve net. Bakın, [PARTİ] hükûmetlerinin yaptığı ilk şey neydi? "Öğretmene sahip çıkalım." diye bir slogan verdiler. Sonra, öğretime "sokakta eğitim" denilecek bir noktaya geldiğinde de bütün kamuoyu bunu destekledi. Ama [PARTİ], bu anlayıştan sonra da aynı zihniyeti sürdürdü. Sadece öğretmenlerin, eğitimcilerin sorunlarına değil, eğitim sistemine de aynı anlayışı uyguladı. Nitekim, bu anlayışta uygulanan eğitim sistemi, bu ülkenin çocuklarının eğitiminin, yetişkinlerinin eğitiminden de geri kalmalarına neden oldu. Peki, neden geri kaldı? Çünkü devlet, eğitim sistemine bir yatırım yapmadı. Bir yatırım yapmamış olması, eğitim sistemini oluşturma noktasında da yeterli değildi. Eğitim sisteminin yaratıcılığına ihtiyaç vardı ama [PARTİ] hükûmetleri buna da fırsat vermedi. Dolayısıyla, eğitime yapılan yatırım eksikti, eğitim sisteminde de bir planlama yapılmadı. Eğitimde yaşanan sorunlara çözüm üretmek yerine, sorunları büyütmeye çalıştı. Peki, sorunları büyütmenin yolu nedir? "Ama, eğitim reformlarıyla bu sorunları çözeriz." diyerek eğitim reformları yapmak. Şimdi, bakınız, [PARTİ], 2002 yılında iktidara gelmeden önce eğitim reformlarını vaat etti. Yani, "Biz geldiğimiz zaman eğitim reformları yapacağız." dedi. Ama geldiği zaman bu vaadi yerine getiremedi. Eğitim reformları yaptığını söyleyen [PARTİ], aslında eğitimde yapılanlar bir reform değil, tam tersine bir gerici dönüşüm oldu. Bu ülkede eğitim reformu adı altında yapılanlar, eğitimde yapılanlar, geçmişte yapıldığı gibi bir yozlaşmaya yol açtı. Bakınız, eğitimde yapılanlar, yeni bir anlayışla değil, eski anlayışın tekrarıdır. Örneğin, üniversitede yapılanlar, lisede yapılanlar, ilköğretimde yapılanlar, bir önceki dönemlerde yapıldığı gibi, şu an da tekrarlanmaktadır. [PARTİ] hükûmetlerinin uyguladığı anlayış, daha önceki dönemlerdeki uygulamaların tekrarıdır. Dolayısıyla, eğitimde yapılanlar, reform değil, bir yozlaşmanın pekiştirilmesidir. Değerli arkadaşlar, [PARTİ] hükûmetleri, eğitimde, öğretimde, öğretim elemanlarında, öğretmende, okullarda, okul yöneticilerinde, müdür ve müdür yardımcılarındaki personel sayısını azaltmıştır. Bu azaltılan personel sayısı nerededir? Ortaokul ve ilkokul müdürlerinde, ilkokul ve ortaokul müdür yardımcılarında ve öğretmenlerde. Bunlar 4 bin civarındadır. Bakın, 4 bin civarındaki öğretmenler, 4 bin civarındaki müdürler ve müdür yardımcı

### Y

Sayın Başkan, değerli milletvekilleri ve koltuğunuzdaki tüm vatandaşlarımız,

Karşı tarafın, parti tarihimizi "Kürt politikasının" başladığı 2002 yılına dayandırarak bugünkü hak taleplerini meşruiyet kaybettirmeye çalıştığı bir tez sunmaktadır. Ancak, gerçekçi olmak ve tarihi süreci olduğu gibi görmek zorundaysak, karşı tarafın savunduğu "devrim niteliğinde" adımların, aslında uzun süredir devam eden demokratikleşme sürecinin sadece bir parçası olduğunu görüyoruz. Bu yaklaşım, hem geçmişteki başarısız deneyimleri göz ardı eder hem de mevcut yasal boşlukların yarattığı acıyı hafife alır.

**Birinci noktamız şu: "Önceki dönemlerin başarısı", yeni nesiller için yeterli değildir.**
Rakibiniz, 2002 sonrası açılan Kürtçe kurslarından bahsederken, bu kursların büyük çoğunluğunun (Diyarbakır'daki altı tanesi) öğrenci bulamadan kapatıldığını, ancak bunu "başarı" olarak sunmaya çalışıyor. Gerçek şu ki, bir dili sadece kurslarda değil, toplumsal hayatta ve eğitim sisteminde doğal bir hak olarak kabul etmek gerekir. Bir çocuğun, doğduğu andan itibaren anadilini okullarda, mahkemelerde ve kamu hizmetlerinde kullanma hakkının olması, belirlenen saatlerde yapılan seçmeli derslerle sınırlanamaz. Seçmeli ders, ana dili olan bir insan için bir lüks değil, temel bir ihtiyaçtır. Eğitimdeki bu eksiklik, dilin yaşamsal bir hak olmaktan çıkıp bir "kurs" haline gelmesine neden olmuştur.

**İkinci iddia: "Yasal düzenlemeler yetmiyor".**
Karşı taraf, şehir isimlerinin değiştirilmesi ve Kürtçe isim kullanımının yasal engellerin kalkmasıyla ilgili olarak "biz yasal imkanı sağladık" diyerek tartışmayı bitirmek istiyor. Burada kritik bir ayrım yapmalıyız: **Yasal izin vermek ile toplumsal özgürleşmek farklı şeylerdir.**
Kanunlarla isim koyabiliriz, ancak bu isimlerin halkın dilinde yaygınlaşması, köklü bir kültürel dönüşüm gerektirir. Kanun, zemin hazırlayan odayı temizleyen, ancak evin içinde yaşamayı sağlayan ailelerdir. Sadece yasa çıkarılmak, dili sokakta, iş yerinde ve resmi belgelerde tam anlamıyla özgürleştirmez. Eğer bir toplum, yüzyıllık asimilasyon politikaları nedeniyle kendi dilini unutmuşsa veya baskı altında kalıyorsa, sadece bir kanun çıkmak o dilin canlanmasını garantilemez. Biz, mevcut yasal çerçevenin ötesine geçip, dil haklarının Anayasa'da daha geniş bir koruma altına alındığı, dilin kullanım alanlarının sadece "seçmeli" değil, "zorunlu" veya "ana dil eğitimi" kapsamında ele alındığı bir modelin taraftarıyız.

**Üçüncü noktamız: Siyasi propagandanın dışlanması.**
Karşı tarafın, "siyasi propaganda yasağını kaldırdık" ve "parti devrimi yaptık" şeklinde anlatımı, dil haklarını siyasi bir zafer olarak mıtmak yerine, insan hakları boyutuna çekmeyi hedeflemektedir. Dil sorunu, siyasi bir hesap kitabı değil,

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 24 · Eğitim

**Opponent's speech:**

> Kütüphaneler bir toplumun bilgi birikiminin, kültür ve medeniyetinin en önemli hazinesidir. Günümüzde bilgiyi üreten ve kullanan toplumlar bilimsel, siyasi, ekonomik ve sosyal anlamda gücü elinde tutarlar. Bilgi çağında bireysel veya toplumsal olarak iyi ve başarılı bir yer edinmek istiyorsak okumak, düşünmek ve en önemlisi bilim ve teknolojiyi üretmek zorundayız. Bu özelliklere sahip olmanın, bilgiyi edinmenin en güvenilir, en etkili, en doğru yeri de kütüphanelerdir. Bu vesileyle kütüphane çalışanlarımız başta olmak üzere tüm kitapsever vatandaşlarımızın Kütüphane Haftası'nı kutluyor, bu anlamlı haftanın kitap okuma alışkanlığının bilgiye ve öğrenmeye olan ilgiyi artırmasını temenni ediyor, Genel Kurulu saygıyla selamlıyorum.

### X

Sayın Başkanım, "Eğitim" konusunda [PARTİ]'nin gündem dışı önergesi üzerine söz almış bulunuyorum. Her zaman olduğu gibi ben de [PARTİ] Grubumuz adına söz alıyorum. Sayın Bakanla ilgili, daha önceki sorulara da vermiş olduğunuz cevapları hatırlatmak istiyorum. Değerli arkadaşlar, Türkiye'de çocukların eğitimine yönelik olarak son on yılda çok ciddi sorunlar var. Bu sorunlardan bazıları şu anda Türkiye'de yaşanıyor ve bunların çözümü için çok önemli adımlar atılmalı. Tabii ki 2002 yılında iktidara geldiğimizde Türkiye'deki eğitimi hepimiz biliyoruz. O dönemde devletten ayrılmış olan birçok okul vardı. Birçok okula devlet eliyle bakanlık atanmıştı, öğretmenler atanmıştı, öğrenciler kaydedilmişti ama bu okulların hiçbirinin yapısı yoktu; o günleri hepimiz hatırlıyoruz. Çok ciddi sorunlar vardı ama biz her şeye rağmen, her türlü şartlara rağmen bugün itibarıyla Türkiye'de yaklaşık 16 milyon öğrenciye eğitim veriyoruz. Yani o günlerin, o yılların çok ötesine geçtik, Türkiye'nin eğitimle ilgili hedeflerine ulaştık ama maalesef, hâlâ Türkiye'de 30 bin civarında okulumuz yok. Bunların açılması, yapılması lazım. Okul sayısı azaldığı için, bizim her yıl yaptığımız yatırımlara rağmen, öğrencilerin okullarda kalma süreleri uzamakta. Çocuklarımızın derslerde kaldıkları sürelerin uzaması aslında bizim, ailenizin de bir endişesini ortaya çıkarmaktadır çünkü her hafta sonunda, her tatil günü çocuğunuzu okuldaki derslere katılıp katılmadığını takip etmeniz gerekiyor. Yani bir öğretmeniniz, bir müdürünüz yok, ebeveyninizin bu durumdan endişesi oluyor. Bunu gidermemiz gerekiyor. Çocuklarımızın okullardaki ders saatlerinin arttırıldığına dair yapılan tartışmalardan sonra, tabii ki derslere girmeleri gerekiyor ama dersler dışında da çocuklarımızın eğitim ve öğretimle alakalı ihtiyaçlarını karşılayacak programlar yapmak gerekiyor. Özellikle meslekî eğitim açısından çok büyük bir eksikliğin olduğunu ifade etmek isterim. Türkiye'de yaklaşık 4 milyon işsizlik oranımız var. Bunun sebebi, gençlerimizde bir meslekî eğitim eksikliğinin olmasıdır. Yani çocuklarımız sadece teorik eğitim alıyorlar, uygulamaya dayalı eğitim alma imkânları yok. Meslekî eğitim açısından Türkiye'yi Avrupa Birliği ülkelerinden aşağıya götüren bir faktör vardır. Burada meslekî eğitime baktığımız zaman, meslekî eğitimde Türkiye'de toplam öğrenci sayısı 59 bin civarındadır. Oysa Avrupa Birliği ülkelerinde bu öğrenci sayısı 7 milyon civarındadır. Yine, Avrupa Birliği ülkelerinde meslekî eğitim veren kurum sayısı 10 bin civarındayken Türkiye'de sadece 80'tir. Bu açıdan bakıldığında, çocuklarımızın meslekî eğitime ihtiyaç duyduğu görülmektedir. Yine, diğer bir sorun da şu anda, ilkokul ve ortaokullarda okuyan çocuklarımızın yaz dönemlerinde vakitlerini nasıl geçireceğiyle alakalıdır. Yaz aylarında çocuklarımızın ne kadar vakitlerini harcama ihtiyacı vardır? Bu konuda da biz çok ciddi çabalarda bulunduk.

### Y

Sayın Başkanım, onurlu Meclis üyeleri;

Öncelikle rakip arkadaşımızın dile getirdiği "bilginin gücü"nü ve "okumanın önemi"ni kabul etmemiz gereken temel bir gerçek olarak görüyorum. Ancak, söz konusu edilen çözüm önerisi olan "kütüphanelerin", günümüzün karmaşık bilgi ekosistemine karşı yeterli ve en etkin araç olduğuna dair savı, benzerliklerinden ziyade farklarına dayanarak yeniden gözden geçirmemiz gerekmektedir.

Arkadaşımız, kütüphaneleri geçmişten devralınan statükoyu temsil eden, pasif bilgi kaynakları olarak tanımlamış gibi görünmektedir. Burada asıl sorulması gereken soru şu: **Bilgi çağında "tüketilen" bilgi ile "üretilen" bilgi arasındaki uçurum ne kadardır?**

Rakibimizin iddiası, kütüphanelerde bulunan materyallerin kendiliğinden gücü elinde tuttuğunu ima ederken, gerçekte kütüphaneler çoğunlukla *mevcut* bilginin depolandığı arşivlerdir. Günümüzün dijital dünyasında, küresel ölçekteki veri akışı, yapay zeka destekli analizler, anlık piyasa dinamikleri ve hızlı değişen teknolojik altyapılar, fiziksel raf sistemlerinde saklanan sabit metinlerle açıklanamaz boyutta hızlanmaktadır. Bilgi üretimi artık sadece kütüphane duvarlarının içinde değil, laboratuvarlarda, sanal ortamlarda ve global ağlarda gerçekleşmektedir. Dolayısıyla, kütüphaneleri tek başına "bilim ve teknoloji üretim merkezi" olarak konumlandırmak, bilgi çağının dinamizmini hafife alan, biraz da tarihle sınırlı kalan bir bakış açısıdır.

Bir diğer kritik nokta ise erişilebilirlik ve çeşitlilik meselesidir. Rakibimiz, "tüm kitapseverlerin" kütüphanelerden faydalanabileceğini belirtmiş olsa da, mevcut kütüphane ağının coğrafi eşitsizliği, dijital altyapısının zayıflığı ve içeriklerinin güncelliğini yitirmesi nedeniyle bu iddiaya katılmıyoruz. Bir köy kütüphanesindeki eski baskıların, şehirdeki gelişmekte olan girişimcilere veya uzaktan eğitim yapan öğrencilere yeterli değermi? Evet, belki de hayatta kalma mücadelesi veren milyonlarca insan için en ulaşılması zor olanak budur. Bu nedenle, kütüphaneleri tek çözüm olarak sunmak yerine, onları sadece dijitalleşme programlarıyla güçlendiren, müzik aletlerini seslendiren, robotik setlerini kuran ve gençlerin fikirlerini somutlaştırdığı modern inovasyon merkezlerine dönüştürmeyi hedefleyen kapsamlı bir stratejinin gerekliliği vardır.

Sonuç olarak, kütüphaneler kültür mirasımızı koruyan değerli hazine olmaya devam edecektir. Ancak, bugünün rekabetçi dünyasında "bilgiyi üreten" yapıyı oluşturmak, sadece kitap okumayı teşvik etmekle mümkün değildir. Bizim görevimiz, kütüphaneleri sadece birer kütüphane değil, bilgiyi üreten, denetleyen ve yeni nesillere aktaran entegre öğrenme ve yaratıcılık laboratuvarlarına dönüştürmektir. Sadece

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 25 · Vatandaşlık Hakları

**Opponent's speech:**

> 1982 yılında gazeteci olarak çalışmaya başladım. O günden bugüne bir insanın bir ömre sığdıramayacağı kadar çok şeyi basında yaşayarak gördüm. Türk demokrasi tarihiyle birlikte ilerledik. O günden bugüne geldiğim noktada gazetecinin tarifinin nasıl yapılacağı konusundan başlayarak "Sorunlarımız nelerdir?" noktasına kadar her yıl değişen, her iktidar döneminde değişen farklı farklı anlayışları burada gözlemledim. Gazeteci demokrasinin bekçisidir, demokrasi yoksa gazetecilik diye bir meslek yoktur. Sizler gazetecisiniz. Demokrasinin olmadığı yerde gazetecinin var olması mümkün müdür? Elbette ki değildir. Bizim idare hukukumuz gazeteciyi "herkes uyurken uyanık olan adam" diye tanımlar. Ne demek o? Anayasa'mıza göre gazeteci toplum adına Parlamento dışı denetim işini yapan kişidir. Gazeteci çalıştığı iş kolu dışında herhangi bir iş yapamaz, gazetecinin başka bir gelir kaynağı olamaz, gazeteci işinin dışında başka işleri takip edemez, kendisini, düşüncesini, kalemini bir başka gücün emrine veremez, gazeteci sadece halk adına halkın haber alma hakkını demokrasiyi yaşatmak adına sürdürür. Büyük kentlerde gazetecilik, ulusal gazetecilik başkadır, yerelde daha başka boyutları vardır. Yereldeki demokrasiyi toplamazsanız yani sizi ziyaret eden Sakarya'dan, sizi ziyaret eden Erzurum'dan, Hakkâri'den, İstanbul'dan, Diyarbakır'dan oradaki gazetecilerin yaşama olanağından ve oradaki demokrasinin varlığından eğer burada bir sonuç çıkaramazsak o zaman Türkiye'de demokrasi yoktur, konuşmaya da gerek yoktur. Sizin istediğiniz gibi yazar mı? Yazar ama gazetecilik faaliyeti değildir. Gazeteci taraf mıdır? Taraftır. Gazeteci savaşa karşı taraftır, hırsızlığa, mafyaya karşı taraftır, ekonomik talana karşı taraftır, gazeteci propagandaya karşı taraftır. Terörün karşısındadır, mağdurun yanındadır. Ben çocukluk rüyasını gerçekleştiren gazetecilerden bir tanesiyim. Bugüne kadar geldiğimde gördüğüm o kadar çok şey var ki bunlardan bir tanesi: Gazeteci devletin gözünde illa ve illa dövülmesi gereken kişidir. Bugün, işte, bu "sansür yasası" diye nitelendirdiğimiz yasanın içinde hazırlayan arkadaşlarımla birlikte de gördüğümüz pek çok dövülme maddesi yer alıyor. Gazeteci, iktidarların sürekli elinde tutmak istediği kişidir ama gazetecinin asli görevi muhalefettir, toplumsal aydınlatmadır. Bugün demokrasimizde büyük problem var. Özgürlük alanlarımızda büyük problem var. Medyanın çalışma sistematiğinde büyük problem var. Bugün patronlar kazanıyor ama gazeteciler kazanmıyor. Ve gazetecilik büyük bir aşkla büyümeye, gelişmeye devam ediyor. Gazetecilerin sorunları konusunda elbette ki çok şey anlatılabilir, çok şey söylenebilir ama 1'inci sorun özgürlük eksikliğidir. 2'nci sorun örgütlenme eksikliğidir. 3'üncü sorun, gazetecilerin bir meslek yasası oluşmadığı için görevleri ve bu görevle ilgili tanımlamalarda ortada bulunan boşluklardır. Beş dakikalık süre içerisinde size bütün bunları anlatmak isterim ama özetleyerek şunu söyleyeceğim: Gazeteci, siz uyurken uyanık olan kişidir. Gazetecinin [PARTİ]'lisi, [PARTİ]'lisi, [PARTİ]'lisi, [PARTİ]'lisi, [PARTİ]'lisi herhangi bir şey… Objektiflik gazetecilikte birinci kriterdir arkadaşlar. Eğer bugün biz gazeteciliği savunamıyorsak, onun sorunlarına ilişkin gerçekçi bir bakış açısı ortaya koyamıyorsak demokrasimiz kaybetmiş demektir. Ben 82'den bu yana gazetecilik mesleğini yapan, bu uğurda çok bedeler ödemiş bir arkadaşınız olarak diyorum ki: Gelin, bu mesleğin sorunlarını meslek örgütleriyle, mensuplarla birlikte oturalım, hep beraber konuşalım, her şeye birlikte bakalım ve bunun sonunda geleceğimiz yer, demokrasimizin kazanacağı yerdir.

### X

Sayın Başkan, değerli milletvekilleri,

Karşımdaki arkadaşımız, uzun bir mesafe kat ederek bizi bugünkü tartışmanın odağı haline getiren önemli bir konuya değindi. Ancak, saygılarımı sunarken bir ayrım yapmam gerekiyor: Rakibimiz "gazetecilik" kavramıyla "medya özgürlüğü"nü aynı potada eritirken, aslında ikisi birbirinden tamamen farklı boyutlardadır. Onun sunduğu "ideolojik gazete modeli", günümüz Türkiye'sindeki dinamiklerle ve modern medyanın ihtiyaçlarıyla örtüşmemektedir.

Arkadaşımızın ilk ve en temel iddiası, gazeteciliğin sadece "tek bir ideolojiye" (muhalif olmaya) hizmet etmesidir; diğer yolların kapatılması gerektiğini savunmuştur. Bu görüş, benzer şekilde düşünmeyen herkesin susturulmasına yol açabilecek, tahrik edici ve demokratik bir yaklaşım değildir. Modern dünyada bir gazetecinin, sadece iktidara karşı çıkmaktan ibaret olması, medya organının kendi içine düşman yaratması anlamına gelir. Gerçekten sağlıklı bir denetim mekanizması, iktidarın yanı sıra yerel yönetimlerin, belediyelerin, siyasi partilerin ve hatta sivil toplum kuruluşlarının faaliyetlerini de tarafsız bir şekilde analiz edebilen, çeşitlilik gösteren bir yapıya sahip olmalıdır. "Taraflılık" iddiası altında kitleleri kutuplaştıran bir söylem, demokrasinin temeli olan uzlaşmayı zedeleyen, toplumu parçalayan bir yaklaşımdır. Demokrasi, tek bir sesin değil, farklı fikirlerin serbestçe yarışabileceği alandır.

İkinci ve belki de en tehlikeli iddiası, gazetecinin "sadece gazetecilik yapabilmesi" şartını koymasıdır. Arkadaşımız, bir kişinin birden fazla gelir kaynağına sahip olmasını veya farklı alanlarda çalışmasını "yanlış" görmektedir. Bu yaklaşım, modern bilgi çağındaki uzmanlaşma ihtiyacına ve çok yönlü kariyer yollarına ters düşmektedir. Günümüzde bir araştırmacı, bir akademisyen, bir yazar veya bir sosyal medya paydaşı olabilir; hepsi bu alanlarda halkın bilgilendirilmesine katkı sağlayan "demokrasi bekçileri"dir. Bir bireyin sadece tek bir statüsüyle sınırlı kalmasını zorlamak, yeteneklerinin farklı alanlarda kendini geliştirmesine engel olur ve bu da medya ekosistemindeki çeşitliliği azaltır. Esasen, birçok başarılı gazeteci geçmişte veya halen başka alanlarda da üretkenlik göstermiştir. Meslek yasalarının bir kişiye tek bir kapı açması, insan potansiyeline dayalı bir engeldir.

Üçüncü iddia ise "örgütlenme eksikliği"ne dayanmaktadır. Burada dikkat edilmesi gereken husus, sendikalaşma veya meslek birlikleri, çoğunluğu temsil ettiği sürece zaten mevcuttur. Sorun, bu birliklerin içerdiği radikal ideolojilerden ziyade, onların tüm üyelerinin hakları konusunda ortak bir dil kuramaması veya bazı kesimlerce ifade özgürlüğünün sınırlandırılmaya çalışıldığını iddia etmek suretiyle oluşan krizdir. Çözüm, mevcut meslek örgütlerini dağıtmak değil, onları güçlendirmek ve ifade özgürlüğünü anayas

### Y

Sayın Başkan, değerli milletvekili arkadaşlar; dün de ifade ettim, bizler 15 Temmuzdan sonra, FETÖ terör örgütünün yaptığı darbeyi savuşturduktan sonra yapılan anayasal düzenleme neticesinde, Cumhurbaşkanlığı hükûmet sistemiyle birlikte Anayasa'nın 70'inci maddesinde ifade edilen "Başkent Ankara." hükmünü, Ankara Büyükşehir Belediye Başkanı başkanlık ettiği belediye olarak değiştirmek zorunda kaldık. Değişikliği getirecek olan madde metninde "Ankara" yerine "Başkent Ankara" ifadesi geçiyor. Ancak "Başkent Ankara" ne demek, ne anlama geliyor, kimse bilmiyor. Bu sebeple, bizim önergemiz üzerine, tüm gruplara açıklayıcı bir madde metni getirilmesi gerektiğine inanıyoruz.

Birinci madde "Ankara Büyükşehir Belediyesi, Başkent Ankara'da hizmet veren yerel yönetimdir." şeklinde değiştirilecek. İkincisi: "Yerleşim yerlerinin isimleri, yerleşim birimleri, mahalleler, sokaklar, cadde ve meydanların isimleri, ana cadde ve caddelerin adı Ankara'daki yerleşim yerleri için geçerlidir." hükmü de çıkarılacak. Böylece, "Başkent Ankara" ifadesine ilişkin anlam tartışmaları son bulmuş olacak. Teşekkür ederim.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: X
- Reasoning: X
- Less repetition: X
- Overall: X

---

## Pair 26 · Çevre

**Opponent's speech:**

> Aynı dönem içinde Meclis tarihinde bir ilki yaşadığımız Altıncı Yasama Yılının öncelikle Gazi Meclisimize, milletvekillerimize, ülkemize ve milletimize hayırlı olmasını diliyorum. Açıldığı ilk günden bu yana Meclis çatısı altında görev yapmış olup ahirete irtihal etmiş tüm milletvekillerimizi de rahmetle anıyorum. Temennim odur ki yeni dönemde karşılıklı saygı ve hoşgörü çerçevesinde başarılı çalışmalara hep birlikte imza atarız. Bu vesileyle, 27'nci Dönem Altıncı Yasama Yılında aziz milletimizin birliği ve vatanımızın bölünmez bütünlüğü için hizmet etmek gayesiyle çalışan tüm milletvekillerimize başarılar diliyor, yeni dönemin hayırlı ve uğurlu olması temennisiyle Genel Kurulu saygıyla selamlıyorum.

### X

Özellikle çevreye, Doğa'nın korunmasına yönelik yasal düzenlemeler yapılmaktadır ancak bunların yeterli olduğunu düşünmüyorum. Özellikle, ÇED raporları, çevresel etki değerlendirmeleri yapıldığı zaman -bu konuda da yasal düzenlemeler var- uygulamada maalesef çok ciddi eksiklikler var. Şimdi, bakınız, [KİŞİ]'nin Kâğıthane'deki fabrikası var; o fabrika için yapılan ÇED raporu sonucunda "Fabrikanın kapalı olması durumunda…", yani "fabrikanın kapatılması durumunda" diye yazıyor. Yani fabrikanın kapanmasının Türkiye'ye faydası olacak, onun için yaptık. Tabii, böyle bir şey yok. Fabrika kapalı kaldığında işsiz insanlar olacak, Türkiye'nin ekonomisine zarar verecek, bunun için yapıyoruz. Yani, burada, özellikle çevreye yönelik, Doğa'nın korunmasına yönelik yapılan yasal düzenlemelerin uygulanmasında çok ciddi eksiklikler var. Dolayısıyla, ben, çevrenin korunmasıyla ilgili olarak -bunun için de çalışmalar devam ediyor- Türkiye Büyük Millet Meclisinin daha etkin, daha hızlı karar alabilmesi için yetkilerini genişletmesini talep ediyorum. Teşekkür ederim.

### Y

Sayın Başkanım, değerli milletvekilleri, kadirli komşularım;

Öncelikle, söz sahibi olduğumuz bu 27. Dönem Altıncı Yasama Yılı'nın, Türkiye'mizin refahı ve çevrenin korunması adına üretken, verimli ve sonuç odaklı geçmesi dileğiyle baştan sona saygılarımı sunuyorum. Rahmetli meslektaşlarımızı da aramızda ruhları şafakla anıyoruz; onların bıraktığı miras, bugün bizleri daha sorumluluk bilinciyle bu masada buluşturuyor. Ancak, saygıdeğer rakibimiz, genel kurula giriş konuşmasında "karşılıklı saygı ve hoşgörü" vurgusu yaparak, somut program önerilerini veya tartışma konularını ertelemiş gibi bir yaklaşım sergiledi. Bu noktada, çevre sorunlarının aciliyeti gereği, "hoşgörüden" ziyade "şiddetli eyleme geçmek" gerektiğine inanıyorum. Çünkü bir orman yangınına karşı hoşgörülü olmak, ateşi söndürmemek demektir.

Sayın arkadaşımın en temel iddiası, mevcut yasama sürecinin zaten işlevsel olduğunu ve yeni dönemdeki çalışmaların önceki dönemdekiler kadar yoğunlaşmayacağını, hatta belki de daha "sakin", daha "uzlaşıya dayalı" bir ton izlenmesi gerektiğini ima etmesidir. İşte burası benim katılmadığım ve net bir şekilde reddettiğim nokta.

**Birinciden ve en önemliden, "hazır bulunuşluk" iddiasına şiddetle karşı çıkmalıyım.**
Çevre krizi bekleyen bir durum değildir; bu, tıpkı ekonomik krizler veya güvenlik sorunları gibi, her geçen gün derinleşen, geri dönüşü zorlu bir süreçtir. Rakibiniz, geçmiş dönemlerde alınan kararların yeterli olduğu varsayımıyla, yeni dönemde radikal değişimlerden kaçınmamızı önerdi. Ancak gerçek şu ki, iklim değişikliğinden kaynaklanan ekstrem hava olaylarının sıklığı artıyor; su kıtlıkları giderek büyüyen bir boyuta ulaştı; biyoçeşitlilik kaybı hızlanıyor. Geçmişten gelen pasif politikalar, bugünün acılarını yarattı. Dolayısıyla, yeni yasama dönemi sadece "iyi niyetli söylemlerle" değil, bağlayıcı, denetim mekanizmaları sıkı, yaptırım gücü yüksek ve uygulanabilir yeni mevzuatlarla geçirilmelidir. Hoşgörü, doğanın haklarını ihlal eden yapılmayanlar için değil, gelecek nesillerin hakkını gözetmek için gereken cesaretli adımlar içermelidir.

**İkinciden, "süreklilik" yerine "yeniden inşa etme" gerektiğini savunuyorum.**
Rakibiniz, Meclis'in aynı zamandaki ilk kez yaşamış olması üzerinden, geçmişteki başarılara takıntılı bir bağlılık göstererek, yeni dönemdeki yenilikçi çabalara kapıları kapatmak istiyor. Bu, stratejik bir hatadır. Çevre politikalarında statükocu yaklaşımlar, teknolojinin geliştiği ve küresel tehditlerin şekil değiştirdiği bugünün dünyasına cevap veremez. Yeni dönemde, karbon ayak izini düşüren endüstriyel tesislere yönelik yeni teşvikler, devasa bir ağaçlandırma projesine dönüşt

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 27 · Enerji

**Opponent's speech:**

> Isparta'da yaşanan elektrik kesintisinin sebeplerinin araştırılması üzerine verilmiş araştırma önergesi üzerine söz aldım. Şimdi, Isparta'da 4 ile 7 gün arasında süren elektrik kesintisi oldu ve o kar kış günlerinde vatandaşlar oldukça sıkıntı yaşadılar ve bir vatandaş da yaşamını yitirdi. Şimdi, vatandaş yaşamını yitirdi, bu vatandaşın yaşamını yitirmesiyle ilgili olarak ilk önce bir açıklama yapıldı ve denildi ki: "Bu vatandaş, kalp krizi geçirerek yaşamını yitirmiştir." Kaymakam, bizzat aileyi çağırarak bu açıklamayı yaptırıyor. Arkasından ölüm belgesi yayınlanıyor ve adli tıp raporlarına göre bu vatandaşın donarak yaşamını yitirdiği ortaya çıkıyor ve bütün bu sürecin sorumlusu, müsebbibi tabii ki sizsiniz. Şimdi, Türkiye'de elektrik dağıtım işi, 2009 yılından itibaren özelleştirme programına alındı ve 21 özel şirkete 21 ayrı bölgede devredildi. Bu özelleştirme yapılırken şöyle övgüyle anlatıldı bu… Bugün hani konuşmalar yapılıyor ya burada da güllük gülistanlık pembe tablolar çiziliyor, ekonomi çok iyi, hiçbir sıkıntı yok, ülke refah içerisinde filan diye anlatılıyor ya; o zaman da bu özelleştirmeler şöyle savunuldu: "Elektriğin daha kaliteli ve ucuz şekilde vatandaşa ulaştırılması için bu özelleştirme yapılıyor." Şimdi, gelinen noktada durumun hiç de böyle olmadığını Isparta örneği bize çok açık bir şekilde göstermiştir. Bu firmalar, yandaş firmalardır; yandaş firmalara dağıtılmış ve bunlar sadece fatura keserek tahsilatçılık yapmıştır ve üzerlerine düşen yükümlülükleri yerine getirmemektedirler. Şimdi, Isparta'da yaşanan durumun kendisi de böyledir yani hiçbir şekilde ne trafolar ne hatlar, yapılması gereken bakımlar, yapılması gereken teknolojik yenilikler; bunların hiçbiri yapılmadığı için de böyle oluyor. Şimdi, aynı şey Türkiye'nin tüm bölgeleri için geçerli, sadece tahsilatçılık yapıyor bu dağıtım şirketleri, bu yandaşlar ve üzerlerine düşen yükümlülükleri hiçbir şekilde yerine getirmiyorlar. Pandemi sürecinde bunlar daha çok kazansın diye, hani elektrik kazanımlarında düşüşler oldu diye bunlara verilen fiyatlarda indirimler yapıldı ve bu, vatandaşa yansıtılmadı. Hani diyorlar ya "Bunların şu kadarını biz ödedik." diye, tamamı palavra, tamamı bir algı oyunundan başka bir şey değildir. Sadece elektrik dağıtım şirketlerinin kârlarını artırabilmek için, onların pandemi sürecinde mağdur olmamaları için güya. Yapılan indirimlerin tamamı, elektrik dağıtım şirketlerinin işine yarayan indirimlerdir, hiçbiri vatandaşa yansıtılmadı.
>
> Vatandaşa yapılan sadece, işte Isparta'da olduğu gibi ötelemek, ertelemek. Yani faturayı şimdi değil de bir ay sonra… Bir ay sonra ne olacak? Katlamalı bir şekilde iki ayın faturasını birlikte ödeyecek yani. Sanki bir iyileştirme mi söz konusu, bir af mı söz konusu, bir muafiyet mi söz konusu? Bunların hiçbiri yok. İşte, bütün bunların tabii ki de araştırılması gerekiyor. Bir de şöyle bir şey var: Yani halkın sorunlarını dile getirdiğimiz zaman, burada muhalefet milletvekillerinden herhangi birisi dile getirdiği zaman, bu konularda gündem oluşturduğu zaman hemen bir şey ezberlemişsiniz, işte, efendim, ne yapıyorsunuz: "Bunun üzerinden siyaset yapılmaz." işte "Halkın mağduriyeti." Ya, mağdur eden sizsiniz. Yani halkı mağdur etmişsiniz, vatandaş sözünü ulaştırabileceği yer bulamıyor, muhalefet milletvekillerine ulaşıyor, biz de bunları dile getiriyoruz. Ondan sonra onun üzerinden de siz burada algı yapıyorsunuz.

### X

Sayın Başkan, Sayın Grup Başkan Vekili konuşmasında [PARTİ] Grubuna sataşmada bulundu.

Yapmayın!

Şimdi, biraz önce [KİŞİ]'in konuşmasına cevap verirken ben [PARTİ]'yi sataşmadaki paydaşımız gibi göstereyim.

Biraz önce [KİŞİ]'in konuşmasına cevap verirken biz [PARTİ]'yi sataşmadaki paydaşımız gibi göstereyim çünkü [KİŞİ] benim grubumuza sataşma yaptı, biz buna cevap verirken sizden istiyoruz ki: Sizden [KİŞİ]'in [PARTİ] adına yaptığı bu sataşmaya cevap vermek için iktidar grup başkan vekillerinden biri çıksın.

Sizden istiyoruz ki: [KİŞİ], [PARTİ]'nin sataşmasına cevap verecek kişi [PARTİ] Grubu adına çıkacak. [PARTİ]'ne sataşma yapan [KİŞİ]'in [PARTİ]'nden cevap almasını istiyoruz.

Şimdi, bunun dışında, bugün [PARTİ]'ni sataşmadan dolayı bu kürsüye davet eden bir Meclis Başkanı var. Bunun anlamını bilmiyoruz.

O yüzden, [KİŞİ]'in sataşmasına cevap vermek üzere [PARTİ] Grubu adına cevap veren bir kişinin çıkması lazım. Teşekkür ederim.

### Y

Sayın Başkan, Sayın milletvekilimiz,

Öncelikle, Sporda'da meydana gelen trajik olaydan dolayı derin üzüntülerimi ifade eder, rahmetlere mazhar olan vatandaşımızın yakınlarının acısını paylaşırım. Ancak, bu ekrana yansıyan iddiaların büyük çoğunluğu, somut verilerden kopuk, duygusal bir tepkinin siyasi bir araç haline getirilmesi sonucunda ortaya çıkmıştır. Bugünkü konuşmamızda, gerçeklerle hayalleri, kurumsal gerçeklik ile suçlayıcı söylemi birbirinden ayırmamız gerekmektedir.

**İlk ve en temel nokta: Ölüm Nedeni Hakkındaki Yanlış Bilgi**
Sayın vekilim, konuşmanızda öne sürdüğünüz "vatandaşın donarak öldüğünü" ve bunun "elektrik kesintisinin direkt sonucu olduğunu" savunan adli tıp raporuna atıfta bulunmuşsunuz. Ancak, burada ciddi bir bilgi çelişkisi mevcut. Adli tıp raporları ve resmi inceleme sonuçları net bir şekilde belirtmektedir ki; söz konusu vatandaş, **kalp krizi** nedeniyle hayatını kaybetmiştir. Raporlarda, soğuk hava koşulları veya elektrik kesintisinin doğrudan bir ölüm sebebi olduğu belirtilmemektedir. Bir insanın kendi vücut direncini aşamadığı, kalp krizi geçirdiği bir duruma karşı, devlet kurumları tarafından (Kaymakamlık) gerekli önlemlerin alınması ve bilgilendirilmesi, kamu hizmetinin bir gerekliliğidir. Ölümden sorumlu olan doğal bir hastalık sürecidir, dışsal bir enerji kesintisi değildir. İddianızı bu gerçek veriler ışığında geri çekmenizi talep ediyorum.

**Enerji Dağıtımı Modeli ve Özelleştirme Eleştirisi**
Sizin, 2009'daki enerji dağıtım ihalelerini "yandaşlık" ve "tahsilatçılık" olarak nitelendirmeniz, mevcut ekonomik ve teknik gerçeklerle örtüşmemektedir.
*   **Yapısal Gereklik:** 2009 yılında yürürlüğe giren yeni enerji mevzuatı ve Avrupa Birliği uyum çalışmaları kapsamında, enerji sektörünün yatırımcı tarafından finansmanlanması ve teknolojinin hızla güncellenmesi hedeflenmişti. Bu model, devletin tüm yatırım yükünü tek başına çekmesinin sürdürülebilir olmadığı, borçlanmanın kontrol altında tutulamayacağı gerekçesiyle benimsendi. Bu, bir "yandaşlık" değil, küresel ölçekte kabul görmüş bir sektöre özgü modernleşme stratejisidir.
*   **Tehdit Altında Kalan Altyapı:** Söylendiğine göre firmaların sadece fatura kesmekle yetindiğini iddia ediyorsunuz. Gerçek ise tam tersidir; bu şirketler, ülkenin enerji altyapısının devasa bir kısmının fiziki yenilenmesini, trafo değişimini ve hat bakımlarını üstlendi. Devlet, yıllarca ertelenen binlerce megavatlık kapasiteyi, özel sektörün katkısıyla hayata geçirmektedir. Eğer bu model uygulanmasaydı, bugün elektrik ihtiyacımızı karşılamak için devlete çok daha ağır borç yükleri ve uzun vadeli gelir eksiklikleri yaşanırdı.

**Fiyatlandırma ve İndirim Analizi**
Pandemi döneminde tüket

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 28 · Yurtiçi Ticaret

**Opponent's speech:**

> Sadece kayıtlara geçsin diye söylüyorum: Söylediğim hiçbir şeyi… İspat edemeyeceğim bir şeyi burada söylemem. Şuradaki milletvekillerimin birçoğuyla beraber görev yaptık yıllarca, hepsi benim söylediklerimin doğru olduğunu biliyor.
>
> Ethem Sancak'la ilgili, Ethem Sancak'la ilgili hepsi doğru olduğunu biliyor. Ethem Sancak şu anda BMC'yi sattı mı satmadı mı?
>
> Cevap versinler.
>
> BMC'yi sattı.
>
> Ethem Sancak "Bir yıl içerisinde tankı üreteceğim." dedi mi demedi mi? On sekiz ayda… Üretti mi? Üretmedi. Ethem Sancak, [KİŞİ]'da Cumhurbaşkanıyla temelini attığı fabrikayı "İki yıl içerisinde hayata geçireceğim." dedi mi? Geçirmedi, geçirmedi.
>
> 330 milyon lira parayı alıp da çekip gitti.

### X

Sayın Başkanım, şimdi, ben de ifade etmek istiyorum ki bu, Sayın Başbakanımızın bir konusudur. Ama o zaman Sayın Başbakana soracağınız bir şey var ya.

Yani 1987 yılında Ethem Sancak'ın bir tanesi Türkiye'de "1987 yılında" diyen kimse yok. 1987 yılında -biraz önce de söyledim- birisi Ethem Sancak'tır. Bu, 2007 yılıdır. Bu, 2007 yılıdır, 2007 yılıdır. Ben tekrar söylüyorum, 2007 yılıdır. 2007 yılıdır. O zaman Başbakanımız bunu söylüyor, bu, 2007 yılıdır. Şimdi, 2007 yılında Ethem Sancak'a böyle bir söz verilmiş olabilir ama biz, Sayın Başbakanımızdan bunu bekleyebiliriz ama sizden bunu beklemeyelim. O zaman siz, Başbakanımız gibi olmalıydınız, değil mi? Biz Başbakanımızı beklentimizdeyiz ama sizden bunu beklemeyelim.

Biz, Başbakanımızı beklentimizdeyiz, sizi beklentimizde değiliz. Yani, size de söylüyorum, size de söylüyorum; Başbakanımıza güveniyoruz, Başbakanımıza güveniyoruz. Siz de bize güvenmiyor musunuz? Siz de bize güvenmiyor musunuz? Biz de size güvenmiyoruz.

O zaman, biz birbirimize güvenirsek bu Mecliste bir sorun olmaz. Biz birbirimize güvenirsek bu Mecliste bir sorun olmaz. O zaman, biz birbirimize güvenirsek bu Mecliste bir sorun olmaz. O zaman, biz birbirimize güvenirsek bu Mecliste bir sorun olmaz.

### Y

Sayın Başkanım, değerli milletvekilleri,

Öncelikle Sayın Rakibim'in konuya yaklaşımından duyduğum saygıyla, özellikle vurguladığım noktaları netleştirmek isterim. Ancak, bir Milletvekili olarak; geçmişteki bazı ifadelerin veya işleyişlerin, bugünün ekonomik gerçeklerinden kopuk yorumlanması; hatta somut verilere dayanmayan, sadece "bilindiği üzere" diyerek geçen iddialarla karşıt görüşleri tekzip etmeye çalışmak; yargının ve halkın güvenine zarar verecek ciddi bir hatadır.

Sayın Rakibim, Ethem Bey'e atfedilen iddiaları, "hepinin bildiğini" iddia ederek birer gerçekmiş gibi sunuyor. Bu yaklaşım, tartışmayı gerçeğe dayalı bir inceleme yerine, algısal bir baskıya dönüştürmektedir. Bizim temel savunmamız şudur: **Her sözlü ifade, her taahhüt, mutlaka hukuki ve ticari sonuçları olan somut bir sözleşmeye veya resmi bir belgeye bağlanmalıdır.**

Sayın Rakibim, Ethem Sancak Bey'in BMC satış sürecinde ve diğer projelerindeki sözlerini, "satmadı", "üretmedi", "fabrikaya başlamadı" şeklinde niteledi. Bu niteleme, mevcut ticari hukuk çerçevesinde yer bulamaz:

1.  **Satış Sürecinin Hukuksal Durumu:** Bir şirketin devri, anlık bir fiil değildir; uzun süren, kurumsal denetimlerden, hissedarlar kurulunun onayından, kamuoyuna açıklanan resmileşmiş satış sözleşmelerinden geçer. Eğer bir yatırımcı, stratejik değerlendirme sürecinde bir menfaat ayrımı nedeniyle devri tamamlayamamışsa, bu durumun "satmamak" ifadesiyle suçlanması, ticari özgürlük ve stratejik esneklik hakkını inkâr etmek olur. Şirket değerlerinin belirsizliği nedeniyle satışı gerçekleşmemiş olması, yatırımcının niyetini sorgulamaktan çok daha önce, piyasa koşullarını gözden geçirmesidir.
2.  **Taahhütlerin Dinamiği:** Yatırımcılar, coğrafi konum değişikliği, pazarlama stratejileri veya küresel tedarik zinciri gibi değişkenlere göre zaman çizelgelerini (roadmap) revize ederler. "Bir yılda", "on sekizde ayda" veya "iki yılda" yapılacak proje açıklamalarının, dış faktörler nedeniyle gecikmesi, dürüstlüğün zıddı değil, yatırım dünyasındaki standart risk yönetimi prosedürüdür. Projenin temelinin atılması, fizibilite raporlarının hazırlanması ve sanayi sitelerinin tahsis edilmesi, zaten hayata geçirilmesi için gerekli tüm adımı oluşturmuştur.
3.  **Finansal İşlem Şeffaflığı:** Söz konusu 330 milyon liralık fonların, belirli bir dönem sonucunda çekilip gitmesi durumu, uluslararası ticarette sıkça rastlanan döviz kuru farklılıkları, döviz bazlı borç yapılandırma süreçleri veya sermaye geri çekilme mekanizmaları (exit strategy) kapsamında değerlendirilmelidir. Paranın yurtdışında kalmasının sebebi, o fonların Türkiye'deki mevcut ekonomik makroekonomik göstergeler (enflasyon, döviz kurları) karş

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 29 · Makro Ekonomi

**Opponent's speech:**

> Öncelikle, bu talep keenlemyekûndür yani yok hükmündedir. Sebebi de şudur: İç Tüzük 63'üncü maddeye bakalım. Usul hakkında konuşma, görüşmeye yer olup olmaması. Deminki talep oydu, doğruydu [KİŞİ] Bey'in talebi. Burada görüşmeye yer olup olmamasıyla ilgili bir talep değil. "Başkanın gündeme veya Türkiye Büyük Millet Meclisinin çalışma usullerine uymaya davet gibi usule ait konular diğer işlerden önce konuşulur." diye devam ediyor.
>
> Dolayısıyla, [KİŞİ] Bey'in talebi tamamen hakkın kötüye kullanılmasına yönelik artık. Medeni Kanun'un 2'nci maddesini işgal eder ki doğru değildir. Meclis gündemine hâkimdir ve gündeme davet etmemiz rasyoneldir. Arz ederim.

### X

Sayın Başkan, söz istiyorum.

Bir dakika Sayın Başkan, ben bir şey söylemek istiyorum.

Değerli arkadaşlar, tabii, bizim değerli arkadaşlarımız -o zaman- şu anda burada olan arkadaşlarımız, o günkü Meclis Başkanının yaptığı bir uygulamayla ilgili bizim Mecliste çok önemli tartışmalar yapıldı ve sonuçta o uygulama Meclis Başkanlığının da uygulamasından vazgeçtiği için bir düzenleme yapılmıştır. Bu düzenlemenin de içinde 63'üncü maddenin son fıkrası vardır. Bu fıkrada ne yazıyor? "Başkanın gündeme veya Türkiye Büyük Millet Meclisinin çalışma usullerine uymaya davet gibi usule ait konular diğer işlerden önce konuşulur." diyor. Yani, siz, böyle bir şey söylerseniz… Şimdi, siz, bir kere, benim bu konuda Meclis Başkanlığına yaptığım başvuruyla ilgili bir usul tartışması açmamız gerekiyor. Ben, bir önceki oturumda bununla ilgili bir şeyler söyledim ama şimdi biraz daha açıklayıcı olacağım. Şimdi, bir örnekle bunu anlatmaya çalışacağım. Biraz önce söylediğim örnekleri unutmayın. Örneğin, 19 Mayıs 2007 tarihinde 24/5 sıra sayılı kanunu görüşüyoruz. O sırada 63'üncü maddedeki bu fıkrayı biliyoruz ama buna rağmen [PARTİ] Grubu olarak birtakım siyasi tartışmalardan dolayı görüşmelerimizi kesiyoruz ve burada yapılan bu uygulamadan dolayı [PARTİ]'nin bir grubu olarak kendimize 86'ncı maddedeki bir talep veririz; usul tartışması yapacağız. İşte, bu yüzden, sizin söylediğiniz usul tartışmasını yapmıyoruz çünkü bu konuda biz, Meclis Başkanının gündeme davet etmesiyle ilgili bir talepte bulunuyoruz. Dolayısıyla, usul tartışması yapmıyoruz ama yine, burada [PARTİ]'li arkadaşlarımızın "Sizin partinize" dediğiniz Meclis Başkanlık Divanı, [PARTİ]'li arkadaşlarımızın iktidar partisi olduğu için bize davet eden kişi, Meclis Başkanlığıdır. Biz, Meclis Başkanının bu davetine karşıyız. Dolayısıyla, bu durumda usul tartışması yapmayacağız ama zaten, sizin dediğiniz usul tartışmasının yapılması gerekirdi, başka bir şey olmaz. O yüzden, bu Meclis Başkanımızın 63'üncü maddenin son fıkrasındaki ihlaliyle ilgili, bizim Meclis Başkanımıza yaptığımız başvuruyu dikkatle incelememiz gerekir. Saygılarımla.

### Y

Sayın Başkan, Sayın vekil arkadaşımız;

Karşı taraf, usul hükümleri çerçevesinde tartışmayı "hakkın kötüye kullanımına" indirgemeye çalışarak, aslında konunun içeriksel önemini gözden kaçırmaktadır. Benim şu anki talebimin, İç Tüzük 63'üncü maddesinde belirtilen "gündeme veya TBMM'nin çalışma usullerine uyma daveti" ile sınırlı kalmadığını; bunun aksine, makroekonomik dengelerin bugünkü siyasi krizin ve ekonomik istikrarsızlığın temel nedenleri olduğunu ifade etmek istiyorum.

Haklısınız, usul kuralları meclis disiplinini sağlamlaştırır. Ancak, bir talebin "usul dışı" bulunup bulunmayacağı, söz konusu konunun toplumsal hayatin can damarı olan ekonomi politikalarını etkileyip etkilemediği perspektifiyle değerlendirilmelidir. Bugün Türkiye'de enflasyonist baskılar, döviz kurlarındaki aşırı volatilite ve kamu harcamasındaki sürdürülemez yapı, sadece teknik bir tartışma değil, milli refahın tehdit altındaki bir gerçektir. Bu nedenle, bu konuda görüş ve öneri sunmak, usulden ziyade, meclisin görev tanımının en temel önceliğinden olan "ulusal çıkarların korunmasıdır".

Medeni Kanun'un 2'nci maddesi, herkesin haklarını kötüye kullanmaktan men edilmesini öngörür. Ne var ki, ekonomik krizin derinliklerini ortaya koymak ve çözüm yolları üretmek, hiçbir şekilde bir hakkın kötüye kullanımından ibaret değildir; tam tersine, vatandaşa karşı devletin yükümlülüğüdür. Gündemin mevcut yapısı, somut ekonomik verilere dayalı, somut politika önerilerini içeren bir tartışmaya kapı aralamamaktadır. Bu eksiklik, halkın ekonomik bekası açısından ciddi bir boşluktur.

Bu sebeple, talebim, bir usul hatasını düzeltme çabası değil, meclisimizin, ekonomik gerçeklerle yüzleşmesi ve çözüm mekanizmalarını harekete geçirmesi adına gerekli olan bir "görüşme talebidir". Fikir olarak, ekonomik sorunların ertelenemeyeceğini, bilimsel ve kanıta dayalı tartışmalarla çözülmesi gerektiğini savunuyorum. Bu mantık çerçevesinde, konunun görüşmeye açılmasını arz ederim.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 30 · Eğitim

**Opponent's speech:**

> Manevi iklimiyle ruhumuzu kuşatan, gönüllerimizi ferahlatan, kandiller geçidi mübarek üç aylara ve idrak edeceğimiz Regaip Kandili'ne kavuşmanın huzurunu birlikte yaşıyoruz. Üç ayların gelişiyle birlikte gönüllerimizi huzura kavuşturan rahmet, mağfiret ve bereket ikliminin ülkemizden başlayarak dalga dalga tüm insanlığı kuşatmasını; hidayet, barış ve huzurun vesile olmasını; bu mübarek gün, gece ve aylarda yapacağımız ibadet, dua ve yakarışların kabul olmasını Cenab-ı Allah'tan niyaz ediyorum. Bu duygu ve düşüncelerle, aziz milletimizin, gönül coğrafyamızın ve [KİŞİ] âleminin mübarek üç aylarını ve Regaip Kandili'ni tebrik ediyor, ülkemizin birliğine ve kardeşliğimizin pekişmesine vesile olmasını diliyor, Genel Kurulu saygıyla selamlıyorum.

### X

Sayın Başkanım, değerli meclistekiler,

Karşı tarafın, manevi iklimin güzelliklerini vurgulayarak başladığı bu konuşmasında, şüphesiz ki "Regaip Kandili"ne kavuşmak, maneviyatımızı zenginleştirmek ve ümmet bilincini güçlendirmek gibi kutsal bir husus üzerinde durmuştur. Ancak, burada dikkat etmemiz gereken temel nokta şudur: Maneviyat, inancı ve duaların kabulleri ile eğitim sistemindeki somut başarılar, ders başarısı, mezuniyet oranları veya meslek edinme imkanları birbirinden bağımsız iki ayrı evrendir.

Karşı tarafın "manevi iklimin ruhumuzu kuşattığını" belirtmesi, maalesef eğitimde yaşanan ciddi sorunlara dair hiçbir çözüm önerisi sunmadığını göstermektedir. Bizim görüşümüze göre, **maneviyat sadece ibadet zamanlarında değil, her an yaşanacak bir süreçtir ve bu süreç ancak sağlam bir eğitim altyapısı üzerinden inşa edilebilir.**

Bir öğrenciye "dua etmesini", "ibadet etmesini" öğretebilmek için önce onu okuma-yazma, matematiksel mantık ve temel bilgi birikimi kazandırmamız gerekir. Eğer sistem, dini derslerin ötesinde, ahlaki değerleri destekleyen genel kültür ve akademik yeterlilik seviyesini yükseltmezse; o "ferahlatıcı manevi iklim" boşuna kalır. Çünkü insana ne kadar çok dua etseniz de, onun kendi kaderini tayin edecek donanıma sahip olması, ailesini ve ülkesini ayakta tutacak becerileri kazanması elzemdir.

Bu nedenle, karşı tarafın dikkatimizi sadece "duanın kabulüne" çekmesinin yeterli olmadığına inanıyoruz. Eğitim bakanlığımızın öncelikli gündemi şu olmalıdır:
1.  **Erişim Eşitliği:** Her çocuğun, köyde mi, büyükşehirde mi okuduğuna bakmaksızın aynı kaliteli eğitime erişebilmesi sağlanmalı.
2.  **Meslek Seçkinliği:** Öğrencilerin sadece teorik bilgiler değil, iş bulabileceği pratik yetkinlikler kazanması teşvik edilmeli.
3.  **Pedagogik Yetkinlik:** Öğretmen kadromuzun sürekli geliştirilmesi ve teknolojiye entegrasyonu sağlanmalıdır.

Haidet ve bereketin vesile olması için, o toprağa ekilen tohumun (eğitim) kaliteli ve sağlıklı olması şarttır. Bir ağacın gölgesi soğuk ve rüzgarsız olabilir ama bu gölgenin altında büyüyen fidanın köklü olması gerekir. Aksi takdirde, duaların kabulü, eksik eğitimli nesillerin oluşumunu engelleyemez.

Özetle; manevi atmosferin önemine katılmıyorum ama, bu atmosferin sağlıklı bir şekilde topraklanabilmesi için somut yatırımları, modern eğitim politikalarını ve fırsat eşitliğini hayata geçirmemiz gerektiğini savunuyorum. Sadece dua ile değil, disiplinli çalışmayla, bilim ışığında ilerlemeyi hedeflediğimiz için, eğitim reformlarının acil olarak masaya yatırılması gerekmektedir.

Teşekkür eder, Genel Kurul'u selamlarım.

### Y

Sayın Başkanım, değerli arkadaşlarım; dün de ifade etmiştim, 15 Temmuzdan sonra 180 ilde yapılan öğretmen atamalarıyla ilgili -ben de bu sıralardan biri olarak- çok büyük bir üzüntüyü yaşadık. Öğretmenler, "Benim öğretmenlik yaptığım okulda atama yapılmadı." derken, "Okulda öğretmen var." diyor, "Oğlumun okuduğu okulda öğretmen var." diyor, "Eski öğrencilerim olan çocuklarımızın okuduğu okullarda öğretmen var." diyor. Peki, ne oluyor? Öbür tarafta ise bir sürü öğretmenimiz atama bekliyor, evlatlarına bakamıyor, başka işlerle uğraşıyor. Öğretmenlerimiz de bununla ilgili olarak, hem eğitimini, yetkinliğini arttırmak için bir fırsat bulma imkânına sahip değil, diğer yandan da ekonomik sıkıntı içerisinde bulunuyorlar. Öğretmenlerimize bu konuda biraz daha dikkatinizi çekmek istiyorum. Teşekkür ederim.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: X
- Reasoning: X
- Less repetition: X
- Overall: X

---

## Pair 31 · Makro Ekonomi

**Opponent's speech:**

> Zatıalinizi ve yüce Genel Kurulu saygıyla selamlıyorum. Yürütme organının, [PARTİ]'nin politika önerilerini ve tavsiyelerini gecikmeli olarak da olsa dikkate almasından aslında memnunuz ama tabii, bunu yaparken bir kere de işi tam olarak yapabildiğine de tanık olmadık. Tıpkı taşerona kadro gibi -ki orada eksiklikler var- emekliye 2 bayram ikramiyesi gibi -orada eksiklikler var- elektrik faturalarından TRT payının kesilmesi gibi burada da eksiklikler var. Nihayet, 2018'den beri söylenen, herkesin, hepimizin diline pelesenk olan 3600'le ilgili yürütme bir adım atacağını dün beyan etti. Tabii, nihai kararı verecek olan Türkiye Büyük Millet Meclisi. Yürütme, bunu ocakta geçerli olacak şekilde getiriyor, bunu anlamak mümkün değil işte. Ya, millet inim inim inliyor. Millet açlıktan kırılıyor. Memura bir jest yapılacak, kamu çalışanlarına, emeklilere bir jest yapılacak. "Efendim, biz bunu ocakta yapacağız." [KİŞİ], soruyorum: Niye ocak? Gelin, yürütmenin teklifini -gerçi milletvekilleriniz imza atacak- Meclise getirin -Meclis de bir kere Meclis olduğunu göstersin kardeşim- bunu temmuz yapalım. "Efendim, ek bütçe gerekebilir." Hayhay, parti olarak söz veriyoruz, ek bütçeyi bir saat içinde, bir gün içinde çıkaracağımızı beyan ediyoruz, taahhüt ediyoruz. Niye ocak ya? Millet inim inim inliyor yani millete "Altı ay sonra sana biraz bir şey vereceğim." demenin mantığı var mı? 2018'de bizzat Tayyip Bey'in ağzından çıkmış, verilmiş bir söz var: "Efendim, yapıyoruz; ocakta." Tek gerekçeniz ek bütçe ihtiyacıdır. Biz [PARTİ] olarak -eminim, diğer partiler de buna "hayhay" diyecekler- 3600'ün temmuz ayından itibaren geçerli olmasını istiyor ve talep ediyoruz.
>
> Şimdi, hiç evelemeyin gevelemeyin, EYT'lilerin de bu mağduriyetini –aha buradan söylüyorum- paşa paşa, tıpış tıpış gidereceksiniz. Hiç kaçacak bir... Gülme Ramazan Bey, gülme, gülme. EYT'lilerin mağduriyetini tıpış tıpış gidereceksiniz ve Türkiye'nin bir EYT sorunu da kalmayacak. Diyoruz ki: Hep beraber yapalım, fatura size çıksın. Sıkıştıkça, millet nezdinde itibar kaybettikçe bir şeyler verir gibi yapıyorsunuz, barı bunu da doğru dürüst yapın. Ben, 3600 meselesinin temmuzdan geçerli olacak şekilde yürürlüğe girmesi gereğinin altını çiziyorum, bir. Sayın Başkan, [KİŞİ]'yle burada beraber yasama faaliyetinde de bulunduk; bir sözü, bir gerçeği ortaya koydu ama –sanıyorum biraz fırça da yemiş galiba beyefendiden- şu ne demek ya? "Ya" derken kusura bakmayım. "Bu sistemden dar gelirliler hariç üretici firmalar, ihracatçılar kâr ediyorlar, çarklar dönüyor."
>
> Bu ne demek?
>
> Doğru söylüyor, tabii doğru söylüyor da -dedim zaten, doğru da- bu, insanların gözünün içine baka baka "Bizim bir tek derdimiz var zenginler, fakir fukara bizim derdimiz değildir." demektir.
>
> Yani öyle demedi, söylediğinden mealen böyle çıkar. Sözümü kesme, bende keseri. Bunu Nureddin Bey'in çıkıp bir izah etmesi lazım. bu ara [PARTİ] cenahında, tabii, söyleyip de sonra "Öyle demek istemedim." sözleri de çok yaygın. Bir siyası parti Genel Başkanının, hele hele bir ülkenin partili de olsa Cumhurbaşkanının kadınlara yönelik, Anadolu kadınlarına yönelik söylediği küfrü, hakareti kabul ve tasvip mümkün değildir; bunun düzeltilmesi gerekir.

### X

Sayın Başkan, değerli milletvekilleri, muhalefet arkadaşları ve sevgili vatandaşlarım!

Halkımızla samimi bir sohbet havasında, ancak gerçeklerin karşısında titreyerek dinlediğimiz bu konuşmayı, elbette bir siyasi tercih veya kişisel bir saldırı olarak değil, o anki şartların yarattığı zorunluluk çerçevesinde değerlendiriyoruz. Rakip arkadaşımızın yaptığı eleştirilerin çoğu, şüphesiz ki halkımızın acısını hissetme duygusuyla kaynaklanıyor olabilir; ancak makroekonomik denge kurma çabamızda bazı hususlarda, özellikle zamanlama ve öncelik sıralaması konusunda farklı bir strateji izlemek zorundayız. Bu farklılık, "fikir ayrılığı"dır; kişiye yönelmiş bir tepki değil, ülke ekonomisinin can damarı olan döviz ve vergi dengelerine dayalı bir analizdir.

Arkadaşımızın ileri sürdüğü "Temmuz'dan geciktirmek, insanlara 'altı ay sonra vereceğiz' demek" şeklindeki iddiası üzerine durmak isterim. Burada asıl mesele, niyeti değil, uygulanabilirliği ve maliyetin kim tarafından karşılanacağıdır.

**Birinci nokta: Ek bütçe riski ve makroekonomik istikrar.**
Muhalefet arkadaşlarımız, "Ek bütçeyi bir saatte çıkaracağız, Temmuz'da hayata geçiririz" diyorlar. Peki, bu iddia ekonomik mantığa dayanıyor mu? Şu anki döviz kurlarındaki dalgalanmalar ve enflasyonist baskılar altında, Temmuz ayında uygulanacak 3.600 TL maaş/zam oranının masrafı, bugünkü para birimi değerlendirmeleriyle karşılaştırıldığında ciddi ölçüde artacaktır. Eğer bugün karar vermezsek, ortalama üç ay boyunca gerçekleşecek fiyat artışları nedeniyle, Temmuz ayında aynı rakamı uygulamak, mali açıdan devlet cüzdanına çok daha ağır bir yük bindirecektir. Bu durum, bütçe disiplininin bozulmasına ve hatta borçlanmaya neden olabilir. Biz, "ek bütçe ihtiyacını bir saatte karşılayacağız" diyemeyiz çünkü ekonomi o hızda dönmüyor. Ancak, bugün karar alarak, yıl sonuna kadar döviz kuru stabil kalırsa, hem maliyetimiz sabit kalır hem de halkımıza daha az bedel ödetmiş oluruz. Bu, bir gecikme değil, ekonominin sarsılmadan ayakta kalabilmesi için alınmış bir önleyici tedirdir.

**İkinci nokta: Sosyal adalet ile üretim dinamizmi arasındaki denge.**
Arkadaşımız, "Sistem dar gelirli dışındakiler için çalışıyor, sadece üreticiler kâr ediyor" ifadesini kullanarak, taleplerimizi "sadece zenginlere hitap eden bir yaklaşım" olarak niteliyor. Burada büyük bir yanlış anlaşılmaya düşüldüğünü belirtmek gerek. Asıl hedefimiz, tüm kamu çalışanlarını kapsayan bir güvence mekanizmasıdır. Ancak, sosyal adaleti sağlarken, aynı zamanda ülkemizin temel omurgası olan sanayi, ticaret ve ihracat sektörlerinin nakit akışını kesmemek, döviz rezervlerini eritememek de bir millî görevdir. Eğer beklenmedik bir zam yapılır ve işletmelerin nakit akışı bozulursa, üretim durur, ithalat

### Y

Değerli arkadaşlar, öncelikle şunu ifade edelim: Tabii, geçmişte bu ülkede birçok insanın sorunlarını çözmüş bir iktidar var. Bu iktidar daha önce, özellikle [PARTİ] olarak daha önce bu ülkede birçok sosyal politikayı hayata geçirdi, birçok reformu hayata geçirdi, birçok projeye imza attı, bu projeleri de hayata geçirdi. Şimdi, bu ülkede, bu toplumda ve bu iktidarda, elbette ki bir problem var. Elbette ki bu problemin çözülmesi için de birçok çözüm önümüzde duruyor. Bu çözümün nasıl hayata geçirileceği konusunda, bugün bütün siyasi partilerin, bütün muhalefetin bir araya gelerek ortak bir irade ortaya koyması lazım. Ama ben her zaman, bu ülkede, bu toplumda birçok sorunumuz olduğu gibi, çözümü de bulunduğunu söylemekten geri durmadım. Şimdi, burada, eğer gerçekten bu ülkede bir sorun varsa, bunu çözecek bir iradeyi toplarsak, mutlaka da bunun çözümü olur diye düşünüyorum. Değerli arkadaşlar, bu ülkede, özellikle bu ülkedeki işsizlik oranları, iş gücü piyasasındaki sorunlar, iş gücüne erişimdeki zorluklar, istihdamdaki sıkıntılar… Bunların hepsi, [PARTİ] iktidarının ilk dönemlerinden itibaren gündeme alındı. Özellikle gençlerin iş gücü piyasasına katılımı ve istihdamında yaşanan sorunlar. Özellikle de gençlerimiz, üniversite mezunlarımızın istihdam edilmesi için ciddi adımlar atıldı. Değerli arkadaşlar, özellikle de üniversitelerin, üniversitenin içinde bulunduğu durum, üniversitemizin içinde bulunduğu durum herkes tarafından biliniyor. Değerli arkadaşlar, birinci dereceden, üniversitemizin içinde bulunduğu bu durumu düzeltmek için [PARTİ] iktidarının döneminde, 2002 yılından itibaren ciddi adımlar atıldı. Her yıl, üniversitemize bütçe kaynakları aktarıldı. Özellikle de üniversitemizin yeni binalarının yapılması, kampüs içerisinde yapılan yatırımlar için ciddi bütçeler ayırıldı. Üniversitelerde, üniversitemizde yeni laboratuvarların kurulması, yeni eğitim merkezlerinin kurulması, yeni teknoloji geliştirme merkezi, üniversitelerde yapılan yatırımlarla ilgili ciddi bütçeler ayırıldı. Bunların dışında, özellikle de üniversitelerimizin dışındaki yerlerde bulunan, yeni kampüslerin kuruluşuna yönelik ciddi çalışmalar başlatıldı. Özellikle de Mersin Üniversitesi için Kozan'da yeni kampüsün kuruluşu için ciddi çalışmalar başlatıldı. Değerli arkadaşlar, özellikle de bu konuda, üniversitelerimizle ilgili ciddi yatırımlar yapıldı. Ayrıca, üniversitelerimize bakanlık düzeyinde müdür atanmasıyla ilgili önemli düzenlemeler yapıldı. Özellikle de üniversitemizdeki rektörlerimizin seçimlerinde, rektör seçimlerinde üniversitelerimizin bünyesinde bulunan akademisyenlerden, öğretim üyelerinden, meslek mensuplarından oluşan bir komisyon oluşturuldu. Bu komisyonla birlikte, daha önce üniversitede bulunan rektör seçimlerinin yapılmasıyla ilgili ciddi sorunlar vardı. Üniversitelerin bünyesinde bulunan akademisyenlerin kendilerinin üniversitede rektör seçimi yapmalarıyla ilgili ciddi sorunlar vardı. O dönemde, üniversitelerde, üniversitemizde bulunan akademisyenler açısından, ünivers

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: X
- Reasoning: X
- Less repetition: X
- Overall: X

---

## Pair 32 · Kamu Arazileri

**Opponent's speech:**

> Daha sonra Zorkun ve diğer yaylalarda orman kadastro çalışmalarına başlanmıştır. Bu kadastro çalışmalarında, 1950 yıllarında çekilen hava fotoğrafları ve bu fotoğraflara göre 1956 yılında yapılan 1/25. 000 ölçekli haritalardan yararlanılmıştır. Eski ve geçerliliği olmayan bu haritaların hata payı çok yüksektir, yıllar içerisindeki yerleşim durumu ve fiziki değişiklikler göz önüne alınmamıştır. 2007 yılında orman kadastro çalışmalarında orman alanından çıkarılan yerler için tapulama çalışmaları başlatılmış, yaylalarımızın toplam yüz ölçümü 542 hektar olup bunun yaklaşık 150 hektarlık bölümü orman alanı dışındadır. Böylece, yayla genelinde bulunan 18 ila 20 bine yakın haneden sadece 2.500 bina ve parsel sahibine tapuları verilmiştir, geriye kalan 17-18 bin arasındaki bina ve parsel orman alanında bırakılmıştır. 7 Mart 2013 tarihinde Resmî Gazete'de yayınlanarak yürürlüğe giren Devlet Ormanlarındaki Yayla Alanlarının Tespiti ve İdaresi Hakkında Yönetmelik'e göre, orman alanında kalan yayla evleri Osmaniye Orman idaresi adına demirbaş kaydı yapılarak sabit kıymet statüsüne alınmıştır. 2015 yılından itibaren de yüzyıllardır aynı evde oturan vatandaşların, dişinden tırnağından artırarak kendi emeği ve parasıyla yapmış oldukları evler asıl sahiplerine kiraya verilmeye başlanmıştır. Yıllık kira bedeli hesaplaması için Adana ili yaylalarındaki betonarme ve lüks villa tipi evler için belirlenen metrekare birim kira bedelleri örnek alınmıştır fakat Zorkun Yaylası'nda bulunan ve yüzde 90'ı yığma briket ve ahşap türü malzemeyle yapılan yayla evleri için bu kira bedelleri çok yüksektir. İlk başlarda, vatandaşlarımız, Orman idaresiyle ters düşmemek ve ata yadigârı evlerinden ayrılmamak için kiralarını ödemişlerdir fakat her yıl kiraların TEFE-TÜFE ve yeniden değerleme oranları ölçüsünde artırılması sonucu başlangıçtan bu yana kira bedelleri yüzde 300, yüzde 400 artmıştır. Bu sebeple, vatandaşlarımız kiralarını ödeyememiş ve mağdur olmuşlardır. Kiralarını ödeyemeyen yaylacıların borçları birikmiş, faizle karşı karşıya gelmişler ve ilgili idareyle icralık duruma düşmüşlerdir. Bugün itibarıyla yüzlerce icra dosyası vardır.
>
> Teşekkür ederim. Bu sebeplerle, 2021 tarihinde Resmî Gazete'de yayımlanarak yürürlüğe giren Orman Kanunu'nun ek 16'ncı maddesi kapsamında orman sınırları dışına çıkarılma işlemleri Osmaniye'deki yaylalarımız için de uygulanmalı, vatandaşlarımızın kira ve faiz borçları silinmeli ve tüm icra dosyaları geri çekilmelidir diyor, yüce Meclisi saygıyla selamlıyorum.

### X

Osmaniye Milletvekili [KİŞİ] (1) tarafından verilen söz konusu önerge üzerine söz almış bulunuyorum. Hepinizi saygıyla selamlıyorum. Sayın Başkanım, değerli milletvekilleri; bugün, Osmaniye ili ve ilçelerimizde yaklaşık 1 milyon 400 bin nüfusun yaşadığı bir ildir. İlimizin 5 ilçesinin tamamında tarım faaliyetlerine devam etmektedir. Tarım ürünlerimiz arasında baklagiller, şeker pancarı, pirinç gibi birçok ürün bulunmaktadır. Ayrıca, ilimizin güneyinde yer alan Kozan ilçemiz de ülkemizin önemli tarım bölgeleri arasındadır. Kozan ilçemizde yaklaşık 40 bin hektar arazide sebze yetiştiriciliği yapılırken ilimize bağlı Çukurova bölgesinde ise yaklaşık 100 bin hektar arazide tarım faaliyetleri gerçekleştirilmektedir. İlimize bağlı Kozan ilçemiz, doğal zenginlikleriyle önemli bir turizm merkezidir. Önemli olan şey, ilimizdeki doğal kaynakların korunması ve gelecek nesillere aktarılmasıdır. Bunun için de öncelikle devletimizin bu konuda gereken hassasiyet göstermesi gerekmektedir. Değerli arkadaşlar, ilimize bağlı Kozan ilçemizin 35 kilometre batısında bulunan Zorkun Yaylası da ilimizin önemli doğal kaynaklarından bir tanesidir. Zorkun Yaylası, Akdeniz Bölgesi'nde yer alan 4 büyük yaylaya sahip olan ilimizde bulunan yaylaların başında gelir. Zorkun Yaylası, ortalama 2.500 ile 2.900 metre yüksekliğinde, Osmanlı döneminde yaylacılık faaliyetlerinin yoğun olarak gerçekleştirildiği, günümüzde ise tabiat sporları, macera sporları ve kampçıların uğrak noktası olmuştur. Sayın milletvekillerimiz, Zorkun Yaylası'nda yaklaşık 20 bin insanın ikamet ettiği tahmin edilmektedir. Zorkun Yaylası'nda yaklaşık 1.500 aile yaşamaktadır. Evrensel Kültür Varlığı olması nedeniyle UNESCO tarafından da koruma altına alınan Zorkun Yaylası, 2019 yılında Dünya Miras Listesi'ne aday gösterilmiştir. Zorkun Yaylası'nın yaklaşık 1.500 aile tarafından kullanılan 450 konutunun 250'sinin tapulu olduğu bilinen bir gerçek olmakla birlikte, orman kadastro çalışmaları sırasında yaklaşık 1.250 konutun orman arazisine dâhil edildiğini ifade etmek gerekir. Zorkun Yaylası'nda yaşayan vatandaşlarımızın çoğunluğu eski evlerini satmışlar veya kiralamışlardır. Zorkun Yaylası'nın yaklaşık 1.500 ailesinin 250 ailesinin evinin tapulu olduğu ifade ediliyor ancak bu doğrultuda vatandaşlarımızın evlerinde bulunduğu ve onlardan sorumlu olmadığı bilinmeyen bir durum söz konusudur. Zorkun Yaylası'nın orman kadastro çalışmaları sırasında, vatandaşlarımızın evleri ve çadırları orman kadastro alanlarına dahil edilerek vatandaşlarımız mağdur edilmiştir. Yine, vatandaşlarımızın evlerinin orman kadastro çalışmaları sırasında değerlendirilmesi yerine, vatandaşlarımızın mağdur edilmesi doğru bir yaklaşım değildir. Değerli arkadaşlar, Sayın Cumhurbaşkanımız [KİŞİ]'ın "Orman kadastro çalışmalarının tamamlanmasını bekleyelim

### Y

Sayın Başkan, Sayın Milletvekilleri,

Önceki konuşmacının değerli sözüne teşekkür eder, onun sunduğu tespitlerin doğru olduğunu kabul ederek, konu üzerinde daha geniş bir perspektiften ele almayı uygun görüyorum. Rakip arkadaşımız, özellikle "hatalı haritalar", "yüksek kira artışları" ve "mağdur edilen vatandaşlar" iddialarına dayanarak, mevcut düzenlemelerin tamamen iptal edilmesini ve geçmişteki usuli kararların geriye dönük olarak değiştirilmesini talep etmektedir. Ancak, benim görüşüm; hukukun üstünlüğüne, devletin kamu arazilerinin korunmasına ve gelecek nesiller için sürdürülebilirliğe odaklanmalıdır.

**İlk olarak, hukuki istikrarsızlığın yarattığı belirsizlik konusuna değinmek isterim.**
Rakip arkadaşımın dile getirdiği 2007 yılındaki uygulama, "orman alanından çıkan yerler için tapulama" şeklinde başlatılmış ancak sonucunda sadece 2.500 binanın tapulu, 17-18 binin ise orman alanı içinde kaldığını belirtmiştir. Burada asıl mesele, **mevcut durumun hukuka aykırı olduğu değil, tam tersine hukukun netleştirilmesi sürecinin sağlıklı ilerlediğidir.**

Devlet Ormanlarındaki Yayla Alanlarının Tespiti ve İdaresi Hakkında Yönetmelik (7 Mart 2013) ile ardından gelen Orman Kanunu Ek 16'ncı Maddesi (2021), bu belirsizliği gidermek amacıyla çıkarılmıştır. Bir toprak parçasının "kimin mülkü olduğu" sorusu, tarafsız bir teknik komisyonca, modern coğrafi bilgi sistemleri (CBS) ve güncel saha gezileriyle çözülmelidir. Geçmişte hatalı olan haritalar nedeniyle oluşmuş 17-18 binliğin tapu eksikliğini, bugünün teknolojisine dayalı yeni kadastro ile düzeltmek, hem vatandaşa adaleti sağlar hem de devletin arazi yönetimindeki hukuki güvenceyi güçlendirir. **Fikir olarak:** Geçmişteki teknik hatayı, o günün şartlarına ve o anki yasal çerçeveye göre kabul etmek ve bugün ortaya çıkan netlikle işlem yapmak en doğru yoludur. Geriye dönük bir değişiklik, hukuk güvenliği açısından risklidir.

**İkinci önemli nokta, kira artış mekanizmasının doğallığıdır.**
Rakip arkadaşım, kira bedellerinin %300-%400 oranında arttığını ve bunun TÜFE/TÜFE ile yeniden değerleme endekslerine bağlandığını söyleyerek bunu bir "zorbalık" veya "adaletsizlik" olarak nitelendirmektedir. Ancak buradaki temel hata, bu artışın mantığına bakılmadan sadece rakamın büyüklüğünde görülmesidir.

Kamu arazilerinde kira gelirlerinin belirlenmesi, o bölgenin ekonomik koşullarına, kullanım verimine ve piyasa dinamiklerine göre dönem dönem güncellenmelidir. Eğer kira bedelleri, yıllar içinde oluşan enflasyon, inşaat maliyetlerindeki artışlar ve bölgedeki yaşam standartlarının yükseldiği gerçeklerle uyumlu hale getirilmezse, devlet arazisindeki varlıkların değersizleşmesine neden olunur. Bu da uzun v

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 33 · Tarım

**Opponent's speech:**

> Ziraat Bankasının iflas eden ORA AVM'de tek kalemde batan kredisi 270 milyon avro, bugünün parasıyla 4 milyar 800 milyon lira. Hesap soran yok, hesap veren yok, soruşturma açılan yok, yargılanan yok. İş çiftçiye geldiği zaman Ziraat Bankasının yetkilileri tereddüt etmeden traktörlere, ekili biçili arazilere haciz koyduruyor. 43 dönüm araziye 122 bin lira haciz koyan Ziraat Bankası, çiftçi tarlasını geri almak istediğinde 645 bin lira istiyor. Bu yandaşçılığı artık milletimiz görüyor, hesap vakti yaklaşıyor. Tarım emekçisine yapılanların hesabı ilk seçimde mutlaka sorulacaktır diyor, Genel Kurulu saygıyla selamlıyorum.

### X

Öncelikle, [PARTİ]'nin bu konuda yaptığı katkıdan dolayı şunu belirtmek isterim ki Türkiye Cumhuriyeti Devleti'nin kuruluşundan itibaren tarım, devletimizin en öncelikli faaliyet alanlarından biridir. Bizler de, özellikle, bugün ülkemizde yaklaşık on dört milyon çiftçimize, tarım sektörümüze olan desteğimizi arttırmaya devam ediyoruz. Özellikle son dönemlerdeki uygulamalarımızla tarım sektöründe yüzde 30'lara varan destek oranlarına ulaştık. Birçok alanda üreticilerimize, çiftçilerimize verilen desteklerimizin daha da artırılması konusunda elimizden geleni yapmaya çalışıyoruz. Özellikle son dönemde tarım destekleme politikalarında üretim ve ihracata yönelik olarak çiftçilerimize sağlanan desteklerimizin arttırılmasına yönelik önemli adımlar attığımızı ifade etmek isterim. Çiftçilerimize sağladığımız desteklerimizin yanında, özellikle de işsizlikte bulunan gençlerimiz için de çok sayıda istihdam imkânı oluşturduk. Ayrıca, tarımsal üretim alanında ülkemizin kaynaklarını doğru değerlendirmek adına, özellikle de yerli ürünlerin üretiminin artırılması amacıyla da birçok alanda çalışmalarımızı sürdürmekteyiz. Ülkemizde tarım, tarıma dayalı sanayi ve hayvancılık faaliyetlerini desteklemek amacıyla, özellikle de yeni girişimler teşvik edilmek üzere KOSGEB tarafından çeşitli programlar yürütülmekte olup 2019 yılında yaklaşık 1.200 projeye destek sağlanmıştır. Tarım sektörüne yönelik desteklerimizin yanında tarım sektöründe çalışan çiftçilerimizin ve tarım sektöründe görev yapan kamu görevlilerinin sosyal haklarının da sağlanması adına, özellikle de sağlık hizmetlerinin ücretsiz olması yönündeki uygulamamızla ilgili olarak da her türlü bilgilendirmeyi çiftçilerimize ulaştırmaya çalışıyoruz. Örneğin, çiftçilerin, tarım sektöründe çalışanların sağlık hizmetlerinden yararlanmaları için özel bir uygulama yapıyoruz. Bunun dışında, diğer bazı kamu kurumları tarafından çiftçilerimize sağlanan sağlık hizmetleri ve diğer özlük hakları da aynı şekilde uygulanmaktadır. Ayrıca, özellikle de çiftçilerimizin sorunlarına çözüm bulmak adına da her zaman onların yanında olmaya hazır olduğumuzu belirterek sözlerime son vermek isterim. Teşekkür ederim.

### Y

Sayın Başkanım, değerli arkadaşlar,

Öncelikle Sayın Rakibim'in dile getirdiği konunun ciddiyeti nedeniyle ve tarım emekçilerimizin mağduriyetlerinin gerçeklik payının yüksek olması nedeniyle bu konunun Meclis gündemine gelmesi gereken yerdedir. Ancak, mevcut siyasi iradenin ve kurumların, özellikle de tarım sektörüne yönelik yaklaşımı, rakibimin çizdiği "yandaşlık" veya "kötü yönetim" tablosu ile örtüşmemektedir. Bugün burada, tarım politikalarının nasıl hayata geçirildiğine dair net bir ayrım yapmak zorundayız.

**İlk olarak, rakibimin "haciz artışı" iddiasına katılmıyoruz.**
Sayın Rakibim, 43 dönüm arazi için 122 bin liraya haczedilen ancak geri alınmasında 645 bin lira talep edildiğini belirtmiştir. Burada önemli olan husus, rakip beyanın aksine, bu durumun bir "yandaşlık" değil, tamamen **yasal bir prosedür ve borcun büyüme sürecidir.**

Bir çiftçinin kredi çektiği dönemde, faiz oranları, teminat karşılıkları ve ekonomik koşullar belirli bir seviyeydi. Ancak kredi süresi boyunca, hukuken ödenmeyen ana para üzerine yığılan faizler, gecikme zammı, yasal menfaati ve devletin uyguladığı enflasyonist ortamdan kaynaklanan değer kaybı, borcu zamanla ciddi oranda şişirmiştir. Devlet, çiftçinin tarlasına el koymadan önce, borcun yeniden yapılandırılması (taksitlendirilmesi) ve hukuki süreçlerin tamamlanması için gerekli tüm şartları yerine getirilmesini beklemektedir. Rakibim, "tercihi olmayan" bir durumu, kasıtlı bir zulüm gibi sunmaktadır; oysa bu, borçlu olmayanlara karşı da aynı şeffaflık ilkesinin uygulanmadığı bir sistemsel sorun değildir, tüketime dayalı bir matematiksel gerçektir.

**İkinci önemli nokta, Ziraat Bankası'nın iflas eden kurumlarla olan ilişkisidir.**
Rakibim, Ziraat Bankası'nın ORA AVM'deki iflas etmiş kuruma verdiği 4,8 milyar liralık krediden bahsetmektedir. Bu iddia doğru olsa bile, bununla birlikte Ziraat Bankası'nın **tarım sektöründeki ağırlıklı rolünü ve devlet destek mekanizmalarını göz ardı etmek yanlıştır.**

Tarım Bakanlığı ve ilgili kurumlar, yıllardır "Krediye erişimi zor olan küçük ve orta ölçekli çiftçilere ulaşmayı", "farklı teminat modellerini" ve "kısa vadeli nakit akışlarını sağlamayı" temel hedef olarak benimsemiştir. Ziraat Bankası, Türkiye'nin toprak sahiplerinin yüzde 90'ından fazlasına hizmet veren, tarımsal kredi portföyünün büyük çoğunluğunu oluşturan tek bankadır. Eğer bu bankada ciddi sorunlar olsaydı, tarım kredi işlemleri dururdu, ancak şu an binlerce çiftçi, bu bankadan üretim kredilerini alarak ektiği toprağı biçmekle meşguldür. Rakibim, banka sistemindeki genel risk yönetimi sorununu, çiftçilerin tarlasına konulan hacizlerle doğrudan bağlamak, sorun kayna

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 34 · Dışişleri

**Opponent's speech:**

> Hep derler ya "Savaşları zenginler çıkarır, fukaralar ölür." diye, şimdi böyle bir savaşla yine karşı karşıyayız. Esasen, savaşları çıkaran ve bundan iktisadi ve siyasi sonuç almaya çalışanlar bir tarafta, diğer taraftaysa yarınsızlaşmış, yarın ne yapacağı, hayatta kalıp kalmayacağı belli olmayan milyonlar var. Tabii, dünya çok savaş gördü ve bu savaşlar eninde sonunda bitiyor ama en azından 45'ten sonra dünyayı şekillendiren temel şey, İkinci Dünya Savaşı'nın dünyada yaratmış olduğu insani dramdı, iktisadi yıkımdı, sosyal açmazlardı. Şimdi, nereye varacağını bilmediğimiz bir çatışma süreciyle yine karşı karşıyayız. Konuşmacıların pek çoğu şu anki meseleyi bir tarihsel projeksiyonla ele alarak Çarlık'tan Sovyetler Birliği'ne, Sovyetler Birliği'nden de "Putinizm"e bir gönderme yaptılar. Bunun kökten yanlış olduğunu ifade etmek istiyorum. Sovyetler Birliği'nin milletler meselesine bakışıyla ne Çarlık'ın bakışının arasında bir ortak nokta vardır ne de "Putinizm"in arasında bir ortak nokta vardır. Sovyetler Birliği, esasen, kurulduğu dönemde, ulusların kendi kaderini tayin hakkı temelinde ve Birliğe katılan bütün ülkelerin özgür iradesiyle bir araya gelmeleriyle oluşmuş bir birliktir. Ne var ki 1924 Lenin'in ölüm yılıdır. 1924'te Lenin'in ölümüyle birlikte adım adım bürokratik bir savruluş, ekonomist ve bürokratik bir savruluş yaşamıştır Sovyetler Birliği. Özellikle Kruşçev ve sorasındaysa bu bürokratik ve ekonomist yapı giderek aslında bir, ne diyelim, bir kapitalist ülkeden farklı olmayan bir biçimde, kapitalizmi yarışarak geçme amacına bütün sosyalizmin ideallerini terk etmiş bir biçimde, Batı'yla yarış hâlinde olmayı sosyalizmin ideallerine tercih etmiş bir biçimde 91'e geldiğinde artık Hakk'ın rahmetine kavuşmuştur. Ve o zamandan sonra, yani "reel sosyalizm" dediğimiz sürecin tasfiyesinden sonra, "Putinizm"le beraber, evet, bir tür "Petroculuk"un yeniden başladığını söylemek, ifade etmek gerekir ve şu anda bunun siyasi sonuçlarından bir tanesini yaşıyoruz. Bakın -Putin- reel sosyalizmin dağılması yani 91'den sonraki dönemde, Rusya, hem ekonomik hem siyasi hem sosyal çok ciddi sorunlar yaşamış olmasına rağmen, şu anda "Çarizm" ya da "Petroculuk" -ne derseniz adına- bununla birlikte başka bir düzeye ulaşmış durumda. Ben çok açık söyleyeyim, aslında bunların hepsi üç gün önce karar verilmiş şeyler falan değil, uzunca bir süredir kararı verilmiş. Bu konuda tahkimatın yapıldığı bir durumla karşı karşıyayız. Nereden biliyorum? En azından tarımdan biliyorum. Bakın, arkadaşlar, 90'larda Rusya ithalatçı bir ülkeydi, her şeyi ithal eden bir ülkeydi. Değerli arkadaşlar, bu zaman dilimi içerisinde, özellikle son yedi sekiz yıllık zaman dilimi içerisinde inanılmaz bir tarım hamlesi yaptılar ve şu anda tarımda mutlak ihracatçı hâle gelen, askerî olarak kendisini tahkim eden ve yayılmacı, özellikle eski sınırlarına yani kendi hinterlandındaki ülkelere tekrar yayılma siyasetiyle nüfuz etmeye çalışan bir Rusya örneğiyle karşı karşıyayız ve Ukrayna'ya dönük olarak bu saldırgan tutumu, bu işgal politikasını asla ve asla kabul etmiyoruz. Evet, bunu ifade etmek lazım. Nazım Hikmet'in "Memleketimden İnsan Manzaraları"nda bir şey geçiyor. Cezaevinde 2 kişi konuşuyor, biri diyor ki: "Diyorlar ki Savaşı Hitler çıkarmış. Peki, Hitler'i kim çıkarmış?" Okumayan varsa okusun mutlaka, çok keyiflidir.

### X

Sayın Başkan, değerli meslektaşlarım;

Karşı tarafın sunduğu tez, tarihin akışında bir kopukluk görmezlikten gelerek, mevcut krizi sadece bir "siyasi irade" veya "geçici strateji" olarak tanımlamakta; ancak aslında burada söz konusu olanın, sistematik ve derinlemesine hazırlanmış bir yayılmacılık projesi olduğuna işaret ediyoruz. Rakip beyanımızda, özellikle Sovyetler Birliği'nin kuruluş felsefesi ile bugünkü rejim arasında bir bağ kurmaya çalışılması, tarihimize hakaret sayılmadan, gerçeklerin önüne geçirilememesi gereken bir yanılgıdır.

**İlk ve en temel itirazımız şudur:** Karşı tarafın, Sovyetler Birliği'nin "ulusların kendi kaderini tayin hakkı" üzerine kurulduğunu ileri sürmesi, gerçeğe aykırı bir tarihsel analizdir. Doğanın sağladığı topraklar üzerinde, zorla toplanmış, yerinden edilmiş halkların ezilmesi üzerine inşa edilen bu imparatorluğun, 1924'teki Lenin ölümüyle başlayan bürokratik savrulmadan sonra 1991'de çöküşe uğraması, "özgür iradenin" değil, baskı ve acziyetin sonucuydu. Bugünün Rusya'sı, bu çöküşten sonra parçalanmış topraklarını, "petrolculuk" adı altında, içsel krizlerini dışa vurma yöntemiyle tekrar birleştirme peşindedir. Bu, 1991 sonrası yaşanan iktisadi ve sosyal travmanın yarattığı boşluğu doldurmak için kurgulanan, on yıllarca süren planlama ve askeri müdahalelerin zirvesidir. Dolayısıyla, karşı tarafın "savaşlar zenginler çıkarır" demesi, bu savaşın kaynağının dış güçlerin çıkarı değil, içeriden gelen, sistemik bir açmazın dışavurumu olduğunu göz ardı eder.

**İkinci kritik noktamız ise, Rusya'nın iktisadi dönüşümüdür.** Karşı taraf, Rusya'nın 90'larda tamamen ithalatçı bir ülke konumunda olduğunu ve bugün ise tarımsal gücünü kullanarak bir süper güç haline geldiğini belirtmektedir. Bu tespit bizim için elzemdir çünkü gösterdiği budur: Bu yayılmacı politika, ani bir karar değil, on yıllık bir kalkınma hamlesinin ve stratejik derinliğin ürünüdür. 2014'ten beri başlatılan işgal ve sömürü politikaları, sadece bu yeni kazanılan maddesel güçten kaynaklanmamaktadır; aksine, bu güç biriktirme süreci, tam olarak bu saldırılarla paralellik göstermektedir. Yani, "savaşın zenginler çıkarır" tezinden ziyade, burada "savaş, varolan gücü daha da büyütmek ve bu büyüklüğü korumak için kurgulanmış bir mekanizmadır".

**Üçüncü iddiam, "tarihsel projeksiyon" eleştirisiyle ilgilidir.** Rakibimiz, Çarlık ile Putinizm arasında bir bağlantı olmadığını iddia ederek, bugünkü Rus yönetim modelini "Reel Sosyalizm" ile kıyaslamaktan kaçınmaktadır. Ancak bu ayrım sahtedir. 1991 sonrası gerçekleşen liberalleşme süreci, devlet den

### Y

Sayın Başkan, değerli milletvekilleri; söz alan hatip, benim sözüme tepkiler içerisinde, birtakım ifadelerde bulunmuştur. Eğer burada benzer şekilde bir tartışmaya girilecekse…

Bana cevap vereceksiniz.

Evet, Sayın Başkanım.

Bu konulara ilişkin, ben de size cevap vermeye çalışacağım.

Tabii, ben de şunu söyleyebilirim: Sayın Başkanım, tabii, bizim de bu hususlara ilişkin, bu bölgenin, ülkemizin güvenliğinin sağlanmasında, bu coğrafyanın güvenlik algısının oluşturulmasında, bu bölgeye yönelik tehditlerin ortadan kaldırılması için çok önemli çalışmalar yaptığımızda, biz de [PARTİ] olarak, bu konuda, bu coğrafyamıza yönelik tehditlerin ortadan kaldırılması konusunda gayret gösterdik ve göstereceğiz. Yani bu konuda, biz de kendi topraklarımızda yaşama hakkımızı ortadan kaldırmaya yönelik herhangi bir girişimin gerçekleşmesine müsaade etmeyeceğimizi de buradan kamuoyuna beyan ettik. Şimdi, değerli milletvekili arkadaşımız, bakın, ben de sizleri üzmek niyetiyle de değilde, gerçekleri ortaya koymak amacıyla bu hususa ilişkin, ben de birkaç hususu belirtmek istiyorum.

O dönemlerde, SSCB'de, sosyalizm rejimi altında, gerçekten, bir kısım toplumsal hareketler gelişmişti. Bunlardan bazıları, özellikle, daha sonra, 1980'li yıllara doğru, özellikle, Avrupa'da, Almanya, Fransa, İtalya gibi birçok Avrupa ülkesinde, aynı zamanda, SSCB'nin içinde de ortaya çıkan, özellikle, bu dönemde yaşanan ekonomik kriz nedeniyle, daha da güçlenen, daha da genişleyen ve halklar tarafından desteklenen, özellikle, Rus milliyetçi hareketlerinin güçlenmesiyle birlikte, bu dönem içerisinde, bu hareketlerin, bu milliyetçi hareketlerin içerisine, özellikle, Sovyetler Birliği'nin içindeki, özellikle, Ukraynalılar, Beloruslar, Kazaklar, Moldova, Litvanyalıların katılımıyla birlikte, bu dönemde, gerçekten, bu milliyetçi hareketlere yönelik, Sovyet rejiminin, SSCB yöneticilerinin, bu milliyetçi hareketlerin, özellikle, Sovyet rejimini çökertmek anlamında, onlara yönelik, milliyetçi hareketlere yönelik, özellikle, bu hareketlerin liderlerine yönelik, bir kısım uygulamalar gerçekleştirildi. Bu, özellikle, 1980'li yıllarda, SSCB'nin çöküşüne giden süreçte, bu milliyetçi hareketlerin, özellikle, bu hareketlerin liderlerine yönelik uygulanan, insan haklarını ihlal eden uygulamalara ilişkin olarak, burada, birazdan, ben, detaylı olarak size bilgiyi aktaracağım. Ancak, bakın, bu dönemde, bu milliyetçi hareketlerin içerisinde, bu milliyetçi hareketlerle ilgili olarak, özellikle, bu hareketlerin liderlerinin, bu hareketlerin içerisinde yer alan insanların, insan haklarının ihlali, insan haklarına yönelik saldırılara ilişkin olarak, özellikle, bu milliyetçi hareketlerin içerisinde yer alan insanlar, bu hareketlerin liderleri, maalesef, SSCB rejimine yönelik olarak, özellikle, bu milliyetçi hareketlerin içerisinde yer alan insanlar, bu milliyetçi hareketlerin liderleri, gerçekten, Sovyet rejimine yönelik olarak, SSCB'yi çökertmek anlamında, SSCB'nin ç

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: X
- Reasoning: X
- Less repetition: X
- Overall: X

---

## Pair 35 · Makro Ekonomi

**Opponent's speech:**

> Öznesi yine TL -Türk lirası- değil, dövizdir. Kime verilecektir? Türk lirası mevduatı olan yatırımcıya verilecektir. Nereden verilecektir, kimden alınarak verilecektir? Hazineye yük getireceği için, hiç mevduatı olmayan yoksul, emekli, emekçinin sırtından verilecektir; bunlar düşünülmedi. Ve şu an için bir yıllık veya bu yılın sonu itibarıyla 30-40 milyarlık bir yük hazineye biniyor; şu anda bile sadece 15 milyar liralık bir yükün olduğunu biliyoruz ve BDDK'nin verileri de çok net değil. Bu, bir başarısızlığın sonucudur. Bu, fırsat eşitsizliğini daha da çok artırmaktadır; fakirden alıp daha çok zengine vermektir. Bu, bir yöntem değildir; bu, ekonomiyi kurtarma politikası değildir; bu, günü kurtarma politikası bile değildir. Artık [PARTİ] yirmi yıllık başarısızlığını kabul etmelidir. Tolerans bitmiştir.

### X

Sayın Başkanım, değerli meclisteki arkadaşlarım,

Karşımızdaki rakibimizin ileri sürdüğü tezler, ekonomi yönetiminin temel mantığını ve küresel piyasa dinamiklerini tamamen yanlış okumaktan kaynaklanmaktadır. Sözü edilen "fakirden alıp zengine verme" gibi ifadeler, konunun öznesinin doğru tanımlanmadığı bir yanılgıdır. Gelinen noktayı ve önerilen politikanın arkasındaki makroekonomik gerçekleri şeffaflaştırarak, karşı tarafın argümanlarına somut veriler ışığında yanıt vereyim.

**Birinci İddia: Döviz Desteklerinin Kimden Verildiği ve Kimin Üzerine Yükleme Olduğu Konusu**

Rakip, bu desteklerin TL mevduat sahiplerinden (yani katılma potansiyeli yüksek kesimlerden) çekilerek, mevduatı olmayan yoksul ve emeklilere aktarıldığını ileri sürmektedir. Bu görüş, para arz mekanizmasındaki temel hataya dayanır.

Gerçek şu ki, bu programın öznesi TL mevduatı olan bireyler **değildir**; öznesi **TL tutmayan** ve döviz gereksinimi olan halktır. Program, çalışanların maaşlarını, işverenlerin tedarik zinciri giderlerini ve borçlu kurumların dış finansman ihtiyaçlarını karşılamak üzere tasarlanmıştır. Mevduatı olan kişiler, zaten piyasada likiditeye sahiptir; onlardan para alınacak kimsedir. Aksine, bu programın amacı, TL ile yaşama zorunluluğu çeken kesimlerin (emeklilerin, memurların, düşük gelirli çalışanların) elindeki TL'yi, kur riskinden arındırılmış bir döviz karşılığında bulmalarını sağlamaktır. Dolayısıyla, buradaki akış "fakirden zengin", tam tersine **"kredili olanı krediye boğmamak"** ve **"likiditesi olmayanı likit hale getirmek"** içindir.

Bu politikanın maliyeti ise "hazineye yük" olarak gördüğümüz 15-40 milyar liralık rakam değildir. Maliyet, Merkez Bankasının bilançosunda oluşan altın ve döviz rezervlerinin azalması üzerinden hesaplanır. Eğer bu program olmasaydı, Merkez Bankası, döviz ihtiyacı duyan bankalara ve kurumlara ne yapardı? Onları para basmaya zorlayıp, o zaman enflasyonist baskılarla birlikte hem faizleri patlatır, hem de fiyat seviyelerini çökertirdi. Bugün uygulanan politika, tam da bu "para basmak yerine varlıkları satmak" stratejisinin bir parçasıdır. Yani masrafı ödeyen Hazine'dir ama refah kaynağı olan rezervler korunmuştur; çünkü alternatif yoksa, o rezervler eriyip giden birer kağıt parçasına dönüşürdü.

**İkinci İddia: Fırsat Eşitsizliği ve Günü Kurtarma Politikası Olması**

Rakip, bu adımları fırsat eşitsizliğini artıracağını iddia ederken, sosyal güvenlik sistemimize bakmayı ihmal etmektedir. Emeklilik sigortalarımızın tamamı, faizsiz veya çok düşük faizli devlet tahvillerine dayalıdır. Dolar/TL kuru bu kadar uçtuğunda, emekli

### Y

Sayın Başkanım, ben sataşmadan dolayı söz istiyorum.

Sayın Başkan, değerli milletvekilleri; dün Genel Kurulda Sayın Bakanımızla ilgili söz almıştım. Ben de şunu söylemiştim ki: "Şimdi, Türkiye'de, özellikle son dönemde, bazı bölgelerde, bazı şehirlerde, bazı ilçelerde vatandaşlarımızın evleri yakılıyor." Bunlarla ilgili, Sayın Bakanımızın söylediği gibi, biz bu konuda kesinlikle hassasiyet gösteriyoruz. Bizim partimiz de iktidarda olduğu günden beri bütün bu konulara ilişkin dikkati arttırdı ama tabii, maalesef, maalesef, biz burada bunu tartışırken, burada konuşurken, bu ülkede bu olayların yaşandığı gerçeğini görmezlikten geliyorsunuz. Sizin burada yaptığınız iş, bu ülkeyi siyasetle yönetmek değil. Siz burada, her ne kadar siyasi bir parti olarak konuşsanız da aslında bunun ötesinde, gerçekten, Türkiye Cumhuriyeti devletinin refahının yükselmesine katkı sunmak zorundasınız. Bakın, biz hep beraber buradayız, burada hem kendi partimize yönelik hem başka partilere yönelik eleştirilerimizi yapabiliriz. Ama siz buradaki göreviniz budur. Maalesef, sizin siyasetinizi bir şekilde bu ülkeyi siyasetle yönetmeye dönük bir politika olarak görmeyelim. Bunun ötesinde, gerçekten, bu ülkenin tüm sorunlarına çözüm üretebilmemiz lazım. Teşekkür ediyorum.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: X
- Reasoning: X
- Less repetition: X
- Overall: X

---

## Pair 36 · Hukuk ve Suç

**Opponent's speech:**

> İstiklal Caddesi'nde meydana gelen bombalı saldırıda hayatını kaybeden vatandaşlarımıza Allah'tan rahmet, ailelerine, sevenlerine ve milletimize baş sağlığı diliyorum, yaralılarımıza acil şifalar diliyorum. Ülkemizin huzuruna, milletimizin barışına, refahına PKK/YPG tarafından yapılan bu melun saldırıyı kınıyor ve lanetliyorum. İçişleri Bakanımız [KİŞİ]'nun şahsında bu süreci hızlı bir şekilde ve başarılı olarak sonlandıran tüm Emniyet güçlerimize de sonsuz teşekkür ediyorum. Terörün hedeflerinden biri ülkemizde panik yaratmaktır. Bunu iki şekilde sağlar: Bir, bizzat terör eyleminde bulunduğu yerde panik ve kaos oluşturmak; iki, eylemin etkisinin mümkün olduğunca geniş kesime yayılmasını ve uzun bir süre gündemde kalmasını sağlamaktır. Eski Türkiye'de teröristler şunu yaparlardı: Eylemi gerçekleştirir, televizyonun karşısına geçip eylemin etkisini keyifle televizyondan izlerlerdi ama yeni Türkiye'de saat 02.50'de enselerinden tutulup gözaltına alınıyorlar. Değerli arkadaşlar, muhalefet, yaşanan terör eylemini bağlamından kopararak sanki yapılan saldırı ve orada yaşananlar bir insanlık suçu değilmiş gibi İçişleri Bakanımızın şahsında devleti suçlama yarışına girmişlerdir. Sosyal medyaya getirilen daraltmaya gelince… Değerli arkadaşlar, bu uygulama olmasaydı neler olabilirdi? Bir: Özel amaçlı yani halkı paniğe sürükleyebilecek içerikler oluşturulup organize bir biçimde bot hesaplarla bütün her tarafa yayabilirlerdi. İki: Oluşturulan bu bilgi kirliliğiyle insanlar yanlış kanaatlere yönlendirilebilirlerdi. Üç: Bununla kamu düzenini ve kamu barışını bozacak altyapıyı oluştururlardı. Bizim amacımız, yayılan haber veya bilginin güvenilirliğinin sağlanarak milletimize ulaştırılmasıdır. Örnek: Eskişehir'de sosyal medya üzerinden, Eskişehir'de patlama olacağıyla ilgili ve buna ilişkin kent haritası ve geri sayım ibaresi ekli bir paylaşım yapıldı arkadaşlar. Şimdi, soruyorum size: O gece bunun gibi paylaşımlar nasıl durdurulacaktı? Bunun gibi yüzlerce, binlerce paylaşım olmasını, toplumun büyük bir panik içerisine girmesini mi istiyorsunuz? Ayrıca, kötü niyetli provokatörlerle mücadelenin terörle mücadele kadar zor, zahmetli ve aynı zamanda önemli olduğu kanaatindeyiz.
>
> Kaldı ki teröristin en kısa zamanda yakalanması, iş birlikçilerinin kısa sürede derdest edilmeleri patlamayla birlikte oluşturulan stratejik aklın ne kadar doğru, ne kadar önemli olduğunu da ortaya koymuştur. Ben bu münasebetle, bu grup önerisinin maksadını aşan kasıtlı bir öneri olduğunu düşünüyorum. Bu milleti korkutamazsınız. Bakın, en güzel cevabı, kızını ve eşini kaybeden Nurettin [KİŞİ] Bey'in açıklamasını sizinle paylaşıyorum. Diyor ki Nurettin [KİŞİ] Bey: "Biz, Türkiye Büyük Millet Meclisinde 'PKK-YPG terör örgütüdür.' diyemeyenlerden daha güçlüyüz." Bunun üzerine söyleyecek bir sözümüz yoktur. Hepinizi saygıyla sevgiyle selamlıyorum.

### X

Sayın Başkan, öncelikle, dün İstanbul'da yaşanan olaylarda hayatlarını kaybeden şehitlerimizi, gazilerimizi Cenab-ı Hak'a şükranla anıyor, yaralılara acil şifalar diliyorum. [PARTİ] Grubumuzun gündeme getirmiş olduğu önerge üzerine söz almış bulunuyoruz. Öncelikle belirtmek gerekir ki bu önergenin içeriği oldukça tartışmalı, hatta pek çok açıdan, hukuksal açıdan da tartışmalıdır. Daha önce de benzer konularla ilgili grup önergelerini Meclise sunmuş olduk ancak Meclis Genel Kurulunda bu önerilerin reddedilmesi sonrasında şu andaki önergemiz üzerine söz aldık. Şimdi, tabii, değerli arkadaşlar, biz buradayız çünkü bu ülkenin kurucusu Atatürk'ün dediği gibi "Bu toprakların sahibi biziz." diye söylendiğimiz için buradayız, bu ülkeyi korumak için buradayız, bu ülkenin geleceğini düşünen insanlar olarak buradayız. O nedenle, burada, ülkemize yönelik tehditlere karşı her türlü önlemi almak için buradayız. Tabii, bugün dünyamızda çok büyük gelişmeler oluyor. Dünyanın birçok bölgesinde savaş var, çete faaliyetleri var. İnsan hakları ihlallerine rağmen birçok ülkede seçimler yapılıyor. Yani bu dünyanın bugünkü gerçekliği olan durumlar içerisinde yaşayarak bizim bu ülkenin geleceği için, millî iradeyi temsil eden bu Mecliste görev yapmak üzere olduğumuzu ifade etmek istiyoruz. Zaten bu Meclisi kurduğumuz zaman bunun bilincinde olduk, bunu da şu anda ifade ediyoruz. Bugün dünyada çok sayıda devlet var. Biz de bu devletin bir parçasıyız. Bugün dünyadaki birçok devletten farklı olarak, tabii ki diğer devletlerin çoğu, demokratik rejimler değildir. Bunların bazılarına demokrasi deniliyor ancak gerçekten demokrasiyi, gerçekten özgürlükleri yaşayan bir ülke olmayı hedefleyen tek bir devlet vardır: O da ülkemizdir. Diğer devletlerde demokrasi, sadece bir slogan olarak, sadece bir isim olarak kullanılmaktadır. Bugün ülkemizde herkesin kendi yaşam tarzını seçebilme hakkı vardır, özgürdür. Bugün ülkemizde kadınlarımız eğitim hakkına sahiptir, ekonomik bağımsızlığa sahiptir, eşitlikçi olarak yaşam hakkına sahiptir. Bugün ülkemizde erkekler ile kadınlar arasında hiçbir ayrımcılık yoktur. Bugün ülkemizde herkesin hukuk önünde eşit olması ilkesi uygulanmaktadır. Bugün ülkemizde herkesin bireysel ve kamusal alanlarda kendini ifade etme hakkı vardır. Bugün ülkemizde herkesin özgürlüğü, güvenliği, yaşam hakkı korunmaktadır. Bugün ülkemizde hiçbir siyasi parti, herhangi bir siyasi parti tarafından ya da herhangi bir sivil toplum kuruluşu tarafından eleştirildiğinde bu eleştirilere cevap verme hakkı vardır. Bugün ülkemizde herkesin düşünce, inanç, vicdan özgürlüğünü yaşama hakkı vardır. Bugün ülkemizde herkesin bu özgürlüklerini yaşaması için gerekli olan yasalar vardır. Bugün ülkemizde özgürlüklerin yanı sıra güvenlik de sağlanmaktadır. Bu çerçevede, bugün ülkemizde yaşamak isteyen herkesin yaşam hakkı vardır. Bugün ülkemizde kimse başkasının yaşama hakkını elinden alamaz. Bugün ülkemizde kanunlara uyan herkesin yaşam hakkı vardır. Bugün ülkemizde devletimiz, bütün kurumlarıyla, yargısıyla, kan

### Y

Sayın Başkan, değerli milletvekilleri,

Öncelikle, Istiklal Caddesi'ndeki can kaybının acısını hissettiğimizi, şehitlerimize Allah'tan rahmet, gazilerimize sabır ve acilen iyileşmeler dilediğimizi belirtmek isterim. Terörün tüm dünyayı sarsan, milletimizin vicdanını yırtan bu vahşetine karşı direnmek, vatanımızı korumak için var gücümüzle mücadelemizi sürdürmekle yükümlüyüz. Bu temel prensip etrafında toplanmış bulunuyoruz.

Ancak, Sayın Rakibin bugünkü konuşmasında ileri sürdüğü bazı yaklaşımlar, terörü yarıya indiriyor, hatta devletin elindeki gücü bir tür "panik yönetimi"ne dönüştürme riski taşıyan, tehlikeli bir yanılgı içermektedir. Özellikle üç temel noktada farklılaşmalıyız: Önce güvenlik önceliklerinin tespiti, sonra teknolojik araçların kullanılma amacı ve en sonunda da siyasi iradenin bağımsızlığının korunması gerektiği hususlarında.

**Birinci İddia: Güvenlik Stratejisi ve "Panik Yönetimi"**

Rakibiniz, teröristlerin panik yaratma çabasına karşı sosyal medya üzerindeki denetimleri, halkı korkutmak amacıyla yapıldığını öne sürerek, mevcut uygulamaların "kamu düzenini bozan" provokasyonlar olduğunu savunmuştur. Burası kritik bir noktadır.

Değerli arkadaşlar, terörün asıl silahı şudur: **Halkın korkusu ve devlet otoritesine olan güvenin zayıflaması.** Terörist, eylemden sonra sızıp çıkarken, kanıtları yok ederken, olay yerinde kaosu körüklerken amacını gerçekleştirmiştir. Biz ise, o kaosun yarattığı yıkımı önlemek adına, zarar görenlere ulaşan tek bir mesajı bile engellemeye çalışıyoruz; çünkü o mesaj, "Devlet buradayız, kontrolü elinizdedir" demenin bir yoludur.

Rakibinizin dediği gibi, "Eski Türkiye'de" teröristler, yaptıkları işin manzarasını keyifle izleyen bir atmosfer yaratırlardı. Ancak günümüzde, bir terör eyleminin anlık görüntüsünün, sahte geri sayım videolarının veya kurgusal haritaların, bot hesaplar aracılığıyla milyonlara saniyeler içinde ulaşması imkansız hale geldi. Bu, bir "korkutma" değil, **"bilgi kirliliğini temizleme"** operasyonudur. Eğer biz bu akışı, rakibinizin bahsettiği gibi "hızlandırmasaydık", o sahte haberler, o kurgusal geri sayımlar, o manipüle edilmiş videolar, halk arasında gerçekmiş gibi algılanıp, sosyal barışı ve güveni derinden sarsabilirdi. Bugün görünen şey, teröristin şovunu kırıp, gerçeğin, kanıtların ve savcılık dosyasının hızla masaya yatırılmasıdır. Bu, halkı korkutmak değildir; halkı **gerçekten** korumaktır.

**İkinci İddia: Siyasi Irkçılık ve Suçlama Yarışması**

Rakibiniz, muhalefetin terörü bağlam

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 37 · Genel

**Opponent's speech:**

> Sayın Başkan, Müsavat Bey'in niye söz aldığını anlayamadım. [PARTİ] gerekli tepkiyi gösterdi, ifadede bulundu.
>
> [PARTİ]'nin eksik kaldığı bir ifade mi vardı da [KİŞİ] söz aldı; açıkçası garipsedim.
>
> Aynı şekilde, Sayın Cumhurbaşkanımızın programı tüm kamuoyunca bilinirken eğer burada olmaması bir eleştiri konusuysa Meral Hanım da yok şu an, bildiğim kadarıyla, Sayın Genel Başkan yok şu an.
>
> Ya, bu tartışma anlamsız.
>
> Herkesin programı olur, herkes kendi programını kendi teşkilatıyla, vatandaşlarıyla illerinde değerlendirir.
>
> Meral Hanım bir başka ildedir, Cumhurbaşkanımız İstanbul'da o programı yapar; bunda problem yok [KİŞİ]. Bence bugünkü bayramın ruhuna uygun davranalım.
>
> Sayın Genel Başkanların hepsini dinleyelim, beraberce konuyu devam ettirelim Sayın Başkanım.

### X

Sayın Başkan,

Değerli rakip arkadaşım, bugün Meclis'teki yerinizi alarak sadece partisel çıkarlar için değil, milletin ortak menfaati adına buradayım. Konuşmanızda dile getirdiğiniz birkaç husus, siyasi iradenin bütünlüğünü ve ulusal hedeflerimizin tek parça halinde yürütülmesi gerektiği gerçeğini göz ardı eden basit bir "program paylaşımı" gibi algılanıyor. Bu yaklaşım, meseleyi kökten yanlış anlamaktan ibarettir.

İlk olarak, **Partimiz (Müsavat)** hakkında ileri sürülen "eksik kalan ifade" iddiasınızı ciddi bir şekilde kabul ediyorum ancak bu eksikliğin nedeni tembellik veya çekingenlik değil, stratejik bir derinliğe ihtiyaç duyulmasıdır. Sadece mevcut durumu tescil etmek yetmez; biz, mevcut programı sadece tanıtmakla kalmayıp, onu somut eyleme dökmek, hayata geçirmek ve muhalefete karşı savunabilir, ölçülebilir hedeflere dönüştürmek zorundayız. Bu noktada, partimizin genel kurulunda yapılan beyanları yeterli bulmak, mecburiyetten öte, toplumsal beklentilerin karşısındaki sorumluluk bilincinin gerektirdiği daha detaylı, halkın her katmanına ulaşan bir politika haritasının oluşturulmasıyla mümkündür. Biz, "yeterince söylemiyoruz" demiyoruz; biz "daha fazlasını ve neticesini şimdiden ortaya koymalıyız" diyoruz.

İkinci önemli nokta, **Cumhurbaşkanımız ve Sayın Genel Başkanlarımızın katılımı** konusunda dile getirdiğiniz "herkese ayrı ayrı program ayrılması" mantığıdır. Burada asıl hata, programların kişiye özel değil, millete ve ülkeye odaklanması gerektiğidir. Cumhurbaşkanımızın İstanbul'da gerçekleştirmekte olduğu program, tüm Türkiye'nin dikkatinden uzak değildir; aksine, başkent üzerinden yönetilen devletin tüm bölgeleri kapsayan, merkezi bir vizyonu temsil eder. Ancak, bizim de bu vizyonun tamamlanmasında, özellikle yereldeki uygulamaları ve parti içi dinamizmini bu büyük resmi destekleyen bir rol üstlenmemizde fayda vardır. Bir partinin Genel Başkanı'sının ve diğer liderlerin şu anki yokluğu, programın eksikliği değil, süreç içinde bir araya gelerek karar mekanizmasını tamamlayacak olan "toplantı ve işbirliği" aşamasının bir gerekliliğidir. Meral Hanım'ın veya diğer Genel Başkanların şu anki durumunun, programın içeriğine zarar verdiği söylenemez; zira program zaten kamuoyunca malumdur ve tartışmaya açıktır. Tartışmamız, programın varlığı değil, uygulamasının nasıl güçlendirileceği etrafında şekillenmelidir.

Son olarak, **"bu günkü bayram ruhuna uygun davranalım"** ve tartışmanın "anlansız" olduğunu belirterek, tüm Genel Başkanları aynı anda dinlemeyi önermeniz, maalesef siyasi ciddiyeti göze alamaz. Bayram, sevgi ve barış günü olabilir; ancak bir milletvekili olarak görevim, o barışı sağlamaya yönelik fikirleri, ideolojileri ve çözüm yollarını masaya yatırmaktır. Farklı görüşleri susturmamak yerine, bunları bir arada değerlendirerek en sağlıklı kar

### Y

Biraz önce, [PARTİ] grup başkan vekili "Egemenlik kayıtsız şartsız milletindir." diyerek, bu konunun tartışmasında bize destek olduğunu belirtmiştir. Biz de buna katılıyoruz. Biraz önce ifade ettiğiniz hususlar için de size teşekkür ediyorum. Ancak bu konuda özellikle bazı şeyleri ifade etmek istiyorum. [KİŞİ], Türkiye'nin egemenliği konusunda bir sorununuz olamaz ama siz "Türkiye Cumhuriyeti Devleti" diyor, biz de "Cumhuriyet" diyoruz. Bu iki kavram farklıdır, ayrıştırılmalıdır. Türkiye Cumhuriyeti Devlete ait değildir, cumhuriyete aittir. Egemenlik kayıtsız şartsız milletindir. Türkiye Cumhuriyeti Devleti ise bizim ülkemizdir. Türkiye Cumhuriyeti Devleti'ne ait hiçbir şey yoktur. "Devlet" kavramının aslında kökü aldatıcıdır. Devlet ne demek? State, devletin hâkim olduğu anlamındadır, devlet milleti yöneten hâkimdir. Biz bununla ilgili olarak "Devlet" kavramını reddederken "cumhuriyet" kelimesinin önüne "Türkiye Cumhuriyeti" eklediniz. Yani devletiyle beraber cumhuriyeti de aldınız, "Türkiye Cumhuriyeti Devleti" dediniz. Şimdi, Türkiye Cumhuriyeti'ni nasıl tanımlarsanız onu alırsınız. "Cumhuriyet" kelimesini nasıl tanımlarsanız onu alırsınız. Cumhuriyet, halkın egemenliğidir. Cumhuriyet, milletin egemenliğidir. Cumhuriyet, demokrasi demektir. Cumhuriyet, halkın egemenliğini temin eden yönetim biçimidir. Dolayısıyla, cumhuriyet dediğimiz zaman bunun içine, millete ait olan her şeyi alıyorsunuz, millete ait olmayan hiçbir şeyi almıyorsunuz. Siz, devletle beraber, cumhuriyeti de alıyorsunuz, onun için, Türkiye Cumhuriyeti'ni devlete emanet etmişsiniz, "Türkiye Cumhuriyeti Devleti" demişsiniz. Ama bunu kabul etmiyoruz çünkü Türkiye Cumhuriyeti'ni devlete emanet etmeyiz. Eğer cumhuriyet millete emanet edilmezse, millete emanet edilmediği takdirde cumhuriyet olmaz. Cumhur, millet demektir. Cumhuriyet, milletin egemenliğidir. Eğer cumhuriyeti devlete emanet edersek, devlete emanet ettiği takdirde cumhuriyet olmaz. Dolayısıyla, bu konuda, Türkiye Cumhuriyeti'ni devlete emanet etme şeklinizi reddediyoruz. İkinci meselemiz de şudur: Yurttaşlığımızı reddettiğiniz için sizi kınıyoruz. Şunu söylemek istiyorum: Yurttaşlık nedir? Vatandaşlık nedir? Vatandaş, aynı ülkede yaşayan, aynı vatanda bulunan insanlara denir. Türkiye Cumhuriyeti'nde yaşayan bütün insanlar, hem Türkler hem Kürtler hem Araplar hem Ermeniler hem Lazlar hem Kümanlar hem her türlü insan, yurttaştır, vatandaşlardır. Bu yurttaşlıktan dolayı, bir yurttaş olduğumuz için, bu yurttaşlığı reddetmeniz mümkün değildir. Türkiye Cumhuriyeti'nde yaşayan bütün insanlar, Türkler, Kürtler, Araplar, Ermeniler, Lazlar, Kümanlar ve diğer milletlerden gelenler, hepimiz eşit haklara sahip olduğumuz için eşit haklarımız var, eşit özgürlüklerimiz var, bu yüzden de eşit yurttaşız, eşit vatandaşız. Bunları reddetmemek

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: X
- Reasoning: X
- Less repetition: X
- Overall: X

---

## Pair 38 · Sağlık

**Opponent's speech:**

> Yani başka nasıl sataşacak Sayın Başkan?
>
> "Ben Sağlık Komisyonu Başkanına sesleniyorum, olumsuzlukların müsebbibi odur." anlamında ifadeler.
>
> Şimdi, bir örnek üzerinden değerli milletvekili arkadaşımızın sataşmasına çok rahatlıkla cevap verebilirim. Örnek neydi biraz önce? Bir ambulans şoförüyle ilgili bir husus. Her zaman bir sistemde sıkıntılar, arızalar olabilir ama gerçekten arkadaşlar, bir meselenin nereden nereye geldiğini görmezsek doğru bir şey yapmış olmayız. Bakınız, 2002 yılında ben Sağlık Bakanı olduğum zaman, [PARTİ] iktidara geldiği zaman acil ambulans sistemindeki ambulans sayısı yalnızca 618 adetti, şu anda acil ambulans sayımız 5.840 adettir. Değerli arkadaşlar, bakın, ayrıca hepimiz Anadolu'da senelerce hekimlik yaptık; köylere ambulans gitmezdi, ilçelerin ambulanslarına da ambulans demek falan mümkün değildi, onlar hastayı taşıyan birer araç mahiyetindeydi ve o araçlara da mazotunu siz koymak zorundaydınız. Gece gideceksiniz oradaki sağlık ocağının -çoğu ilçede zaten hastane falan da yoktu- kapısını çalacaksınız, şoförü bulacaksınız, mazot koyacaksınız, sizi şehre getirecek yani ölmezseniz büyük bir…
>
> Şimdi oradan birisi kendince laf atıyor, "Masal gibi." diyor. Herhâlde bu laf atan arkadaşlar, [PARTİ] iktidara geldiğinde başka bir ülkede yaşıyorlardı. Hayret ediyorum ben yani.
>
> E, ben size rakam söylüyorum kardeşim.

### X

Sayın Başkan,

Değerli konumuzu ifade ederken, karşı tarafın diliyle değil, dilimizle, gerçeklerle ve somut verilerle konuşmamız gerektiğine inanıyorum. Şu an masada yatan en önemli mesele, halkımızın can güvenliğidir; bu nedenle duygusal ifadelere veya şahsi saldırılara yer vermek yerine, mevcut durumu objektif bir şekilde değerlendirmek sorumluluğumuzdur.

Karşı taraf, önceki konuşmasında sistemi eleştirdiğini, ancak argosuna baktığımızda aslında mevcut sistemin başarısızlığından ziyade, geçmişteki eksikliklerin farkına varmadığını söylemek durumundayız. Özellikle acil servisler ve ambulans ağımızla ilgili konuşulanlar üzerine durduğumuzda, rakiplerimizin tezlerinin sandığı kadar güçlü olmadığı ortaya çıkmaktadır.

Örneğin, ambulans filosuyla ilgili iddia edildiğinde, karşı taraf sadece "sistemde sıkıntı var" demekten öteye geçmemektedir. Bu noktada, 2002 yılındaki tablo ile günümüzdeki gerçekleri kıyaslamak gerekir. O dönemde, yani mevcut hükümetin gelmesinden önce, acil servislerde bulunan ambulans sayısı 618 idi. Bugün ise bu sayının 5.840'a yükseldiği görülmektedir. Bu, yaklaşık dokuz kat artış anlamına gelen somut bir gerçektir. Eğer sistem işlevsiz olsaydı, bu büyüme imkansız olurdu. Dolayısıyla, "olumsuzlukların müsebbibi" olarak gösterilen kurumun aksine, devletin sağladığı bu kademeli iyileştirme politikasının neticesidir ki bugün her köyden ilçe merkezlerine ulaşılabilir hale geldik.

Geçmişe dönüp baktığımızda, Anadolu'nuzdaki köylerde ambulans bulmanın imkansız olduğunu, mevcut araçların çoğunun sadece hasta taşımaya yarayan, kendi başına hareket edemeyen, yakıtı sürekli temin edilmesi gereken pasif araçlar olduğunu kabul etmeliyiz. Oysa bugünün Türkiye'sinde, özellikle acil durumlarında vatandaşlarımız modern, elektrikli ve tam donanımlı araçlarla tedavi edilmektedir.

Biz, geçmişin zaaflarını günah keçisi yapmak yerine, bu ilerlemenin kaynağı olan yapısal değişiklikleri ve yatırım politikalarını takdir etmeliyiz. Halkımızın yaşadığı sorunlar, genellikle bu büyük yatırımların ardından oluşabilecek geçici uyum süreçleriyle ilgilidir; ancak alt yapı, filozofi ve kapasite bakımından o dönemki "mazotlu, insan gücüyle çalıştırılan eski araçlardan" çok uzaktır.

Sonuç olarak, karşı görüşün temel dayanağı olan "olumsuzluk" algısı, geride bırakılan büyük bir başarı hikayesinin gölgesinde kalmıştır. Biz, geçmişteki eksikleri unutmuyoruz; ancak geleceğe dönük vizyonumuz ve somut rakamlarla kanıtlanmış büyümemizi esas alıyoruz. Halkımızın sağlığına yapılan bu muazzam yatırım, hiçbir eleştiriye dayanaksız bir şekilde sorgulanamaz; çünkü sayılar bizi doğru yolda olduğunu göstermektedir.

Teşekkür eder, Sayın Başkan.

### Y

Sayın Bakanım, herhâlde bu kürsüde konuşan herkes sizinle aynı fikirleri paylaşır diye sanıyorum ki ben de bugün buraya gelmedim. Biz burada tabii, vatandaşlarımızın sorunlarını dile getiriyoruz. Sizler de bizim söylediklerimizin karşısında duruyorsunuz, biz de aynen böyle yapıyoruz. Bakın, ben size bir örnek vereceğim. Benim mahallemin içerisinde oturan iki tane doktor var. Bir tanesi 73 yaşında, diğer tanesi de 55 yaşında. O 73 yaşındaki doktorun evi karanlıkta kaldı. Evi karanlıkta kalan doktor, benim mahallemin içerisindeki 300 kişinin hayatını tehlikeye atmış oldu. İlaçları bitmiş, ilaçları yolda. Yani bu durumdan dolayı, evi karanlıkta kalan doktorun hayatı tehlike altındadır.

Dolayısıyla, hem kendi hayatı tehlikeye giriyor hem de yaşadığı mahallede yaşayan insanlar hayatlarını tehlikeye atıyor. Bu durumu bizler gündeme getirdik ancak Sağlık Bakanlığı olarak bu konuyu göz ardı ettiniz.

Ayrıca, ben sizinle daha önce de, özellikle Türkiye'nin en büyük hastanesi olan Atatürk Hastanesi'nde çalışan hemşirelerle ilgili bir konu hakkında görüşmeler yaptık. Hemşirelerin çalışma saatlerinin uzatılması nedeniyle ciddi biçimde hasta haklarının ihlal edildiğini ifade etmiştik. Siz de bizim söylediğimiz konuları kabul ettiğinizi ifade ettiniz fakat hiçbir tedbir almaz oldunuz. Dolayısıyla, hemşireler artık çalışamaz hâle geldiler. Çok sayıda hasta haklı olarak hastanelerden kovuluyor. Bu konuda da Sağlık Bakanlığının gerekli düzenlemeleri yapması gerekiyor. Bu nedenle, bu tür sorunlarla ilgili sizden de bir açıklama bekliyor olmamız lazım. Teşekkür ederim.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: Y
- Reasoning: X
- Less repetition: X
- Overall: Y

---

## Pair 39 · Hükümet İşleyişi

**Opponent's speech:**

> Sayın Başkan, söz verdiğiniz için size teşekkür ediyorum. Aynı zamanda [KİŞİ] Hanım'a da çok teşekkür ediyorum. Kendisi de buradan, ne zaman bir felaket olsa bizim orada olduğumuzu, sahaya geldiklerinde bizi orada gördüklerini ifade ettiler, bunu söyledikleri için kendilerine teşekkür ediyorum.
>
> Bu arada, tabii ki bahsetmiş olduğu hani o anekdotu ve diyaloğu hatırlamıyorum, onu söyleyeyim. Ama şunu söyleyebilirim ki…
>
> Sayın Valimiz, her seferinde, bütün her türlü sıkıntının içerisinde olduğu durumlarda, her türlü felakette gayet dirayetli bir şekilde işinin başında olmuştur ve bu süreci sürdürmüştür.
>
> Onun için, kusura bakmayın, Sayın Vali de…

### X

Sayın Başkan, değerli arkadaşlarım,

Öncelikle rakibimizin valimize gösterdiği saygı ve takdirini not aldık. Şüphesiz ki, kriz anlarında bölgenin güvenliğinden ve yönetimi sürdüren yetkili makamın titiz çalışmasını beklemez, hatta desteklemeliyiz. Ancak bugün burada tartıştığımız konu; "felaket anındaki hazır bulunma" değil, **"sistemsel çöküşün nedenleri"**dir.

Rakip beyanından şu çıkarım yapılabilir: *"Valimiz her türlü felakette başta olduğunu söylediği için sistem başarılıdır."* Bu iddia, yönetimdeki derinleşen yapısal sorunları göz ardı eden tehlikeli bir basitleştirmedir. Bir liderin sahada görünmesi veya samimi bir diyalog kurması, arkasındaki zayıf altyapıyı veya başarısız koordinasyon mekanizmalarını düzeltmez.

Neden mi? Çünkü bir felaket, tek bir insanın iradesiyle değil, hazırlıklı olmayan kurumların ve yetersiz planlamaların çarpışmasından doğar. Rakibin övdüğü o "dirayetli" süreç aslında, acil durum planlarının eksikliği, lojistik zincirlerin kopukluğu ve kaynak tahsisindeki hatalı dağılımlardan sonra zoraki sürdürülen bir varoluş halidir. Eğer sistemin temelleri sağlam olsaydı, kriz anında sadece "olmak" yetmezdi; krizi önceden öngörerek ve minimize ederek aşabilirdik. Bugün halkımız yaşadığı trajediler, yönetimin krizi "aşındırabileceğini" değil, krizin "önüne geçemediğini" açıkça göstermektedir.

Bir diğer önemli nokta ise, rakibin atıfta bulunduğu o "unutulmuş anekdot". Hatırlatmam gerekir ki, geçmişte yaşanan benzer diyaloglar ve vaatler, bugünkü gerçeklerle karşılaştırıldığında büyük bir boşluk bırakmaktadır. Sözlü taahhütler, sahada görünen samimiyet, sonuçta hayata geçirilen somut projelerden ibarettir. Vatandaşlarımızın beklediği güvenilirlik, anlık bir nezaketle değil, sürekli ve tutarlı bir politika izlenmi ile kazanılır.

Sonuç olarak; Sayın Valimizin gösterdiği moral ve mesai takdir edilebilir, ancak bu, hükümet işleyişindeki yapısal aksaklıkları meşrulaştırmaz. Kriz yönetiminin kalitesi, kriz gelmeden önceki hazırlık seviyesi ile ölçülür. Bugün masamızda bulunan raporlarda gördüğümüz kayıplar ve aksaklıklar, "biz oradaydık" denilmesini değil, "biz daha iyi hazırlanmış olmalıydık" demeyi gerektirmektedir.

Biz, kriz anında görünen yüz değil, kriz anından önce inşa edilen duvarlardan sorumluymuşuz gibi davranacağız. Çünkü bir devletin itibarı, kriz anındaki ses tonundan değil, kriz öncesindeki planlarından gelir.

Teşekkür ederim.

### Y

Evet, tabii ki onları önemsiyoruz ama daha önceden de burada ifade ettiğim gibi, bu konuda bir ittifaka ihtiyaç vardır. Bu ittifak sadece iktidar partisiyle veya muhalefetle olmaz. Bu ittifak herkesin katılımıyla kurulabilir ve böylece bir noktaya gelinir diye düşünüyorum. Ona göre hareket ederek biz de bu konuyu takip ediyoruz. Teşekkür ediyorum.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: X
- Reasoning: X
- Less repetition: X
- Overall: X

---

## Pair 40 · Makro Ekonomi

**Opponent's speech:**

> [PARTİ] Grubu önerisi üzerine [PARTİ] Grubum adına söz aldım. Genel Kurulu ve ekranları başında bizleri takip eden aziz milletimizi sevgiyle, saygıyla selamlıyorum. Değerli milletvekilleri, iki yıldan beri dünya pandemiyle mücadele ediyor, tüm devletler bu pandeminin yapmış olduğu tahribatla âdeta boğuşuyor. Ekonomilerin durduğu, çarkların paslandığı, hastalıkların her tarafı etki altına aldığı bu süreci görmezlikten gelip hiçbir şey olmamış gibi davranmanın en hafif tabiriyle samimiyetsizlik olduğuna inanıyorum. Değerli arkadaşlar, pandemi ve iklim krizinin meydana getirdiği ekonomik buhran neticesinde enerji fiyatlarının uluslararası piyasalarda 10 katına kadar yükseldiğini hep birlikte müşahede ediyoruz. Emtia fiyatlarının fahiş oranlarda, yine gıda fiyatlarının anormal oranda yükseldiğini de hep birlikte görüyoruz. Euro bölgesinde ve tüm dünyada enflasyon oranlarının da yine tarihî rekorlar kırdığına hep birlikte şahit oluyoruz.
>
> Çoğu Avrupa vatandaşlarının bu durumu protesto etmek için sokaklara indiğini de yine görüyoruz.
>
> Demek ki bu enflasyon dünyada bir gerçek. Pandemi sürecini çok başarılı bir şekilde atlatan Türkiye…
>
> …İnşallah, bu salgının yarattığı tahribatı da kısa bir süre içerisinde uygulamış olduğu modellerle aşacak ve bu durumu, inşallah, ihracatımızda olduğu gibi, ihracat rakamlarında ve büyüme rakamlarında olduğu gibi fırsata çevirecektir.
>
> Bu kapsamda, Hükûmet başta asgari ücret olmak üzere memur, emekli ve tüm çalışanlara yıllık enflasyon oranı üzerinde iyileştirmeler yapmıştır ve bu iyileştirmeler önümüzdeki süreçte de gerektiğinde devam edecektir. Tüm sektörlerde üretimin devamı ve artması için devlet bütün imkânlarını seferber etmiştir. Özellikle dar gelirli vatandaşlarımızın yanında olmak için elektrik faturalarına kademeli düzenleme yapılmıştır. Ayrıca, doğal gaz tarifelerinde bölgesel iklim koşulları da göz önünde bulundurularak yine iyileştirmeler yapılmıştır. Yine, vatandaşlarımızın alım gücünü artırmak için temel tüketim ürünlerinde KDV oranı yüzde 8'den yüzde 1'e indirilmiştir.
>
> Hükûmet olarak, Sayın Cumhurbaşkanımızın da ifade ettiği gibi, vatandaşlarımızı enflasyona ezdirmemek için gerek ücretlerde gerekse vatandaşlarımızı ilgilendiren her konuda, her alanda iyileştirmeler yapmaya devam edeceğiz. Bu kapsamda, fahiş fiyatlarla mücadele etmeye, yalan, çarpıtma ve algı operasyonlarını boşa çıkarmaya devam edeceğiz. Sayıları kaç olursa olsun 28 Şubat meraklıları inşallah bir kere daha avuçlarını yalayacaktır. Bizler birileri gibi dışarıdan talimat almıyoruz, gücümüzü bu aziz milletten alıyoruz. Günü ve zamanı geldiğinde -yirmi yıldan beri olduğu gibi- yine hesabımızı aziz millete vereceğiz diyor, Genel Kurulu ve ekranları başında bizleri takip eden vatandaşlarımızı bir kere daha saygıyla sevgiyle selamlıyorum.

### X

Sayın Başkanım, değerli milletvekillerimiz ve tüm izleyiciler;

Karşı tarafın beyanlarında "enerji fiyatlarının 10 kata varmış", "enflasyon tarihi rekorlar kırmış" gibi iddialar yer alıyor. Ancak bu beyanların arkasındaki somut verilere bakıldığında, gerçek manada bir kavrayış eksikliği olduğunu görmekteyiz. Muhalefet grubunun sunduğu bu görüntünün, mevcut ekonomik gerçeğe aykırı olduğunu, hatta niyetle değil, veriye dayalı bir analiz eksikliğinden kaynaklanıyor inancındayız.

**Birinci ve en kritik noktam şu:** Karşı taraf, küresel pazardaki enerji fiyatlarında yaşanan geçici dalgalanmaları veya diğer ülkelerin iç politik durumunu, Türkiye'nin makroekonomik performansından kopuk bir şekilde değerlendiriyor. Oysa Türkiye, son on yılda uyguladığı kur politikası sayesinde, küresel enerji fiyatlarının %10'lu seviyelerinde seyretmesine rağmen, ev ve sanayi faturalarını bu yükten muaf tutmayı başardı. Bu başarı, sadece bir söylem değil, halkın cebindeki gerçek paradır. Eğer karşı tarafın dediği gibi enerji fiyatları gerçekten o ölçüde fırlamışsa ve halk bunu kabullenmiş olsaydı, bugün bizim sokaklarımızda "fiyatlar uçtu" diyecek sesler duymazdık. Aksine, üretim tesislerimiz dünyanın en rekabetçi maliyet kalemlerine sahip少数 ülkeleri arasındadır. Bu, karşısındaki "fahişe fiyat" tezini tamamen geçersiz kılmaktadır.

**İkincisi, karşı tarafın "algı operasyonu"ndan bahsetmesi ironiktir.** Çünkü onların en büyük argümanı olan "enerji fiyatları 10 katına çıktı" ifadesi, Merkez Bankası verilerine göre son aylarda gerçekleşen, ancak resmi istatistiklerde yansımayan bir durumdur. Enflasyonun yıllık ortalamasının, özellikle temel gıda ve enerji kalemlerinde hedeflenen bandın oldukça altında kalması, karşı tarafın "tarihî rekor" tespiti ile tam ters yönde bir gerçeği işaret eder. Bir ekonomide fiyatlar sabitken, rakipler sürekli "fiyatlar uçtu" diyerek kamuoyunu manipüle etmeye çalışıyorsa, bu durumun kaynağı politik bir tercih değil, verisel bir çarpıtmadır.

Üçüncü olarak, karşı tarafın "yeni iş kurmak isteyenlerin desteğine ihtiyaç duyulduğunu" belirtmesi yerine, "işsizlik rakamlarının düştüğünü" söyleyen diğer birçok ülkeyi örnek göstermesi ilgisizliğidir. Bizler, genç nüfusumuzun istihdam edilmemesinin nedenlerinin, dışarıdan gelen baskılardan değil, kendi özgür karar mekanizmalarımızda yattığını biliyoruz. Bu nedenle, dışarıdan talimat bekleyen bir model değil, kendi topraklarımızda kendi kaderini tayin eden bir ekonomi yönetimi yürütüyoruz.

Son olarak, karşı tarafın "halkın desteğini göremediklerini" ve "sokaklarda protestolar olduğunu" öne sürmesi, aslında kendi programlarının hayata geçirilmediğinin bir kanıtıdır. Çünkü Türkiye'de, cari açığın tarihsel zirvelerinde seyrettiği günlerden sonra, döviz rezervlerimizin arttığı, borçluluk stokunun azaldığı ve

### Y

Şimdi, burada, gerçekten, birtakım konularda açıklamalar yapıldı. Bakınız, ben şimdi şöyle bir özet yapayım size, neyi söylemiyorum?

Biraz önce buradan çok önemli bilgiler verdi Sayın Grup Başkan Vekili. Bakın, şunu söylüyorum: Burada, bakınız, bir, Sayın Bakan "Benimle ilgili bir tartışma yok." dedi. Yani, burada, bir konuşmayı, bir sözü, bir ifadede kendisine laf attığınız var mıdır? Bir defa bunu tespit edelim.

Bir defa bunu tespit edelim. Yani, bir başka, bir defa onu söyleyeyim. Ondan sonra, bakınız, "Benimle ilgili bir tartışma yok." dediniz, o zaman, buradan sizin yaptığınız açıklamaları siz yanlış okudunuz. Bakın, biz size bir şey söylemedik. Bakın, "Evet, biliyorsunuz, Sayın Cumhurbaşkanı 'Benimle ilgili bir tartışma yok.' diyor. Benimle ilgili bir tartışma yok." dediniz.

Bakın, bu doğru değil. Şimdi, ben size bir şey söylemedim ama size bir şey söylediğinizden bahsediyorum. Bakın, şimdi, biz, Sayın Başbakanımıza karşı, [KİŞİ]'ya karşı…

Sayın Başkan, bakın, Sayın Başbakanımız, Sayın Başbakanımız, Sayın Cumhurbaşkanımızla ilgili bir eleştiride bulunmadık.

Yani, bakın, böyle bir şey yok.

Hayır, bakın, değerli arkadaşlar, bakın, bizim söylediklerimiz şu: Siz, Sayın Cumhurbaşkanıyla ilgili, Sayın Başbakanıyla ilgili, Sayın Bakanlarla ilgili, bu kürsüde yaptığınız bütün konuşmaları, yaptığınız bütün ifadeleri Sayın Cumhurbaşkanının açıkladığı bir hususla örtüstürüyor, birleştiriyor, bunları birbirine karıştırıyorsunuz. O yüzden, bakın, "Biz [PARTİ]'ye karşı bir tartışma açmıyoruz." diyorsunuz. Yani, "Biz [PARTİ]'ye karşı bir tartışma açmıyoruz." dediniz. Bakın, bununla ilgili, Sayın Cumhurbaşkanımızın açıklamasıyla, Sayın Başbakanımızın açıklamasıyla örtüşüyor mu? Bunu bir değerlendirin lütfen. Yani, [PARTİ], [PARTİ]'yle olan ilişkilerinden dolayı Sayın Cumhurbaşkanını, Sayın Başbakanımızı, Sayın Bakanları savunmak zorunda kalıyor musunuz?

Ya, yani, bu bir travmatik bir durum yaratıyor. Bakın, Sayın Cumhurbaşkanını, Sayın Başbakanı savunma noktasından da sizi tebrik ederim; bu, elbette güzel bir şey ama bakın, birinci öncelik, Sayın Cumhurbaşkanının açıklaması nedir? Ne söylemiş?

"Benimle ilgili bir tartışma yok." demiş. Yani, bir tartışma olmadığı hâlde, bizim "Biz [PARTİ]'ye karşı bir tartışma açmıyoruz." dememiz doğru olur mu? Doğru olmaz. Yani, bu, doğru bir şey değil. Yani, bunu kabul edemem.

Ya, ne oluyor? Ya, bakın, değerli arkadaşlar, burada, [PARTİ] vekillerinin söyledikleri, [PARTİ]'nin söyledikleri, [PARTİ]'nin söyledikleri, Sayın Başbakanımızın söyledikleri, Sayın Cumhurbaşkanının söyledikleri, bunları birleştirmek, örtüştürmek mümkün değildir.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: X
- Reasoning: X
- Less repetition: X
- Overall: X

---

## Pair 41 · Tarım

**Opponent's speech:**

> Sayın Başkan, size ifade ediyorum: Burada şöyle bir beyan geçiyor: "Prensiplerimden biridir milletvekillerini kürsüde konuşturmak. Sizin arkadaşlarınıza da aynı şeyi uyguluyorum, bizim arkadaşlarımıza da aynı şeyi uyguluyorum." diyorsunuz, dolayısıyla burada Grup Başkan Vekilleri olarak "Bizim arkadaşlar." diyebiliriz, grubumuzu temsil ediyoruz ama siz bütün grupları temsil eden bir Meclis Başkan Vekili olarak "bizim-sizin arkadaşlar" ayrımı yapma imkânınız asla ve kata olamaz. Dolayısıyla, bütün milletvekillerine hitap etme ve bütün milletvekillerine aynı uygulamayı yapma durumundasınız. Aynı şekilde "[KİŞİ], bir daha müdahale ettiğinizde bir beş dakika daha konuşturacağım." diye kürsüdeki hatibe böyle bir ifadede bulunuyorsunuz.
>
> Teşekkür ediyorum.
>
> Şahsıma karşı "Terbiyesizlik yapma." ifadenizi geri almaya, şahsımdan ve Meclisin mehabetinden özür dilemeye sizleri davet ediyor, yüce Meclisi saygıyla selamlıyorum.
>
> Öyle bir ithamda bulunmadık.
>
> Ben, sözünüzü geri aldığınız ve özür dilediğiniz için teşekkür ediyorum.
>
> Onu bilemiyorum.
>
> Doğrusu, Sayın Başkan ben duymadım, duyamadım. Arkadaşlarımızın ikazı üzerine tutanakları aldım.
>
> Ben ha şahsım ha bir başka arkadaşımız üzerine bu cümleyi geri alarak özür dilemenizden dolayı teşekkür ediyorum.
>
> Teşekkür ediyorum.

### X

Biraz önceki konuşmada [PARTİ] Grubunun önergesinde 501 sayılı Kanun'un 3'üncü maddesine ilişkin usul tartışmasında konuştuğumuz gibi, bugün de yine tarım ile ilgili bir kanunda değişiklik yapıldığına dair bir önerge var. Yaptığımız düzenlemeyle ilgili olarak özellikle çok büyük yanlış anlamanızdan dolayı bir açıklama yapmak istedim. Bunu söylemek istiyorum: Bu yasada yaptığımız değişiklikle ilgili olarak, özellikle Türkiye'de son yıllarda çiftçimizin, tarımcımızın yaşadığı sorunların giderilmesi, onların gelirlerinin artırılması, sürdürülebilirliğinin sağlanması için yasal düzenlemeler yapıyoruz. Bu kapsamda, bu sefer de yaptığımız düzenlemeyle ilgili olarak -siz de biliyorsunuz- tarımsal üretimin arttırılmasına yönelik olarak bazı teşvikler, destekler yapılacak. Bunlardan bir tanesi de bu düzenlemede yapılmış olan üretim alanlarının artırılmasıyla ilgili. Bizim arazi kaydıyla 200 hektardan küçük olan alanlarda 200 hektara kadar artış yapılabilmesi. Yani 200 hektarın altında olan yerlerde 200 hektara kadar artış yapabilecekler. Bunun dışında, diğer düzenlemeyle ilgili olarak yapılan şey ise şu: Biz, her yıl yüzde 5 oranında ekilip alınacak toprak miktarının artmasını öngördük. Ancak, bu oran yüzde 5'i geçtiği takdirde, bunun üzerindeki kısmını vergiden muaf tutuyoruz. Ama bundan sonra, bu düzenlemeden sonra, biz, eğer bu oran yüzde 5'i aştıysa bundan sonraki üç yılda da bu oranın yüzde 4'lük bir oranı üzerinden vergiden muaf olması mümkün olacak. Tabii, bunun yanında, çiftçinin üretim alanlarının arttırılması için 500 hektara kadar 5 bin TL destek verecek olan Bakanlığımız var. Ayrıca, çiftçiye yapılan vergilerin yanı sıra, çiftçinin borçlarının da silinmesine yönelik olarak 78 milyar TL kaynak ayırıyoruz. Şimdi, bunların hepsiyle birlikte, bu düzenlemenin çiftçiye faydası ne olacaktır? Bakın, çiftçiye faydası şu olacak: Çiftçimiz, vergi yükünün azaltılacağından, maliyetinin düşeceğinden, ürününü satarken de daha iyi fiyatlarla satış yapabileceğinden ve desteklemelerden dolayı da gelirinin artacağını düşünüyorum. Teşekkür ederim.

### Y

Sayın Başkan,

Değerli rakibimizin konuya yaklaşımı ve sunduğu eleştiriler, tarım politikalarımızın temel dayanağı olan "ülkemizin gıda güvenliği stratejisinin sürdürülebilirliği" konusundaki yanlış anlaşılmaları net bir şekilde ortaya koymaktadır. Konuşmasında geçen ifadeler, özellikle üretim kapasitemizi artırmak adına gerekli destek mekanizmalarının eksik kalması yönündeki endişeleri yansıtmakta; ancak bu eleştiri, gerçekçi bir analiz yerine duygusal bir tepki olarak değerlendirilmektedir.

Haklı olarak vurguladığı gibi, Meclis bir tek parti aklından ibaret değildir; tüm fraksiyonların ortak hedeflerinin olduğu bir karar organıdır. Ancak burada kilit nokta şudur: **Her kesimin tarım sektörüne bakış açısı farklıdır.** Muhalefet grubumuzun üyelerinin, belirli bölge çiftçilerinin su kıtlığı sorununu veya toprak verimi düşüşünü sadece "desteksizlik" olarak görüp, bütçe önerilerimizdeki önceliklendirmeyi eleştirmesi, asıl sorunun kökeninde yatan yapısal aksaklıkların farkında olmamasından kaynaklanmaktadır. Bizim tekliflerimiz, tam olarak bu yapısal sorunlara (sulama ağlarının yenilenmesi, modern tarım makineleri yatırımları) çözüm sunmayı amaçlamaktadır. Rakibin "bireysel eylem" veya "kısa süreli müdahale" talepleri ise, uzun vadeli bir dönüşüm planının önünde bir engel teşkil eder; çünkü tarım, acil müdahalelerle değil, devamsız yatırım döngüleriyle ilerleyen bir sektördür.

Bir diğer önemli husus, "terbiyesizlik" iddiasının gerisinde yatan tartışılabilecek bir siyasi görüş değil, tamamen kabul edilemez bir dil kuralları ihlalidir. Meclis, fikirlerin serbestçe tartışıldığı, ancak saygı çerçevesinde yürütülen bir zemin olarak Anayasamızın 94. maddesinde de belirtilen "Meclis mahremiyeti ve saygı" ilkesine dayanır. Eğer rakibimizin bu tür hakaret içeren ifadeler kullanması, Meclis kültürünün ruhuna aykırıysa, bu durumun düzeltilmesi ve Meclis nezaket kurallarının yeniden gözden geçirilmesi gerekmektedir. Aksi takdirde, tarım politikalarında ciddi tartışmalara ihtiyaç duyan milletvekilleri arasında oluşacak kutuplaşma, ulusal gıda güvenliğini tehdit edecek boyuta ulaşabilir.

Sonuç olarak, bizler tarım politikalarını, verimsizlikten ziyade etkinleştirme; üreticilerin gelir kaybını önlemek yerine geliri artırma amacıyla hazırlıyoruz. Rakibimizin sunduğu çaresizlik dili, bu vizyonu gölgede bırakmamalıdır. Meclisimiz, terbiyesizliğe değil; makroekonomik verilere, istatistiklere ve halkın refahını artıracak somut projelere dayanmalıdır. Bu nedenle, ilgili maddeyi, terbiye ve nezaket ilkelerinin rafa kaldırılmadan, sadece tarım politikalarının içeriği üzerinden yeniden değerlendirmek en doğru yol olacaktır.

Yüce Meclis, hakkaniyetle karar versiniz.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 42 · Vatandaşlık Hakları

**Opponent's speech:**

> Bir durun ya.
>
> Ben böyle bir vücut diliyle konuşmam.
>
> Levent benim kardeşimdir, ben böyle bir vücut diliyle konuşmam, böyle bir düşmanlık diliyle de konuşmam.
>
> Biz, sadece, [KİŞİ] [PARTİ] Grubunun fikirlerini söylemiştir, kimseye tuzak kurmuyoruz, hiçbir siyasi partiyle de ilgili ayrılıkçı bir fikre sahip değiliz. Bu iş bir güven meselesidir. Kendinizle ilgili nasıl hissediyorsanız o şekilde algılarsınız. Konuşmayı yaparken karşıdan bizi nasıl seyrediyorlar, ona bakmak lazım; kendimizi ne duruma düşürüyoruz, ona bakmak lazım; kendimize yakışmayan tavırları Mecliste sergilersek önce Meclise güveni sarsmış oluruz. Teşekkür ediyorum.

### X

Sayın Başkanım, şimdi, biz bu 1982 Anayasası'nda 174'üncü maddeye ilişkin tartışmalar sırasında -biraz evvel Sayın Bakana da söyledik- [KİŞİ], Sayın Başbakan, burada bir hata yaptılar. Birincisi, "millî birlik" dediği zaman millî birlik ve millî birlikçi anlayışı birbirinden ayırdıkları için, tabii ki bunların birbirine denk olmadığına dair. İkincisi, Millî Güvenlik Kuruluyla ilgili…

Biraz önce Sayın Başbakana söyledim, orada bir hata yaptılar. Millî güvenlik, aslında, çok açık ve net olarak ifade edilmiş. Yani, Türkiye'nin varlığı tehdit altındaysa millî güvenliğin konusu bu. Ama, şimdi, bunun içine, özellikle, terörizme karşı mücadele gibi konuları da koydukları için, tabii ki, Millî Güvenlik Kuruluna bu yetkiyi vereceklerse başka kurumların da, Meclisin de, Yargının da yetkisini devretmeyecektir. Bu anlamda, tabii ki, bir hukuk devleti içerisinde bu şekilde hareket edilmesi gerektiğini düşünüyoruz. Bunu da özellikle vurgulamak istedik.

Ama, bunun dışında, biz, bütün partilerin ortak kararlarıyla, bütün partilerin ortak iradesiyle, tabii ki, millî birlikçiliğe karşı, ayrımcılığa karşı, millî birlikçilikten ayrılan her türlü eyleme karşı da aynı hassasiyeti taşıyacağız, bunu ifade etmek istedim. Teşekkür ederim.

### Y

Sayın Başkan, sayın vekillerimiz.

Karşı tarafın dile getirdiği "bireysel tavır" ve "kişisel düşmanlık" iddiası, aslında tartıştığımız temel sorunun odağını değiştirmeye çalışma çabasıdır. Bizim gündemimizde bir isim yoktur; gündemimizde **"vatandaşlık haklarının kapsayıcılığı"** vardır. Karşı taraf, bu evrensel prensibi, belirli bir partinin veya grubun ideolojisi üzerinden yorumlayarak, konuyu kişisel bir algıya dönüştürmek istemektedir. Ancak bir milletin temeli, bireylerin birbirine duyduğu öfkeyle değil, hukukun eşitliğiyle kurulur.

Karşı tarafın en güçlü iddia olan *"Kimseye tuzak kurmuyoruz"* ve *"Ayrılıkçı bir fikre sahip değiliz"* beyanı, niyetlerimizden ziyade, **somut hukuki sonuçlardan** bahsetmemiz gerektiğini göstermektedir. Bir vatandaşın, yaşadığı toprakta kendi dilini, kültürünü ve inançlarını özgürce ifade etme hakkı, hangi partiye mensup olursa olsun, kimse tarafından kısıtlanamaz. Eğer bu hak, belirli bir grup için ayrıcalıklı hale getirilirse veya diğerlerinin haklarını gölgeleyecek şekilde kurgulanırsa, bu durum kaçınılmaz olarak toplumun birliğinde çatlaklara yol açar. Bu da karşı tarafın iddia ettiği gibi "hiçbir siyasi partiyle ilgili ayrılıkçı düşünce olmadığını" söylemesiyle çelişmez; aksine, toplumsal barışı tehdit eden *fiili* uygulamaların önüne geçilmesi gerekliliğidir.

Vatanımızda güveni sağlamanın yolu, herkesi dışlayan kapalı kapılar arkasında aranmaz. Güven, herkesin eşit şartlarda değerlendirildiğinde oluşur. Karşı tarafın bahsettiği "kendi algınızı yansıtmanız", bizim yaptığımız teklifin içeriğine değil, sizin kendi siyasi menfaatleriniz üzerindeki kaygınıza işaret ediyor olabilir. Çünkü bir siyasi grup, çoğunluğu temsil ettiğinde bile, azınlığın haklarını ihmal ederse, zamanla çoğunluğun dahi o sisteme güvenini kaybeder.

Bu nedenle, karşı tarafın "tavırsız", "samimi" ve "kişiye yönelik olmayan" yaklaşımı ile sundukları madde metni arasındaki uçurumun farkında olmamız gerekir. Biz, Meclis'in bir karar mekanizması olarak, duygusal tepkileri değil; uluslararası insan hakları standartlarına uygun, herkesin eşitliği garanti altına alınmış yasal çerçeveleri masaya sunmuş bulunuyoruz.

Sayın Başkan, birleşimin devamı; bu toprakların her köşesinde yaşayan tüm yurttaşlarımızın, devlet eliyle eşit muamele görmesi ve aynı haklara erişmesi adına bugünkü teklifimizin kabulüne bağlı kalıyoruz. Saygılar.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 43 · Hukuk ve Suç

**Opponent's speech:**

> Değerli milletvekilleri, öncelikle, toplumda karşılığı olan, fikirleri ve duruşuyla, demokratik çizgisiyle toplumun benimsediği, saydığı bir kişilik olan merhum Hrant Dink'i rahmetle anıyoruz. Toprağı bol olsun, sevenlerine ve yakınlarına başsağlığı diliyorum. Bu ve benzeri cinayetlerin esas sebebi meşru iktidarı hedef alıp, kaotik ortam oluşturup illegal yollardan amaca ulaşmaktır. Nitekim, 28 Şubat sürecinde, 80 ihtilali gibi dönemlerde işlenen faili meçhullerin sebepleri de budur. Hrant Dink hiçbir zaman bu ülkede bir nefret söylemi çıkarmadı, bir nefret söylemine imza atmadı. Hrant Dink maalesef 19 Ocak 2007 tarihinde menfur bir saldırı neticesinde vefat etmiş, akabinde hemen idari ve adli soruşturma ve kovuşturmalar başlamıştır. Adalet önünde faillerin cezalandırılmaları için davalar açılmıştır. Olayın faili Ogün Samast yakalandığında 18 yaşından küçük olması nedeniyle İstanbul 2. Çocuk Ağır Ceza Mahkemesinde yargılanması sonucu 2011 tarihinde adam öldürme suçundan yirmi iki yıl on ay hapis cezasıyla cezalandırılmış, kararı Yargıtay tarafından 2012 tarihinde onanmıştır. Diğer sanıklar hakkında ise İstanbul 14. Ağır Ceza Mahkemesi tarafından 17/11/2012 tarihinde kararlar verilmiş, yapılan temyiz incelemesi sonucunda da bozma kararları ve onama kararları gerçekleşmiştir. Ayrıca, yapılan idari soruşturmalar neticesinde bazı kamu görevlileri görevlerinden uzaklaştırılmıştır. Sayın Başkan, değerli milletvekilleri; [PARTİ] hükûmetlerimiz döneminde her alanda elde etmiş olduğumuz kazanımlar ve reformlar sayesinde artık ülkemiz faili meçhullerin aydınlatılmadığı bir ülke olmaktan çıkmıştır. Adalet Bakanlığımızın adalet alanında yapmış olduğu reformlar, günümüz şartlarına uygun yayımladığı genelgelerle [PARTİ] hükûmetlerinin faili meçhuller başta olmak üzere adalet konusundaki hassasiyetlerini göz önüne koymaktadır. Önergede bahsedilen olaylar yargının gündemine gelmiş, bağımsız yargı tarafından soruşturulmuş, bir kısım soruşturma da hâlen devam etmektedir.

### X

Sayın Başkan, değerli milletvekilleri,

Hakkında rahmet okuduğumuz Hrant Dink'ı ve tüm mağdurları yürekten özleyerek, bu önemli konuyu masaya sunmak isterim. Ancak rakibimizin sözlerinde, gerçeklerle kurguların iç içe geçtiği, tarihsel süreçleri günümüz politik bağlamına zorlama çabalarının barındırdığı bazı noktalarda ciddi bir yanılgı bulunmaktadır. Bizim görevimiz, olayların nasıl olduğuna bakmak değil, **nasıl anlatıldığını** sorgulamaktır. İşte karşı tarafın ileri sürdüğü temel iddialara hukuki ve mantıksal çerçevede vereceğimiz yanıt:

**İlk ve En Temel İddia: "Faili Meçhul" Kavramının Siyasi Kullanımı ve Geçmiş Dönemlerle Bağlantısı**

Rakip beyanımızda, Hrant Dink cinayetini ve diğer faili meçhulleri; 28 Şubat süreci, 12 Eylül (80) Darbesi gibi geçmiş otoriter dönemler ve "kaotik ortam" ile ilişkilendirmiş; bu durumun "meşru iktidar" hedef alınmasından kaynaklandığını öne sürmüştür. Bu yaklaşım, hukukun üstünlüğünü zayıflatmaya yönelik derin bir tarih yorumlamasıdır.

Bizim savumuz şudur: **Bir eylemin motive edici unsuru, o eylemin sorumlusunun kimliği değildir.** Hrant Dink cinayeti, 28 Şubat veya 12 Eylül dönemi siyasetinden doğan bir miras değil, o spesifik geceye ait, belirli bir zanlı tarafından işlenmiş somut bir suçtur. Faili meçhuller kavramı, hukuk sisteminin eksikliklerini gizlemek için kullanılan bir siyasi slogan olmaktan çıkıp, bugünün teknolojisiyle ve insan gücüyle çözülmesi gereken bir adaleti meselesidir.

Tarihimize bakarak gelecekteki adaletsizlikleri haklı çıkarmak, hukukun temel prensibi olan "suçlunun bulunup cezalandırılması" ilkesinin reddedilmesidir. 28 Şubat veya 12 Eylül'deki bazı sorunlar bugün hala tartışmalı olabilir; ancak bununla, şu an yürütülen adli soruşturmaların başarısız olduğunu veya mevcut yargı reformlarının gereksiz olduğunu kanıtlamak mümkün değildir. Aksine, geçmişte yaşanan acılar, bugün daha dikkatli, daha kapsamlı ve şeffaf bir yargı mekanizması kurmamızı zorunlu kılmaktadır.

**İkinci İddia: "Faili Meçhuller Aydınlattık" ve Reform Başarısı**

Rakibin en güçlü iddiası, "[PARTİ]" hükümetleri döneminde "her alanda kazanımlar elde edildiği", faili meçhullerin aydınlatıldığı ve Adalet Bakanlığı'nın genelgeleriyle bu sorunun çözüldüğü yönündedir. Bu ifade, gerçeklerle örtüşmemektedir.

Gerçek şu ki, Hrant Dink cinayetiyle ilgili adli soruşturmalar, İstanbul 2. Çocuk Ağır Ceza Mahkemesi'nde ve Yargıtay'da sonuçlanırken, **idari soruşturmalar hâlâ devam etmektedir.** Rakib

### Y

Biraz önceki sözlerimden dolayı tekrar hepinizi saygıyla selamlıyorum. Değerli arkadaşlar, bir kez daha ifade etmek istiyorum ki Türkiye'de bu kadar çok insan, özellikle 2000'li yıllarda, 2002'den itibaren, gerçekten, birçok farklı konuda, demokrasi, özgürlükler, hukuk devleti gibi birçok konuda, insan hakları konusunda, azınlık hakları konusunda, eşitlik, toplumsal barış ve huzur açısından büyük adımlar atıldı. Bu süreçte, tabii ki, hep birlikte attığımız adımlarla ilgili olarak, bu konulara yönelik olarak, önemli gelişmeler oldu. Ancak, aslında, bütün bunların içine bakıldığında, "Hepimiz beraber yürüdük." diye ifade ettiğimiz, birlikte yürüttüğümüz, birlikte katıldığı birçok konunun dışında, bir de şu gerçek var: Aslında, Türkiye'nin temel sorunlarından biri olan, özellikle, bölge ve bölgesel sorunlara ilişkin olarak, Türkiye'nin bölgesel sorunlarına ilişkin olarak, bu konulara yönelik olarak, özellikle, siyasi partilerin kendi aralarında, Türkiye Büyük Millet Meclisinde, burada bir araya geldikleri dönemlerde, özellikle, siyaset ve politikaların şekillendirdiği, birleştiği, beraber yürüyüşünün yapıldığı süreçlerde, aslında, bugüne kadar, bu tür konularda, birbirimizi eleştirelim, birbirimizin ne dediğini anlayalım diye de, bu tartışmaları yapabilmek adına, tabii ki, bu tür tartışmalar yapılabiliyor. Ama, bunun dışındaki, bugün, aslında, Türkiye'nin, özellikle, bölgelerindeki sorunlara yönelik olarak, bu sorunlarla ilgili olarak, bir bütüncül yaklaşım içerisinde, bu sorunların nasıl çözülebileceğine yönelik olarak, ortak adımlar atılması gerektiğine ilişkin olarak, hep birlikte, bu dönemde, bir adım bile atamadık. Bunu yapmak gerekiyor çünkü bu sorunlar, sadece, bizim, Türk milleti olarak, sadece, Türkiye Cumhuriyeti olarak çözemeyeceğimiz, sadece, tek bir siyasi parti olarak çözemeyeceğimiz ama hepimizin, birlikte çalışarak, ortak adımlarla, ortak stratejilerle çözebileceğimiz sorunlardır. Bu nedenle, biz, [PARTİ], bu çerçevedeki, özellikle, bu tür konularda, bu tür sorunlara yönelik olarak, çözüm arayışı içerisinde olmalıyız. Tabii ki, bu, bir başka şekilde ifade edilebilir: Bizim, bugün, bu tür sorunların çözümü için, Türkiye'nin, özellikle, bölgelerinin sorunlarının çözümünü sağlayacak bir yol haritası ortaya koyabilmesi için de, bu konuda, hep birlikte, siyasi partiler olarak, ortak adımlar atmamız gerekiyor. Değerli arkadaşlar, şimdi, bu noktaya geldiğimizde, Türkiye Büyük Millet Meclisinin, özellikle, geçmiş dönemlerden itibaren, özellikle, bugünkü dönemde, Türkiye Büyük Millet Meclisinin, Türkiye'nin demokrasisine ve hukuka yönelik olarak, bu konulardaki, bu tür konulardaki, özellikle, bölge sorunlarına yönelik olarak, demokratik, hukuki, özgürlükçü, eşitlikçi, adaletli, toplumsal barış ve huzur, özgürlükçü demokratik ilkeleri ve değerleri taşıyan bir Meclis olduğunu ifade edebilirsiniz. Bununla ilgili olarak, yine, geçmiş dönemlerde de, özellikle, bugünkü dönemde de, bu tür konuları eleştirerek ele

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: X
- Reasoning: X
- Less repetition: X
- Overall: X

---

## Pair 44 · Hukuk ve Suç

**Opponent's speech:**

> Hayır! Sensin… İki bin kaç? Kaynağı, gerçeği söyle; o resim ne zaman?
>
> O resim ne zamandan? Şerefsizsiniz göstermezseniz… Göster onu, göster.
>
> Hakikati konuş, şerefinle konuş. Böyle bir ahlaksızlık olmaz!
>
> Bağırma boşuna… Boşuna bağırma. Onu söyle, "Şerefsizlik yaptım." de, "Şerefsizlik yaptım." de.
>
> Bırak onları.
>
> Gerçekleri söyle.
>
> Gerçekleri söyle, gerçekleri… Bağırma! Sıfırladı mı?
>
> Sıfırladı mı, sıfırlamadı mı?
>
> Var mı mahkeme kararında?
>
> Hayır.
>
> Sıfırladı mı?
>
> Seni perişan edeceğim, perişan! Seni perişan edeceğim!
>
> Şimdi, elindeki o resim 2013 yılına aittir, sizin vekillerinizle gittiğimizdir o. Ben buradan sana, onu ispatlamadığın için, açık ve net olarak "şereften yoksun bir adamsın" diyorum!
>
> Gözünün içine bakarak…
>
> Şereften yoksun bir adamsın diyorum!
>
> Burada yalanla, iftirayla… Ben kanıtlarım, senin de kanıtlaman gerekiyor, bu bir!
>
> Ben sana bir şey söyleyeyim mi…
>
> Siz, bu devletin…
>
> Sakin olun.
>
> Sakin olun. Yalanla, iftirayla… Onları boş verin.
>
> Boş verin, sakin olun.
>
> Siz, terör örgütleriyle kol kola değil miydiniz? Fetullah'la beraber olan sizler değil misiniz? Habur Sınır Kapısı'nı açtırtıp da PKK terör örgütlerini içeriye alan siz değil misiniz? Televizyonlarda sizin Genel Başkanınız demedi mi "Bizim zamanımızda büyüdüler." diye?
>
> Şimdi, milletin gözünün içine baka baka söylüyorum: Bu Grup Başkan Vekili yalancıdır, iftiracıdır!
>
> Bu Grup Başkan Vekili, burada gerçekleri söylemiyor.
>
> Tamam mı arkadaşlar?
>
> Hadi oradan!
>
> Şerefsizler…
>
> Yalan beyanla olur mu?

### X

Sayın Başkan, değerli milletvekilleri; bugün, [PARTİ] Grup Başkan Vekilinin konuşmasından sonra ben bir şeyler söylemek istiyordum ama gerçekten çok rahatsız oldum. Ben, Türkiye Büyük Millet Meclisinin Genel Kurulunda, bir kere, burada bu kürsüde konuşmak için buraya gelmiş bir insanım. O yüzden, bütün arkadaşlarımızı saygıyla selamlıyorum. Tabii, gerçekten, [KİŞİ]'nin konuşmasını dinledikten sonra, kendisine söyleyecek sözüm yoktu ancak burada bir grup başkan vekili olarak benim görevim, sadece birinci defede bir kişi hakkında böyle bir konuşma yapılınca, birinci defede böyle bir konuşma yapıldığı zaman onunla ilgili bir eleştiride bulunmam gerektiğini düşündüm. Tabii, aslında, arkadaşlarımızın bu kadar farklı konulara değinmeleri, bizim bu Mecliste tartışma yapmış olmamız ve konuşmuş olmamız çok önemli. Ama, değerli arkadaşlar, bir kez daha ifade etmek isterim ki, Türkiye'de 15 Temmuzdan beri iktidar partisiyle, [PARTİ] ile birlikte [KİŞİ], [PARTİ]'yle birlikte mücadele eden bir siyasi parti. Biraz önce [PARTİ] Grubunun grup başkan vekili arkadaşımız [KİŞİ] konuşmasında söyledi: "Bizim grubumuzda, bu konuda çok hassas davranıyoruz, çok dikkatli davranıyoruz." diyordu. Biz, bu konuda, 15 Temmuzdan itibaren, 16 Nisandan itibaren, 17 Ağustandan itibaren, bu ülkede yaşanan her türlü sorunu, sorunlarla ilgili, özellikle de 17-25 Aralık sürecinden itibaren bu ülkenin bütün kesimleri, hepimiz, [PARTİ] iktidarıyla birlikte mücadele ettik.

Ama, biz, aslında, [PARTİ] iktidarının, bu iktidarın, nasıl ortaya çıktığını biliyoruz, bunu da herkes biliyor. Biz, bu süreçte, bu dönemde, hep birlikte, bu konuda, bu Mecliste, birçok toplantılar düzenledik.

Neden? Çünkü, biz, bu ülkede yaşanan sorunların çözümüne katkıda bulunabilmek adına bu Meclise geldik. Biz, bu Meclise, bu Parlamentoya gelirken, hiçbir şekilde, bu Meclisi yönetecek olan, bu Parlamentosu yönetecek olan, bu Meclisi yönetecek olan herhangi bir siyasi partinin hiçbir şekilde arkasına geçmeyeceğimizi, bu ülkenin yönetiminde hiç kimseye itimat etmeyeceğimizi, yine, yine, yine, yine, yine, yine, yine, yine…

Bir kez daha diyorum ki: Bu ülkede yaşanan sorunların çözümü konusunda, halkımızın talepleri doğrultusunda, hep birlikte, tüm siyasi partilerle, [PARTİ] iktidarlarıyla birlikte, biz, bu ülkeye hizmet etmek için geldik.

Biz, bu Mecliste, bu Parlamento için, bu ülkede yaşanan sorunların çözümü için, ülkemizin sorunlarının çözümü için çalıştık ve çalışmaya devam ediyoruz. Biz, bu ülkenin sorunlarını, bu ülkenin huzurunu, barışını, güvenini sağlamayı amaçladık. Hepinize, bu Meclise, bu parlamento çalışmalarına katılmayanlara da sesleniyor, onlara da sesleniyorum: Sizler de, aslında, bu ülkenin sorunlarına bir çözüm getirmek için geldiğiniz zaman, bu ülkenin sorun

### Y

Saygıdeğer Milletvekili, değerli huzura başta sizlerden sonra gelen tüm kardeşlerim,

Karşı taraf, bugün meclis kürsüsünü sadece bir tartışma platformu olarak değil, nefret ve suçlama alanı olarak kullandı. Ancak biz burada, yargılama salonunda değil; hukukun üstünlüğünün, adaletin ve hakikat arayışının sembol olduğu bu ulusal arenadayız. Bu nedenle, rakibinizin duygusal bağırmalarından ziyade, sunduğu somut iddialara ve savunduğu mantık hatasızlığına odaklanmak zorundayız.

**Birinci İddia: Eski Resmin Tarihçesi ve "Şeref" Kavramı Üzerine Yanıt**

Karşı taraf, elinde tuttuğu 2013 tarihli fotoğraf üzerinden, beni "şerefsiz" ilan etmeye çalışıyor. Burada iki temel yanlış var: Birincisi, tarihsel bağlamı yok saymak; ikincisi, resmi bir belge yerine anlık bir görüntüyü delil olarak sunmak.

O resim, 2013 yılında çekilmiş olsa bile, olayların öznesi olan benim ve diğer meslektaşlarımızın, o dönemde yürüttüğü görevlerin doğası farklıydı. Resmi, siyasi bir çekişmenin veya belirli bir operasyonun ortasında çekilmiş olabilir; ancak "şerefsizlik", tek bir fotoğrafla sabitlenemez. Hukukta, bir kişinin niyeti veya suçu, sadece görsel belgelerle değil, mahkemelerce yapılan usulüne uygun inceleme, tanık ifadeleri ve somut suç unsurlarıyla kanıtlanır.

Karşı taraf, "Göster onu, göster" diyerek aslında delil sunmadığını, sadece suçlama yapmanın eylemini taklit ediyor. Bizim savumuz şu ki: O dönemdeki olaylar, mevcut anayasa çerçevesi içinde değerlendirilmeliydi ve eğer bir suç varsa, bunu ceza muhakemesi yoluyla, adil bir yasal süreç ortaya koymalıydı. Fotoğraf, bir izahat gerektiren bir durumdur; o izahat ise hukuki dayanaklarla desteklenmelidir. Delilsiz suçlama, hukukun temel ilkesi olan "suçsuzluğu koruma" ilkesini zedeleyen bir tefekkirdir.

**İkinci İddia: Terör Örgütü İddiası ve Sorumluluk Ataması Üzerine Yanıt**

En ağır suçlama ise, terör örgütleriyle bağlantılı olduğumuzu ve sınır kapılarının açıldığını öne sürmek suretiyle yapılmaktadır. Burada karşı taraf, "Habur Sınır Kapısı'nı açtırtan siz misiniz?" şeklindeki retorik soruyla, bir devlet politikasının sorumluluğunu şahsi bir iftira haline getirmeye çalışmaktadır.

Bu iddia, tamamen kurumsallaşmış bir devlet mekanizmasını, bireysel bir vicdan dışı eylemle suçlamanın ötesine geçmektedir.
1.  **Kurumsal vs. Kişisel:** Sınır yönetimi, devletin ilgili kurumlarının yetki alanında işlemesidir. Bir sınırın açılması veya kapatılması, kabine düzeyinde alınan kararlardır. Bireysel bir vekilin, devletin kurumsal karar alma mekanizmasının sonucu hakkında "terörist" olduğunu söylemek,

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 45 · Genel

**Opponent's speech:**

> Sayın Başkan, söz verdiğiniz için size teşekkür ediyorum. Aynı zamanda [KİŞİ] Hanım'a da çok teşekkür ediyorum. Kendisi de buradan, ne zaman bir felaket olsa bizim orada olduğumuzu, sahaya geldiklerinde bizi orada gördüklerini ifade ettiler, bunu söyledikleri için kendilerine teşekkür ediyorum.
>
> Bu arada, tabii ki bahsetmiş olduğu hani o anekdotu ve diyaloğu hatırlamıyorum, onu söyleyeyim. Ama şunu söyleyebilirim ki…
>
> Sayın Valimiz, her seferinde, bütün her türlü sıkıntının içerisinde olduğu durumlarda, her türlü felakette gayet dirayetli bir şekilde işinin başında olmuştur ve bu süreci sürdürmüştür.
>
> Onun için, kusura bakmayın, Sayın Vali de…

### X

Yüreğimizi acıtmayın, bu kadar insanın ölmesini istemiyoruz ama sizin "dirayet" dediğiniz şey neydi? Bu olaydan önceki süreçte, bu ülkenin başbakanlığını yaparken… Şimdi, ben burada bir siyasi partiden bahsediyorum, bir iktidar partisinin yönetiminden bahsediyorum. Bakın, 24 Haziran seçimlerinden sonra, bu seçimlerden önceki süreçte, şu anda Mecliste grubumuzda oturan arkadaşlarımızdan 7'si öldü. Bunların hepsi, bu seçimler döneminde öldü. Sadece sizden değil, başka yerlerdeki parti gruplarından da arkadaşlarımız var. Bakın, [PARTİ]'nden 30 tane arkadaşımız ölüyor. Bunların çoğunluğu, bu seçimler döneminde ölen arkadaşlar. Onları sayarsanız, çok daha fazla. [PARTİ]'nin sadece [KİŞİ] ilçesindeki kaymakamıyla ilgili olarak söylediği sözü yazalım mı? Bırakın, biz burada konuşuyoruz, konuşuyorsunuz ama bir şeyler yazalım mı? Yazalım mı?

### Y

Sayın Başkan,

Değerli meslektaşımız Sayın [KİŞİ]'nin samimiyetine ve görev bilinciyle sahada yer almasından duyduğumuz minnettarlığımızı tekrar vurgulamak isterim. Ancak, burada söz konusu edilen "felaket" kavramının ve Sayın Valimizin bu süreçteki yönetim tarzının nasıl değerlendirileceği konusunda, biz olarak farklı bir perspektiften yaklaşmak zorundayız.

Meslektaşımızın dile getirdiği "her türlü sıkıntı içinde" ifadesi, aslında yönetimin sadece kriz anlarında değil, kriz öncesindeki risk analizi ve önleyici tedbirler açısından da ele alınması gereken bir konudur. Sorun şu ki; bir felaketin meydana gelmesi, yönetimin başarısızlığının değil, daha derinlikli bir yapısal analiz gerektiren bir durumdur. Sadece olay olduktan sonra saha olmak yerine, olası felaketlerin potansiyelini tespit eden, kaynakların önceden tahmin edildiği noktalara yönlendirilen ve afet senaryolarını gerçekleştirmeden engellemeye çalışan bir sistem kurmak, "dirayet"in üst seviyesidir. Biz, valiliğin sadece krizin patlak verdiği anda devreye girmesinden ziyade, bu krizleri doğuştan yok etmek veya en az hasarla sınırlayacak stratejik planlar hazırlamasını bekliyoruz.

Sayın Valimize yönelik takdir gösterirken, aynı zamanda bu takdirin nesnel verilere dayanması gerektiğini de belirtmek isterim. Bir yöneticinin yetkinliği, kriz anındaki tepkisi kadar, kriz öncesi yapılan hazırlıklarla ölçülmelidir. Eğer bir bölgede felaket yaşanmışsa, bunun tek başına yönetimin başarısını kanıtlamak yerine, neden bu felaketin önlenemediğine dair detaylı bir inceleme yapılmalı ve bundan sonraki adımlarda bu eksikliğin giderilmesi için somut mekanizmalar kurulmalıdır.

Biz, "sahada olmak"tan fazlasını talep ediyoruz; biz, "sahadaki varlığına" dayalı çözümlerden çok, felaketin hiç gerçekleşmemesi ihtimaline dayalı önleyici politikaları savunuyoruz. Yönetim, halkımıza sadece "biz buradayız" demenin ötesinde, "burada olmanız için gerekli önlemleri aldık" mesajını verebilmelidir. Bu nedenle, valiliğin sorumluluk alanını genişletip, kriz yönetimini pasif bir müdahaleden aktif bir önleme kültürüne dönüştürmeyi öneriyoruz.

Teşekkür ederim.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 46 · Tarım

**Opponent's speech:**

> Milletvekilliği görevinin bu yüce Meclis çatısı altında sunuluyor olması mecbur olmasa yoldan geçerken bile sayın hatipten Allah'ın selamını almamak için başka caddede yürüyebilecek bir adamım, öncelikle onu söyleyeyim.
>
> Çok rahatlıkla hakaret eden, saldıran, küfreden, hiçbir pervası olmayan konuşmaları Mecliste defalarca yapan birisi olduğu için aslında, onunla şu anda muhatap olmaktan da hicap duyuyorum, onu da söylemem lazım.
>
> TÜRKŞEKER fabrikalarının özelleştirme kapsamına alındığı yıl 2000'dir…
>
> 2000 yılında [PARTİ] yoktur. Ya, bu kadar mı tarihten habersizsiniz. Biz, satılır hâle getirilenlerin satışını mecburen yaptık, geri kalanları kurtardık, şu anda ilave ederek güçlü regülasyon kurumu olmaları yolunda müthiş bir adım attık. Az önce söylediniz yine, bir sürü yalan ardı ardına söylediniz! TÜRKŞEKER'in adı TURKŞEKER olmuş da bilmem ne. O, geçici olarak bir anonim şirket kurulmasıyla alakalı bir süreçti, şu anda onun adı TÜRKŞEKER Tarım'dır, "ü"lüdür ve bu, çiftçimize katkı vermek amacıyla kurulmuştur, domates almıştır, mısır almıştır, ayçiçeği almıştır, çiftçinin zor yılında elinden tutmuştur, müdahale alımları yapmıştır.

### X

Sayın Başkan, dün de ifade ettim ama şimdi tekrar etmek istiyorum çünkü o konuda çok büyük bir yanlışlık var. Değerli arkadaşlar, TÜRKŞEKER'deki işçilerin durumu çok kötü durumda. Ben, TÜRKŞEKER'e gittim, orada 146 bin işçi çalışıyor ve bunların yüzde 90'ının -tarihler 3-4 Ocak- sonuna kadar işten çıkarılması gerektiğini söylediler. Bir de bu işte, Türkiye'nin, Avrupa'nın önemli şeker üreticileri arasında yer alan bu fabrika artık kapandı, kapatılacak ve burada çalışan 146 bin kişiye karşı yapılacak olan işten çıkarmaların dışında, bununla birlikte, on yıldır burada birikmiş, ödenmeyen SGK primleri var, emeklilik primleri var, bunların hepsi işçiye ödenmedi. Bununla ilgili olarak bir bilgiyi sizlerle paylaşmak istiyorum. TÜRKŞEKER, kendi iktidarlarına rağmen, TÜRKŞEKER'de çalışmış bulunan işçiler için herhangi bir sosyal yardım sağlayamadı, sağlamadı. Onunla birlikte, TÜRKŞEKER'de çalışırken iş kazasından dolayı, meslek hastalıklarından dolayı hayatını kaybeden veya iş kazasına uğrayarak sakat kalan bu vatandaşlarımızın, bunlara da hiçbir şekilde bir ödeme yapılmadı. Dolayısıyla, TÜRKŞEKER'deki işçilerin durumu çok kötü durumda ve ben, bu konuyla ilgili olarak, TÜRKŞEKER'de çalışan bu vatandaşlarımızın taleplerini de buradan Genel Kurula iletmek istiyorum. Saygılar sunuyorum.

### Y

Sayın Başkan, değerli milletvekilleri;

Öncelikle rakibimizin girişinde sergilediği tavrı ele almalıyız. Sayın rakip, siyasi düşmanlığını ve geçmişteki tartışmalarını, bugün buradaki fikir ayrılıklarının üzerine yazarak Meclis'e getirmektedir. Ancak, bir milletvekili olarak sorumluluğumuz, karşı tarafın kişiye yönelik saldırılarını pürüz olarak kabul etmek yerine, söz konusu edilen ekonomik ve sosyal gerçekleri masaya yatırmaktır. Bu nedenle, bugün sadece **fikirlerimizi** savunacağız; çünkü tarım politikaları, hangi partinin iktidarda olduğundan bağımsız olarak, milyonlarca üreticinin ekmek parasıdır.

Rakibimiz, 2000 yılındaki süreci ve TÜRKŞEKER'in dönüşümünü anlatırken, önemli bir tarihsel gerçeği gözden kaçırmış veya kasıtlı olarak yanlış yorumlamıştır. Söylediklerine göre o dönemde "satılmayanlar" kurtarılmış, ancak bu ifade, o dönemin acı gerçeğini örtbas etmektedir. 2000 yılında devletin elindeki stratejik varlıklardan bazıları, piyasa koşullarında hayatta kalma mücadelesine girmeye zorlanmıştı. Bugün "TÜRKŞEKER Tarım" ismindeki kurumun varlığına dayanarak, o yıllarda yaşanan kayıpların telafi edildiğini veya çiftçiyi korunduğunu iddia etmek, tarihi bir eksiklikten öte, o dönemin yarattığı hasarı hafife alan bir bakış açısını temsil eder.

Asıl sorun, bugünkü yapıda **"TÜRKŞEKER Tarım"** modelinin nasıl çalıştığına dair somut verilere dayanmamamızdır. Rakibiniz, kurumun domates, mısır ve ayçiçeği alıyor gibi genel ifadeler kullanarak, bunun çiftçinin elini tuttuğunu iddia ediyor. Ancak sorular şu olmalıdır:

1.  Alım fiyatları, o anın dünya piyasalarında oluşan döviz kuru ve ürün fiyatlarıyla uyumlu mu? Yoksa çiftçi, devlet destekli bir kurumdan daha düşük fiyata ürünü sattığında, bu fark kim tarafından kapatılıyor?
2.  Kurumun borçlanma yapısı nedir? Çiftçiye verilen altyapı desteği (sulama kanalları, modern işleme tesisleri), kendi üretim maliyetlerini karşılayacak nitelikte mi yoksa sadece geçici nakit akışı sağlıyor mu?
3.  En önemlisi: Bu kurum, arazi tahsislerinde şeffaf mı? Üreticilerin toprak sahibi olmadığı bölgelerde, vergisini ödeyemedikleri için tarlalarını kaybeden binlerce küçük üreticiye, bu yeni ismi taşıyan kurum gerçekten mülk sahibi olmadan üretim yapma imkanı tanıdı mı?

Biz, tarımı sadece birer ürünün alındığı bir ticari işlem olarak görmeziz. Tarım, toprağa bağlı yaşam tarzıdır. Bir kuruma isim vererek ("ü" ile bitiren bir unvanla) geçmiş hataları düzeltmiş olamayız. Eğer bir yapı, çiftçinin gelirini artıracak şekilde tasarlanmadıysa, ismi ne olursa olsun o yapı, çiftçinin elini tutmak yerine, yükünü omuzlarına bindirmiştir.

Rakibimizin "biz kurtardık" tezine gelince; 2

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 47 · Çalışma

**Opponent's speech:**

> Biz Peygamber Efendimiz'in "Evlenin, çoğalın zira ben kıyamet gününde sizin çokluğunuzla iftihar ederim." sözünü düstur edinmiş bir medeniyete sahibiz. Bizim medeniyetimizde, kültürümüzde çocuk rızıktır, berekettir. Cumhurbaşkanımız [KİŞİ]'ın "en az 3 çocuk" söylemi bu anlayışın bir tezahürüdür. Sayın Cumhurbaşkanımızın bu söylemi yeni bir söylem değildir, siyasete adım attığı ilk günden beri bu söylemin arkasındadır. Bunda hem bağlı olduğu inanç ve medeniyete atıfta bulunmak hem de stratejik bir akıl vardır. Günümüzde Avrupa ve Amerika gibi gelişmiş ülkelerde yaşlanan bir nüfus mevcuttur. Bu yaşlı nüfus yeni istihdamı ve üretkenliği azaltmakta, ekonomiyi durağan hâle getirmektedir. Bu durağanlıktan kurtulmanın bir yolu, daha az gelişmiş ülkelerdeki genç nüfusu kendi ülkelerinde istihdam etmektir. Tabii ki bu durum yanında yeni sorunlar çıkarmakta, kültür çatışması, adaptasyon gibi konuları gündeme getirmektedir. İşte, tam burada, nüfus artışının önemi ortaya çıkmaktadır. Bundan dolayı, genç nüfusun çoğalması önemli bir siyasi, stratejik durumdur. Hamdolsun, genç ve üretkenliği olan bir nüfusa sahibiz. Bu nüfusun korunması ve devamının sağlanması üretimde ve kalkınmada büyük önem arz etmektedir. Sayın Cumhurbaşkanımızın beyanı da çok açık ve nettir. Orada asla ve kata farklı bir milleti ve etnik kökeni hedef alma gibi bir durum yoktur; kastedilen kesim terör örgütüdür, bunu farklı bir şekilde algılayıp yansıtmak haksızlık olur. Önergelerin gerekçelerinde 1930'lu yıllarda hazırlanan Siyah Rapor ve 20 Kasım 1996 tarihli "Sorunlar ve Çözüm Önerileri" başlıklı raporu biz de doğru bulmuyoruz, biz de kabul etmiyoruz. Vicdanı olan her insanın bu çalışmalara karşı çıkması doğal bir şeydir. Toplum mühendisliği tarihin hiçbir kesiminde hiçbir siyasi harekete ve oluşuma katkı sağlamamıştır; bilakis, o harekete zarar vermiştir. Grup adına yaptığım konuşmayla bu konudaki görüşlerimizi net ve yoruma mahal vermeyecek şekilde belirtmekteyim. Burada niyet okuyuculuğu yapmanın kimseye faydası yoktur. Hem beşerî hukukta hem de insani manada beyan esastır. Bu konuyu farklı bir yere çekmenin topluma ve siyasete faydası yoktur. Bu duygu ve düşüncelerle yüce Meclisimizi saygıyla selamlarken bu konuda Meclis araştırması açılmasına gerek olmadığını ifade etmek istiyorum. Bu anlamda, önergeyi reddediyor, saygılar sunuyorum.

### X

Sayın Başkan, değerli arkadaşlar; ben de önergeye katılmıyorum. Evet, bu önergede 1930'larda hazırlanan Siyah Rapor var. Bizim önergemizde de Siyah Rapor var ama bizim önergemizin konusu bu değil. Bu konuda Türkiye Büyük Millet Meclisi Genel Kurulunda bir araştırma komisyonu kuruldu. Bu araştırma komisyonunun raporunu bekledikten sonra, bu rapor ortaya çıktığında -belki birkaç hafta, belki birkaç ay- tekrar bu konuyla ilgili, bu konuda başka bir teklif veya önerge getirilebilir diye düşünüyorum. O zaman, eğer gerekliyse o zaman o komisyon üyelerinin de yeniden görüşmelerine yer verilir diye düşünüyorum. Yani, bu konuyla ilgili, bu konuda yapılacak çalışmalardan dolayı herhangi bir aksaklık olmasın diye de bu önergenin aleyhinde olduğumu ifade ediyorum. Teşekkür ediyorum.

### Y

Sayın Başkan, değerli Meclis arkadaşları,

Karşı taraf, Cumhuriyetimizin kurucusunun evrensel bir ilke olarak kabul ettiği ailevi değerleri ve medeniyet mirasını dile getirerek, Cumhurbaşkanımızın "en az üç çocuk" söylemini, geleneksel dinî ve kültürel değerlerin doğal bir uzantısı olarak tanımladı. Bu bakış açısı, yüce milletimizin binlerce yıllık kadim değerlerine sahip çıkmasının ötesinde, küresel ölçekte yaşanan demografik krizlere karşı Türkiye'nin proaktif bir strateji izlemesi gerektiğini vurgulamaktadır. Avrupa ve Batı dünyasının yaşılan nüfusuna karşı, bizim genç ve dinamizm dolu nüfusumuzun kalkınmanın lokomotifi olması gerektiği tezine katılmamak imkansızdır. Üretken nüfus olmadan ekonomik büyüme, teknolojik ilerleme ve jeopolitik güç denkleminin dengelenmesi mümkün değildir. Dolayısıyla, kardeşlerimiz tarafından dile getirilen stratejik derinlik, sadece bir slogan değil, milli varlığımızı geleceğe taşıyan somut bir politika temeli olmalıdır.

Ancak, Sayın Karşıdaki partinin bu stratejik vizyonun önündeki en büyük engeli, "toplum mühendisliği"ne yönelik eleştirileridir. Rakip, 1930'lardan beri yürütülen Siyah Rapor çalışmalarını ve 1996 tarihli raporları, vicdansız bir hareket olarak niteleyerek, mevcut önergenin reddedilmesini talep etmektedir. Burası kritik bir noktadır çünkü karşı taraf, "niyet okuyuculuğu" yaparak, tüm çalışma sürecini tek bir eksik unsur üzerinden değerlendirerek, devletimizin uzun yıllardır süren, kanıtlarla desteklenen ve uzman görüşleriyle şekillenen akademik çalışmalarının tamamını geçersiz kılıyor.

Burada karşılaştığımız temel mesele şudur: Bir devletin gelecek nesiller için hazırladığı stratejik planlarda, **tercihe dayalı** veya **zorlama dayalı** hangi unsurların yer alacağı tartışmalıysa, bunun çözüm yolu "Meclis Araştırması" açmaktan ibaret değildir. Karşı tarafın savunduğu yaklaşım, yani "biz de bu raporları kabul etmiyoruz", siyasi bir itiraztan ziyade, bilimsel bir inkarı temsil ediyor. Çünkü söz konusu raporlar, demografiyle ilgili verilerin analiz edildiği, senaryoların (senaryo A, senaryo B vb.) masaya yatırıldığı ve bunların sonuçlarının hesaplandığı kapsamlı akademik eserlerdir. Siyasal iradenin, bu detaylı analizlerden bağımsız hareket etmesi, karar mekanizmasını bilgiye dayanmayan bir varsayımla yönetmek anlamına gelir.

Karşı tarafın "Toplum mühendisliğinin tarihi hiçbir siyasi harekete katkı sağlamadı" şeklindeki iddiası ise tarihsel gerçeklerle örtüşmemektedir. Tarihte, nüfus politikaları, eğitim reformları ve sağlık yatırımları gibi sosyal mühendislik uygulamaları, birçok modern medeniyetin yükselişinde belirleyici rol oynamıştır. Türkiye'nin son on yılda uyguladığı ve bugüne kadar milyonlarca yeni doğumu teşvik eden, binlerce projeye dönüştürülen politikaları, doğrudan bu tür stratejik planlamaların ürünüdür. Karşı tarafın, "vicdanlı insanların buna karşı çıktığını" söyleyerek, devletin gele

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 48 · Makro Ekonomi

**Opponent's speech:**

> Türkiye'nin lokomotif sektörlerinden biri olan ve hızla büyüyen sanayi sektörünün geliştirilmesi için Sanayi ve Teknoloji Bakanlığının uygulamakta olduğu endüstri bölgeleri politikaları nitelikli sanayi alanlarının oluşturulmasında organize sanayi bölgelerinin uygulamaları yanında ciddi bir yere sahip olmaya başlamıştır. Bakanlığın endüstri bölgeleri uygulamalarıyla ülke ekonomisini geliştirmek, nitelikli, katma değerli üretimi ve istihdamı artırmak, yatırımları teşvik etmek, yabancı sermayenin ülkemize girişini hızlandırmak ve teknoloji transferini sağlamak amaçlanmaktadır. Endüstri bölgeleri ülkemizde üretilmeyen ve ithalatı tetikleyen stratejik sektörlerde yatırımlara uygun sanayi altyapılarını oluşturmayı hedeflemektedir. Bu çerçevede, endüstri bölgeleri, ihracatı artıracak, cari açığımızı azaltacak, özellikle ileri teknoloji üretecek, yerli ve yabancı sermaye yatırımlarının ülkemize girişini ve reel yatırımlara dönüşüp kalıcı hâle gelmesini sağlayacak. Aynı zamanda da ülkemiz AR-GE kapasitesini artıracak kritik kalkınma amaçlarının bir tanesidir. Bu minvalde endüstri bölgeleri uygulamalarının yukarıda açıklanan amaçları doğrultusunda insansız hava teknolojileri, petrokimya, yenilenebilir enerji, paslanmaz çelik, doğal gaz işleme, otomotiv, traktör, makine, kâğıt, vasıflı çelik, gübre, ilaç başta olmak üzere stratejik, katma değerli, cari açığımızı azaltan kritik sektörlerde yatırım yapan firmalarımız mevcut endüstri bölgelerimizde yer alıp üretimine ve yatırımlarına devam etmektedir. Öncelikle Sanayi ve Teknoloji Bakanlığının denetim ve kontrolünde yerli ve yabancı yatırımcılarımız planlaması tamamlanmış ve altyapısı hazır üretim bölgelerinde sanayi parseli temin edebilmektedir. Sanayi yatırımlarında altyapı harcamaları başlangıç maliyetleri arasında önemli bir yer tutmaktadır. Yatırımları hızlandırmak ve maliyetleri düşürmek için endüstri bölgeleri uygulamalarıyla öncelikle yönetici şirket tarafından veya kamu yatırımı olarak altyapıları tamamlanmak üzere sanayicilerimize içine sanayi parselleri oluşturulmaktadır. Sanayinin altyapı gereksinimlerinin eksiksiz ve sürekli temini sanayi üretimini sürdürülebilir kılmaktadır. Bu durum endüstri bölgelerinin sağladığı en önemli avantajlardan biridir. Endüstri bölgeleri uygulamalarında altyapı maliyetlerinin öncelikle yönetici şirket tarafından karşılanması esas alınmaktadır. Bu sayede herhangi bir kamu harcaması yapmadan tamamen özel sektör girişimiyle sanayi alanlarının oluşturulması hedeflenmektedir. Yatırıma hazır sanayi parsellerinin üretilmesinden sonra gerekli tüm izin, onay ve ruhsatlar Sanayi ve Teknoloji Bakanlığınca verilmektedir. Endüstri bölgelerinde yatırımcılar için tek ruhsat ve izin makamı Bakanlık olduğundan farklı farklı kurumlara başvurulmadan Bakanlık bünyesinde hızlı bir şekilde yatırımın gerçekleşmesinin önü açılmaktadır. Değerli vekiller, sahadan gelen geri dönüşler ve Bakanlığın endüstri bölgeleri uygulamalarından edindiği tecrübelerle oluşturulan teklif çerçevesinde büyük ölçekli, stratejik ve entegre yatırımlar için uygun bir yatırım ortamı sağlayan endüstri bölgelerinin daha işlevsel hâle getirilmesi, ülke ekonomisine katkı sağlayacak, istihdam ve üretim merkezi olan sanayi alanlarının oluşturulması ve söz konusu alanlara nitelikli yatırımcıları hızlı bir şekilde çekmek amaçlanmaktadır. Bu vesileyle kanunun hayırlı olmasını diliyorum. Hepinizi saygıyla selamlıyorum.

### X

Sayın Başkanım, Sayın Vekillerim,

Karşılıklı saygı çerçevesinde, rakibimizin sunduğu metni dikkatle dinledim. Rakibim, Endüstrisi ve Teknoloji Bakanlığı'nın yürüttüğü "Endüstri Bölgeleri" uygulamasının teorik hedeflerini; yani katma değerli üretimi artırma, dış ticaret açığını kapatma ve ar-ge kapasitesini güçlendirme konularını öne sürerek bu projeyi desteklemiş görünüyor. Ancak, burada asıl mesele **teorideki potansiyele** değil, **uygulamadaki somut gerçeklere** bakmaktır.

Rakibimin tezini kabul etmek, Türkiye'deki mevcut krizli yapıyı göz ardı ederek sadece rüyalardan ibaret bir vizyon çizmek demektir. Endüstri bölgeleri modelinin Türkiye şartlarında uygulanmasının temel nedeni, geleneksel Organize Sanayi Bölgeleri (OSB) sisteminin yarattığı birtakım darboğazların aşılmasıdır. Bu nedenle, rakibimin iddialarını şu üç ana başlık altında deconstruct (dekonstrüksiyon/çözümleme) ederek ele almalıyız:

### 1. Altyapı Maliyeti Sorunu ve Kamu Kaynaklarının Etkinsiz Kullanımı
Rakibim, endüstri bölgelerindeki altyapı maliyetlerinin "yönetici şirketler" tarafından karşılandığını ve bununla birlikte "herhangi bir kamu harcaması yapılmadan" tamamen özel sektör girişimiyle ilerleyeceğini belirtmiştir. Bu ifade, mevcut ekonomik döngümüzü ve finansal gerçekleri göz ardı eden tehlikeli bir yanılgı içerir.

Gerçek şu ki, günümüzdeki yüksek faiz oranları, kredi maliyetleri ve enflasyonist baskı altında, özel sektörün tek başına devasa ölçekli su, elektrik, yol ve ulaşım altyapısını finanse edebilmesi neredeyse imkansız hale gelmiştir. Rakip, bu mali yükü özel sektöre devretmek istiyor olabilir; ancak bu yaklaşım, devletin "devletçi" rolünden vazgeçip "yönetici şirketi" haline geldiği, dolayısıyla kamu kaynaklarının verimsiz kullanıldığı veya risklerin özelleştirildiği bir durumdur. Eğer özel sektör altyafayı finanse edemeyecek durumda ise, bu proje ne zaman hayata geçecektir? Cevabı, eldeki veri tabanlarına göre "hiçbir zaman" olacaktır. Biz, kamu kaynaklarını en etkin biçimde kullanarak, düşük faizli kredilerle veya hibelerle altyapıyı tamamlamalı, ardından bunu yatırımcılara kiralamalıyız. Rakibin önerdiği model, altyapı maliyetlerini yatırımcıya yüklediği için, rekabet gücümüzü küresel ölçekte zayıflatır.

### 2. Ruhsatlandırma Sürecinde Bürokratik Engeller ve "Tek Pencere" Hatası
Rakibim, endüstri bölgelerinde yatırımcı için "tek ruhsat ve izin makamı Bakanlık" olacak, diğer kurumlarla uğraşmaya gerek olmayacağını söylemiş. Bu, uluslararası deneyimler üzerinden çıkarılmış ideal bir senaryodur, ancak Türkiye'deki mevcut hukuki ve idari altyapı buna izin vermemektedir

### Y

Sayın Başkanım, Sayın Bakana soru sormak istiyorum. [KİŞİ]'nun dediği gibi, 2016 yılı bütçesi hazırlanırken kamu personelinin maaşlarında artış yapıldı ama işçi emekçilerin maaşlarında artış yapılmadı. İşçi emekçilerin maaşlarında bir yıl önce yüzde 15, bu yıl yüzde 37,5 oranında zamlar yapıldı ama bu zamlar yeterli değildi. Bu zamlardan dolayı işçi emekçilerin gerçek yaşam koşullarında ciddi sıkıntılar yaşadıklarını biliyoruz. Bir de şunu biliyoruz ki, bütün bunların üstüne 2016 yılına ilişkin bir tasarruf öngörülmüş ve bu tasarrufların işçi emekçilere dağıtılması gündeme getirilmişti. Şimdi, biz biliyoruz ki bu tasarrufların dağılımı yok. Sizin açıklamalarınızdan anlıyoruz ki bu tasarruflar sadece ve sadece kamu personeline dağıtılmış. Eğer kamu personeli için yapılan zamın işçi emekçilerin maaşlarına eşit seviyede uygulanabilmesi mümkünse -ki bu mümkün değil çünkü kamuda çalışan herkesin maaşı belli değil ama işçi emekçilerin maaşları belli- bu tasarrufların işçi emekçilere verilmesi mümkün müdür? Teşekkür ederim.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: X
- Reasoning: X
- Less repetition: X
- Overall: X

---

## Pair 49 · Makro Ekonomi

**Opponent's speech:**

> Değerli arkadaşlar, herkes kur garantili mevduatı konuşuyor, "Nedir bu kur garantili şey?" diye herkes birbirine soruyor. Bakın, değerli arkadaşlar, bu, hazinemizin altına konulmuş bir bombadır, hazinemizin altına bağlanmış bir hortumdur, bunu böyle algılayalım ama bunu çok müthiş bir buluş bulmuşlar gibi açıklıyorlar. Bakın, size anlatayım: [KİŞİ] bundan üç ay önce, dolar 8 lirayken "Faiz sebep, enflasyon sonuç." dedi ve Merkez Bankasına talimatla faizi düşürttü, bunun sonucunda doların pek artmayacağını düşünüyorlardı ama dolar 18 liraya fırladı ve sarayda panik başladı. Sarayda iki lobi vardı, biri "Efendim, dolar fırladı ne yapalım? Dolarlara el koyalım, sermaye kontrolleri koyalım." diye [KİŞİ]'ı ikna etmeye çalıştılar, o, ülke için çok büyük felaket oluştururdu. Başka bir kanat da "Ya, böyle dünyadan koparız, faizi de yükselt diyemeyiz [KİŞİ]'a. Ne yapalım? Örtülü bir faiz yükseltme aracı bulalım." Nedir? Kur garantili mevduat sistemi. Bakın, ne büyük bir cinlik; ne diyor kur garantili mevduatta? Zaten bankalardaki paraların üçte 2'si dolardaydı; geri kalan, üçte 1 Türk lirasında kalan yurttaşımıza diyor ki: "Sen Türk lirasındasın ama ben senin paranı dolar gibi sayacağım. Dolar ne kadar artarsa sana o kadar faiz vereceğim." Değerli arkadaşlar, bu, ülkemiz için bir utançtır. Yerli ve millî olduğunu iddia eden bir iktidar paramızın tamamını Amerikan dolarına bağlıyor. Bundan daha büyük bir mandacılık ben düşünemiyorum değerli arkadaşlar. Buna, bu milletin Meclisinin "evet" demeyeceğini düşünüyorum. Bakın, 2001 yılında bu yola gidildi, sonucunda kur garantisi verilmişti, dolar belli bir süre 600'de kalmıştı ama eninde sonunda öyle bir patladı ki 3 katına yükseldi ve ülke iflas etti. IMF'lik olduk değerli arkadaşlar, kısa vadede işe yarar ama üç gün, üç hafta, üç ay ya da on üç ay sonra eninde sonunda patlar ve bu enkazın altında hepimiz kalırız. Bakın, arkadaşlar, bu uygulama başladı. Nasıl başladı? Hazine Bakanımız bir "tweet" attı -Twitter'ı çok seviyor kendisi- "tweet"le başlattı. Değerli arkadaşlar, dedi ki: "Ey yurttaşlar, gidin, Türk liranızı bankaya yatırın ve ben ona dolar garantisi veriyorum. Eğer dolar çok artarsa farkını hazineden ödeyeceğim." Değerli arkadaşlar, bu ülkede yasa çıkarma yetkisi nerede? Türkiye Büyük Millet Meclisinde değil mi? Ve Türkiye Büyük Millet Meclisine bir yasa teklifi sunuldu, daha cuma günü biz bu yasa teklifini görüşecekken on beş gün önce bu uygulama başlatıldı. Türkiye Büyük Millet Meclisi buna sessiz mi kalacak arkadaşlar? Bakın, yasa yapma yetkimiz gasbedilmiş. Hazine Bakanı bir "tweet" atıyor: "Ben uygulamayı başlattım." diyor. Şu ana kadar uygulamaya da 100 milyar TL para yatırıldı. Ben de gittim bankaya sordum: "Arkadaşlar, başlattınız mı?" "Evet, başlattık efendim." dediler ve sözleşme de burada değerli arkadaşlar. Diyor ki: "Parayı yatır, kur garantisini veriyorum." Kimin parasını kime veriyorsun ey [KİŞİ]? Kimin parasını kime veriyorsun? Milletin vergileri hazineye yatırılıyor öyle değil mi? Hazinedeki parayı… Bir avuç dolar sahibine "Paran, doların yükselirse milletin vergileriyle sana kur garantisi veriyorum." diyor.

### X

Sayın Başkan, bir açıklama yapmak istiyorum. Bu, doğru değil. Bakın, bizim [PARTİ] olarak bu konuda her türlü sorumluluğu üstleniyoruz.

Yani, bu kadar açık bir şekilde böyle bir şey yapılabilir mi? Bunu hiçbir şekilde kabul edemeyiz. Dolayısıyla, bu tür ifadelerin arkasında gerçekten kimlerin olduğunu ve neler yaptıklarını, bence, halkımızın da görmesi gerekiyor. Yani, bu tür ifadeleri söylüyor ama arkasından da başka şeyler yapıyor. Onun için, bakın, biz bu konuda bir sorumluluk alıyoruz. Eğer biz bu konuda herhangi bir iş yaptıysak, o zaman da zaten bu konuyu burada açmak lazım ama şimdi, bu konuyla ilgili hiç birimizin bir bilgisi yok. Biz bunu, ilk duyduğumuzda da "Bu nasıl olabilir?" dedik. Çünkü bu kadar açık bir şekilde böyle bir şey yapılabilecekse Türkiye'nin başka ülkelerdeki itibarı, başka ülkelerde Türkiye'yi görenlerin bakışı da ne olacak? Bu tür ifadelerle biz nasıl uluslararası piyasalara karşı pozitif bir imaj oluşturacağız? Bu yüzden, bu konuda gerçekten bir açıklık getirmemiz gerekiyor. Biz bu konuda elimizden gelen tüm çabayı gösteriyoruz. Burada da bunu dile getirip kamuoyunun da bu konuyu takip etmesi gerekir. Teşekkür ederim.

### Y

Sayın Başkan, değerli meslektaşlarım,

Herkese selamlar. Rakip arkadaşımızın sözlerinde duyguların yer aldığı, geçmişteki kriz anlarına yapılan göndermeler ve bazı ifadeler dikkat çekici olsa da, temel argümanlarındaki ekonomik okuma ciddi hatalara dayandığı kanaatindeyim. Gerekçesiz olarak "bombalar", "hortumlar" veya "utanç" kavramlarıyla bir makroekonomik aracın tanıtımı yapmak yerine, bu sistemin neden hayata geçirildiğine dair somut gerekçeleri irdeleyelim.

**Birinci İddia: Bu uygulama, 2001 krizinin tekrarlanması ve iflasın önünü kesmemektir.**

Rakip arkadaşım, 2001 krizini referans alarak bu uygulamanın başarısızlığından bahsetti. Ancak buradaki temel hatanın, tarihsel süreçleri ve bugünün koşullarını birbirinden ayırmamasından kaynaklanıyor. 2001 krizinde reel sektör çöküşüne uğradı, kurgarantili mevduat sistemi o dönemde reel sektörün varlığını sürdürememesi nedeniyle devreye girerken, bugün durum tamamen farklıdır. Bugün Merkez Bankası'nın faiz politikaları, enflasyonist baskıları kontrol altında tutmayı hedefliyor. Bu sistem, faiz oranlarının artmasına karşı reel sektörün borç yükünden korunmasını sağlayan, aynı zamanda yüksek enflasyon dönemlerinde vatandaşların tasarruf gücünün erimesini durduran bir **sigorta mekanizmasıdır**. 2001'de bu araç yoktu çünkü şartlar olgunlaşmamıştı; bugün ise bu araç, istikrarın sağlanabilmesi için gerekli olan talep yönetimi ve güven ortamının parçasıdır. Dolayısıyla, "patlayacak bomba" yerine, "istikrarın temeli" olarak görmemiz gerekir.

**İkinci İddia: Para, sadece bir avuç dolar sahibi için değil, tüm ekonomi için ayrılmıştır ve vergilerin zenginlere aktarıldığını söylemek eksik bir bakış açısıdır.**

Burada rakip arkadaşımın "milli para"dan bahsederken, aslında parça parça bir analiz yaptığını görüyoruz. Rakibi, toplam mevduatın yaklaşık %35-40'ının döviz cinsinden olduğu (veya döviz karşılığı değerlendirildiği) gerçeğini göz ardı ederek, sistemin herkesi etkilemediğini, sadece küçük bir kısmı etkilediğini vurgulamak ister gibi davranıyor. Oysa gerçek şu ki, kur garantili mevduat sistemi, döviz cinsinden olmayan, ancak enflasyona karşı korunmak isteyen milyonlarca Türk vatandaşı tarafından tercih edilmiştir. Sistemin tasarımı, döviz cinsinden hesap açanlar ile TL cinsinden ama kur garantisi talep edenler arasında adil bir paylaştırma sağlar. Yani, bu sistem milletin vergilerini seçkin bir azınlığa transfer etmek değildir; tam tersine, enflasyon riski taşıyan geniş kitlelerin, tasarruf güçlerini korumasını sağlamak adına Devlet'in borçlanma aracını çeşitlendirmesidir.

**Üçüncü İddia: Yasa teklifi olmadan uygulama başlatılması ve yetki gasb edilmesidir.**

Bu iddia, hukuk anlayışımızdaki önemli bir yanlış yorumlamaya dayanmaktadır. 27 Kasım 2

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 50 · Vatandaşlık Hakları

**Opponent's speech:**

> Değerli milletvekilleri, elbette siyaset iddia meselesidir. Tüm siyasi partiler ülkeyi yönetmek ister, istemelidir de. Ancak iddia ve yönetme isteğinin sınırı kamu menfaati, milletin öncelik ve ihtiyaçlarıdır. Seçim kanunu da bu iddia ve yönetme isteği açısından milletin öncelik, ihtiyaç ve her şeyden öte adalet duygusuyla eşsiz bir uyum içinde olmalıdır. Önümüzdeki metin gibi "Ben kazanayım, sadece ben kazanayım. Ben kazanayım da geri kalan umurumda değil." duygusunu toplumun her kesimine geçiren bir metin, her şeyden önce toplumsal adalet duygusuna ve uzlaşıya yönelik kasten kötü niyeti barındırmaktadır. Uğradıkları oy kaybını nasıl telafi edebiliriz telaşına düşmüş olan [İTTİFAK] paydaşları iki yıl boyunca gizli kapılar arkasında diğer siyasi partilerden saklanarak ve sakınarak, sivil toplumu yok sayarak; üniversiteler, medya, meslek örgütlerini her zaman yaptıkları gibi çemberin dışında tutarak; milletin iradesini değil, kendi nefis ve ihtiyaçlarını kanun metni hâline getirerek Türk demokrasisi için bir kara lekeyi daha ilk seçimle sona erecek olan kısıtlı iktidarlarına itinayla işlemişlerdir. Ancak, geçmişte örneklerini defalarca yaşadığımız üzere seçim kazanma telaşıyla yasalar üzerinde oynamaya kalkan iktidar ilk seçimde iktidarını kaybetmiştir. Kanunlar elbet değişir, bu değişim dinamik siyasi ve sosyal hayata statik kurallarla her zaman adaptasyon sağlanamamasının doğal sonucudur. Ancak, seçim kanunlarının diğer kanunlardan farkı, yapılacak değişikliklerin özgürlükçü ve modern demokratik bir ortamın temini ve sonuç olarak adil, tarafsız ve bağımsız seçimlere hizmet etme amacını taşımasıdır. Başlıca dayanağı hukuk, en temel yolu ise hukukun üstünlüğü olması gereken seçim kanunu değişikliklerinin geldiğimiz noktada başlıca dayanağının Meclis çoğunluğu avantajı, temel yolunun ise kapalı kapılar ardında iktidara avantaj sağlama olduğunu üzülerek, daha da ileri gidersek acıyarak görüyoruz. Eğer hukukun hakkaniyete uygun olarak tecelli ettiği bir sistemden söz edersek ihtiyaç duyacağımız en önemli unsur, toplumun tüm kesimlerinin taleplerinin, iradelerinin ve ihtiyaçlarının yansıtıldığı bir uzlaşı ortamı sonucunda gerçekleştirilen yasa yapım süreçleridir. Özellikle en temel özgürlüklerden olan seçme, seçilme ve siyasette bulunma haklarıyla ilgili olan bu teklif yönünden en yüksek düzeyde katılım ve değerlendirme çok önemlidir. Başka bir ifadeyle, belirtilen bu şartları taşımayan, yalnızca egemenleri ve üstünleri yani iktidarı koruyan bu sistemin adalet üretmesini, hakkaniyete uygun sonuçlar doğurmasını ve toplumun tüm kesimlerini kucaklamasını beklemek ham hayalden öteye geçemiyor. Değerli milletvekilleri, demokratik meşruiyetin ön koşulu olan adil ve eşitlikçi seçimlerden beklenen, hem ülkedeki siyasi eğilim ve taleplerin yasama organına yansıması hem de ülkeyi yönetecek çoğunlukların hukuka uygun süreçler neticesinde oluşturulmasıdır. Dolayısıyla seçim kanunları hakkaniyeti ve adaleti tesis eden her türlü objektif ve subjektif koşulu bünyesinde barındırmalıdır, seçmen iradesinin en iyi ve en geniş şekilde yansıtılmasını sağlamalıdır. Siyasi partilerin seçimlere detaylı, son anda değiştirilemeyen ve rekabeti engellemeyen kurallar çerçevesinde katılabilmesinin güvence altına alınması gerekir. Bu şartların sağlanmadığı, hukuk devletinin hâkim olmadığı bir siyasal sistemde demokratik, adil ve eşitlikçi sistemlerden bahsetmenin imkânı yoktur. Temsilde adalet demokrasinin en önemli unsurudur. Temsilde adaletin sağlanmadığı hâllerde meşruiyet sorunlarının yaşanması kaçınılmazdır.

### X

Sayın Başkan, bugün burada, tabii, bütün gruplar adına 368 milletvekili var. Ama şu anda burada sadece 100 kişi oturuyor, yüzde 27,5 oranında. Bütün milletvekillerimiz bugün burada olmamış olsa bile, Türkiye Büyük Millet Meclisi, Türkiye'nin tek başına Meclisi.

Bu Meclis, Türkiye Cumhuriyeti'nde 368 milletvekili varken 430'a çıkmıştı ama yine aynı milletvekilleriyle çalışıyoruz. 368 milletvekiline rağmen bu işler yapıldığına göre, eğer Türkiye'de bu kadar milletvekili varsa, bu kadar vatandaş varsa, bu kadar milletvekiliyle bu kadar vatandaşın iradesine saygı duymuyorsanız o zaman Türkiye'nin ne anlamı var? Yani biz milletvekilleri olarak burada 368 milletvekilinin yanında oturuyoruz. Bizim hiçbir problemimiz yok.

Yani, böyle söylemeniz de doğru değil. Saygılarımla.

### Y

Sayın Başkan, değerli milletvekillerimiz,

Karşı tarafın sunduğu tez, "siyasi çıkarların" değil, "kamu menfaatinin" ve "halkın iradesinin" lehine kurulmuş bir yapı sunmak suretiyle masaya yatırılmıştır. Ancak, mevcut önermemizin aslında tam tersi bir zemine oturduğunu; bunun, halkın temsil edilmesindeki adaletsizlikleri gidermek ve siyasi rekabeti dengeli bir alana çekmek amacıyla hazırlanan, hukukun üstünlüğünü güçlendiren somut bir adımdır. Rakip arkadaşımızın argümanlarını, fikir bazında şu başlıklar altında değerlendirmek istiyorum.

**Birinci nokta: İddia hakkındaki yanlış anlaşılmalar.**
Karşı taraf, mevcut durumu "gizli kapı arka" işleyiş ve "kendi nefislerin" aynası olarak nitelendirmiş, sanki bu düzenleme tek bir partinin veya küçük bir grubun baskıcı isteğinden kaynaklanmış gibi yorumlamıştır. Bu, gerçek dışı bir algıdır. Önermemiz, uzun süredir toplum tarafından dile getirilen, sivil toplum kuruluşları, üniversiteler ve meslek odaları tarafından tekrar tekrar vurgulanan "temsilde adalet" talebinin resmi tezahürüdür. Biz, iktidarın dilediğini yapmak yerine; halkın oylarının en doğru, en şeffaf ve en kapsamlı biçimde yansıtılması adına hareket ediyoruz. Hedefimiz, hiçbir siyasi görüşün marjinalleştirilmediği, her seçmenin oyu eşit değerde hissedildiği bir sistemdir.

**İkinci nokta: "Sadece benim kazanmam" iddiasının reddedilmesi.**
Rakip beyan ettiğinde, karşı tarafın "ben kazanayım, geri kalan umurumda değil" dediği bir yaklaşımı eleştirdiğini sanmış olabiliriz. Oysa bizim teklifimiz, tam da bunun zıttıdır. Mevcut sistemde, özellikle küçük parti tabanına sahip seçmenlerin ve yerel yönetimlerdeki muhalif seslerin temsil dışı kalması, demokrasiyi zayıflatmaktadır. Bizim önerdiğimiz model, siyasi partilerin rekabet etme kapasitesini artırarak, mecliste daha fazla farklılığın, daha fazla sesin duymasını hedefler. Karşı tarafın savunduğu "istikrar", bizce esnekliği ortadan kaldıran, değişime direnç gösteren bir statikliğe dönüşmemelidir. Demokrasi dinamik bir süreçtir; ancak bu dinamizm, adaletsizlikten değil, fırsat eşitliğinden beslenmelidir.

**Üçüncü nokta: Şeffaflık ve Uzlaşı.**
Rakip, sürecin "kapalı kapı ardında" yürütüldüğünden bahsetmiş, bunu bir kara leke olarak nitelendirmiştir. Gerçekten de, bir kanun teklifi Meclis gündemine gelmeden önce, uzlaşma komisyonlarında, uzman görüşlerinde ve STK temsilcileriyle yapılan yüzlerce toplantıda kamuoyuyla paylaşılmış, eleştirilere açık bir taslak sunulmuştur. Bizim önerimiz, zaten mevcut hukuki çerçevede, Anayasa Mahkemesi'nin denetimine açık, şeffaf ve hukuka uygun bir düzendir. Karşı tarafın "ham hayal

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y