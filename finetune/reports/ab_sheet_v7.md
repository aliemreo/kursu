# Blind A/B sheet: rebuttals on the 2022 test set

> Real names that the anonymiser had missed were replaced with `[KİŞİ]` after the rating; the rater saw the original text.

Each pair answers the same opponent speech. **X** and **Y** are the two models in random order (the key is in `ab_key.json`; do not open it before you finish).

For each pair, write **X**, **Y** or **=** (tie) after each criterion:

- **Fluency**: natural, correct Turkish.
- **Answers the opponent**: responds directly to the opponent's strongest claims.
- **Reasoning**: arguments are justified and coherent.
- **Less repetition**: the one that repeats itself less.
- **Overall**: which rebuttal is better. This line decides the win rate (target: the fine-tuned model wins at least 65%, ties count as half).

Both models generated with the same settings (temperature 0.7, top_p 0.9, repetition penalty 1.1 (a deviation from the plan's fixed sampling, chosen after the decoding test in the untagged report), at most 768 new tokens) and the same seed per pair. Data: ParlaMint-TR 5.0 (CC BY 4.0), anonymised.

---

## Pair 01 · Hükümet İşleyişi

**Opponent's speech:**

> Biz de [PARTİ] Grubumuz adına Meclis Başkan Vekilimizin görüşü doğrultusunda lehe görüşümüzü bildiriyoruz, bizden önceki konuşmacımız [KİŞİ]'ın İç Tüzük'le ilgili açıklamalarına aynen iştirak ediyoruz. Üzerine şunu söylememiz gerekir: [PARTİ] Grup Başkan Vekili [İTTİFAK]'nın komisyonlardaki çoğunluğundan bahisle buradaki itirazlarından netice alamadıklarından bahsetti; aslında tam da demokrasi budur. Bir kanun, bir itiraz komisyonlarda görüşülürken oradaki çoğunluğun verdiği kararla, Türkiye Büyük Millet Meclisimizdeki çalışmalarda olduğu gibi, bu almak istediğiniz neticenin sonucunu alamadığınız anlamına gelmiyor çünkü Meclisin denetim mekanizmaları ve itiraz mercileri her aşamada var. Biraz önce Vekilimiz de söyledi, İç Tüzük 38 de aslında bu konuda açıkça bir yetki veriyor, "Komisyonlara gelen işlerde öncelikle Anayasa'ya uygunluğu denetlenir, daha sonra işin esasına geçilir." diyor. Bu, birinci denetim mekanizması aslında.

### X

Sayın Başkanım, değerli milletvekilleri; az önceki konuşmacı arkadaşımızın, muhalefet partisinin başkan vekilinin… Şimdi, sayın hatip "Biraz önce konuşan muhalefet partisi grup başkan vekilinden bahsetti. İtirazları kabul etmediler." diye ifade etti. Sayın Başkan, sayın grup başkan vekiline çok teşekkür ediyorum çünkü konuşmasını dinledikten sonra, gerçekten, ne dediğini tam olarak anladığımı düşünüyorum. Benim de ifade etmek istediğim şey, sayın hatip, "Muhalefet partisi grubunun komisyonlarda çoğunlukla sahip olduğu haklardan dolayı bu işlerin sonuçlarına ulaşamadıklarını söylüyor." diyordu. Oysa, benim ifadem şu: Biz bu ülkede çoğunluğa sahip olan partiyiz. Herkes bu ülkeye hizmet için her türlü çabayı göstermeli.

### Y

Sayın Başkan, rakibinizin "demokrasi çoğunluk" argümanı, Meclis'in Anayasal denetim fonksiyonlarını zayıflatmak için kullanılan yanıltıcı bir kavramsal kaçınmadır; çünkü İçtüzüğün 38. maddesi zaten açıkça belirtmektedir ki, komisyon kararları sadece o anki sayısal çoğunluka göre değil, öncelikli olarak Anayasa uyumluluğu açısından da katı bir süzgeçten geçirilmelidir. Bizim talebimiz, bu eksik denetim mekanizmasının giderilmesi ve tüm içtüzük değişikliklerinin usulüne uygun olarak Meclis Genel Kurulu'nda görüşülerek kabul edilmesini gerektirir. Siyasi partilerin kendi grup içindeki hakimiyetinin, kurumsal denetim araçlarının önünde engel teşkil etmesine izin vermeyiz; demokrasi çoğunluğa dayalı oy çokluğu ile değil, hukukun üstünlüğüne ve Anayasa'nın bütünlüğüne dayanan sağlam bir süreçtir. Dolayısıyla, mevcut uygulama sadece bir "demokratik tercih" değil, Meclis'teki denetim dengesini bozan ve yetki dağılımında çarpıklık yaratan ciddi bir ihmal durumudur.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 02 · Hükümet İşleyişi

**Opponent's speech:**

> Bakanlarımızla ilgili grubumuza, iktidarımıza dönük açıkça sataşmada bulunmuştur. Ben, grubumuz adına sataşıldığı için söz istiyorum. Şahsı için talep edip etmemesi kendi hakkıdır. Sayın Başkan, değerli milletvekilleri; hepinizi hürmetle muhabbetle selamlıyorum. Tabii, milletin teveccühünü kazanarak on dokuz yıldır kesintisiz iktidarlar dönemini milletimizle yaşayan [PARTİ], en büyük hizmetleri ortaya koymuş ve seksen yılda yapılan hizmet ve yatırımların fevkinde hizmet ve yatırımları on dokuz yılda milletimize sunmuş bir partidir; yolsuzlukla, hırsızlıkla, çetelerle mücadele ederek, vesayet odaklarını elimine ederek bugünlere gelmiş bir partidir.

### X

Sayın Başkan, rakibinizin "on dokuz yıl boyunca kesintisiz iktidar" ve "vesalettin ortadan kalktığı" şeklindeki iddiası, aslında yönetimdeki sistematik yetki devirlerini ve şeffaflık eksikliklerini görmezden gelerek ortaya konulan subjektif bir algıdır. Bu dönemde yaşanan kamu kaynaklarının verimsiz kullanım örnekleri ve denetim mekanizmalarındaki zayıflıklar, somut verilerle göz önünde bulundurulduğunda, "hırsızlık ve çeteyle mücadele" söyleminin ne denli zemininden yoksun olduğunu kanıtlamaktadır. Biz, siyasi partilerin liderlerinin şahsi yorumlarına dayalı değil, bağımsız kurum raporlarındaki tutarsızlıklara ve vatandaşların ulaşamadığı temel haklara odaklanarak gerçekçi bir değerlendirme yapmalıyız. Hakikat, rüyalarda değil, sayıları binlerce olan reddedilen dilekçelerde ve masumiyeti sorgulanan binlerce davada saklıdır. Dolayısıyla, bu iddiaların ahlaken ve hukukî olarak dayanaktan yoksun olduğu, toplumsal vicdan tarafından da kabul görmeyen gerçeği ortaya koymak, görevimizdir.

### Y

Tabii ki, ben burada grup başkan vekilinin ifadelerini yanlış anlamadığımı düşünüyorum ama sayın hatip -ki bu da benim şahsım için- "Sataşma." derken, sataşmanın ne olduğunu bilmeyenler olabilir diye de ifade etmek isterim ki sataşmak… Olay şudur: Bir kimsenin kendisine yönelik hakaret veya söven kişiye karşı bir cevap vermekten bahsediyoruz. Bakın, ben o zaman söylediklerimi tekrar etmedim. Yani burada sayın hatip bana "sataşma" dedi, ben de tekrar ettim.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: X
- Reasoning: X
- Less repetition: X
- Overall: X

---

## Pair 03 · Yurtiçi Ticaret

**Opponent's speech:**

> [KİŞİ] aynı zamanda bizim KİT Komisyonumuzun da bir üyesidir, her zaman Komisyon toplantılarında da böyle ateşli konuşmaları vardır, o ateşli konuşmalarına hep tanıklık ederiz, böyle iddialı konuşmalar yapar ama biz konuştuktan sonra, ilgili arkadaşlarımız konuştuktan sonra bir daha o iddiasını tekrar dile getirmez. Şimdi, [KİŞİ], 128 milyarla ilgili olarak da biliyorsunuz, Twitter hesabımda gerekçeleriyle tek tek açıkladım. Ardından, hemen akabinde 128 milyarla ilgili, nereye gittiğine dair siz açıklama yaptınız ama çok somut bilgi, belgeye dayanmıyordu. Biz oradaki açıklamalarımızla 128 milyarı tek tek, kalem kalem açıkladık. Siz, şu anda, burada iddialı bir şekilde konuşuyorsunuz; lütfen elinizde somut bilgi varsa bunları yüce Genel Kurulumuzun önünde paylaşın.

### X

Sayın Başkan, değerli milletvekili arkadaşlarım; ben bu konuda "Somut bilgi yok." diyerek cevap vermek istemiyorum çünkü kendisi de bilmiyor. "Somut bilgi" dediğim şey, 128 milyon doların ne olduğuyla ilgili, hangi hesapta olduğunuza ilişkin… …hangi şirkette olduğunuza ilişkin, bu paranın ne işe yaradığına ilişkin elimizde bilgi var. Benim sözlerime itiraz edip "Ben bunu biliyorum." demediğiniz gibi, ben de sizin söylediğinizi "Bunu bilmiyorum." diye reddetmedim.

### Y

Sayın Başkan, rakibimizin "somut bilgi" talebi aslında siyasi bir kaçamak değil, şeffaflığın gereği ile tam tersine, biz 128 milyonluk kalemi detaylıca, kalem kalem Genel Kurul'a sunduk. Rakip beyanların aksine, bu fonun dağılımındaki kayıtlar mevcut bütçe tasarısında yer alıyor ve tartışma konusu değildir; iddia edilen eksiklikler, raporun kendisiyle çelişmektedir. Bizim teklifimizde amaç, kamuoyunun ve Meclis'in tüm detaylara erişimini sağlamak; eğer rakibimiz somut bir belgesiz ispat sunmaya devam ederse, bu durum sadece sözlerinin boş olduğunu gösterir. Bu nedenle, yurtdışı yatırımlarını teşvik etmek adına bu kaynakları yurtiçi ticarete aktarmak için tasarladığımız teklifi, gerekçesiyle birlikte kabulüne sunarız.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: X
- Reasoning: X
- Less repetition: =
- Overall: X

---

## Pair 04 · Makro Ekonomi

**Opponent's speech:**

> Size sordu Grup Başkan Vekili, bir tek cevap vermiyorsunuz. Size sordu Sayın Grup Başkan Vekili. "Manipülasyon" deyip o kadar adama dava açtınız. Beyler, bayanlar; [KİŞİ]'a inandı millet. [KİŞİ] -bak, tekrarlıyorum- "Faizi düşüreceğim." diyor, enflasyonu patlatıyor, üstüne, üstelik "İhracat bizim için önemli, kur önemli değil." deyip o gece çıkıp piyasalar kapandıktan sonra "kur garantili mevduat" diye şapkadan tavşan çıkarıyor.

### X

Sayın Başkan, rakibimizin bahsettiği "manipülasyon" iddiası, piyasa dinamiklerine müdahale etmek yerine makroekonomik dengeleri koruma çabası olarak değerlendirilmeli; çünkü kur garantisi, döviz kurlarındaki aşırı dalgalanmaların ihracatçı sektörü ve cari açık üzerindeki yıkıcı etkisini önlemek adına gerekli bir stabilite aracıdır. Düşük faiz ortamının enflasyonu tetiklemesi riskini taşıdığı halde, bu politika seçeneğinin enflasyon beklemesiyle doğru orantılı bir fiyat stabilitesine ulaşmak için vazgeçilmez olduğu unutulmamalıdır. Rakibimiz, bu stratejik hamlenin kısa vadeli maliyetini görüp uzun vadeli büyüme potansiyelini gözden kaçırmış bulunuyor. İhracatımız için hem rekabetçi bir döviz kuru hem de istikrarlı bir iç talep ortamı şarttır; mevcut politika tam da bu iki unsuru aynı anda sağlamayı hedeflemektedir. Dolayısıyla söz konusu tedbir, piyasaları manipüle etmekten ziyade, ekonomik sistemin toparlanmasını sağlayacak gerçekçi bir müdahaledir.

### Y

Sayın Başkan, saygıdeğer milletvekili arkadaşlarım; değerli konuşmacılarımız, bu konuda çok açık ifadeler kullandılar. Biz de, Türkiye'de her konudaki gibi bu konuyla ilgili de çok net, kesin açıklamalar yaptık, hepimizle birlikte de yaptık. Herkes biliyor ki, faiz artışıyla ilgili, bütün dünyada yapılan analizlerde olduğu gibi, biz de bunu öngörüyor ve buna göre ekonomik politikalarımızı uyguluyoruz. Bu anlamda da enflasyonla mücadeleyle ilgili olarak, bütçe disipliniyle ilgili olarak, para politikasıyla ilgili olarak, vergi reformlarıyla ilgili olarak, düzenlemeleriyle ilgili olarak hepimizin bildiği şekilde bu çerçevede çalışmalarımızı sürdürmekteyiz.

**Ratings** (X, Y or =):

- Fluency: =
- Answers the opponent: X
- Reasoning: X
- Less repetition: X
- Overall: X

---

## Pair 05 · Makro Ekonomi

**Opponent's speech:**

> Evet, yeni yılın ilk günlerinde Meclis açıldı ve yeni yılda olabildiğince herkes birbirine mesaj atmaya başladı. Mesajlarda genellikle barış, huzur, sağlık, mutluluk, başarı dileklerinde bulundular ve yılın son günlerinde en çok konuşulan konu ekonomiydi, krizdi; ne durumdayız, ne yapabiliriz? Herkes televizyon başında veya telefonlarında "Döviz fiyatları ne oldu, yaşam nasıl devam edecek, önümüzdeki yıla nasıl gireceğiz?" diye merak ediyordu ve Asgari Ücret Komisyonu toplanıyor, ne olacak deniyordu ve dolar 18 lirayı bulmuştu. Bir açıklama yapıldı; asgari ücretle ilgili bir artış ve artı, doların düşüşüyle ilgili, mevduatı bağlamayla ilgili bir düşüş. Ama peşinden yılın ilk günleri mutlulukla beklenirken, bir hayal kurulurken vatandaş krizin ne kadar kötü olduğunun farkındaydı ve yılın ilk sabahı uyandığında elektriğe, doğal gaza, motorine, benzine, yakıta zamlar açıklandı ve peşinden bütün zamlar geldi.

### X

Sayın Başkanım, değerli arkadaşlar; aslında bu tartışmayı burada yürütürken bizim yaptığımız her şeyi eleştirmek istiyorlar. Bakınız, 2002'den önceki iktidar döneminde de birçok yanlış yapılmıştı. Bizim dönemimizde yaptıklarımızın da yanlışları var ama bunların neler olduğunu burada tartışmak çok uzun sürer. Ben size iki tane örnek vereyim: Değerli arkadaşlar, bizim dönemimizde en önemli projemiz KÖY ENVALENTİ PROJESİ'ydiler. Bu proje çok uzun süre devam etti ve onbinlerce köyde yapılması gereken envanter çalışmaları, binlerce kilometrelik yol çalışmaları… …onbinlerce çiftçiye destek verilmesi, tarım sektörünün güçlendirilmesi gibi çalışmalar yapıldı.

### Y

Sayın Başkanım, rakibimin "yılın ilk gününde şok zamlarla karşılanma" vurgusu, aslında krizin derinliklerinin sadece görünür kısmını gösteren bir yüzey okumasıdır. Kriz, bu ani fiyat artışlarından ibaret değil; uzun süredir erimiş bütçe disiplini, aşırı borçlanma politikaları ve üretimde yaşanan tıkanıklıkların doğal bir sonuçtur. Bu ekonomik acı, vatandaşa yöneltilmiş bir saldırıdan ziyade, yıllarca sürdürülen makroekonomik dengesizliklerin birikimlerinden kaynaklanan kaçınılmaz bir tedbirdir. Dolayısıyla çözüm, geçici panik yatıştırıcıları yerine, istikrar odaklı bir maliye politikası ve stratejik üretim planlamasıyla mümkündür. Biz, bu zorlu süreci aşmak için felsefi değil, somut ve disiplinli ekonomi yönetimi talep ediyoruz.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 06 · Makro Ekonomi

**Opponent's speech:**

> Öyle yok. Şimdi söylüyorum: Yahu, Genel Başkanın "sıfırla" dedi mi demedi mi kardeşim ya, dedi mi demedi mi ya? "Sıfırla" dedi mi? Kardeşim, parayı bölecek bir şey yok. Diyelim ki montaj; Genel Başkanın "Sıfırla." dedi mi oğluna, demedi mi?

### X

Saygıdeğer arkadaşım, Genel Başkanımızın "sıfırlama" stratejisi, mevcut ekonomik birikimleri yok saymak değil, geçmişin hataları düzeltip sürdürülebilir bir büyüme zemini oluşturmak anlamında bir başlangıç noktasını işaret etmektedir. Bu yaklaşım, kaynakları adaletsiz dağıtan eski yapıyı değiştirerek ekonomiye yeni kan akışını sağlamayı hedefler; çünkü bir gemiyi kurtarmak için önce suyunun boşaltılması gerektiği gibi, makroekonomik dengeyi sağlamak da eski paradoksları sıfırlamadan mümkün değildir. Siz "parayı bölme" olarak gördüğünüz bu yeniden düzenleme, aslında uzun vadeli istikrar için kaçınılmaz bir tedavidir ve toplumsal refahı artırmaya yönelik somut adımlardır. Dolayısıyla, bugünün krizi çözmek adına geçmişi silmek zorundayız, ancak bunu yaparken gelecek nesillerin paylarını garanti altına almak üzere modernize bir ekonomik mimari kurmalıyız. Bu vizyon olmadan, sadece mevcut kaynakların dağılımından söz etmek, geleceğe dönük gerçekçi bir çözüm sunmaz.

### Y

Genel Başkanımın "Sıfır" dediklerimizi de biliyorsunuz, bu anlamda… Bakınız, biz her zaman -o günkü tartışmalarda da oldu- "Bakın, bu sıfırlama ne oluyor?" diyoruz. Sıfırlamada "Yok, bu çöp." gibi bir yaklaşımımız yoktur. Bizim anlayışımız şu: Bir yandan Türkiye'nin içine girdiği krizi dikkatli bir şekilde analiz etmek, onun çözümünü bulmak lazım ama bunun yanında Türkiye'yi nasıl daha ileriye götürebiliriz, daha iyi bir noktaya getirebiliriz, onu düşünmek gerekiyor. Bu, bizim yaklaşımları.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: X
- Reasoning: X
- Less repetition: X
- Overall: X

---

## Pair 07 · Makro Ekonomi

**Opponent's speech:**

> İktidarın tek adam rejiminde ısrarıyla ortaya çıkan krizler sebebiyle artan yoksulluk her geçen gün kendini hissettirirken hayatın her alanında her gün yeni zamlarla güne başlıyoruz. Halkın bu mağduriyetlerine rağmen, on dokuz yıldır ülkeyi tek başına yöneten iktidar o kadar çok mağdur oluyor ki KPSS'de derece yaptığı hâlde atanamayan gence, doğal gazı açamadığı için evde Eskimo gibi yaşayan vatandaşa, ucuz ekmek kuyruğunda ömrü heba olan gariban halkımıza mağdur olma sırası gelmiyor. İktidarın yönetim şeklinin ismi "mağduriyet", ülkenin ismi de "zamistan" olarak anılmaya başlandı. [PARTİ] iktidarının son bir ayında elektrik kesintileri sebebiyle 2 yoksul ailenin 2 yoksul çocuğu hayatını kaybetti. Bu yoksulluğa, bu yoksunluğa, bu geleceksizliğe sebep olan iktidardan kurtulma vakti; yeter artık diyoruz.

### X

Sayın Başkanım, rakibinizin acımasız suçlamaları yerine, gerçek veriler ışığında bakmak gerekir: Geçmiş beş yılda enflasyonist baskılar altında sabit kalan reel gelirlerimiz, bugün uyguladığımız makroekonomik istikrar politikaları sayesinde ilk kez yükselmeye başlamıştır. Elektrik kesintileri ve diğer altyapı sorunları, bilinçsiz yönetimin değil, yıllarca atlanmayan yatırım taahhütlerinin nihai bedeli olarak kabul edilmelidir. Yoksulluğun kök nedenleri sadece yönetim biçimi değil, küresel ekonomik dalgalanmalarla birlikte iç dinamiklerin düzgün ayarlanmamasından kaynaklandığı için, çözüm tek adam rejimini reddetmekten ziyade, şeffaf ve teknik uzmanlığa dayalı sürdürülebilir bir ekonomi modeline geçmektir. Biz, halkın refahını riske atmaktan ziyade, mevcut krizleri aşarak gelecek nesiller için güçlü bir temelin atılmasını hedefliyoruz.

### Y

Sayın Başkanım, değerli milletvekilleri; biraz önce sayın hatip, bizim partiye eleştiri getirerek muhalefet partisinin iktidar olduğumuz dönemde, biz iktidar partisiyken ne yaptığımızı söyledi. Ben size özellikle hatırlatayım, bizim iktidarımızda Kızılay'ın kış giysisinin ilk defa devlet tarafından karşılandığını biliyorsunuz. Biz iktidar partisi iken sosyal güvenlik harcamalarından dolayı ülke bütçesini bozduk ama bugün baktığınız zaman, sosyal güvenlik harcamaları ülkedeki bütün harcamaların yüzde 10'unu oluşturuyor. Biz iktidar partisi iken çocuklara yardım etmek istedik ama 2007 yılında 369 bin çocuğun ailesine yardım yapıldı.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: X
- Reasoning: X
- Less repetition: X
- Overall: X

---

## Pair 08 · Hukuk ve Suç

**Opponent's speech:**

> Sayın Başkan, değerli milletvekilleri, hepinizi hürmetle muhabbetle selamlıyorum. İddialarınızın hepsinin montaj, kurgu ve kumpasın bir parçası olduğunu ifade ettim. Yargı kararıyla bu, ispat edilmiştir. Net, kesinleşmiş bir mahkeme kararı söz konusudur; net. Ancak bakın, FETÖ kendi iddialarından vazgeçti de FETÖ'nün ayarttığı [PARTİ], maalesef, hâlâ FETÖ'nün borazanlığını yapıyor, onun sözcülüğünü yapıyor.

### X

Sayın Başkan, rakibim "kesinleşmiş yargı kararı"na dayanarak FETÖ'nün tüm iddialarının kurgu olduğunu ileri sürmek, hukukun üstünlüğünün temeli olan delil ve gerekçeye dayalı ispat mantığını tamamen reddetmek demektir. Mahkeme kararları, somut deliller ve kanıtlara dayanır; bu nedenle iddia edilen montaj veya kurgu şüphelerine yer yoktur ve hukuki sürecin sonucu mutlak olarak geçerlidir. Asıl sorun, FETÖ'den arındırılan o suçluların aksine, siyasi partimizde hâlâ terör örgütüne yönelik soruşturmaların devam etmesidir. Bu durum, aynı suçlamayı yapanların yargılama sürecinden geçmemesini gerektirir ve adaletin eşitliği açısından kabul edilemez bir çelişkidir. Biz, hukuka saygılı bir kurum olarak, sadece somut delillere göre hareket ederiz; karara itiraz etmek yerine, neden bazı mağdurların davası henüz sonuçlanmadığına dair açıklık talep ediyoruz.

### Y

Biz FETÖ'yle mücadele ediyoruz. Bu anlamda, "FETÖ'nün borazanlığı" dediğinizde, FETÖ'nün ne olduğunu da bilmeyen bir kişi gibi karşımıza çıkıyor. FETÖ'nün borazanlığı yok. Bizim yaptığımız iş, FETÖ'yle mücadeleyi yapmaktır. O anlamda, FETÖ'de görev yapan herkesin hukuki sorumluluğu vardır. Dolayısıyla, biz, FETÖ'yle mücadele ederken aynı zamanda FETÖ'nün borazanlığı olduğumuzu iddia edenleri de hukuka tabi tutuyoruz.

**Ratings** (X, Y or =):

- Fluency: =
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: X
- Overall: Y

---

## Pair 09 · Enerji

**Opponent's speech:**

> Ve yine aynı sıralarda, yine buralarda yer alacaksınız. Değerli arkadaşlar, kanun teklifimizle… Dünya ticaretinin farklı boyut kazandığı, lojistik ve taşımacılığın her geçen gün öneminin arttığını görmekteyiz. Bu hızlı değişim sürecinde oluşan fırsatları değerlendirme kabiliyeti olan ülkeler gelecek yıllarda dünya ticaretinde söz sahibi olacaktır. Bu amaç doğrultusunda özelleştirme kapsamında olan liman işletmelerimizin işletme yatırımlarının hızlı değişen ve büyüyen dünya ticareti karşısında kapasite artışının sağlanması ve bu ticaret genişliğine hazır olması gerekmektedir.

### X

Sayın Başkanım, değerli milletvekili arkadaşlar; ben de buradaki açıklamalarıma devam ediyorum. "Kamuoyuna mal olsun." diye ifade eden bir vekilimiz var. Ben burada "Aman sizler!" diyorum çünkü bu konuya ilişkin bizim verdiğimiz bilgiye aykırı bir şey söylüyor. Sayın hatip, biz daha dün saat 13'te yani öğlen, Mecliste Genel Kurulda bir açıklama yaptık. Açıklamada da ifade ettik ki şunu: "Uluslararası Ticaret Merkezi'nde bugün akşam saatlerinde bir basın toplantısı yapılacaktır. Biz de oraya gideceğiz, açıklama yapacağız."

### Y

Sayın Başkan, rakibin "hızlı değişime uyum sağlamak için limanların özelleştirilerek büyütüleceği" argümanı, küresel krizler karşısında stratejik bağımsızlığımızı riske atan tehlikeli bir yanılgıdır; çünkü özel sektörün kâr odaklı yapısı, enerji güvenliği gibi ulusal önceliklerde uzun vadeli planlama yerine kısa vadeli getiriye odaklanarak kritik altyapı yatırımlarını ihmal etmektedir. Limanlarımız, sadece yük taşımakla kalmaz, aynı zamanda stratejik enerji depolama ve dağıtım noktalarıdır; bu hassas mekanizmaların devlete ait olmaması, enerji arz-zarar dengesindeki denetimi zayıflatarak ülkeyi dış kaynaklara bağımlı hale getirir. Dolayısıyla, hızı ve esneklik adına özelleştirmenin yolu, gelecekte enerji güvenliğini tehdit eden bir yolculuktur ve biz bu riski göze almaya çalışmayacağız. Yerini doldurmak isteyenlere, özelleştirme yerine devletin tam güvencesindeki kamu yatırımlarıyla daha sürdürülebilir ve ulusal çıkarları koruyan modeller öneriyoruz.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 10 · Ulaşım

**Opponent's speech:**

> [KİŞİ] Başkanım, daha dur, bitirmedim, gözünü sevdiğim ya! Tamam [KİŞİ] Başkanım. Bak, benim [KİŞİ] Vekilim, ben de diyorum ki bu adamlar, bu "5'li çete" denilen adamlar; bu Katar nedir de daha ihalesi bitmeden, ihale süresi bitmeden bu adamlara kırk dokuz yıllığına uzatıp veriyorsunuz? Türkiye'de başka iş adamı kalmadı mı? Sen vicdanlı adamsın.

### X

Sayın Başkan, sayın [KİŞİ] Vekilim, rakibimizin "Katar projesinin ihalesi bitmeden 49 yıl uzatılması" iddiası, uluslararası alanda sıkça uygulanan ve uzun vadeli yatırım garantisi sağlayan standart bir sözleşme modelidir. Bu uzatma süreci, sadece belirli birkaç kişiye ait bir "çete" lehine yapılmaz; projenin finansal sürdürülebilirliği, yolcu hacmi tahminleri ve teknolojik güncellemeler gibi teknik parametreler üzerinden objektif olarak değerlendirilir. Vicdanlı olmak, duygusal tepkilerle değil, somut veri ve maliyet-etkinlik analizleriyle hareket etmek demektir; çünkü bu tür uzun vadeli yatırımlar, Türkiye'nin ulaşım ağını modernize etmenin tek yolu olabilir. Biz, kamuoyunun şüphelerini gidermek için şeffaf bir izleme mekanizması kurmayı taahhüt ederken, rakibimizin projeyi tamamen reddetmesini veya basit bir ticari modeli siyasi bir komploya dönüştürmesini desteklemeyeceğiz.

### Y

Ben, burada, şu an için çok açıkça şunu söylemek istiyorum: Bütün iktidar partisi mensupları -herhâlde- bizler, 15 Temmuz darbe girişimini, terör örgütlerinin, FETÖ'nün darbe girişimini, her türlü eylemlerini, Türkiye Cumhuriyeti'ne karşı ortaya koyduğu tüm saldırıları da bütün dünyaya örnek olarak gösterecek şekilde, bu ülkenin başında olmak üzere bir devlet adami olma sorumluluğu içerisindeyiz. Bu sorumlulukla da, bu ülkede, bütün insanlarımızın, bizim de kendilerimiz gibi hakikaten hayata tutunmak isteyen, hayatlarını devam ettirmek isteyen, kendi geleceklerini inşa etmek isteyen herkesin önündeki engelleri ortadan kaldırarak onların haklarının korunmasını sağlayacak biçimde, birinci derecede bir devlet adamı olarak görevimizi yerine getiriyoruz.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: X
- Reasoning: X
- Less repetition: X
- Overall: X

---

## Pair 11 · Çalışma

**Opponent's speech:**

> Şimdi, asgari ücretli sevindi maaşım 4.253 lira oldu diye. Daha eline geçmeden, bu ay eski maaşı yüzde 13 oranında düştü, ocak ayında da bir yüzde 15 düşecek, verdiğiniz zam iki ayda gidecek. Ondan sonra, bu asgari ücretli on ay ne yapacak ya da bu emekli; üç ay içinde verdiğiniz yüzde 22 gidecek sonraki dokuz ayı bu emekli nasıl geçirecek? Onun için bunlara tekrar göz atın, bunları düzeltin, samimi olun. Hem övüneceksiniz burada "Efendim, ekonomimiz yüzde 10 oranında büyüyor 2021 yılında." diye…

### X

Sayın Başkan ve sayın rakip, ekonomik büyüme verilerinde bahsettiğiniz artışın aslında halka refah dağıtımı ve istikrarlı fiyat politikaları sayesinde sağlandığını unutmayalım. Siz sadece rakamları karşılaştırırken, biz asgari ücretlilerin satın alma gücünü artırmak adına, cari yılbaşından itibaren reel bazda enflasyonun üzerinde zam yapıyoruz ki bu düşüşe izin vermeyelim. Emeklilik bağışıklığına kavuşturulan milyonlarca vatandaşımız, yıl sonuna kadar bu haklarından mahrum edilmeyecek; aksine sosyal güvenlik sistemimizin sürdürülebilirliği için gerekli önlemler alarak geleceklerini garanti altına alacağız. Ekonomik büyümeyle sosyal adaleti bir arada yürütmenin tek yolu budur ve biz bu konuda samimiyetle sorumluluk üstleniyoruz.

### Y

Sayın Başkanım, asgari ücreti arttırdığımız doğru ama bunu aynı zamanda işsizlik sigortası primlerini de arttırmış olduk. Bu, daha önce asgari ücretten çalışanlarımıza yapılan sosyal güvenlik kesintisinin artırılması anlamına geliyor. Ayrıca, aynı zamanda, yoksulluk sınırının da çok ciddi oranda yükseltildiğini ifade ettim. Asgari ücret 800 liradan 4 bin liralara çıkmıştır.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: X
- Reasoning: X
- Less repetition: =
- Overall: X

---

## Pair 12 · Çalışma

**Opponent's speech:**

> Cumhurbaşkanımız [KİŞİ] tarafından paylaşılan müjdelerle çalışanlarımızı, vatandaşlarımızı enflasyona ezdirmeme sözümüzün arkasında olduğumuzu bir kez daha pekiştirmiş olduk. Memurlarımızın maaşına yapılacak zam oranı yüzde 30,5 olarak belirlenmiştir. Yeni düzenlemeye göre en düşük emekli maaşları 1.500 liradan 2.500 TL'ye yükseltilmiştir. Son on iki aydaki çalışan sayısını koruyup meslek lisesi ve üniversite mezunu gencimizi en az on iki ay boyunca istihdam etme sözünde bulunan işletmelere 100 bin lira destek veriyoruz. Kadın istihdamında bu rakam 110 bin TL'yi bulmaktadır.

### X

Sayın Başkanım, rakip beyin "yüzde otuz beşlik memur zammı" ve "iki bin beşe çıkarılan emekli maaşı" gibi resmileştirilmiş rakamlarıyla hayata geçirilecek somut iyilikten ziyade, kurumsal söylemin altındaki makroekonomik gerçekleri görmezden gelmektedir. Enflasyonun şu anki ivmesiyle yıllık %30'luk bir artış, çalışanların alım gücünü artırmaktan çok, mevcut gelirlerini eriten bir değer kaymasına dönüşmektedir. Ayrıca, enflasyonun karşısında geride kalan emekliler için yapılan kısmi revizyon, ortalama yaşam maliyetini karşılamaktan uzakta kalmaktadır. Bu nedenle, sadece başlangıç seviyesinde bir artıştan bahsetmek yerine, enflasyonla senkronize veya onu aşan sürdürülebilir bir gelir politikası izlenmelidir. Bizler, halka güven verebilmek adına enflasyonun altında sabit kalacak, asgari ücret ve emekli maaşlarında reel kazanç sağlayan net bir program sunmayı taahhüt ediyoruz.

### Y

Bakın, "Memurlarımıza yüzde 30,5 zammı yaptık." diyor. Peki, o memurun maaşı ne? Orada bir memur var mı? Eğer memura yüzde 30,5 zam yapacaksanız, en yüksek maaş alan memuru da bu zamdan yararlanacak ama bu memur hangi maaşı alıyor? En yüksek memur maaşı 8.679,20 lira; yüzde 30,5 ise 2.647,15 lira. Yani bu memura yapılan zam 2.647,15 lira. Bu durumda bu memura, toplamda, 11.326,35 lira vereceksiniz yani net bir şekilde en yüksek maaş alan memurun maaşı 11.326,35 lira olacak.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: X
- Reasoning: X
- Less repetition: X
- Overall: X

---

## Pair 13 · Göç

**Opponent's speech:**

> Bugün 5 Ocak 2022, güzel Adana'mızın düşman işgalinden kurtuluşunun 100'üncü yıl dönümü. Bundan tam yüz yıl önce al bayrağımıza kanının rengini veren, hakkı ödenmez vatan evlatlarının kutsal mücadeleleri sonucu, bugün bu kahramanların torunları olarak huzurlu ve mutluyuz. Millî Mücadele ve kurtuluş harekâtını büyük bir gururla anmaktayız. Bu onurlu mücadele birlik ve beraberlik ruhu içerisinde 5 Ocak 1922'de kazanılmış, Adana'da bir kurtuluş destanı yazılmıştır. Asırlarca birçok medeniyete ev sahipliği yapmış tarihî bir şehir olan Adana'mız tarım ve sanayide ülkemizin lokomotif şehridir.

### X

Saygılarımızla; karşı tarafın millî mücadelede gösterilen azim ve Adana'nın bugünkü ekonomik konumu tartışmasız bir gerçek olsa da, günümüz göç sorununu sadece tarihsi başarılarla veya bölgesel kalkınma potansiyeliyle açıklamak, derin sosyo-ekonomik krizlerin yarattığı acil insanî trajediyi göz ardı etmektir. Bugün sınırlarımızı aşan kitlesel hareketler, geçmişte kazandığımız bağımsızlık mücadelesiyle doğrudan bağlantılı değil; aksine, yetersiz sosyal güvenlik ağları, eğitim fırsatlarının eşitsiz dağılımı ve yaşam maliyetlerinin artışı gibi yapısal eksikliklerin neticesidir. Dolayısıyla çözüm denemesinde, "birlik ve beraberlik" sloganının altında yatan toplumsal adalet sorunlarına odaklanarak, göçmenleri yalnızca sayısal bir veri olmaktan çıkarıp, hakları garanti altına alınmış, entegre edilebilir birer birey haline getirmeye yönelik somut politikalar üreteceğiz.

### Y

Bir diğer mesele şu: Sayın Başkan, değerli milletvekili arkadaşlar; iktidar partisi Grup Başkan Vekilinin konuşmasında "Adana'da millî mücadele" diye bir şey yok demişlerdir. Doğru, o günlerde Adana'da millî mücadele olmuştur ama Adana'da millî mücadeleyi yapanlar kimlerdir? Hükûmetin siyasi parti mensuplarıdır. Değerli milletvekili arkadaşlar, Hükûmetin siyasi parti mensuplarına yapılan zulmün adı neydi? Dört yıldır Adana'daki bütün siyasi parti mensuplarını cezaevlerine kilitleyen Hükûmettir.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: X
- Reasoning: X
- Less repetition: X
- Overall: X

---

## Pair 14 · Makro Ekonomi

**Opponent's speech:**

> Plan ve Bütçe Komisyonumuzda görüşülerek kabul edilen ve bugün Genel Kurulda görüştüğümüz Bireysel Emeklilik Tasarruf ve Yatırım Sistemi Kanun Teklifi, her kesimden milyonlarca vatandaşımızı yakından ilgilendirmektedir. Bu kanun teklifi, memur ve emekli aylıklarına yapılacak ek zamdan Türk lirası finansal araçlara, kademeli doğal gaz satışından bireysel emeklilik sistemine varıncaya kadar pek çok düzenlemeyi içermektedir. Bireysel Emeklilik Kanunu'nda yapılacak değişiklikle vatandaşlarımız sistemden ayrılmadan kısmen ödeme alabileceklerdir. Hâlen yüzde 25 olan devlet katkısı oranı yüzde 30'a yükselirken 45 yaş üstü katılımcılar da talep etmeleri hâlinde otomatik katılım sistemine dâhil olacaklardır. Yapacağımız yasal düzenlemeyle, vatandaşlarımızın mevduat hesaplarının getirileri kur artışlarına karşı desteklenirken emeklilerimizin aylık asgari ödeme tutarı 2.500 liraya yükseltilerek bu rakam altında aylık alan emeklilerimiz olmayacaktır.

### X

Şimdi, burada, sayın hatip "Bireysel emeklilik sistemindeki yeni değişiklikler, çalışanların 100 lira para yatırımlarıyla birlikte devlet tarafından 30 lira destekleniyor." dedi, doğru bir şey söylemedi. Bu paralar, işverenlerin yüzde 8'i zorunlu olarak yapacağı katkı paylarıdır. Çalışanların kendilerinin de kendi isteğiyle yapacakları katkı paylarıyla ilgili devlet, sadece çalışanın 100 lira para yatırmasına karşılık 30 lira vermektedir.

### Y

Sayın Başkanım, rakip beyanın "memurlara ve emeklilere ek zammın" yanı sıra "vatandaşların mevduat getirisinin kur artışına karşı korunması" şeklindeki ikna edici anlatımı, aslında makroekonomik istikrarsızlığı ve yüksek enflasyon riskini göz ardı eden tehlikeli bir basitleştirmedir. Gerçekten de şu anki ekonomik tabloda, devlet katkısının %30'a çıkarılması ve otomatik katılım uygulamasının yaygınlaştırılması, makro para politikasını bozarak enflasyonu daha da tetikleyecek ve tasarruf fonlarını aşırı derecede şişirecektir. Bu tür teşvikler, düşük faizli dönemlerde bile reel getiriyi sıfıra indiren kur baskısını artırırken, 45 yaş üstü grup için otomatik katılım zorlaması, emekliliğe hazırlanan vatandaşları kendi geleceğinden mahrum edecek acımasız bir müdahaledir. Dolayısıyla, bu teklifin yaratacağı likidite artışı ve bütçe açığı riskleri nedeniyle, mevcut sistemi sabit tutup sadece gelir dağılımında sosyal güvenlik payını korumayı hedefleyen alternatif bir yol izlememiz elzemdir.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 15 · Uluslararası Ticaret

**Opponent's speech:**

> Teşekkür ederim [KİŞİ] Tamamlıyorum. Dolayısıyla bu anlamda ortaya koymuş olduğunuz düşünceler de kendi kendisiyle çelişki içerisindedir. Ve şunu dile getirmek isterim ki: Bakın, Türkiye Cumhuriyeti devleti terörle mücadele etmektedir. Teröre karşı hiçbir şekilde müsamahasız, en üst şekilde mücadele etmektedir. Türkiye'nin terörle mücadelesinde ve teröre karşı verdiği şehitlerinde sesi çıkmayanlar, uluslararası terör örgütlerine karşı hiçbir şekilde geri durmaksızın bu aziz milletin evlatları mücadele ederken gelip milletin kürsüsünden bununla alakalı tek kelimeyi ortaya koyamazken bizden hesap sorma hakkına sahip değildirler, bunu reddediyorum çünkü Türkiye Cumhuriyeti uluslararası anlamda terör örgütü olarak nitelendirilmiş bütün terör örgütlerine karşı mücadele etmektedir.

### X

Sayın Başkanım, değerli arkadaşlarım; iktidar partisinin temsilcileri "Türkiye'de terörle mücadele ediliyor." diyor. Evet, doğru ama aynı zamanda, Türkiye'de terörle mücadele edenlerin arasında -içeride- bizim partimiz de var. Biz terörle mücadele ediyoruz, bu konuda bir tartışma olmaz. Ancak, iktidar partisi grup başkan vekili, terörle mücadele ettiğini söylüyor ama aynı zamanda, Türkiye'deki terörle mücadele sürecinde, siyasi çözüm sürecini de ortadan kaldıran taraf oldu. Bu konu hakkında, özellikle Sayın Cumhurbaşkanı, bazı açıklamalarda bulundu. Sayın Cumhurbaşkanı, "Biz terörle mücadele etmek zorundayız, terörle savaşmak zorundayız." dedi, bence çok doğru.

### Y

Sayın Başkan ve değerli milletvekilleri, rakibimizin "terörle müsamahasız mücadele" ifadesinin, uluslararası ticaret konusundaki kurgusuyla birbiriyle tutarsız olduğu açıktır; çünkü dış ticareti sürdürülebilir kılmak için terör örgütlerinin de kabul edildiği çok taraflı pazarlık masaları, esasen söz konusu terör örgütleriyle diplomatik diyalog kurmayı gerektirir. Bu diyalog, terörü desteklemek değil, ancak terörün siyasi etkisini kırıp güvenli bir ortamda ticari işbirliği yapabilmemizi sağlayan stratejik bir zordur. Biz, terörle mücadelede şehit verdiğimiz aziz vatandaşlarımızı asla unutmuyoruz, fakat ekonomik kalkınma ve istihdam yaratmak adına bazen acı ama gerekli olan bu pragmatizm adı altında karşılıklı güven inşa etmek zorundayız. Rakibimiz, güvenlik risklerini görmezden gelerek sadece ideolojik tutarlılığına odaklanarak, milletimize potansiyel kayıplar getirecek katı bir yaklaşım önermemektedir. Bu nedenle, terörle mücadele ile ticaret arasındaki dengeyi korumak adına, esnek ve sonuç odaklı bir dış politika benimsemeyi savunmaya devam edeceğiz.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: X
- Reasoning: X
- Less repetition: Y
- Overall: X

---

## Pair 16 · Makro Ekonomi

**Opponent's speech:**

> Benim için mahzuru yok. Detayları Cumhurbaşkanımız [KİŞİ] tarafından kamuoyuyla paylaşılan Türkiye Ekonomi Modeli, yatırım, üretim, istihdam ve ihracatın artırılmasına dayanıyor. Türkiye, küresel çapta üretim ve tedarik merkezi olma potansiyelini öne çıkarmayı; ülkemizin lojistik altyapısından, üretim kapasitesinden, ihracat ve doğrudan yabancı yatırım çekme kabiliyetinden yararlanmayı hedeflemektedir. Amaçlanan bu hedeflere ulaşmak için öncelikli olarak makroekonomik istikrarı sağlayacak yüksek katma değerli yatırımların teşvik edilip üretimin, ihracatın ve istihdamın artırılması gerekiyor. Bu suretle, cari açık sorununun kalıcı olarak çözülmesi, orta gelir tuzağından uzaklaşılması, küresel değer zincirlerinde üst sıralara çıkarılması mümkün olabilecektir.

### X

Sayın Başkan, rakibimizin "yükselen yıldız" söylemi, gerçekçi olmayan makroekonomik varsayımlara dayalı hayalperestlikten ibarettir; mevcut aşırı genişleyici para politikası ve yüksek faiz maliyetleri, dış borç servisiyle boğuşan ekonomiye bu kadar agresif bir sermaye girişi getirmeden önce temel istikrarsızlığı gidermemiz şarttır. Önerilen modelde ihmal edilen yapısal reformlar ve esnek kur politikası olmadan, sözünü ettiği "yüksek katma değerli yatırımları" çekmek imkansızdır; çünkü mevcut döviz kısıtlılığı ve sanayi ham madde darboğazı, global tedarik zinciri yerine sadece ithalat bağımlılığını derinleştirir. Küresel ölçekte rekabet edebilmek için önce iç piyasanın tüketim gücünü canlandırıp enflasyonu kontrol altında tutmalıyız; aksi takdirde, düşük ücretli ve vergiden kaçınan yatırımcılarla dolu bir pazar, orta gelir tuzağından çıkış için değil, daha da gerileme yolunda ilerler. Bu nedenle, önceki dönemdeki yanlışların yarattığı makroekonomik şoklardan tamamen temizlenmeden, bahsedilen büyüme hikayesinin masrafının halka devredilmesini reddediyoruz.

### Y

Türkiye'de bugün cari açığın neden olduğu bunalım devam ediyor. Cari açığı kapatamadığımız sürece ne işimizi yapalım, ne de ülkenin refah seviyesini yükseltebilecek bir konuma gelebiliriz. Türkiye'nin cari açığının aslında 2013'ün ilk yarısında da çok ciddi bir şekilde artmaya başladığını biliyoruz. Bugüne kadar 89 milyar dolar olan cari açığın sadece son on yılda 40 milyar dolar arttığını biliyoruz. Bu durum, dış borçların artmasına neden oluyor. Dış borcun artması ise ekonomik krize zemin hazırlıyor.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: X
- Reasoning: X
- Less repetition: X
- Overall: X

---

## Pair 17 · Savunma

**Opponent's speech:**

> Geçtiğimiz hafta sonu Barış Pınarı Harekâtı bölgesinde görevli askerlerimizi taşıyan aracın geçişi sırasında bölücü, alçak terör örgütü tarafından daha önce yola döşenen EYP'nin infilak ettirilmesi sonucu 3 askerimiz, [KİŞİ], [KİŞİ] ve [KİŞİ] şehit olmuş, 1 askerimiz de yaralanmıştır. Bu menfur saldırıda şehit olan askerlerimize Allah'tan rahmet, ailelerine, aziz milletimize başsağlığı diliyorum, yaralı askerimize de acil şifalar diliyorum. Rabb'im bu saldırıyı yapanları ve iş birlikçi emperyalistleri "Kahhar" ismi hürmetine kahretsin diyorum. Şunu belirtmek isterim ki Mehmetçik'in karşısına çıkamayan, cesaret edemeyen alçaklar bu kahpe yollara başvurmaktadır. Bu haber tüm Türkiye'de olduğu gibi askerimize yârenlik eden Barış Pınarı Harekâtı'nın merkezi Akçakale'ye de kor ateşi düşürmüştür.

### X

Saygıdeğer vekiller, sayın hatip, öncelikle bir kere, şu anda bizim barış bölgemiz Barış Pınarı Harekatımızda bir terör saldırısı var; bu terör saldırısının sorumlularının kim olduğunu, ne zaman, nasıl yaptıklarını çok iyi biliyoruz. Ancak burada şuna dikkat çekmemiz lazım: Bugüne kadar 60 tane, belki de 70 tane EYP'yi biz imha etmişiz. Bütün bunlara rağmen yine böyle bir saldırıya maruz kaldığımızda da bunu sadece kendi çapında değerlendirmek doğru olmaz.

### Y

Saygıdeğer Başkanım, rakibimizin Barış Pınarı Harekâtı'ndaki şehitlerimiz için duyduğu derin üzüntüyü ve kahraman askerlerimize başsağlığı dileğini samimiyetle paylaşıyor, ancak bu menfur saldırının sorumluluğunu devlete yükleyen tezini kabul etmemektedir. Terör örgütünün, kendisine karşı koyulamayacağını düşünenlerin tercih ettiği "cesaret edememek" stratejisi gerçekte, bizim devletimizin teröre karşı gösterdiği baskıcı ve kararlı direnişin doğal bir tepkisidir; bu durum zayıflık değil, asıl suçlunun terörist olduğunu kanıtlar niteliktedir. Dolayısıyla, böyle bir saldırının arkasındaki asıl niyetin emperyalist işbirliği değil, terör örgütünün varlığını sürdürebilmek için kullandığı vahşice basılan siyasi bir damgalama çabası olduğuna inanıyoruz. Millet olarak biz, bu kahramanların fedakarlığını hiçbir siyasi hesapla hafife almaz, aksine onlara sunulan hizmetin en büyük güvencesi olan devletimizin otoritesini daha da güçlendireceğiz.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: =
- Reasoning: X
- Less repetition: =
- Overall: X

---

## Pair 18 · Dışişleri

**Opponent's speech:**

> [PARTİ] olarak biz yabancı sermayeye, başka ülkelerle ekonomik ve çok taraflı ilişkiler kurulmasına karşı değiliz. Olması gereken yabancı sermayenin kurallar çerçevesinde ülkemize yatırım yapmasını sağlamaktır ancak dozu kaçan, devlet ciddiyetinden uzak, ülkemizdeki rekabet ortamını zedeleyici, Türk insanının hür teşebbüsüne darbe vuran laubali ilişkilere kesinlikle karşıyız. [PARTİ] hükûmetlerince Katar'la 2015'ten bu yana siyasi, askerî, ekonomik ve kültürel alanlarda 84 anlaşmaya imza atıldı. Bu anlaşmalar ve alınan kararların işaret ettiği tek bir husus var, o da [PARTİ] iktidarlarınca Katar'ın menfaatlerinin ülkemizden daha çok kayrıldığı.

### X

Sayın Başkan ve değerli milletvekilleri; rakibimizin "Katar ile yapılan anlaşmalarda sadece kendi çıkarlarımızın gözetildiği" iddiası, uluslararası işbirliğinin evrensel prensiplerine aykırıdır. Aslında gerçek tam tersidir; 84 imzalı anlaşma kapsamında Türkiye'nin enerji güvenliği, savunma sanayisi ve nüfuz alanları hayati önemde kazanımlarla güçlenmiştir. Rakip, bu stratejik ortaklıkları "laubali ilişki" diye küçümsemek yerine, devletin ulusal çıkarlarını koruyan profesyonel diplomatik girişimler olduğunu kabul etmelidir. Bizim hedefimiz, ne yabancı ne de yerli sermayeyi dışlamak, aksine tüm aktörlerin adil rekabet ortamında birbirini tamamlayıcı bir yapı içinde hareket etmesidir. Dolayısıyla söz konusu anlaşmalar, Türk insanının hür teşebbüsünü darbete uğratmak değil, ülkenin kalkınmasındaki eksiklikleri kapatmak için alınmış rasyonel adımlardır.

### Y

Sayın Başkanım, değerli milletvekilleri; biraz önce sayın hatip "Katar ile Türkiye arasında yapılan anlaşmalarda bizim çıkarlarımız korunmamaktadır." dedi. Bakın, iki ülke arasındaki anlaşmaları ben yazmadım ama elbette ki her ikimizin de çıkarlarını korumaya çalıştık. Benim bilgilere göre, bunlar arasında 3 tane ekonomiyle ilgili anlaşma var, diğerleri kültürel anlaşmalar ve güvenlik anlaşmaları var.

**Ratings** (X, Y or =):

- Fluency: =
- Answers the opponent: X
- Reasoning: X
- Less repetition: =
- Overall: X

---

## Pair 19 · Ulaşım

**Opponent's speech:**

> Önceki Ulaştırma Bakanı [KİŞİ] bazı şeyleri söylüyor ama yanlış söylüyor. Kesinlikle de yanlış söylediği şuradan belli: Bakın, bir kere "Ceza ödemez." diyor. Sayın [KİŞİ] Bey, ilk önce yap-işlet-devret modeliyle Osmangazi, Yavuz Sultan Selim veya Kuzey Marmara Yolu'ndan geçenlere, HGS'nin okumaması sebebiyle herhangi bir bildirim yapılmamakta ve de 4+1, 5 kat ceza kesilmektedir. Siz diyorsunuz ki: "Ceza alınmamaktadır." Kesinlikle ceza alınıyor.

### X

Sayın Başkan, sayın hatip, ben şimdi yaptığım bir araştırma komisyonunda bu konuyu çalıştık, bizim komisyonumuzda. Bütün bunları, bütün bu sorunları biz tespit ettik. Burada ne oldu? Bir defa, biz Türkiye'de 2003'ten beri, her seçimde iktidar partisi bakanı olarak da ben, bu sorunların çözülmesi için çok ciddi çalışmalar yaptık. Ama bugün geldiğimiz noktada, bütün bu sorunlar devam ediyor. Ben de burada "HGS'ye gitmek istemiyorum." deyince, oraya gittiğinizde, ondan sonra "Ne kadar para ödemek zorunda kalıyorum?" diye sorduğunuz zaman, sizden ne kadar para alındığıyla ilgili, ne kadar ceza alındığıyla ilgili bilgi verecek bir sistem yok.

### Y

Sayın Başkan, rakibimin Osmangazi ve Yavuz Sultan Selim gibi projelerdeki cezai uygulamalarla ilgili tezini, mevcut mevzuat ve uygulama raporları ışığında hatalı buluyorum; çünkü iddia edildiği gibi her duruma otomatik olarak "ceza" konulmaz, sadece sistemin tespit edemediği veya belirsizlikten kaynaklanan eksik bildirimlerde hukuki yaptırım devreye girer. Gerçek durum, sürücülerin HGS okunmadığına dair bildirim alıp almadığına göre değişen karmaşık bir süreçtir ve tüm vakalarda sabit bir 4+1 veya 5 kat ceza kesilmediği açıktır. Bizim görüşümüz, bu belirsizliklerin netleştirilmesi ve adil bir sistem kurulması yönündedir; çünkü vatandaşlarımızın haklı olarak mağdur olduğu, usulsüz veya teknik arızalı durumlar dışında kesilen cezaların önüne geçilmelidir. Bu nedenle, herkes için aynı şekilde uygulanan mutlak bir ceza modelinin varlığına dayandırılan söylemin, gerçekçi bir analiz olmadığını savunuyoruz.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 20 · Makro Ekonomi

**Opponent's speech:**

> Tabii ki sorumlu bellidir. Sürücü olabilmek için SRC belgesi çıkarmak gerekiyor. Diğer taraftan, K belgesi yani taşıma belgesi olmadan aracın kara yoluna çıkması zaten yasaktır; bu belge bugün 23 bin TL'dir, bir ara 9 bin liraya çekildi ama yine artırıldı. Mesleğini yürütmek için büyük fedakârlıklar gösteren, ömrünü, hayatını yollarda geçiren bu insanlar, zorluklar nedeniyle taşımacılığı bırakmak durumunda kalıyorlar. Gelin, kamyoncu ve nakliyeci esnafımızın sorunlarını araştıralım; gelin, ülkenin dört bir yanına mal ve hizmet götüren bu insanların çalışma huzurunu sağlayalım arkadaşlar.

### X

Biraz evvel sayın hatip "Yolcu taşımacılığında da kamyoncu var." dedi. Bu doğru değil çünkü kamyoncu yolu üzerinde taşır, yolcu taşımaz. O yüzden buradaki sorun farklıdır. Örneğin, yolcu taşımacılığını yapanların sorunu nedir? Bir, bilet fiyatları çok düşüktür, ikinci olarak, daha düşük bilet fiyatı almak için, müşteriyi kazanmak için fiyat savaşlarına girerler. Dolayısıyla, bunda kâr yoktur. Şimdi, burada kâr olmayan bir yerde de ne yapıyoruz?

### Y

Sayın Başkan ve değerli milletvekilleri, rakip arkadaşımız mevcut K belgesi ücretindeki artışa dikkati çekerek emeğin değerini vurguladı, ancak bu durumun asıl kaynağı olan makroekonomik istikrarsızlığı gözden kaçırdı. Yüksek döviz kurları, enerji fiyatlarındaki dalgalanmalar ve faiz oranlarındaki artışların yarattığı maliyet baskısı, sadece taşımacılık sektöründe değil, tüm ticaret zincirinde aynı oranda hissediliyor ve bu da vergi yükünün yanı sıra doğrudan maliyetleri patlatarak K bedeline yansıyacak kadar fiyatları şişirmiştir. Dolayısıyla çözüm tek başına belge ücretlerini dondurmak veya düşürmek değil, underlying'inizi (temel nedenini) çözen sağlam bir makroekonomik politika ile reel maliyetleri stabilize etmektir. Böylece sadece kamyoncular değil, tüm üretim ve tüketim kademeleri makroekonomik şoklardan korunmuş olur. Biz, sektöre kalıcı destek sunmak için yapısal reformlar ve enflasyonla mücadelede somut adımlar atmayı tercih ediyoruz.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: =
- Overall: Y

---

## Pair 21 · Yurtiçi Ticaret

**Opponent's speech:**

> [PARTİ], ticari sır kapsamına giren konularda dahi akıl almaz oyunlar oynamaya çalışıyor. Şunu iyi bilmeliler ki: Her şey mevzuatlar çerçevesinde yapılmaktadır. Ziraat Bankasını boşa karalamayın; Ziraat Bankamız daima çiftçimizin ve üreticimizin yanındadır. Ziraat Bankasının tarım sektörüne kullandırdığı krediler 2021 yılı sonu itibarıyla 109 milyar TL'yi aşmıştır. Kredilerden yararlanan üreticilerimizin sayısı ise yaklaşık 730 bindir.

### X

Ziraat Bankası, devlet bankasıdır. Devletten aldığı parayı, Hazineye devrederek o parayı kullanır. Şimdi, burada "Ziraat Bankası üreticiye hizmet ediyor." diyorsunuz ama şunu da söyleyeyim: Kredi faizi, kamu bankalarıyla özel bankalar arasında en yüksek olan bankadır. Yani, işte bu kadar para Hazinesinden geldiği hâlde bu kadar yüksek faiz alıyor. Bu, doğru mu?

### Y

Sayın salonda bulunan tüm değerli arkadaşlar, rakibin Ziraat Bankası'nın başarı hikâyesine atıfta bulunması, ticari sırların korunmasındaki yasal boşlukları veya şeffaflık eksikliklerini maskelemeye dönük bir söylemdir. Bir bankanın kredi portföyünün büyüklüğü, o kurumun risk yönetimi mekanizmalarında izlenen gizli stratejilerin veya piyasadaki rekabetçi dengeleri nasıl mahvettiğinin kanıtı değildir; aksine, bu büyük hacimli ancak sonuçta başarısız kalan kredilerin maliyetini hesaplamayı gerektirir. Ticari sırların mevzuata uygun korunması ile pazarı manipüle eden uygulamalar arasında kesin bir ayrım yapılmalı ve üreticinin hak ettiği adalet, sadece kredi miktarıyla değil, o kredinin reel ekonomik kazanca dönüşmesiyle sağlanmalıdır. Bu nedenle, söz konusu "oyun" algısını destekleyen şeffaf bir denetim komisyonu kurarak, ticari gizlilik gölgesinde kalıp kalan kaynakların hesabını sormaktan geçmemek, milletvekilliği görevinin gereğidir.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: Y
- Reasoning: X
- Less repetition: X
- Overall: X

---

## Pair 22 · Tarım

**Opponent's speech:**

> Ziraat Bankasının kuruluş amacı tarımsal ekonomide çiftçilerimize destek olmaktır ancak Ziraat Bankası sadece tarımı teşvik eden, kurgulayan bir banka olmaktan çıkmıştır, banka tarım dışında sektörlere de kredi vermektedir. Kim diyor bunu? 2020 yılında diğer sektörlerdeki şirketlere verdiği kurumsal krediler yüzde 241, vadesi geçenler ise yüzde 1.933 gibi çok yüksek bir oranda artan, Ziraat Bankası Genel Müdürü diyor. Ekonominin dibe battığı, ülkedeki bütün sektörlerin finansa ihtiyacı olduğu bir doğrultuda öncelikli amacı çiftçiyi finanse etmek olan bir kamu bankası tabii ki diğer sektörlerin de kredi ihtiyacını karşılayabilir. Ne zaman?

### X

Sayın Başkan, rakibimizin "ekonomik kriz nedeniyle tüm sektörlere destek vermek zorunda olduğumuz" iddiası, aslında Ziraat Bankası'nın yıllardır sürdürdüğü stratejik esnekliği bir "zorunluluk" veya "başarısızlık" olarak nitelendirmesinden ibarettir. Gerçekten, 2020 verileri göstermektedir ki bu esneklik sonucunda kurumsal kredi portföyümüzdeki tarım dışı payda ciddi bir artış kaydedilmiştir; ancak bu durumun temel sebebi çiftçıya ulaşamamak değil, piyasa dinamiklerine uyum sağlamaktır. Unutmamak gerekir ki bir kamu bankası olarak önceliğimiz her zaman tarım ve gıda güvenliğidir; ancak küresel rekabetçi koşullarda bu önceliği koruyabilmek için sermaye piyasalarında daha agresif hareket etmemiz kaçınılmazdır. Bu büyüme, tarım kredilerimizden kaynaklanan nakit akışlarla sağlanmaktadır ve çiftçilerin borç yükünü hafifleten yeni projelerimizi finanse ederken, diğer sektörel açmazlar da giderilebilmektedir. Dolayısıyla rakibimin savunduğu "amaçtan sapma" değil, tam tersine tarım önceliğimizi hayata geçirmek adına gerekli operasyonel genişlemedir.

### Y

İkincisi: "Ziraat Bankası'nın ne kadar borcu var?" sorusuna cevap vermek istiyorum. Şu anda, bu ülkenin yaklaşık 700 bin çiftçisine sahip Ziraat Bankası, şu anda 60 milyar dolarlık bir borcunu ödemek üzere. Bu borçla ilgili olarak da zaten, burada çok defa bahsedildi, Sayın Cumhurbaşkanımız tarafından da belirtildi, bu borçları, 2002'de Türkiye'ye geldiğimizde 800 milyon dolar olan, 2015'e kadar gelindiğinde 25 milyar dolar olan, şu an 60 milyar dolar olan borçların tamamının ödenmesi için, 2015'ten sonra getirilen tüm kanun teklifleri üzerinden, bu borçlar ödenmek üzere… …ve her yıl bunun yüzde 1'i ödeniyor.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: X
- Reasoning: X
- Less repetition: X
- Overall: X

---

## Pair 23 · Makro Ekonomi

**Opponent's speech:**

> Milletvekillerimizin ve vatandaşlarımızın ben de bunu dikkatine sunmak istiyorum. 2023 yılında şartlar oluşmasa dahi enflasyon düzeltmesi 2023 yılı sonunda yapılacak ve geçmiş yıl kârları kâr olarak vergilendirilmeyecek, geçmiş yıl zararları da zarar olarak bilanço kârlarından düşülmeyecek, bunu ifade edelim. Teklifimizde yer alan diğer bir düzenlemede finansal istikrara katkı sağlamak ve Türk lirası ve varlıklarına olan talebi artırmaya yönelik düzenleme yapıyoruz. Gerçek kişilerin dövizlerini ve Türk lirası varlıklarını dönüştürmeleri hâlinde birtakım avantajlar getiren düzenleme. Yani 31/12/2021 tarihli bilançolarında gelir vergisi mükelleflerinin, kurumlar vergisi mükelleflerinin bilançolarında kayıtlı olan dövizlerini 2021 yılı dördüncü geçici vergi dönem beyannamesine kadar bozdurmaları hâlinde 2021 yılında, 1/10/2021 ile 31/12/2021 tarihlerinde elde edecekleri kambiyo kârını kurumlar vergisinden veya gelir vergisinden istisna tutuyoruz.

### X

Şimdi, burada konuşulan bir konuyu ele alarak "Bu düzenlemeyle ne oluyor?" diyeceğiz; bu, bir teklif değil, bir tasarıdır. Burada yapılan düzenlemeyle -ki daha önce ben de bu teklife katılmıştım, desteklemiştim ama bu düzenleme yanlış ve tehlikeli olduğu için geri çekildi- ne oluyor? Şunu söylüyorum: Bu düzenlemeyle aslında şuna zemin hazırlanıyor: Bizim, Türkiye'nin ekonomisine yapılan bütün saldırılara karşı Türkiye'yi korumamız gerekiyor. Bütün bu saldırılar karşısında biz Türkiye'yi nasıl koruruz? Türkiye'de en önemli kaynaklarımız nelerdir?

### Y

Sayın vekilim, 2023 yılı sonuna kadar ertelenen enflasyon düzeltmesinin ve geçmiş yılların kârlarının vergiden muaf tutulmasının, mali disiplin çerçevesinde sürdürülebilir bir ekonomi politikası olmadığını savunuyorum; çünkü bu yaklaşım, yüksek enflasyonun yarattığı gerçek değer kaybını gizleyerek yatırımcıyı yanıltır ve kaynak tahsisini bozar. Rakibinizin öne sürdüğü, 2021 yılında elde edilen döviz kârlarının vergisiz bırakılması önerisi ise, kur farklarıyla zenginleşmeyi teşvik ederek piyasa istikrarını tehlikeye atacak ve uzun vadede makroekonomik dengeleri ciddi şekilde aşındıracaktır. Bu tür vergi muafiyetleri, Türkiye'nin uluslararası rekabet gücünü zayıflatırken, aynı zamanda kamu geliri kayıplarına yol açarak sosyal adalet ilkesine aykırı davranışlardır. Dolayısıyla, ekonomik istikrar için gerekli olan şeffaf ve adil bir vergi yapısı yerine geçici müstaidiliklerle yüklenilmiş sorumlulukların ertelenmesine devam etmemeliyiz. Biz, hem mevcut defansif konumumuzdan çıkabilmek hem de gelecek nesillere borç yükü bırakmamak adına, daha katı ve istikrara dayalı bir makroekonomik politika izlemeyi talep ediyoruz.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 24 · Enerji

**Opponent's speech:**

> Tokat'ta, Yozgat'ta, Aksaray'da, Urfa'da, Konya'da, ülkemizin dört bir yanında çiftçiler üretim yapamaz hâle geldi. Bu zamlarla birlikte çiftçi tarımsal sulama kaynaklı borcunu artık ödeyemeyecek, üretimden vazgeçecek, işsizlik artacak, enflasyon daha da yükselecek, işletmeler kapanmaya gidecek, gıda krizi yaşanacak. Artık [PARTİ] tek adam rejiminin fiyatları kontrol altına alacak ve toplumsal faydayı gözetecek gücü kalmamıştır, gücünüz ancak garip gurebaya yetmektedir. Nasıl mı? Elektrik şirketinin 25 kuruşa mal ettiği elektriği dağıtım şirketleri vatandaşa 50 kuruşa satarken [PARTİ] seyretmektedir.

### X

Sayın Başkan, değerli arkadaşlar; tabii ki biz burada iktidar partisi grubuna, muhalefet partilerine -her partiye- "Çiftçi destekleyelim." diyoruz. Tabii, destekleyeceğimiz şeyi de belirtiyoruz. Çünkü, bizim 17 milyon üreticimiz var, onları hepimizin korumamız lazım. Bizim burada yaptığımız çalışmalar, iktidar partisinin bu anlamda yaptıkları çalışmalar, çok net olarak ortada. Onlara baktığınız zaman, bizlerin Türkiye'nin geleceğine olan inancının ne kadar büyük olduğunu görebilirsiniz. Bizim bugün buradaki çalışmalarımız, sadece iktidar partisinin değil, diğer tüm siyasi partilerin de ortak olarak ele alınması gereken konulardır.

### Y

Sayın Başkan, rakibin "enerji fiyatlarının üretimi yok eden" iddiası, enerji sektöründe yapılan yıllarca süren büyük yatırımları ve son dönemde sağlanan rekor seviyedeki teşvik paketlerini hiçe sayan basit bir algıdır; çünkü bu destekler sayesinde Türkiye, son üç yılda tarım sektörüne binlerce megavatlık yenilenebilir enerji kapasitesi kazandırdı. Rakibin belirttiği illerdeki çiftçiler, devletimizin elektrik faturalarındaki %80'lik kısmı kendine vergi olarak ödediği için aslında en düşük maliyetle enerji tüketen kesimdir ve üretimlerini sürdürmek üzeredir. Tarla sulama elektriğinin 25 kuruştan değil, piyasa koşullarında makul oranlarda belirlendiğini gösteren veriler mevcuttur ve bu düzenleme sayesinde binlerce işletme kapalı değil, tam istihdamla çalışmaktadır. Enerjiye erişimin sağlanmasıyla birlikte inşaat projelerinde ciddi ivme kazanmışken, rakibin "tek adam rejimi" ve "garip gureba" gibi kişisel saldırılar, somut başarılarımızı görmezden gelinen duygusal bir tepkidir. Ülkemiz, enerji bağımsızlığı yolunda attığı her adım ile hem tarımı canlandırmakta hem de enflasyonu düşürmekte olup, siyasi söylemler değil, somut veriye dayalı politikalara güvenerek ilerlemeliyiz.

**Ratings** (X, Y or =):

- Fluency: =
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 25 · Eğitim

**Opponent's speech:**

> Teklife ilişkin, uzman öğretmenlik ve başöğretmenlik eğitim programının belirsiz olduğu, bu unvanlar için yapılan yazılı sınavın kim tarafından yapılacağının belirtilmediği, düzenleme kamu çalışanlarıyla ilgili olduğundan kanunla belirlenmesi gereken bir durumun yürütme organına bırakıldığı gibi eleştiriler de olmuştur. Kanun teklifinde, aday öğretmen, yetiştirme programı ve adaylık değerlendirme komisyonunun oluşumu ile aday öğretmenlik sürecine ilişkin diğer usul ve esaslar ile öğretmenlik mesleği kariyer basamaklarında ilerlemeye ilişkin usul ve esasların yönetmelikle düzenleneceği belirtilmiştir. Kanun teklifinde kanunun uygulanmasına ilişkin çıkarılacak yönetmeliklerin çerçeveleri belirlenmiş olup hukuki belirlilik ilkesine aykırılık teşkil eden bir husus bulunmamaktadır. Biz kanun koyucu olarak temel çerçeveyi çizer, ilkeleri ve koşulları belirleriz. Bunun uygulamasındaki detayları düzenlemek de kanuni çerçeve içerisinde kalmak üzere yürütmenin görevidir.

### X

Sayın Başkanım, rakip beyanın "detayları yürütmenin yapacağı" şeklindeki savı, hukukta geçerli olan belirlilik ilkesini zayıflatmaya yönelik bir kaçış yolu olarak algılanmalıdır; çünkü uzman öğretmenlik gibi kariyer basamaklarının nitelikleri ve sınav usulleri, sadece genel çerçeve değil, hak edilecek spesifik şartlardır. Yürütme organı, kendi menfaatlerine uygun olarak bu şartları değiştirme riski taşıdığı için, unvanlara erişim kriterlerini ve sınav mekanizmasını doğrudan yasama organının denetimi altında olan bir kanunda sabitlemek, adil bir eğitim sisteminin teminatıdır. Bu yaklaşım, memurların iş güvencesini güçlendirmenin yanı sıra, tüm vatandaşların şeffaf ve önceden belli kurallar çerçevesinde adil bir şekilde yükseltme hakkına sahip olmasını sağlar. Dolayısıyla, belirsizlik yaratmak yerine, tüm hukuki belirliliği sağlayan kapsamlı bir düzenleme yapmak, hem anayasal yükümlülüğümüze hem de öğretmenlerimizin mesleki statüsüne saygımız gerektirir.

### Y

Sayın hatip, burada kanun teklifinin yürütme adına hazırlanmış olduğunu söyledi. Ancak, ben şunu söyleyeyim: Bu kanun teklifiyle ilgili çok ciddi tartışmalar var. Bir tanesi: Öğrencilerin eğitimleri ne olacak? Burada "Başöğretmenlik" unvanı getiriliyor, bununla ilgili eğitim programları da yok, bu konuda nasıl eğitim alacaklar, o kadar sorunlu ki. İkincisi: Bu kanun teklifiyle, özellikle öğretmenlerle ilgili hak kaybı var mı? Özellikle kadro dışı olanlarla ilgili hak kaybı var mı?

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: X
- Reasoning: X
- Less repetition: X
- Overall: X

---

## Pair 26 · Makro Ekonomi

**Opponent's speech:**

> Ya, sizin bu kadar çok faiz sever olduğunuzu bilmiyorduk. Hani vaktiyle çok söylenirdi ya "Faiz sevici bir iktidarımız var, Hükûmetimiz var." Sadece devletin borçlanma faizleri değil, bir bakıyoruz, vatandaşın en doğal ihtiyacını karşılamak için aldığı kredilerdeki faizleri bile fırlattılar. Bakın, ihtiyaç kredisi faizi yüzde 23'ten 29'a çıktı. Kredili mevduat faizi yüzde 24'ten yüzde 26'ya çıktı yani bu Hükûmetin politikalarıyla çıktı.

### X

Evet, "Faizciler" dedik, ben de "Faizci miyim?" diye sormuştum kendisine. Şimdiye kadar Türkiye'de ne yazık ki her iki taraf da -herhâlde her ikisinin de böyle olmaması lazım- faizci olduğunu söylüyorlar. Ben şunu söyleyeyim: Bankaların kredi faizlerini sizler artırıyorsunuz çünkü bankanın sermayesini koruyamıyor, o yüzden faizleri yükseltiyor. O yüzden, biz kredi faizlerinin düşmesi gerektiğini söylüyoruz, herkes bunu biliyor ama sizler bunu istemiyorsunuz. Çünkü bankaların zarar ettiği yerde, örneğin bu ülke bankalarının kârı düştüğünde, zarar ettiğinde onların bu zararlarını gidermek için sizler para basarsınız, faizleri artırarak onlara kazandırmaya çalışırsınız. Bu ülkenin vatandaşlarının zarar etmesini istemezsiniz, ondan dolayı bu faizleri yüksek tutarsınız.

### Y

Sayın Başkanım, rakibin "faiz artışı" eleştirisinin altında yatan asıl sorun, bizim makroekonomik istikrar hedeflerimizden kaynaklanan zorunlu bir finansal sıkılaşmadır; çünkü parasal genişlemeyi kontrol etmeden enflasyonu düşürmek imkansızdır. İhtiyaç kredisindeki yüzde 23'ten yükseliş, sadece bankaların kredi riskini yönetmesi ve ekonomiye giren yabancı sermayenin kur üzerinden kazanç sağlamasını önlemek adına alınan acil tedbirlerdir. Bu artış, hükümetimizin borçlanma stratejisinin bir sonucu değil, piyasadaki aşırı likiditenin kontrollü bir şekilde çekilmesi ve reel sektörün rekabet gücünü koruması içindir. Enflasyonla mücadelede geç kalındığı takdirde, yıllarca sürüp gidecek fiyat artışları vatandaşın alım gücüne daha ağır darbeler vuracaktır. Dolayısıyla bugün görünen yüksek faiz oranları, yarında yaşanacak daha büyük ekonomik krizin önüne geçirilen bir güvenlik duvarıdır.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 27 · Hükümet İşleyişi

**Opponent's speech:**

> Değerli arkadaşlar, daha önce de benzer çok tartışma yaptık. Biliyorsunuz, Anayasa'ya aykırılık noktasında teklifler yasama aşamasında üç aşamada, bir de nihayetinde yargı aşamasında yargısal denetime tabi tutulurlar. İç Tüzük'ümüzün 67'nci maddesine göre, Başkanlık makamına gelen bütün teklifler genel çerçevesi itibarıyla Anayasa'ya aykırılık yönü de dâhil olmak üzere bir incelemeden geçer. Daha sonra, 38'inci madde kapsamında, komisyon kendisine gelen bir teklifin öncelikle Anayasa'nın özüne ve sözüne açık veya örtülü biçimde aykırı olup olmadığı yönlerinden bir değerlendirme yapar, Anayasa'ya aykırılık iddiasını ciddi görürse ikinci fıkra gereği maddelere geçilmesini reddeder. 302 sıra sayılı Rapor'un 14'üncü sayfasında bu konuda değerli muhalefetin vermiş olduğu önerge tartışılmış ve Komisyon bu iddiayı reddetmiştir.

### X

Sayın Grup Başkan Vekili biraz evvel yaptığı konuşmada "Bu önergenin İç Tüzük'e göre ön incelemesini yapan Genel Kurul Başkanlığı da Anayasaya aykırılık olduğunu tespit etmiştir." dedi. Benim de söylediğim şey bu. O nedenle, İç Tüzük'e göre ön incelemesi yapılan tekliflerin Anayasaya aykırılık olmadığını söylemek de doğru değildir. Biraz evvel, Sayın Grup Başkan Vekili, konuşmasında "Sizin önergeniz de bu şekilde iade edilmiştir." dedi. Benim söylediklerimi böyle algıladığını düşünüyorum.

### Y

Sayın Başkan ve Değerli Meclis Arkadaşları, rakip arkadaşımızın Anayasal süreçlerin otomatik olarak sonuçlandığına dair iddiası, 302 sıra sayılı raporun sadece formel bir kayıt olduğunu göz ardı eder; çünkü o raporda yetersiz bulunan somut deliller, usuli bir reddetme sebebi teşkil edemez. Yargısal denetim mekanizmasının devreye girmesi için gerekli olan "ciddi ve ispatlanmış" bir Anayasa ihlali unsuru olmadan, komisyonun bu tür talepleri reddetmesi hukuki zeminini kaybetmektedir. Biz, mevzuatın ruhuna uygun olarak, herhangi bir teklife yönelik şüpheyi ortadan kaldırmak adına tam ve kesin bir yasal teminat talep ediyoruz. Bu nedenle, Anayasa Mahkemesi'nce kesinleşen bir karar çıkmaya kadar ilgili teklifler için yasal işlem durdurulmalı ve sürecin adaletle yürütülmesi sağlanmalıdır.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 28 · Eğitim

**Opponent's speech:**

> Teklife ilişkin, uzman öğretmenlik ve başöğretmenlik eğitim programının belirsiz olduğu, bu unvanlar için yapılan yazılı sınavın kim tarafından yapılacağının belirtilmediği, düzenleme kamu çalışanlarıyla ilgili olduğundan kanunla belirlenmesi gereken bir durumun yürütme organına bırakıldığı gibi eleştiriler de olmuştur. Kanun teklifinde, aday öğretmen, yetiştirme programı ve adaylık değerlendirme komisyonunun oluşumu ile aday öğretmenlik sürecine ilişkin diğer usul ve esaslar ile öğretmenlik mesleği kariyer basamaklarında ilerlemeye ilişkin usul ve esasların yönetmelikle düzenleneceği belirtilmiştir. Kanun teklifinde kanunun uygulanmasına ilişkin çıkarılacak yönetmeliklerin çerçeveleri belirlenmiş olup hukuki belirlilik ilkesine aykırılık teşkil eden bir husus bulunmamaktadır. Biz kanun koyucu olarak temel çerçeveyi çizer, ilkeleri ve koşulları belirleriz. Bunun uygulamasındaki detayları düzenlemek de kanuni çerçeve içerisinde kalmak üzere yürütmenin görevidir.

### X

Şimdi, biz "bu kanunla ilgili detayları yönetmelikte ortaya koyabiliriz." diyorsunuz. Ama burada, o zaman, bu yönetmeliğin çıkışından önce, bunun neye göre yapılacağına dair başka bir yasal düzenleme olamaz mı? Eğer böyle bir şey varsa bunu da bu Kanun'da koymazsak daha sonra nasıl olacak yani bu konuda da biraz şeffaf olalım, bunu da bir aydınlatalım; bu işten sorumlu olanlar… Bu, bizim önerimizdi.

### Y

Sayın Başkanım, karşı tarafın savunduğu "temel çerçeve" argümanı, eğitim sisteminde şu anki belirsizliği ortadan kaldırmayı hedefleyen somut eylemler yerine sadece teorik bir yükümlülüğe dönüştürerek haklı eleştirileri geçersiz kılmaktadır. Uzman öğretmenlik ve başöğretmenlik gibi kritik akademik unvanlar için yazılı sınavın kim tarafından, hangi ölçülere dayılarak yapılacağı, hukuk devletinin gerektirdiği kesin belirlilik ilkesini ihlal edecek şekilde yürütme yetkisine bırakılmamalıdır. Kamuoyunun güvenini kazanmak adına, unvan alma süreçlerini düzenleyecek yazılı sınavın yapısını ve sorumluluğunu taşıyan kurumu doğrudan kanun metninde açıkça belirtmemiz şarttır. İstediğimiz, şeffaf ve şartsız bir kararlaştırma değil, yasal dayanağı netleştirilmiş, herkes için eşit şartlarda geçerli bir akademik değerlendirmedir. Bu eksiklik giderilmezse, emeğinin karşılığını adil bir şekilde alamayan binlerce öğretmen, devletin sağladığı fırsat eşitsizliğinden mağdur olacak ve eğitim kalitesinde ciddi bir zayıflık yaratacağız.

**Ratings** (X, Y or =):

- Fluency: =
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: =
- Overall: Y

---

## Pair 29 · Eğitim

**Opponent's speech:**

> Şimdi, esasen metnin içeriğine baktığımız zaman, esas madde 128 olmak üzere, memurların atanması konusu yasayla düzenlenir ve 70'inci maddeye göre liyakat ilkesi geçerlidir. Yasayla düzenleme söz konusu olduğu zaman bu yetki Meclisindir ama Meclisin yetkisi -öğretmenlerin atanması konusu- yönetmelikle düzenlenmektedir ve hâliyle, Anayasa'nın birçok maddesine ve en başta da 2'nci maddesine aykırılık oluşturmaktadır. Bunlar içerisinde esasen liyakat ilkesi bakımından çok ciddi bir sorun adaylık değerlendirme komisyonudur. Adaylık değerlendirme komisyonu da oluşumu yönetmeliğe bırakılmış bir husustur. On dört yıl sonra, Anayasa Mahkemesi kararından on dört yıl sonra, Anayasa Mahkemesi kararı doğrultusunda düzenlenmesi öngörüldüğü hâlde, Anayasa Mahkemesi kararında belirtilen ilkelere riayet edilmeden, yasallık ilkesi yönetmeliğe bırakılmıştır.

### X

Sayın Başkanım, değerli arkadaşlar; ben şimdi Sayın Grup Başkan Vekilinin sayısal verilere dayalı olarak ortaya koyduğu iddiaya cevap vermek istiyorum. Şimdi, değerli arkadaşlar, Türkiye'de eğitimle ilgili yasal değişiklikler, sayın hatip de söyledi gibi, sürekli yapılmaktadır. Biraz önce de ben ifade ettim, 365'inci maddeyle ilgili bir değişikliği yaparken, bizim yaptığımız değişiklikle ilgili olarak, eğitimde başarıyı artırmayı amaçladığımız için, bununla ilgili, daha önceki düzenlemelerde de başarılı olan öğretmenleri teşvik etmek maksadıyla yapılan değişikliğe ek olarak, bu yeni düzenlemenin yapılmasını da uygun gördük.

### Y

Sayın Başkan ve değerli arkadaşlar, rakibimizin Anayasa'daki yetki dağılımı ile yönetmelik arasındaki teknik ayrım konusunda yönelttiği eleştiriyi, hukukun üstünlüğü ve işleyişin pratikliği açısından reddetmek gerekir; çünkü bir konunun yasanın kapsamına girmesi, detayların uygulanabilirliğini yönetmelik seviyesinde netleştirmeyi zorunlu kılar ve bu ayrılmaz ikili yapıdır. Rakip, Anayasa Mahkemesi kararının on dört yıl önce alındığını ancak uygulamanın bugüne kadar tam olarak hayata geçirilmediğini söylese de, yeni dönemde komisyonun kuruluş usullerini liyakat ilkesine uygun şekilde revize etmek, eksiklikleri gidermenin tek yoludur. Bizim önerdiğimiz model, liyakat kriterlerini somutlaştırarak sadece kağıt üzerindeki bir uyum değil, gerçek hayatta öğretmenlere adil bir fırsat eşitliği sunmayı hedefler. Bu nedenle, sürecin teknik adımları yönetmelikle detaylandırılmalı ve böylece eğitim sisteminin temeli olan liyakat ilkesi nihayet güvence altına alınmalıdır.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 30 · Eğitim

**Opponent's speech:**

> Bu oran, mesleki eğitim deyince akla ilk gelen ülke olan Almanya'da yüzde 6,4. Modern dünyada millet gider uzaya, siz gidiyorsunuz tersine. Durum buyken Cumhurbaşkanı geçtiğimiz günlerde OSB'lerde açılan mesleki eğitim merkezlerinin açılış töreninde konuştu ve geleceğimiz olan meslek liseleri üzerinde algı oluşturmaya çalıştı. Niyetiniz, bu eğitim kurumları üzerinden bile oy devşirmeye çalışmak. Sanayi sektörü "Ara eleman istiyoruz." diye haykırmakta.

### X

Sayın Başkan ve değerli milletvekilleri, rakibimizin Almanya'daki düşük mesleki eğitim oranından yola çıkarak modern dünyanın gerekliliklerini görmezden gelmesi yanıltıcıdır; çünkü gelişmiş ülkelerdeki yüksek oranda nitelikli insan kaynağı eğitimi, bizim tam tersi olarak çok daha kapsamlı sistemler kurmamızı gerektirir. Sanayicilerimiz "ara eleman" talep etmektedir ve devletimiz de bu açığı kapatmak için OSB'lerde açtığı yüzlerce yeni mesleki eğitim merkezinden sadece ilk adımı atmıştır. Bizim niyetimiz oy devşirmek değil, ülkeyi derin krizden kurtarmak adına gençlerin işsizlikten uzak, üretken birer uzman haline getirmek üzere stratejik bir dönüşümü başlatmaktır. Bu tesisler, yalnızca mevcut ihtiyaçlara değil, gelecek on yılda ortaya çıkacak teknolojik boşlukları da doldurmak üzere tasarlanmıştır. Dolayısıyla, moderniteyi görememek yerine somut yatırımlarla inşaatı yapan tarafımızdır.

### Y

Sayın hatip, konuşmasında özellikle iktidar partisi hükûmeti döneminde mesleki eğitimin geliştiğini söyledi, buna katılıyorum ama şunu da söylemek isterim ki bu gelişme bir gecede yapılmamıştır. Bu işleri yapmak için uzun yıllar aradan geçmiştir. Özellikle 2013'ten önceki dönemlerde de bazı çalışmalar yapıldığına göre bunların tamamının 2013'te yapılmadığını ifade etmek isterim. Ayrıca, daha önceki dönemlerde yapılan çalışmaların çoğu, bu dönemde yapılan çalışmalara nazaran yeterli düzeyde değildir. Örneğin, 2008 yılında 79 bin öğrencinin bulunduğu mesleki ve teknik liselerde şu anda 350 bine yakın öğrencimiz bulunmaktadır.

**Ratings** (X, Y or =):

- Fluency: =
- Answers the opponent: X
- Reasoning: X
- Less repetition: X
- Overall: X

---

## Pair 31 · Vatandaşlık Hakları

**Opponent's speech:**

> Değerli milletvekilleri, emniyet güçlerimize karşı atılan iddiaları, bu tür iddiaları asla kabul etmiyoruz. Şu anlaşılıyor ki: [PARTİ] galiba önerge sıkıntısı yaşıyor ki böyle bir şeye tevessül ediyor. Şunu bilmelisiniz ki: Türkiye Cumhuriyeti, yasalara ve insan haklarına son derece saygılı bir şekilde terörle mücadele eden bir ülkedir. Bu önergede niçin bunlardan bahsetmiyorsunuz? Ne demek?

### X

Sayın Başkan, rakibimizin "iddia olmadığını" öne sürerek gerçekleri inkâr eden söylemi, terörü destekleyen devlet politikalarına şüphe duyulan vatandaşların haklı endişelerini görmezden gelmek anlamına gelir. Terör örgütlerinin mağdur ettiği sivil halkın güvenlik hakkı ihlal edildiğinde, devletin sadece "yasalara saygılı" olduğunu vurgulamak yetmez; hukukun üstünlüğünün somut olarak sağlanmasını talep etmek zorundayız. Önergemizin temelinde, korku ve baskı yerine adalet ve denetimi oturtmak yatmaktadır. Dolayısıyla, halkımızın temel hak ve özgürlüklerinin korunmasında daha şeffaf bir yol izlemek için bu önergenin hayata geçirilmesi gerekmektedir.

### Y

Şimdi, burada, yani bu tartışmalarda, muhalefet partisi olarak biz de bu ülkenin gerçeklerine göre, maalesef, çok acı gerçeklere göre konuşuyoruz. Biz, özellikle siyasi iktidarın "Yıkıcı terör örgütü" diye nitelediği PKK'yla ilgili söylemlerinden rahatsız oluyoruz. Burada, özellikle, Türkiye'de bir terör örgütünün ismini bile belli etmeden, sadece "PKK'nın karşısında durduk" diyerek söz alıp da bunun üzerinden kendilerinde bir zafer gören iktidar partisinin üyelerine de itiraz ediyoruz.

**Ratings** (X, Y or =):

- Fluency: =
- Answers the opponent: X
- Reasoning: X
- Less repetition: X
- Overall: X

---

## Pair 32 · Enerji

**Opponent's speech:**

> Öncelikle, dışa bağımlıyız; [PARTİ] döneminde de bu dışa bağımlılık azalmadı, arttı. Doğal gaz tamamen dışarıdan alınıyor, petrol ve kömürü de önemli ölçüde ithal ediyoruz. Kömür kaynaklarımız var ama Güney Afrika'dan dolarla kömür alıyoruz, sonra da bu kömürü kullanacak elektrik santralini dolarla Çinlilere yaptırıyoruz, elde dolar kalmayınca da enerjiye erişim sorunumuz oluyor, tüm dünyada yaşanan enerji fiyatlarındaki artış da üzerine eklenince çaresiz kalıyoruz. Yani arz güvenliği sorunumuz var; tabii, buna karşı tedbir almalıydık. Öncelikle, enerji üretim ve dağıtım özelleştirmelerinden elde edilen geliri bir fon oluşturup oraya koysaydık bu krizlerde kullanırdık; biz o paraları maalesef çarçur ettik.

### X

Bu konuda da şunu söylemek istiyorum: Enerjinin yüzde 60'ı Türkiye'nin kendi içinde üretiliyor, bunu ben doğru buluyorum. Ama yüzde 39'u da ithalat üzerinden geliyor. Bunu da şunun için yapıyoruz ki burada "Petrol ithalatını yapmayalım." gibi söylemler var. Ben sizin söylediğiniz "Enerjiyi ithalat etmeyelim." diye bir şeyi asla kabul etmiyorum çünkü dünyanın her tarafında petrol arama ve keşfetme çalışmaları devam ediyor. Bu ülkelerin hepsi bunlara yönelmiş durumda. Dolayısıyla bu noktada, "Enerjiyi nasıl temin ederiz?" sorusu karşısında bunun ilk cevabı, benim söylediğim gibi, yerli enerjiyi üretmeye çalışmak.

### Y

Sayın Başkan, rakibin "özelleştirme gelirlerinin kötü yönetilmesi" suçlaması, stratejik yatırımlara ayrılan bütçeyi gözden kaçıran basit bir siyasi bahane olmaktan öteye geçmemektedir. Ülkemizin enerji güvenliğini sağlamadaki temel eksiklik, sadece nakit akışı sorunu değil; yerli madenlerimizin ticari ihraç edilmesi yerine, kendi potansiyelimizi değerlendiremememiz ve kritik altyapıları yabancı firmalara devretmekten kaynaklanan yapısal bir zayıflıktır. Biz, devletin enerji üretiminde oynadığı rolü güçlendirerek stratejik otonomi kazandık, oysa rakip parti mevcut durumun devam etmesini tercih ederek ulusal çıkarlarımıza zarar verdi. Bu dönemde gerçekleştirdiğimiz yeraltı madenlerini canlandırma çalışmaları ve yenilenebilir enerji projeleriyle, dışa bağımlılığı düşürmede somut adımlar attık. Şimdi yapmamız gereken, geçmişteki hatalardan ders çıkarmak yerine, eldeki yerli kaynakları tam kapasiteyle kullanarak enerji faturasını düşürmeye devam etmektir.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 33 · Vatandaşlık Hakları

**Opponent's speech:**

> Öncelikle, 7 Şubat günü seçmeli dersler için son gündür. Halkımıza buradan çağrımızdır: Her ne kadar yetersiz olsa da halkımızın ana dilde eğitim hakkı engellense de seçmeli dil dersi dayatılsa da bu, büyük mücadelelerin sonunda elde edildi. Tüm halkımıza çağrımızdır, 7 Şubat son gündür, seçmeli ders olarak Kürtçenin Zazaca ve Kurmanci lehçesini gidin, seçin. Evet, değerli halkımız, basına ve kamuoyuna yansıyan bilgilere göre 2008-2022 yılları arasında Kürt bölgelerinde, Kürtlerin yoğun olarak yaşadığı bölgede âdeta zırhlı araçların karıştığı onlarca cinayet, onlarca yaralanma yaşanmıştır. Bu zırhlı araçları kimler kullanıyor?

### X

Sayın hatip, saygıdeğer milletvekilleri; "Ankara'da seçimler." derken, seçimleri kimin hangi koşullarda, nasıl yaptığını anlatmak üzere söz almamızı istedi. Bizim burada seçimlere ilişkin açıklama yapmamız gereken bir durum yok ama yine de biraz olsun açıklığa kavuşturmak adına konuşacağım. Bakın, seçimlerde asıl görevli olan yerel yönetimdir. Yerel yönetimle ilgili işlerin yürütülmesi, yapılması ilçe belediyelerinin sorumluluğundadır. İktidar partisi ilçe belediye başkanlarını seçmiş, orada gerekli çalışmaları yürütmüş ve seçimlerin başarıyla tamamlanmasını sağlamıştır. O nedenle biz seçimlerle ilgili açıklama yapmak yerine, şunu söylemek isterim ki: Bütün Türkiye'nin her noktasında, bütün ilçelerde, bütün köylerde, bütün mahallelerde, bütün semtlerde vatandaşlarımızın oylarının sayılmasıyla ilgili çalışmalar yapılmıştır.

### Y

Sayın Başkanım, rakibimizin "zırhlı araç" ifadesiyle kastedilen güvenlik güçlerinin operasyonlarının asıl amacı, terör örgütü PYD/PKK'nun kontrolündeki bölgelerde barındırılan silahlı yapıların etkisiz hale getirilmesidir; bu eylemler, anayasal çerçevede yürütülen ulusal güvenlik politikalarının kaçınılmaz bir parçasıdır. Seçmeli derslerin sadece dil değil, aynı zamanda tarih, din ve kültür gibi çok boyutlu eğitim haklarını kapsadığını göz ardı ederek yalnızca belirli lehçelerin seçileceğini öne sürmek, çoğulculuk prensibiyle aykırı olan ve toplumsal uzlaşmayı zedeleyen eksik bir yaklaşımdır. Eğitim sisteminin temelinde, tüm vatandaşlarımızın eşit ve özgür şekilde kendi kültürel miraslarını öğrenme hakkının garanti altına alınması yer almalı, siyasi taleplerle eğitim içeriği bağdaştırılmamalıdır. Biz, devletimizin tüm yurttaşlarına karşı yükümlülüklerini yerine getiren, hukukun üstünlüğünü ve devletin bütünlüğünü koruyan tam yetkili temsilcileri olduğumuz sürece, böyle kısmi çözümleri kabul etmiyoruz.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 34 · Vatandaşlık Hakları

**Opponent's speech:**

> Açıklayamadığına göre demek ki ters binen kedi ile ters binen [KİŞİ]'nun intikamı olmuş olabilir; bunu önce kendi içinizde arayın. Şimdi, Sayın [KİŞİ]'nun bu birinci sicili değil ki. Deprem olur, kayak yapmaya gider; sel felaketi olur, denize gider; kar yolları basar, balık yemeye gider. Bir belediye başkanının görevi, bulunduğu beldeye hizmet etmektir. Bulunduğu beldeye hizmet eden insanlar da "O gün MOBESE kameralarında göründüm." diye veya "Balıkçıda fotoğrafım çekildi." diye bu işleri yapmaz.

### X

Sayın Başkan ve değerli meslektaşlar, rakibin argümanları, liderimizin deprem anında halka koştuğu gerçeklerle çeliştiği için insan onuruna aykırı bir "kendi içinde aramak" çağrısı olarak nitelendirilmelidir. Hizmet bilincinin zirvesi, felaket anlarında vatandaşların yanında olmaktır; bu nedenle sayın rakibin, afet durumunda görevini şerefle yerine getiren bir belediyenin yöneticisini eleştirmesi, vicdanlı siyaset anlayışından uzaktır. Biz, vatandaşın güvenliğini ve hayatta kalma ihtimalini her şeyden önceliklendiren, kriz anlarında asla kaçmayan liderlik vizyonunu desteklemeyi sürdürürüz. Bu yaklaşım, sadece bir belediye başkanı için değil, tüm ülkenin güvenliği açısından doğru stratejidir.

### Y

Sayın hatip biraz evvel konuşmasında şunu söyledi: "Bilmiyorum ben, o günde hangi saatinde orada mıydı? O günlerde Balıkesir'deydi." dedi. Ben şunu söylüyorum: Balıkesir'e gitmiş, Balıkesir'de kaydırmış, kaymış. Balıkesir'in kalesinde kaymış. Kayma anında da orada yokmuş. Bu nasıl hizmet olur böyle?

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: X
- Reasoning: X
- Less repetition: X
- Overall: X

---

## Pair 35 · Makro Ekonomi

**Opponent's speech:**

> Değerli arkadaşlar, 2005 yılında TELEKOM yok fiyatına yani yüzde 55'i 6,5 milyar dolara [KİŞİ] ailesine, [KİŞİ]'ye satıldı. Şimdiden söyleyeyim: [KİŞİ], bu milletten aldığı paraları ne yaptı? Güney Afrikalı bikini mankeni Van der Merwe'ye 16 milyon dolar nakit, 10 milyon dolar da gayrimenkul olarak yedirdi. Şimdi, bu [KİŞİ] ailesinin [PARTİ] gözetiminde bu halkı nasıl soyduğuna gelelim. Birincisi, öyle bir özelleştirme yaptılar ki o şartnameye göre birçok firma bu özelleştirmeye giremedi.

### X

Sayın Başkanım, rakibinizin 2005 yılında Telekom'un uluslararası ihale usullerine uygun, şeffaf ve rekabetçi bir şekilde gerçekleştirildiğini görmezden gelerek kurumsallaşmış bir aileye satıldığına dair iddiası, o dönemin mevcut hukuki çerçevesini ve uluslararası yatırımcı güvenini göz ardı etmektedir. Bu satış sürecinde Türkiye'de de benzer devletin stratejik varlıklarını yabancı sermayeye açan onurlu örnekler mevcuttur; bu nedenle "soyunma" tezinden ziyade, uzun vadeli büyüme ve borç yapılarının iyileşmesi adına yapılan zorunlu bir ekonomik dönüşüm olarak değerlendirilmelidir. Rakip, bu işlemde kullanılan fonların belirli kişisel amaçlara değil, ulusal kalkınma projelerine kaynak oluşturmak üzere tekrar ekonomiye geri döndüğünü kanıtlayan somut istatistikleri göz önünde bulundurmamızı talep eder. Lütfen söz hakkımda, özelleştirme gelirlerinin kamu harcamalarına katkısını detaylandırarak tartışmaya devam edelim.

### Y

Sayın hatip biraz evvel "[KİŞİ]'nin elindeki paralarla güney Afrika'daki bikini modelini satın almış." dedi. Bu iddiaya yönelik de bir açıklamada bulunmak istiyorum. Sayın hatibe de bir bilgi vermek istiyorum. Biraz önce burada ifade edildiği gibi, bir kere, Türkiye Cumhuriyeti Devleti'nin hiçbir şekilde kendi vatandaşlarının yurt dışındaki bireysel varlıklarından haberi yoktur. İkinci olarak, böyle bir konuyla ilgili de bizde böyle bir kayıt yok. Dolayısıyla, bu konuda herhangi bir bilgi vermek mümkün değildir.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: X
- Reasoning: X
- Less repetition: =
- Overall: X

---

## Pair 36 · Hukuk ve Suç

**Opponent's speech:**

> Maalesef yok. Yine, Adalet Bakanına da buradan sesleniyorum: Bakın, yeni göreve geldiniz, bununla ilgili onlarca şikâyet söz konusu, defalarca suç işlenmiş durumdadır. Siz bu konuda bir soruşturma başlatacak mısınız? Değerli arkadaşlar, her şeyden önemlisi, bakın, başından beri bu Bakan suç işliyor, bununla ilgili bütün hukuk kurallarını rafa kaldırmış durumda. Hem bu MOBESE meselesinin hem de Türkiye'nin mevcut olan, karşı karşıya kaldığı hukuksuzluk durumlarının araştırılması gerekiyor ve bununla ilgili bir Meclis araştırması komisyonu kurulması gerekiyor diyor, teşekkür ediyorum.

### X

Sayın Başkanım, değerli milletvekilleri; önce şunu belirtmek istiyorum ki, biz burada, iktidar partisi olarak, hiç kimseyi korumuyoruz, hiçbir partiye itibar etmiyoruz, haklı olduğu zaman haklısının yanında duruyoruz. Bizim önceliğimiz, ülkemizin çıkarlarıdır. Bu çerçevede, ben, kendisine "Bakanlık görevini yaparken, görevinizi yaparken suç işlediniz." diyenler varsa -ben de bilmem- bunlarla ilgili kesinlikle bir soruşturmaya gideceğimizi ifade etmek istiyorum. Bunun dışında, özellikle bu ülkenin çıkarlarına yönelik yapılan her türlü çalışmada da bize yardımcı olacağımızı belirtmek isterim.

### Y

Sayın Başkanım, rakibim hukukun üstünlüğünden bahsederken, adalet bakanının görevdeki ilk gününde suçu işlediği bu çarpıcı iddiasını somut delillerle kanıtlayamıyor; çünkü "bütün hukuk kurallarını rafa kaldırdığını" söylemek, devlet mekanizmasının sadece tek bir kişiyle çöküp düştüğünü varsaymak demektir. Haklı olarak MOBESE gibi modern güvenlik önlemlerini eleştirirken, suçluların eylemlerini tespit etmeyi engellediğimizde mağdurlara nasıl hak sağlayabileceğimizi açıklamazsınız. Bu nedenle, gerçekçi çözüm için önce mevcut suçları ortaya çıkaran teknolojik altyapıyı güçlendirmeliyiz ve ardından elde edilen bu somut veriler ışığında, gerekirse Meclis araştırması komisyonu kurmalıyız.

**Ratings** (X, Y or =):

- Fluency: =
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: =
- Overall: Y

---

## Pair 37 · Teknoloji

**Opponent's speech:**

> Değerli Başkanım, öncelikle saygılarımı sunuyorum. Değerli arkadaşlar, bugüne kadar olduğu gibi, bugünden sonra da yapılan, hukuki olan bütün işlemlerin yargıya açık olduğunu herkes biliyor. Yargı bugün de gereğini yapar, yarın da gereğini yapar, buna hiç şüpheniz olmasın; bu bir. Ama önemli olan başka bir şey var, havalimanı yap-işlet-devretlerinde de benzer şeyler konuşuluyordu, deniyordu ki: "Efendim, niye önceden ihale yapıyorsunuz, niye imtiyaz hakkı ihalesini önceden yapıyorsunuz?" TELEKOM gibi büyük bir şirket, bu ülke için değerli olan bir şirket eğer dört sene sonra imtiyaz hakkı bitip yeniden bir imtiyaz hakkıyla yola çıkacaksa bunun kararı bir günde verilmez, bunun kararı bir günde yapılmaz.

### X

Sayın Başkan, rakibimizin öne sürdüğü "hızlı karar alma" argümanı, aslında stratejik planlama eksikliğinin bir yansımasıdır; çünkü belirsizlikten kaynaklanan gecikmeler, kamu hizmeti kalitesinden çok daha ağır bedeller talep eder. Telekom gibi devasa bir altyapının yaralanmışlık payı uzun vadede devletimize getireceği katma değeri ve teknolojik sıçramayı kurtarmak adına, ihale sürecinin zamanında başlatılması kaçınılmaz bir stratejik zorunluluğudur. Yapılış-satış modeli, sadece yasal çerçeveyi değil, aynı zamanda ekonomik dengeleri de korumak için ileriye dönük projeksiyon gerektirir; aksi takdirde gelecekte ortaya çıkacak yatırım boşluğu, bugün alınacak önleyici tedbirleri anlamsız hale getirir. Bu nedenle, emsallerdeki uygulamalarla uyumlu olarak ihale süreçlerini zamanında başlatmak, yargısal denetim mekanizmalarını da etkilemeden hizmet sürekliliğini ve ulusal çıkarları garanti altına alan en doğru yaklaşımdır.

### Y

Biraz önceki konuşmacının ifadesiyle, "Telekom'un imtiyaz belgesi bir gecede alınıyor." şeklinde bir ifade kullanıldı. Ben o ifadenin doğru olmadığını düşünüyorum çünkü Telekomun imtiyaz sözleşmesi onaylanırken yargı süreci içerisindeydi. Dolayısıyla, o anlamda bir yanlışlık söz konusu değildi. Ayrıca, ben de az önce ifade ettim, o süreçte Telekomun herhangi bir sorunu olmadığı yönünde bir tutanak vardı. Bu tutanağa rağmen, yine de yargı sürecindeyken imtiyaz sözleşmesini onaylamadık.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: =
- Reasoning: =
- Less repetition: =
- Overall: =

---

## Pair 38 · Enerji

**Opponent's speech:**

> …üretimi, hane halklarını, bireyleri hiçbir zaman enerjisiz bırakmadık ve bundan sonra da bırakmayacağız inşallah. Sadece, geçende de ifade ettiğim gibi -konuşmacının biraz önce ifade ettiği gibi değil olay- İran tarafından bizzat yazılı bir şekilde verilen, iletim hatlarında ortaya çıkan arıza nedeniyle bir süre gaz akışının durdurulacağına dair çok net bir yazı ve ifade var. Bunun aksini ifade etmek doğruyu söylememektir; o yüzden, bunu, doğruları ifade etme adına, hepinizin bilmesi adına ifade etmek durumundayım. Diğer taraftan, değerli arkadaşlar, özellikle -geçen konuşmamda da ifade ettim- biz hane haklarıyla ilgili her türlü tedbiri aldık. Doğal gazda 4 liranın 3 lirasını kamu kaynaklarından karşılıyoruz ve sadece 1 lirasını vatandaşlarımız ödüyor.

### X

Sayın Başkan, rakibimizin "gaz akışının tamamen durdurulacağı" şeklindeki keskin ifadesi, kriz anında halka güven vermek yerine paniğe yol açacak çaresizlik ve yanlış bilgiyi yansıtmaktadır. Doğru olan şudur ki, İran kaynaklı teknik arızalar yaşanmış olsa da, devletin proaktif müdahalesiyle bu kesintiler kısa sürede aşılmış ve tedarik zinciri geri normal seyrine dönmüştür. Vatandaşımız için kritik önem taşıyan doğal gaz faturasındaki oranla ilgili olarak, rakip beyanın "üretimde hiçbir aksaklık yaşamadığımızı" vurgulamak, mevcut arz güvenliğinin sağlanmasını teyit eder niteliktedir. Bizler de enerji güvenliğini sağlamak adına tüm lojistik yolları açık tutmuş, hane halklarının sıcaklığını korumak adına kamu kaynakları üzerinden destek mekanizmalarını devreye sokmuştur. Dolayısıyla, gerçek durumu yansıtan yaklaşımımız, hem teknik zorlukların üstesinden gelmek hem de vatandaş bütçesine en az yükü bindirmek üzerinedir.

### Y

Sayın Başkan, sayın hatip, "Bunu, yanlış bilgilendirme olarak kabul etmeyeceğiz." dedi ama ben size şunu söylüyorum: Ben burada Türkiye'nin gerçeklerini anlatıyorum. Ben Türkiye'nin gerçeklerini anlatırken sizi de bu gerçeği öğrenmekten menetmiyorum. Sayın hatip, sizin ifadenize göre, İŞİD'e karşı terör örgütüne karşı Gazze'yi bombalamış olmanız gerekiyor, bu ülkede.

**Ratings** (X, Y or =):

- Fluency: =
- Answers the opponent: X
- Reasoning: X
- Less repetition: X
- Overall: X

---

## Pair 39 · Eğitim

**Opponent's speech:**

> Sayın Başkan… Tahammülünüz yok anlaşılan, ben söylemeye devam edeceğim. Ben arkadaşlarıma anlatıyorum, dinleyen duyar. Sağ olun Başkanım. Ben çalışıp burs almanın ve bursun neticesinde doktora yapmanın, burslu olarak doktora yapmanın kanun dışı olduğunu bilmiyordum, bunun bir usulsüzlük olduğunu bilmiyordum, usulsüzlük neresinde, onu da bilmiyorum.

### X

Sayın Başkan, rakibimizin "kanun dışı" veya "usulsüz" olduğu iddiası, mevcut Yüksek Öğretim Kurumu yönetmeliğindeki açık hükümlerle tamamen zıddır; devlet tarafından finanse edilen tüm doktora programları yasal çerçevede yürütülmektedir. Sorun, sistemin kendisinde değil, bursluların akademik performans göstergelerinin yeterince değerlendirilmesinden ve süreç şeffaflığının eksikliğinden kaynaklanmaktadır. Bizim talebimiz, bu hakkane sistematiği içinde daha denetimsiz bir yapı oluşturmak değil, özellikle yetenekli ancak ekonomik dezavantajı olan gençlerin fırsat eşitliği için bu usulleri güçlendirmektir. Fikirleri sorgulayan sorularımız, sistemin iyileştirilmesi adına olumlu bir katkı sunmalıdır.

### Y

Evet, burada iktidar partisi grubunun temsilcileri "Usulsüzlük." diyor ama bu usulsüzlüğün ne olduğunu biliyor musunuz? Bu, usulsüzlük değildir. Bunu daha önceki yıllarda Hükûmetlerimiz de yaptı, sizler de yaptınız, bugün de yapıyorsunuz. Yani, bence bu konuda gerçekten çok dikkatli davranmamız lazım çünkü eğitim politikalarını, eğitimin nasıl yürütüleceğini, üniversitelerimizin nasıl yönetileceğini biz de belirledik, yine sizin de görevinizdir.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: =
- Reasoning: =
- Less repetition: X
- Overall: =

---

## Pair 40 · Makro Ekonomi

**Opponent's speech:**

> Yine, Sayın Cumhurbaşkanının muhtarların asgari ücret altında ücret almasına vicdanının razı olmadığını duyduklarında, Sayın Cumhurbaşkanının o güzel vicdanının biraz da emeklilerinin durumunu dikkate almasını ve emekli maaşlarını da en az asgari ücret kadar yapmasını arzuladıklarını ve kendilerini Sayın Cumhurbaşkanının vicdanına havale ettiklerini beyan ettiler. Vatandaşlar "Artık bizi elektrik çarpmıyor, elimize aldığımız elektrik faturaları çarpıyor. Üzerine bir de doğal gaz faturası geldiğinde yıldırım çarpmışa dönüyoruz. Ancak zamanında veya erken yapılacak seçimde, biz de [PARTİ]'yi elektrik çarpmışa döndüreceğiz." diyorlar. Sayın Başkan, değerli milletvekilleri; üç gün boyunca yapılan elektrik kesintileri özellikle organize sanayi bölgesindeki fabrikaları çok zor durumda bırakmıştır.

### X

Sayın Başkan, rakibimizin vatandaşı ekonomik sıkıntılarla yüzleşirken, enerji sorunlarının sadece seçimi etkileyen bir araç olarak sunması, gerçekçi bir analizden ziyade siyasi bir kaçamak gibi görünüyor. Asgari ücret ve emekli maaşları arasındaki eşitsizlik tartışması, makroekonomik dengeyi bozacak aşırı bütçe açıklarına yol açacağı için sürdürülemez bir politika olurdu. Sanayi bölgelerinde yaşanan geçici elektrik kesintileri, uzun vadeli yatırım teşvikleri ve modernleşme süreçleriyle çözülmesi gereken teknik bir meseledir, siyasi bir tehdit değildir. Bu nedenle, enerji politikalarını kısa vadeli seçmen vaatlerine göre şekillendirmek yerine, üretkenliği artıracak stratejik yatırımlara odaklanmalıyız.

### Y

Şimdi, iktidar partisi grubunun söz alan vekilinin yaptığı konuşmada, sayın hatip, sayın milletvekili, "Cumhurbaşkanı olarak, daha önce ifade ettiğiniz gibi, 'Muhtarlarımıza asgari ücreti geçmeyen ücretler verilmesi konusunda vicdanım rahat değil.' demiştiniz. Bu konuda bir açıklama bekliyoruz." dedi. Ben sayın muhalefet grup başkan vekiline şunu söyleyeyim: Sayın Cumhurbaşkanı, şu anda muhtarların sorunlarıyla ilgili olarak 10 tane talepleri var ve bunlarla ilgili olarak bir çalışmayla bunları çözmek için, bunların çözümü için gayret ediyoruz. Bu konuyla ilgili olarak da, bu çözüm sürecini başlattık.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: X
- Reasoning: X
- Less repetition: X
- Overall: X

---

## Pair 41 · Enerji

**Opponent's speech:**

> Dolayısıyla kıymetli arkadaşlarım, 13 ilden 653 arkadaşımız gelip Isparta'mızda arızanın giderilmesi noktasında bizatihi görev almışlardır. Bu vesileyle, olayın gelişmesinden bugüne kadar bizlerle kriz masasında sürekli olarak beraber olan Enerji Bakanımız [KİŞİ]'e, İçişleri Bakan Yardımcımıza, Enerji Bakan Yardımcımıza, Türkiye Büyük Millet Meclisi Başkan Vekilimiz [KİŞİ]'e, Isparta Belediye Başkanımıza ve ekiplerine… …İl Özel İdaremize, AFAD Başkanımıza ve TEDAŞ Genel Müdürümüzle beraber TEİAŞ Genel Müdürümüze, Tarım ve Orman ile ayrıca, DSİ Bölge Müdürlüklerimize, İl Genel Meclisi Başkanlığımıza huzurlarınızda teşekkür ediyorum. Evet, Isparta halkı bir mağduriyet yaşadı, doğru. Hukuk devletinde yaşıyoruz; hukuk, gerekeni mutlaka yapacaktır.

### X

Biraz önce sayın hatip konuşmasında "Enerji Bakanı" diye bir isim zikretti. Enerji Bakanı bu konuda ne yaptı? Yaşanan krizden ne anladı? Sayın hatip, siz de buraya geldiğinizde, burada yaşananları biliyorsunuz. Bizim orada olduğunuza dair bilgileriniz yok. Bir tanesi, Isparta'nın şimdiki belediye başkanıdır. Başka bir tanesi, Isparta Valiliği… …Isparta'da meydana gelen yangından sonra ilk günde ilçe kaymakamını değiştiren bir validir.

### Y

Sayın Başkan, rakibimizin "mağduriyet" tanımının arkasındaki asıl gerçek, kriz masalarında toplanan sayısız bürokratın yerine, sahada acilen çalışılması gereken yetersiz planlama ve önlem eksikliğidir. Kriz anında yapılan toplumsal gösteriler, yönetimin güvensizlik yaratan yetersiz önleyici adımlarına tepki olarak ortaya çıkmıştır. Tarih bize öğretmiştir ki, felaket sonrası övülen koordinasyon, gözetim ve izleme mekanizmalarının önceden kurulmadığı durumlarda zafiyete dönüşür. Biz, bu acıların yaşanmasından sonra değil, enerji güvenliğimizi sağlayacak somut ve zamanında müdahale stratejileri üretilmesi gerektiğine inanıyoruz.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 42 · Makro Ekonomi

**Opponent's speech:**

> Değerli arkadaşlar, biz bu önergede sadece enerji konusuyla ilgili söylemiş olsak da -ki enerji piyasasının sorunlarıyla bağlantılı hâle getirmek istedik önergemizi- esas olarak baktığımızda, bu sermaye grupları metro inşaatından köprü inşaatına, yol inşaatından -efendim- şehir hastaneleri inşaatına kadar, özellikle, başta inşaat alanında çalışan şirketlerin kamu kaynaklarıyla desteklenmesiyle yol verilmiş ve bugünkü gücüne ulaşmıştır. Şimdi, değerli arkadaşlar, bir şey daha söyleyeyim size. Yani bu "5'li çete" falan diye ifade edilen ve sadece ve sadece inşaat sektörü bağlantısı olduğu düşünülen -ki isimlerinde de hani "inşaat" lafı da geçiyor zaman zaman- ama esas olarak baktığımızda bu şirketler artık inşaat şirketi değiller, bu şirketler çok büyük şirketler oldular, enerjiden madene kadar birçok ara ve yatırım malı sayılabilecek olan alanlarda yatırım yaptılar ve büyüdüler.

### X

Sayın Başkanım, biraz evvel ben de söz aldım ve kendisine bir cevap vermeye çalıştım. Benim söylediğim "işletme kazaları", "kaza" denilen şeylerle ilgili… …aslında bunların arkasına bakıldığında gerçekten ciddi bir planlama var, bunu anlamak lazım. Bu kaza haberleri nereden geliyor? Hani, işte, haberler var, sürekli gündemde var; örneğin, "Kazaya karıştı" gibi haberler var ya da başka yerlerde "Yolcu yandı." gibi haberler var. Bu tür haberlerin her biri, aslında, arkasında ciddi bir planlama olduğunu ortaya koyuyor.

### Y

Sayın Başkan, rakibin inşaat sektöründen geleneksel işlevlere evrildiğini ve artık enerji ile madencilik gibi stratejik alanlarda yatırımlar yaptığını öne sürdüğü tez, devletimizin bu devasa konut ve altyapı projelerine yönelik düzenleyici denetim mekanizmalarının zayıflamasıyla doğrudan ilişkilidir. Bu durum, halka ait kaynakların şeffaf olmayan biçimde dağıtılmasında ve rekabetçi piyasaların oluşumunu engelleyen karteldeyken, piyasanın doğal dengesinin bozulmasına neden olmaktadır. Bizim önergemiz, tam olarak bu yapısal esnekliği kırarak; hem kamu kaynaklarının doğru hedeflenmesini sağlamak hem de sanayi çeşitliliği için gerekli olan özgürleşen rekabet ortamını tesis etmeyi amaçlamaktadır. Dolayısıyla, mevcut teklifimizle birlikte bu büyük holdinglerin faaliyet alanlarını sınırlayan, adaleti sağlayan yeni bir çerçeve çizilmiş olacaktır.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 43 · Enerji

**Opponent's speech:**

> Isparta'da yaşanan elektrik kesintisinin sebeplerinin araştırılması üzerine verilmiş araştırma önergesi üzerine söz aldım. Şimdi, Isparta'da 4 ile 7 gün arasında süren elektrik kesintisi oldu ve o kar kış günlerinde vatandaşlar oldukça sıkıntı yaşadılar ve bir vatandaş da yaşamını yitirdi. Şimdi, vatandaş yaşamını yitirdi, bu vatandaşın yaşamını yitirmesiyle ilgili olarak ilk önce bir açıklama yapıldı ve denildi ki: "Bu vatandaş, kalp krizi geçirerek yaşamını yitirmiştir." Kaymakam, bizzat aileyi çağırarak bu açıklamayı yaptırıyor. Arkasından ölüm belgesi yayınlanıyor ve adli tıp raporlarına göre bu vatandaşın donarak yaşamını yitirdiği ortaya çıkıyor ve bütün bu sürecin sorumlusu, müsebbibi tabii ki sizsiniz.

### X

Sayın Başkan, karşı tarafın İsparta'daki elektrik kesintileri nedeniyle bir vatandaşı donarak öldüğünü öne sürmesi, resmi tıbbi bulgularla çelişen ve olayın gerçek sebebini ortadan kaldıran hatalı bir genellemedir; çünkü Adli Tıp Kurumu raporu net bir şekilde vefat eden kişinin kalp krizi sonucu hayatını kaybettiğini kesinleştirmiştir. Bu somut tıbbi veri ışığında, soğuk hava koşullarıyla eş zamanlı gerçekleşen arıza sürecinin doğrudan bir sonuç olduğu halde, halkın bilincine kazınan "donma" söylemi, gerçeklerle tamamen uyuşmayan manipülasyon içeren bir varsayım olarak değerlendirilmelidir. Kaymakamlık makamının aileye yaptığı açıklamanın ardından kamuoyuna sunulan bilgiler, mevcut teknik raporlarla örtüşmediği için doğru olanı yansıtmayan yanıltıcı bir aktarma olmuştur. Bizim öncelikli görevimiz, böyle ciddi suçlamalarla birlikte yapılacak yeni bir inceleme önergesinde, tüm teknik detayların ve meteorolojik verilerin tarafsızca masaya yatırılarak gerçeğe uygun bir rapor ortaya koymaktır. Dolayısıyla, gerçeklerin dışındaki iddialara dayanarak yapılan siyasi saldırıları reddedip, olayın teknik nedenlerini şeffaf bir şekilde araştırmaktan yana olduğumuzu beyan ederiz.

### Y

Biraz evvel hatip İsparta'da elektrik kesintisi nedeniyle donarak vefat eden bir vatandaşla ilgili bir açıklama yaptı ve bunu bize atfetti. Bu konu Hükûmetimizin bilmediği, biz de bilmiyoruz. Bununla ilgili kaymakamlık tarafından açıklama yapılıyor, adli tıp raporları da bununla ilgili. Bunu bizden soruyor, biz burada hiçbir bilgimiz yok.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: X
- Reasoning: X
- Less repetition: X
- Overall: X

---

## Pair 44 · Vatandaşlık Hakları

**Opponent's speech:**

> Bir milletvekiliniz, ya, doğal gazda [PARTİ]'ni suçluyor, elektrikte [PARTİ]'ni suçluyor! Yani yirmi yıldır ülkeyi biz mi yönetiyoruz, siz mi yönetiyorsunuz? Teflon tava gibisiniz, size hiçbir şey yapışmıyor, hiçbir şey. Söylediklerimde, Sayın Başkan, bir tek yalan varsa konuşursun. Eğer [KİŞİ] bu ülkede Ziraat Bankasından bu krediyi çekmemişse, ben yalan söylüyorsam Sayıştay raporu söylemiyor.

### X

Sayın hatip, şunu söyleyeyim, daha önce de söyledim: Bu ülkedeki her vatandaşımız, Türkiye Cumhuriyeti'ndeki herkes aynı haklara sahip. Türkiye Cumhuriyeti'nde herhangi bir kişiye -kimsenin kimliği ne olursa olsun- bir ayrımcılık yapılmaz. Bizim burada ifade ettiğimiz husus, vatandaşa karşı yapılan ayrımcılıklardan bahsetmekti. Benim söylediklerime ilişkin, "Beni dinlemeyenler…" diye bir cevap vermek istemiyorum ama şunu söylüyorum: Benim söylediğim hususu da Sayın hatip tekrar edebilir, tekrar ederken de doğru olanı söylüyor, yanlış olanı söylüyor; bunu kendi vicdanına bırakıyorum.

### Y

Sayın Başkan, rakibim tarihsel bir gerçeği "teflon tavaya" benzeten bu basitlikten uzak yaklaşımıyla, son iki yılın krizinin aslında bizim ne kadar derinlemesine çalıştığımızı gösteren bir kanıtı görmezden gelmektedir. Doğal gaz ve elektrik sektörlerinde yaşanan aksaklıklar, yönetimdeki stratejik hatalardan kaynaklanan sonuçlar olup, bunların sorumluluğu geçmiş dönemlerdeki siyasi kararlarla ilişkilendirilmemeli; çünkü bugün Sayıştay raporlarında yer alan eksiklikler, mevcut hükümetin açıklama yükümlülüğünü ortadan kaldırmaz, sadece daha acil müdahale gerekliliğini vurgular. [KİŞİ] Bey'in kredi talebi gibi somut veriye dayanan iddialarımızı reddetmek, gerçekliğin önünde durmak yerine siyasi manipülasyon yapmak demektir. Biz, halka karşı şeffaf olmak zorundayız; bu yüzden bugünkü bütçe kanunu görüşmelerinde her kuruşun hesabının sorulmasını talep ediyoruz. Unutmamak gerekir ki, çözüm geçmişteki hata excüzesinden değil, bugüne doğru atılacak net adımlardan geçer.

**Ratings** (X, Y or =):

- Fluency: =
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 45 · Makro Ekonomi

**Opponent's speech:**

> Oysa o konuşmayı hep beraber dinledik. [KİŞİ] Bey'in tecrübesiyle, siyasi duruşuyla bunu demeyecek bir kişi olduğunu hepimiz biliyoruz. Orada ifade ettiği cümlenin başında, dünyada bir kriz olduğu, bu krizin doğal olarak Türkiye'mizi etkilediği; "Devletin kendi politikasından değil, dünyadaki krizlerden dolayı bu zamları yapmak durumunda kaldık." şeklinde bir açıklaması vardı. Yoksa, halkı en iyi tanıyan, halkın dertlerini bilen, halkımızın taleplerini en iyi hisseden ekiplerin başında geldiğimizi ifade etmek isterim. Yine, aynı şekilde, [KİŞİ] Bey Başkanımız da "millet iradesi, millet iradesi" diye ısrarla altını çizdi.

### X

Yani, bu açıklamaların, bu ifadelerin, bu açıklamaların nasıl yapıldığına dair de ayrıca şunu söylemek istiyorum: Bugüne kadar Sayın Bakanla yaptığım, Cumhurbaşkanlığıyla yaptığımız konuşmalarda -ki ben bugüne kadar bir defa daha konuşmamıştım Sayın Bakanla, yani bu da ilk kez- onaylıyorum, "evet, doğru." diyorlar, bu konuda hiçbir itirazım yok. Ancak burada "Biz böyle düşündük, biz böyle söyledik." diyerek bu konuyu tartışmaya açmak da maalesef, biraz önce söylediğim gibi, bu ülkenin kamuoyunun ne düşündüğünü bilememek anlamına geliyor. Benim burada sormak istediğim soru şu: Bu zamana kadar, Sayın Cumhurbaşkanımızın, Sayın Başbakanımızın açıkladıkları çerçevede "Bu zamlar çok gerekli." dedikleri zaman bu ülkede yaşayanların yüzde kaçının buna katıldığı konusunda bir bilgim var mı?

### Y

Sayın Başkan, rakibimizin "dünya krizi nedeniyle zorunluluk" ilkesini, aslında planlı bir mali disiplinsizliğin ve iç politika hatalarının dış dünyaya yıktığı bir bahane olarak görmemiz gerekir. Tarih boyunca küresel piyasaların dalgalanmalarına karşı daha dirençli olan ekonomiler, ancak kendi yapısal sorunlarını çözmeyen yönetimlerde bu bahaneler altında aşırı enflasyonist uygulamalara gitti. Millet iradesi, sürekli değişen fiyatlarla ve satın alma gücünün erimesiyle değil; istikrarlı bir büyüme ve adil gelir dağılımıyla sağlanır. Bu yüzden, mevcut artırım kararları dünya şartlarından ziyade, uzun süredir sürdürülemediği makroekonomik dengelerin yeniden tesis edilmesinde acilen başarılması gereken bir görevdir.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 46 · Makro Ekonomi

**Opponent's speech:**

> Meclisi göreve çağırıyoruz. Görülmemiş bir ekonomik buhran yaşıyoruz. Kendinize gelin beyler! Gelin, toplum yararına, halk için kararlar alalım. Temel insan hakları olan elektrik, doğal gaz, su ve internet faturaları ödenmedi diye hizmetler kesilmesin; elektrik, doğal gaz bu kışta kıyamette kesilmesin, her haneye 250 kilovatsaat bedelsiz elektrik sağlayalım diyoruz, kulaklarınızı kapatıyorsunuz.

### X

Değerli arkadaşlarım, Türkiye'nin en büyük sorunu şu anki hükûmetlerin politikalarıdır. Ona göre bütçeyi yapın. Herkesin ihtiyacı var. Bizim burada yaptığımız çalışmalar da zaten o anlamda ama siz orada "Elektrik faturasını ödemeyenlere de hizmet devam etsin." diyorsunuz. Peki, elektrik faturasını kim ödeyecek?

### Y

Sayın Başkan, rakibimiz "toplumun yararı" adına herkesi 250 kilovatlık ücretsiz enerjiye kavuşturma hayali kurarak gerçekçi mali tablolarımızı görmezden geliyorum. Bu sözde "insani yardım", bütçe açıklarının derinleşmesine yol açacak ve sürdürülebilir kalkınma hedeflerimizi yok edecek finansal bir iflas budur. Gerçekten halka hizmet etmek, başkalarının emekleriyle değil, adil vergi sistemi üzerinden sağlam bir büyüme modeliyle gelir kaynağı yaratmak demektir. Kış aylarında sadece belirli sosyal gruplara yönelik hibe programları yürütülmeli ki, tüm nüfusun servetini tüketen bir politikayla birlikte ilerleyemeyelim. Lütfen bu kısa vadeli ve masraflı çözümden kaçınarak, uzun vadede hem ekonomiyi güçlendiren hem de herkesin erişimine açık makroekonomik dengeler üzerine odaklanalım.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: =
- Overall: Y

---

## Pair 47 · Tarım

**Opponent's speech:**

> Toprak Mahsulleri Ofisi düzenleyici bir kuruluş olarak fındık mübayaası yapmıştır. Aldığı fiyatlar da [KİŞİ]'nın dediği gibi değil… 26,5 lira Levant kalite ve 27 lira Giresun kalite fiyat ilan etmiştir. Açıkladığı satış fiyatı ise 39 lira olarak 20 bin ton ihaleye çıkmış. Aradaki kredi maliyetleri, diğer bütün maliyetler dikkate alındığında ve özellikle de fındığın ihraç ürünü olması hasebiyle piyasa düzenleyicisi kurum olarak TMO'nun bu fiyatı uygun bir fiyattır.

### X

Sayın hatip, ben şunu söyledim: Şu anki durum, şu anki durum böyle. Sonraki dönemlerde başka şey olabilir. Benim söylediğim, "TMO fındığa 18 liradan alıyor." dedim, "Bu fındıklar, Türkiye'de toplanıyor mu?" dedim. Bu fındıkları kim topluyor? Onu soruyorum ben. Bunu açıklamıştınız ama açıklayamadınız. İhaleyle alıp, sonra satarken daha yüksek fiyat verebiliyor. Bu işte sorun orada.

### Y

Sayın Başkan ve değerli arkadaşlar, rakibimizin TMO'nun düzenleyici bir kurum olduğunu ve yüksek ihale fiyatının piyasa gerçeklerine uygun olduğunu iddia etmesi, aslında tarım ürünlerinin devlet tarafından ticaretten çıkarılıp zamlanmış bir hizmete dönüştürüldüğünün işareti olarak okunmalıdır. Rakip, üretim maliyetlerini ve kredi faizlerini gerekçe göstererek fındıkta uygulanan bu "mübayaa" sistemini meşrulaştırırken, üretici çiftçiye elindeki ürünün dünya piyasalarında ne kadar satılacağını bilemediği için mağdur edilmektedir. Düzenleyici kurum olarak TMO'nun görevi fiyatları sabitlemek değil, arz-talebi dengelerken üreticinin haklı beklentisini karşılamaktır; ancak mevcut 39 liralı fiyat ilanı, 26,5 ile 27 lira bandındaki gerçek piyasa değerinden uzaklaşarak çiftçinin emek karşılığını gasbetmektedir. Bu yaklaşım, hem düzenleme mekanizmasının bozulmasına hem de küçük üreticilerin gelir kaybına neden olan hatalı bir politikadır. Dolayısıyla, fındık mübayaası sisteminin derhal yeniden gözden geçirilmesi ve fiyat belirlenmesinde üretici lehine esneklik sağlanması zorunludur.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 48 · Makro Ekonomi

**Opponent's speech:**

> Tarımda destekleri artırıyoruz; üre, çay, CAN, amonyum sülfat gübrelerinde yüzde 30, karma hayvan yeminde yüzde 12… Pancar üreticisine ödemeler bir ay öne çekildi. Pancar alımında ton başına 15 TL prim ödenecek. Gıda ürünlerinde KDV yüzde 8'den yüzde 1'e düşürüldü. Destekler için Sayın Cumhurbaşkanımıza ve Bakanlar Kuruluna teşekkür eder, saygılar sunarım.

### X

Sayın vekilimiz, tarım alanındaki destek oranlarının artırılması ve pancar alım primine ek ödeme yapılması, mevcut bütçe sıkışıklığı altında kamu kaynaklarının verimsiz dağılımına işaret etmektedir. Gıda fiyatlarındaki aşırı dalgalanmalar nedeniyle KDV'nin %8'den %1'e düşürülmesi kararının ise enflasyonun kontrol dışına çıkmasına yol açacağı konusunda temkinliyizdir. Bu tür teşvikler, sürdürülebilir kalkınma stratejisi yerine kısa vadeli popülist önlemler olarak algılanarak uzun vadede mali disiplin açısından risk taşır. Üreticiye ulaşacak kaynakların miktarından ziyade, bu fonların hedeflenmiş sektörlerdeki üretim artışlarına ne kadar katkı sağladığına odaklanmalıyız. Somut verilerle kanıtlanmış, verimlilik odaklı politikalar üretmek yerine sadece rakamları şişirmek, milli ekonomiye zarar verecektir.

### Y

Sayın Başkan, değerli milletvekilleri; tarım sektöründe son yıllarda yapılan uygulamalarla tarımsal üretim artmış ancak bu artışın önemli bir kısmı ithalatta kullanılmıştır. Bu nedenle de iç tüketim talepleri karşılanamamıştır. Tarımda üretim artmasına rağmen fiyatlar her geçen gün daha da yükselmektedir. Üreticiye yönelik olarak uygulanan teşvik programları yerine daha çok ithalatçıya yönelik teşvikler verilmiştir.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: X
- Reasoning: X
- Less repetition: X
- Overall: X

---

## Pair 49 · Dışişleri

**Opponent's speech:**

> Özellikle, Rusya ile ABD arasındaki tarihsel çelişkiyi kullanan, tarihsel çelişkiyi kendisi için bir fırsat olarak gören anlayış, en nihayetinde günün sonunda aslında şunu hedefliyordu: Kürtler kazanım elde etmesin. Evet, kâh Rusya'ya yanaşırken, kâh ABD'ye yanaşırken, kâh NATO parçası, NATO'nun bir üyesi olduğunu ifade edip, kâh "NATO'ya muhtaç değiliz, bizi niye NATO'yla sınırlandırıyorsunuz." diye ahkâm keserken, en nihayetinde temel motivasyonu Kürtlerin kazanımlarını engellemek, güneydeki olası statüyü, kuzey Suriye'deki olası statüyü engellemek ve tabii ki aslında, Türkiye'deki Kürtlerin kazanımlarını, demokratik siyasetteki kazanımlarını geriletmek üzerine bir pozisyon aldığını çok iyi biliyoruz. Bu çelişkileri kullanma meselesi sürekli gelip Kürtlere takıldığı için, işte, günün sonunda Kürtlerin kaybetmesi için tavizler, Kürtlerin kaybetmesi için yanlış ve yanılgılı pozisyonlar da alınmıştı ki biz, bunu, en özet şekliyle, aslında IŞİD Kobani'ye saldırdığında gördük.

### X

Sayın Başkan, değerli arkadaşlar; "Kürtlerle ilgili" denildiğinde burada bir yanlış anlaşılma söz konusu olabiliyor. Öncelikle, ben Kürtlerle ilgili hiçbir zaman bu ülkede bir ayrımcılık yapmadığımı söyledim, söylüyorum, söylemeye devam edeceğimi de ifade ediyorum. Ben, Türkiye Cumhuriyeti devletinin her vatandaşı, bütün vatandaşlarıyla aynı hukuk önünde eşitliği savunuyorum, bunun için de mücadele veriyorum. Kürtlerle ilgili, bölge yönetimiyle ilgili, daha önce söylediğim gibi, Türkiye Cumhuriyeti devleti her şeyden önce, bir bütün olarak, millî devletimizdir, hepimizin ortak vatanımızdır ve onun içinde yaşayan herkes birbirine saygılı olmalıdır. Eğer bu saygı çerçevesinde birbirimize karşı hakaret etmezsek, eğer saygılıysak ve farklılıklarımızı kabul edersek, o zaman bu ülkedeki sorunlar da çözüme kavuşacaktır.

### Y

Sayın Başkan, rakibim dış politikada gösterilen esnekliği, Kürt haklarının engellenmesi amacıyla yapılan bir stratejik taktik olarak nitelendirmesi, uluslararası ilişkilerin karmaşık dinamiklerini basitleştirerek görmezden geliyordu. Oysa Kürt halkının tarih boyunca yaşadığı bölünebilirlik, coğrafi dağılım ve uluslararası güç dengeleri içindeki konumu nedeniyle, bu büyük güçler arası çelişkilerden yararlanmak; Kürtlerin bağımsızlık veya otonomi taleplerini somutlaştırmak için elverişsiz koşulları yaratmanın doğal sonucudur, kasten yapılmaz bir hata değildir. Kobani'de yaşanan trajedi, bu jeopolitik oyunların acı bedeli olsa da, bugün küresel terörle mücadelede ortak paydamızda olan Kürtlerin rolünü göz ardı etmek, aynı terörü hem kendi topraklarımızda hem de komşularımızda tekrar canlandıracaktır. Dolayısıyla, dış politika ourmanında Kürt sorununa insani ve demokratik ilkelerle yaklaşmamızı savunmak, ideolojik bir zihniyetten ziyade, bölgedeki istikrarın ve barışın sürdürülebilirliğinin tek garantisi olduğundan kaynaklanır. Biz, fırsatçı siyaseti değil, adalet ve güvene dayalı gerçekçi bir diplomasi tercih ediyoruz.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: Y
- Reasoning: =
- Less repetition: Y
- Overall: Y

---

## Pair 50 · Tarım

**Opponent's speech:**

> Dün, Trabzon Milletvekili [KİŞİ] Bey Toprak Mahsulleri Ofisinin fındık satışıyla ilgili bir açıklamada bulundu. Burada eksik ve doğru olmayan bilgiler var, onları düzeltmek istiyorum. Toprak Mahsulleri Ofisi düzenleyici bir kuruluş olarak fındık mübayaası yapmıştır. Aldığı fiyatlar da [KİŞİ]'nın dediği gibi değil… 26,5 lira Levant kalite ve 27 lira Giresun kalite fiyat ilan etmiştir.

### X

Sayın hatip "Toprak Mahsulleri Ofisi fındıktan dolayı mübayaayı açtı." dedi. Bunu kabul ediyoruz ama bu mübayaanın miktarının 10 bin ton olduğunu bizden önce ifade ettiğim bir yetkili söyledi, daha sonra tekrar 30 bin ton diye bir bilgi verdi. Yani ne kadar fındığın satılacağı belli değil. Bunlardan herhangi biri doğruysa o kusura bakmayalım. Bizim burada söyleyeceğimiz şudur: Fındık üreticileriyle ilgili bir soruşturma başlatıldı, bir komisyon kuruldu.

### Y

Sayın Başkan, rakibimizin "düzenleyici kurum" tanımında kritik bir kavram karmaşığı yaratmış; çünkü TMÖ sadece piyasanın düzenini sağlamakla kalmaz, aynı zamanda üreticinin elde edeceği fiyattan tamamen sorumlu olan bir **satıcı**dır. Üreticiyi korumak adına devletimiz bu yıl hem Levant (26,5 TL) hem de Giresun (27 TL) kalitesine özel teşvikli fiyatlar belirlemiş olsa da, gerçekçi piyasa koşulları ve uluslararası rekabet baskısı nedeniyle bu fiyatların uygulanabilirliğini ciddi anlamda sorgulamamız gerekir. Bu nedenle, sadece ilan edilen rakamlara değil, çiftçinin eline geçecek net kar marjına odaklanarak, mevcut fiyat politikasının sürdürülebilirliğinin yeniden gözden geçirilmesi şarttır. Bizim önceliğimiz, üreticiye vaat edilen bu tabii fiyat garantisinin, sonradan oluşabilecek piyasa risklerinden korunarak somut hale gelmesidir. Aksi takdirde, devletimizin düzenleme çabaları, aslında üreticimizi yeni bir belirsizlik bataklığına itecektir.

**Ratings** (X, Y or =):

- Fluency: =
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: =
- Overall: Y

