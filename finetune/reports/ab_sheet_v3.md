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

## Pair 01 · Hükümet İşleyişi

**Opponent's speech:**

> Biz de [PARTİ] Grubumuz adına Meclis Başkan Vekilimizin görüşü doğrultusunda lehe görüşümüzü bildiriyoruz, bizden önceki konuşmacımız [KİŞİ]'ın İç Tüzük'le ilgili açıklamalarına aynen iştirak ediyoruz. Üzerine şunu söylememiz gerekir: [PARTİ] Grup Başkan Vekili [İTTİFAK]'nın komisyonlardaki çoğunluğundan bahisle buradaki itirazlarından netice alamadıklarından bahsetti; aslında tam da demokrasi budur. Bir kanun, bir itiraz komisyonlarda görüşülürken oradaki çoğunluğun verdiği kararla, Türkiye Büyük Millet Meclisimizdeki çalışmalarda olduğu gibi, bu almak istediğiniz neticenin sonucunu alamadığınız anlamına gelmiyor çünkü Meclisin denetim mekanizmaları ve itiraz mercileri her aşamada var. Biraz önce Vekilimiz de söyledi, İç Tüzük 38 de aslında bu konuda açıkça bir yetki veriyor, "Komisyonlara gelen işlerde öncelikle Anayasa'ya uygunluğu denetlenir, daha sonra işin esasına geçilir." diyor. Bu, birinci denetim mekanizması aslında.

### X

Sayın Başkanım, ben burada çok basit bir şeyi ifade ettim, Anayasa'ya aykırılık ileri sürülen bir düzenlemeyle ilgili olarak -Anayasa'da açıkça belirtilmiştir- Anayasa Mahkemesinin kararının alınmasını beklememiz lazım. Şimdi, burada Anayasa Mahkemesinin kararı yokken, Mecliste yapılan itirazların sonuçlandırılması üzerine o itirazları kabul edip etmediğini veya reddettiğini bilemiyoruz ama bizim burada Anayasa'ya aykırılık tespit ettiğimiz için, o nedenle Anayasa Mahkemesinin vereceği kararın ne olacağına bakarak bu işlerin sonuçlandırılmasının gerektiğini söyledim. Sayın Başkanım, burada ısrarla, Komisyonlar Kurulu içerisinde -yoksa komisyonlarda da yok- Anayasa'ya aykırı olan bir düzenlemenin anayasal niteliğine binaen, komisyonlarda da Mecliste de Anayasa'ya aykırılığı ortadan kaldırmaya yönelik çalışmalar yapılması gerekiyor.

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

Tabii, ben de sizin grupla ilişkilerinizi çok iyi biliyorum ama bu konuda -hakkında ne söylediği önemli değil- bu kadar hakarete tahammül edilemez. Benim burada yaptığım konuşma, Türkiye'nin gerçeklerini anlatmak yönündedir. Sizin yaptıklarınızı da anlatmaya çalışıyorum. Bu arada, biraz evvel "Çetelerle mücadele eden bir parti." dediniz. Siz, bu ülkede hiçbir şey yapmayan, hiçbir şey üretmeyen bir partisiniz. Sizler sadece çete işbirlikçisi olan bir partisiniz. Bakın, sizden önceki iki tane Başbakanınızdan bile daha kötüsünüz. Her gün yüzlerce insan ölüyor, binlerce insan ölüyor. Siz ne yapıyorsunuz? İstatistikleri değiştiriyorsunuz. Bunu söylemek zorundayım çünkü Türkiye'de, size göre, her gün yüzlerce insan ölüyor.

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

Sayın Başkan, şunu belirtmek isterim: Ben, gerçekten, Türkiye'nin bütün siyasi partilerine saygılı bir anlayış içerisindeyim. Ancak, özellikle bu Parlamentoda konuşurken, kendileri adına konuşurken, bir bakıma "biz" diye, bir bakıma "Biz 128 milyonluk bir rakamı açıklamaya çalıştık." diyerek de bunu kabul etmemiz mümkün değil. Yani, sizin söylediğiniz gibi, ben "Bu rakamları açıklayacak bilgim yok." demek istemedim. Bunu, doğru anlamayabilirsiniz, yanlış anlamayabilirsiniz. Ama, ne zaman ki bir rakam söylüyorum, onu, gerçek bilgilere dayandırmak istiyorum. Dolayısıyla, şimdi, biz [PARTİ]'nin iktidar partisi olarak, 617 milyonluk bütçeyi hazırladığımızda, hazineye giren ve çıkan para akışlarını, nereye harcandığını, nereye ayrıldığını, her şeyini, herkesin görmesi için, halkın görmesi için, Meclisin görmesi için kamuoyuna açmıştık.

### Y

Sayın Başkan, rakibimizin "somut bilgi" talebi aslında siyasi bir kaçamak değil, şeffaflığın gereği ile tam tersine, biz 128 milyonluk kalemi detaylıca, kalem kalem Genel Kurul'a sunduk. Rakip beyanların aksine, bu fonun dağılımındaki kayıtlar mevcut bütçe tasarısında yer alıyor ve tartışma konusu değildir; iddia edilen eksiklikler, raporun kendisiyle çelişmektedir. Bizim teklifimizde amaç, kamuoyunun ve Meclis'in tüm detaylara erişimini sağlamak; eğer rakibimiz somut bir belgesiz ispat sunmaya devam ederse, bu durum sadece sözlerinin boş olduğunu gösterir. Bu nedenle, yurtdışı yatırımlarını teşvik etmek adına bu kaynakları yurtiçi ticarete aktarmak için tasarladığımız teklifi, gerekçesiyle birlikte kabulüne sunarız.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: Y
- Reasoning: =
- Less repetition: Y
- Overall: Y

---

## Pair 04 · Makro Ekonomi

**Opponent's speech:**

> Size sordu Grup Başkan Vekili, bir tek cevap vermiyorsunuz. Size sordu Sayın Grup Başkan Vekili. "Manipülasyon" deyip o kadar adama dava açtınız. Beyler, bayanlar; [KİŞİ]'a inandı millet. [KİŞİ] -bak, tekrarlıyorum- "Faizi düşüreceğim." diyor, enflasyonu patlatıyor, üstüne, üstelik "İhracat bizim için önemli, kur önemli değil." deyip o gece çıkıp piyasalar kapandıktan sonra "kur garantili mevduat" diye şapkadan tavşan çıkarıyor.

### X

Sayın Başkan, rakibimizin bahsettiği "manipülasyon" iddiası, piyasa dinamiklerine müdahale etmek yerine makroekonomik dengeleri koruma çabası olarak değerlendirilmeli; çünkü kur garantisi, döviz kurlarındaki aşırı dalgalanmaların ihracatçı sektörü ve cari açık üzerindeki yıkıcı etkisini önlemek adına gerekli bir stabilite aracıdır. Düşük faiz ortamının enflasyonu tetiklemesi riskini taşıdığı halde, bu politika seçeneğinin enflasyon beklemesiyle doğru orantılı bir fiyat stabilitesine ulaşmak için vazgeçilmez olduğu unutulmamalıdır. Rakibimiz, bu stratejik hamlenin kısa vadeli maliyetini görüp uzun vadeli büyüme potansiyelini gözden kaçırmış bulunuyor. İhracatımız için hem rekabetçi bir döviz kuru hem de istikrarlı bir iç talep ortamı şarttır; mevcut politika tam da bu iki unsuru aynı anda sağlamayı hedeflemektedir. Dolayısıyla söz konusu tedbir, piyasaları manipüle etmekten ziyade, ekonomik sistemin toparlanmasını sağlayacak gerçekçi bir müdahaledir.

### Y

Siz de benim işime baktınız, ben de sizin işinize bakıyorum. Sizin kuruşa bakışınızı da bilirim. Yüzde 30'luk kur artışından bu kadar memnun olmamışsınız. Benim burada faize karşı çıkmadığımı söylemiştim. Benim önergeyi geri çekmemin sebebi şu: Bakınız, ben "Kur garantili mevduat" dediğimde "Bu ne? Şapkadan tavşan çıkarıyorsun." dediniz. Siz biliyorsunuz ki böyle bir şeyi Türkiye'de hiç kimse yapmadı. Ben de "Kur garantili mevduat" diyorum çünkü Merkez Bankasının yaptığı gibi bir şeyi yaptım, bir bankanın mevduatı var, ona yüzde 12 faiz veriyorsunuz ama kur garantiyle beraber yüzde 12'ye ek olarak yüzde 3'lük bir risk primi alıyorsunuz. Yani kur yükseldikçe bankaya daha az ödüyorsunuz, kur düştüğünde bankaya daha fazla ödülüyorsunuz.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: X
- Reasoning: X
- Less repetition: X
- Overall: X

---

## Pair 05 · Makro Ekonomi

**Opponent's speech:**

> Evet, yeni yılın ilk günlerinde Meclis açıldı ve yeni yılda olabildiğince herkes birbirine mesaj atmaya başladı. Mesajlarda genellikle barış, huzur, sağlık, mutluluk, başarı dileklerinde bulundular ve yılın son günlerinde en çok konuşulan konu ekonomiydi, krizdi; ne durumdayız, ne yapabiliriz? Herkes televizyon başında veya telefonlarında "Döviz fiyatları ne oldu, yaşam nasıl devam edecek, önümüzdeki yıla nasıl gireceğiz?" diye merak ediyordu ve Asgari Ücret Komisyonu toplanıyor, ne olacak deniyordu ve dolar 18 lirayı bulmuştu. Bir açıklama yapıldı; asgari ücretle ilgili bir artış ve artı, doların düşüşüyle ilgili, mevduatı bağlamayla ilgili bir düşüş. Ama peşinden yılın ilk günleri mutlulukla beklenirken, bir hayal kurulurken vatandaş krizin ne kadar kötü olduğunun farkındaydı ve yılın ilk sabahı uyandığında elektriğe, doğal gaza, motorine, benzine, yakıta zamlar açıklandı ve peşinden bütün zamlar geldi.

### X

Sayın Başkanım, [KİŞİ] Bey'in ifade ettiği hususlara gelince: Doğrusu, bütçeye ilişkin her şeyi bilen biri olarak bu konuda bilgim var ama burada, muhalefetin de bütçeyi görüşmesi lazım. Bizim iktidarımızda iktidar partisi olarak bütçenin birinci okumasını yaptık, muhalefet partilerinin oylarıyla reddettiği için iki tane daha okuma yaptık ve bu okumalarda da biz bir değişiklik yapmadık yani onlar kendi önerilerini koydular, onları da onlarla birlikte reddettik. Yani o anlamda, iktidar partisi olarak biz, bütçede herhangi bir değişikliğe gitmedik. Diğer taraftan, bütçeye ilişkin değerlendirmelerimizden de bahsetmek istiyoruz. Değerli arkadaşlar, biz bütçeyi şu şekilde görüyoruz: Bütçe, Türkiye Cumhuriyeti devletinin ekonomik kaynaklarının yönetimi ve ülke kalkınmasının planlanmasıdır. Bu çerçevede, bütçeyi hazırlarken Türkiye'deki mevcut durumu analiz etmiş, dünya genelinde yaşanan gelişmeleri dikkate almış, ülkemizde karşılaşılan sorunları tespit etmiş, bunların çözümüne yönelik stratejiler belirlemiş ve tüm bunları içeren bir bütçeyi hazırlamıştır.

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

Sayın Başkanım, bu konuda çok net bir cevap var. Sayın Başbakanımız dün burada açıkça ifade etti, "Bakanlar Kurulu kararıyla sıfırlanmıştır." diyor. Bakın, şunu söylüyorum: Bir iktidar partisi olarak bizim de değerli arkadaşlarımızla birlikte her türlü yanlışlığı ortaya koyduğunuza itiraz edeceğiz ama sizin burada böyle, saygısızlık göstererek, hakarete yönelik ifadeler kullanarak -biraz önceki konuşmanızda da görüldü- kendisine ve ailesine hakaret etmek suretiyle bunu izah etmeye çalışmanız doğru değildir. Biz bu konuyla ilgili bütün detayları Meclise, halka ortaya koyduk.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 07 · Makro Ekonomi

**Opponent's speech:**

> İktidarın tek adam rejiminde ısrarıyla ortaya çıkan krizler sebebiyle artan yoksulluk her geçen gün kendini hissettirirken hayatın her alanında her gün yeni zamlarla güne başlıyoruz. Halkın bu mağduriyetlerine rağmen, on dokuz yıldır ülkeyi tek başına yöneten iktidar o kadar çok mağdur oluyor ki KPSS'de derece yaptığı hâlde atanamayan gence, doğal gazı açamadığı için evde Eskimo gibi yaşayan vatandaşa, ucuz ekmek kuyruğunda ömrü heba olan gariban halkımıza mağdur olma sırası gelmiyor. İktidarın yönetim şeklinin ismi "mağduriyet", ülkenin ismi de "zamistan" olarak anılmaya başlandı. [PARTİ] iktidarının son bir ayında elektrik kesintileri sebebiyle 2 yoksul ailenin 2 yoksul çocuğu hayatını kaybetti. Bu yoksulluğa, bu yoksunluğa, bu geleceksizliğe sebep olan iktidardan kurtulma vakti; yeter artık diyoruz.

### X

Sayın Başkanım, rakibinizin acımasız suçlamaları yerine, gerçek veriler ışığında bakmak gerekir: Geçmiş beş yılda enflasyonist baskılar altında sabit kalan reel gelirlerimiz, bugün uyguladığımız makroekonomik istikrar politikaları sayesinde ilk kez yükselmeye başlamıştır. Elektrik kesintileri ve diğer altyapı sorunları, bilinçsiz yönetimin değil, yıllarca atlanmayan yatırım taahhütlerinin nihai bedeli olarak kabul edilmelidir. Yoksulluğun kök nedenleri sadece yönetim biçimi değil, küresel ekonomik dalgalanmalarla birlikte iç dinamiklerin düzgün ayarlanmamasından kaynaklandığı için, çözüm tek adam rejimini reddetmekten ziyade, şeffaf ve teknik uzmanlığa dayalı sürdürülebilir bir ekonomi modeline geçmektir. Biz, halkın refahını riske atmaktan ziyade, mevcut krizleri aşarak gelecek nesiller için güçlü bir temelin atılmasını hedefliyoruz.

### Y

Tabii, ben şunu ifade etmek isterim: Biraz önce konuşan arkadaşımız, bizim partiye mensup olmayan arkadaşımız, bizim partimizle ilgili "tek adam rejimi" dedi, bununla ilgili birkaç kelimeyi de paylaşmak istiyorum. Biz Türkiye'de, Türkiye'yi ileriye taşıyacak bir siyasi liderlik anlayışına sahip bir partiyiz. Şimdi, siz, "Tek adam rejimi." diyorsunuz. Önce, o bakışı düzeltelim. Bakınız, biz, bütün partilerle işbirliği yapmaya çalışıyoruz. Türkiye Büyük Millet Meclisindeki sayıları da herkes biliyor, bütün partilerin Meclisteki temsilcisi var. Biz, bütün partilerle birlikte ülkede kalkınmayı, istihdamı, barış ve kardeşliğin peşindesiniz. Biz, sadece iktidar değil, muhalefet partilerine de destek veriyoruz.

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

Yani, buradaki tartışmanın tamamı şunu ortaya koyuyor: Bir yanda "FETÖ terör örgütü" diye bir kavram var, onu da hiçbir şekilde kabul edemeyen bir anlayış var. İkinci tarafta ise, o örgütün olduğu gibi kabul eden ama aynı zamanda bu örgütten etkilenerek bu ülkeyi iktidara getirdiğini kabul eden bir anlayış var. Bu iki taraf arasındaki tartışma devam ediyor. Ama biz burada neye inanıyoruz? Bizim inancımız şu: Türkiye'de terör örgütleri vardır, bunlar çok sayıda terör örgütüdür. Bunların içinde bir tanesi FETÖ olarak adlandırılıyor. Ve bu örgütün işlerini yaparken, işlerini yürütürken, siyasi parti olan [PARTİ]'den etkilenmesini veya etkilemesini kabul etmiyoruz. Bu konuda, bu konuda bir kararsızlık içerisindeyiz, buna inanmıyoruz.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: X
- Reasoning: =
- Less repetition: X
- Overall: X

---

## Pair 09 · Enerji

**Opponent's speech:**

> Ve yine aynı sıralarda, yine buralarda yer alacaksınız. Değerli arkadaşlar, kanun teklifimizle… Dünya ticaretinin farklı boyut kazandığı, lojistik ve taşımacılığın her geçen gün öneminin arttığını görmekteyiz. Bu hızlı değişim sürecinde oluşan fırsatları değerlendirme kabiliyeti olan ülkeler gelecek yıllarda dünya ticaretinde söz sahibi olacaktır. Bu amaç doğrultusunda özelleştirme kapsamında olan liman işletmelerimizin işletme yatırımlarının hızlı değişen ve büyüyen dünya ticareti karşısında kapasite artışının sağlanması ve bu ticaret genişliğine hazır olması gerekmektedir.

### X

Sayın Bakan, sizin de çok iyi bildiğiniz gibi, Türkiye'nin ilk özel sektöre devredilen limanı, İstanbul'daki Haydarpaşa Limanıydı. Haydarpaşa Limanı'nda da sizler tarafından öngörülen süre dolmadan 3 ay önce 18 Şubat tarihinde Türkiye Büyük Millet Meclisi kararıyla ihale iptal edildi ve yeniden ihaleye konuldu. İhaleye giren firmalar arasında "A" grubuna giren firmalar var, "B" grubunda da firmalar var. Bütün bunlara rağmen Sayın Bakana sormak istiyorum: Haydarpaşa Limanı'na 2007 yılı sonunda devir edilecek mi? Devir edilmezse bu işe neden 2007 yılında başlamak için acele yapıldı? Eğer bu işe acele yapılıyorysa bunun sebepleri nelerdir? Neden 1 yıl beklenmedi? Bunların cevaplarını bekliyorum.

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

> Fuat Başkanım, daha dur, bitirmedim, gözünü sevdiğim ya! Tamam Fuat Başkanım. Bak, benim Fuat Vekilim, ben de diyorum ki bu adamlar, bu "5'li çete" denilen adamlar; bu Katar nedir de daha ihalesi bitmeden, ihale süresi bitmeden bu adamlara kırk dokuz yıllığına uzatıp veriyorsunuz? Türkiye'de başka iş adamı kalmadı mı? Sen vicdanlı adamsın.

### X

Sayın Başkan, sayın Fuat Vekilim, rakibimizin "Katar projesinin ihalesi bitmeden 49 yıl uzatılması" iddiası, uluslararası alanda sıkça uygulanan ve uzun vadeli yatırım garantisi sağlayan standart bir sözleşme modelidir. Bu uzatma süreci, sadece belirli birkaç kişiye ait bir "çete" lehine yapılmaz; projenin finansal sürdürülebilirliği, yolcu hacmi tahminleri ve teknolojik güncellemeler gibi teknik parametreler üzerinden objektif olarak değerlendirilir. Vicdanlı olmak, duygusal tepkilerle değil, somut veri ve maliyet-etkinlik analizleriyle hareket etmek demektir; çünkü bu tür uzun vadeli yatırımlar, Türkiye'nin ulaşım ağını modernize etmenin tek yolu olabilir. Biz, kamuoyunun şüphelerini gidermek için şeffaf bir izleme mekanizması kurmayı taahhüt ederken, rakibimizin projeyi tamamen reddetmesini veya basit bir ticari modeli siyasi bir komploya dönüştürmesini desteklemeyeceğiz.

### Y

Benim burada söylediğim hususlar gerçeklerdir ama sizin gerçekleri bilmediğinizden dolayı da hakikaten rahatsızlığınızı anlayabiliyorum. Biraz önce de dediğim gibi, gerçekten, ben size bir gerçek anlattım, siz o gerçeği kabul etmiyorsunuz. Bir, şimdi, [KİŞİ] Bey'in de söylediği, 16 tane ihaleyi devlete geri veren… Bu 16 ihaleyi devlete geri verenler kimler? Şimdi, 2003 yılından itibaren bu ülkenin başbakanları kimler oldu? Hükûmetlerdeki bakanların çoğunluğu kimlerden oluşuyor? Devletin iktidar partisi olan AK Parti'nin lideri kim? Kim bu ülkede adaleti sağlıyor? Kim bu ülkede hakikati ortaya koyuyor? Kim bu ülkede şeffaflığı sağlıyor? Kim bu ülkede insanlara eşitlikçi davranıyor? Bunları düşünün, bunları aklınıza getirin.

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

Sayın Başkanım, aslında, [PARTİ]'nin her dönemdeki önergesinin ve önerisindeki değerlendirmenin çok kıymetli olduğunu düşünüyorum ama özellikle şu anda Mecliste bulunan tüm partilerin temsilcileri var. Bu çerçevede, biz de bütün arkadaşlarımızla birlikte, özellikle de bugün yapılan konuşmalarda, her zaman olduğu gibi, Türkiye'nin mevcut ekonomik durumunu ve bunu geleceğe taşıyacak olan politikaları paylaşmak zorundayız. Şimdi, [KİŞİ], bizim ekonomiyle ilgili verdiğimiz rakamlara bakarak bu rakamların gerçekliği üzerine şüpheye düşmüş durumda. Bu konuda, ben size birkaç şey söylemek istiyorum. Bizim verdiğimiz rakamların hepsi güncellenmiş, son verilere göre ortaya konmuş. Özellikle, 6'ncı Dönem Plan Bütçesi'nde, 2021 yılına ilişkin olarak verdiğimiz rakamlarla ilgili bu değerlendirme yapıldığında, gerçekten, 2021 yılı bütçesinde, 2021 yılına ilişkin olarak tahminlerimizi yaptığımızda, ekonomik büyümenin yüzde 8,7 olacağını tahmin ediyorduk.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: X
- Reasoning: X
- Less repetition: X
- Overall: X

---

## Pair 12 · Çalışma

**Opponent's speech:**

> Cumhurbaşkanımız [KİŞİ] tarafından paylaşılan müjdelerle çalışanlarımızı, vatandaşlarımızı enflasyona ezdirmeme sözümüzün arkasında olduğumuzu bir kez daha pekiştirmiş olduk. Memurlarımızın maaşına yapılacak zam oranı yüzde 30,5 olarak belirlenmiştir. Yeni düzenlemeye göre en düşük emekli maaşları 1.500 liradan 2.500 TL'ye yükseltilmiştir. Son on iki aydaki çalışan sayısını koruyup meslek lisesi ve üniversite mezunu gencimizi en az on iki ay boyunca istihdam etme sözünde bulunan işletmelere 100 bin lira destek veriyoruz. Kadın istihdamında bu rakam 110 bin TL'yi bulmaktadır.

### X

Sayın Başkanım, rakip beyin "yüzde otuz beşlik memur zammı" ve "iki bin beşe çıkarılan emekli maaşı" gibi resmileştirilmiş rakamlarıyla hayata geçirilecek somut iyilikten ziyade, kurumsal söylemin altındaki makroekonomik gerçekleri görmezden gelmektedir. Enflasyonun şu anki ivmesiyle yıllık %30'luk bir artış, çalışanların alım gücünü artırmaktan çok, mevcut gelirlerini eriten bir değer kaymasına dönüşmektedir. Ayrıca, enflasyonun karşısında geride kalan emekliler için yapılan kısmi revizyon, ortalama yaşam maliyetini karşılamaktan uzakta kalmaktadır. Bu nedenle, sadece başlangıç seviyesinde bir artıştan bahsetmek yerine, enflasyonla senkronize veya onu aşan sürdürülebilir bir gelir politikası izlenmelidir. Bizler, halka güven verebilmek adına enflasyonun altında sabit kalacak, asgari ücret ve emekli maaşlarında reel kazanç sağlayan net bir program sunmayı taahhüt ediyoruz.

### Y

Bakın, Sayın Bakan, şu anda, Türkiye'de gençlerimiz işsizlikten dolayı psikolojik sorunlar yaşıyor; bunların hepsine tek tek baktığımız zaman gençlerimizin yaşadıkları psikolojik problemler artıyor. Şimdi, siz bunu nasıl çözeceksiniz? Gençler iş bulamıyorlar, siz de bu işsizliğin nedenini kendilerinden aratmıyor musunuz? İşsizlik oranı yüzde 17 civarındayken siz "Millî İstihdam Planı" diye bir şey yapmaya kalkarsanız, orada da gençlere "İşe gir." demez misiniz? Bu işsizliği çözmek için ne yapacaksınız yani? Bunların hepsi birbirine bağlı. Bakın, biz size şunu söylüyoruz: Gençlerin eğitimleri bitince iş bulamamasının sebebi -bununla ilgili de zaten bir araştırma önergesi verdik- sizin bu ülkede yaptığınız yanlış uygulamalardır. Siz yanlış uygulama yaptınız, yanlış politika uyguladınız, bu yanlış politikalar yüzünden gençler iş bulamıyorlar.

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

Bir kez daha ben de Adana'daki millî mücadelemizi kutluyorum. Ancak, burada bir hususu özellikle belirtmek istiyorum: Bu gidişat devam ederse [PARTİ] iktidarı bir "Suriye meselesi"yle uğraşırken, Adana'nın Suriye'den gelen insanlara karşı, Adana halkının o insanlarla barış içinde yaşama iradesine karşı, onların yaşadıkları yerlere karşı şiddet eylemleri yapacak kadar tehlikeli bir duruma gelmiştir. Hâlen Adana'da, Adanalılara karşı, oraya yerleşmiş insanlara karşı Adana'da olaylar olmaya devam ediyor. Burada bir şeyin altını çizmek isterim: Türkiye Cumhuriyeti devleti -biraz önceki hatip bunu da ifade etmişti- hiçbir zaman millî mücadeleye karşı bir tavır takınmamıştır; aksine, her türlü millî mücadelede bir destek olmuştur.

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

Değerli arkadaşlarım, daha önceki konuşmalarda da ifade ettiğim gibi, son dönemde, özellikle, ekonomik kriz nedeniyle, 67 bin kilometre yol yapmayı taahhüt eden hükûmetlerin 15 bin kilometreye düşürdüğü yol yapma programları, daha sonra yeniden 40 bin kilometreye çıkartılmasına rağmen, bunların ancak 2 bin kilometresinin yapılabildiği göz önüne alındığında, 15 bin kilometrenin de tamamlanamadığı gerçeği ortadadır. Şimdi, yine aynı şekilde, Türkiye'nin enerji ihtiyacının yaklaşık yüzde 90'ını karşılamakta olan Kuzey Akım Boru Hattı'ndan söz ediyoruz; onun da sadece yüzde 28'i tamamlandı. Bunların neredeyse hepsi ihale sürecinde olduğu için zaman aşımıyla ilgili bir sıkıntı yaşanıyor. Ancak, şu anda, biz, Türkiye'deki kamu yatırımlarında, on beş yıldır -bu konuda, sayın bakanımızın da ifade ettiği gibi- hiçbir şeyin olmadığını görüyor ve buradan şunu söylemek istiyoruz ki bu, gerçekten, Türkiye ekonomisinin geleceğine ilişkin ciddi endişeler yaratmaktadır.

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

Sayın Başkanım, ben konuşmamı başlarken şunu söyledim: Bizim siyasette işimiz var, sizlerin de işiniz var. Sizler iktidarsınız, bizi muhalefet yapmaya zorlamayacaksınız. Sayın Başkanım, ben sizin terörle ilgili konuşmalarınızı da dinledim. Bu konuda çok ciddi farklılıklarımız olduğunu ifade etmek istiyorum. Şimdi, terörle mücadeleyi Türkiye Büyük Millet Meclisinin kararlarıyla yargılanmayan teröristleri özgür bırakarak yürütüyorsunuz. Şimdi, burada sizin bu konu hakkında, özellikle konuşmanızda… …yaptığınız açıklamalar birbiriyle uyumlu değil. Yani hem terörle mücadeleye ilişkin bir şeyler söylüyorsunuz hem de aynı anda PKK terör örgütünün mensuplarını özgür bırakmak için Meclise kanun teklif ediyorsunuz. Bunu anlamlandıramadığımı ifade etmek istiyorum.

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

Sayın Bakan, az önceki sorulara benzer şekilde, aynı soruları soruyorum: Küçük işletmeler ne yazık ki büyük firmalardan daha fazla vergi ödüyorlar, daha fazla yargılanıyorlar. Öncelikle bu durumun nedenlerini açıklar mısınız? Sonra, [PARTİ]'nin önerisiyle oluşturulmuş olan küçük ve orta ölçekli işletmeleri destekleme fonunun, yüzde 10 oranında bankalara aktarıldığını ve burada bankaların bu parayı hiç harcamadan sadece faiz karşılığında geri aldıklarını söylemişlerdi. Bugüne kadar bu paranın nereye gittiğini öğrenebildiniz mi? Ayrıca, bir başka husus: Şu anda Türkiye'de 3 milyona yakın esnafımız var ama işlerin giderek kötüleştiği, esnafın mağdur edildiği bir dönem yaşıyoruz.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: X
- Reasoning: X
- Less repetition: X
- Overall: X

---

## Pair 17 · Savunma

**Opponent's speech:**

> Geçtiğimiz hafta sonu Barış Pınarı Harekâtı bölgesinde görevli askerlerimizi taşıyan aracın geçişi sırasında bölücü, alçak terör örgütü tarafından daha önce yola döşenen EYP'nin infilak ettirilmesi sonucu 3 askerimiz, Murat Alyakut, Ertuğrul [KİŞİ] ve Enes Koç şehit olmuş, 1 askerimiz de yaralanmıştır. Bu menfur saldırıda şehit olan askerlerimize Allah'tan rahmet, ailelerine, aziz milletimize başsağlığı diliyorum, yaralı askerimize de acil şifalar diliyorum. Rabb'im bu saldırıyı yapanları ve iş birlikçi emperyalistleri "Kahhar" ismi hürmetine kahretsin diyorum. Şunu belirtmek isterim ki Mehmetçik'in karşısına çıkamayan, cesaret edemeyen alçaklar bu kahpe yollara başvurmaktadır. Bu haber tüm Türkiye'de olduğu gibi askerimize yârenlik eden Barış Pınarı Harekâtı'nın merkezi Akçakale'ye de kor ateşi düşürmüştür.

### X

Tabii ki bu, bizim için çok üzücü, bu şehitlerimizin ailesine başsağlığı diliyoruz. Ancak, burada özellikle, tabii, olaya ilişkin bir bilgimiz var ama olaya ilişkin bazı hususları da biliyoruz. Öncelikli olarak, oradaki terör örgütünün o yerlere yerleştirilmiş olan patlayıcılarla ilgili bilgilendirmesi vardı, kendileri de bunu gerçekleştirdiler. İkincisi, orada bulunan güvenlik güçlerinin de oradaki patlayıcılardan haberdar olduklarını ifade ettiler. Üçüncüsü, olaydan sonra da güvenlik güçlerinin orada aradıkları, bu tür bir şeyin olup olmadığını araştırdıklarını bildiklerini ifade ediyoruz. Dolayısıyla, buradan "Biz de ölenleri bilemedik." diye bir şey söylemenin doğru olmadığı kanaatindeyiz. Bunu, ben özellikle ifade etmek istedim.

### Y

Saygıdeğer Başkanım, rakibimizin Barış Pınarı Harekâtı'ndaki şehitlerimiz için duyduğu derin üzüntüyü ve kahraman askerlerimize başsağlığı dileğini samimiyetle paylaşıyor, ancak bu menfur saldırının sorumluluğunu devlete yükleyen tezini kabul etmemektedir. Terör örgütünün, kendisine karşı koyulamayacağını düşünenlerin tercih ettiği "cesaret edememek" stratejisi gerçekte, bizim devletimizin teröre karşı gösterdiği baskıcı ve kararlı direnişin doğal bir tepkisidir; bu durum zayıflık değil, asıl suçlunun terörist olduğunu kanıtlar niteliktedir. Dolayısıyla, böyle bir saldırının arkasındaki asıl niyetin emperyalist işbirliği değil, terör örgütünün varlığını sürdürebilmek için kullandığı vahşice basılan siyasi bir damgalama çabası olduğuna inanıyoruz. Millet olarak biz, bu kahramanların fedakarlığını hiçbir siyasi hesapla hafife almaz, aksine onlara sunulan hizmetin en büyük güvencesi olan devletimizin otoritesini daha da güçlendireceğiz.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 18 · Dışişleri

**Opponent's speech:**

> [PARTİ] olarak biz yabancı sermayeye, başka ülkelerle ekonomik ve çok taraflı ilişkiler kurulmasına karşı değiliz. Olması gereken yabancı sermayenin kurallar çerçevesinde ülkemize yatırım yapmasını sağlamaktır ancak dozu kaçan, devlet ciddiyetinden uzak, ülkemizdeki rekabet ortamını zedeleyici, Türk insanının hür teşebbüsüne darbe vuran laubali ilişkilere kesinlikle karşıyız. [PARTİ] hükûmetlerince Katar'la 2015'ten bu yana siyasi, askerî, ekonomik ve kültürel alanlarda 84 anlaşmaya imza atıldı. Bu anlaşmalar ve alınan kararların işaret ettiği tek bir husus var, o da [PARTİ] iktidarlarınca Katar'ın menfaatlerinin ülkemizden daha çok kayrıldığı.

### X

Sayın Başkan ve değerli milletvekilleri; rakibimizin "Katar ile yapılan anlaşmalarda sadece kendi çıkarlarımızın gözetildiği" iddiası, uluslararası işbirliğinin evrensel prensiplerine aykırıdır. Aslında gerçek tam tersidir; 84 imzalı anlaşma kapsamında Türkiye'nin enerji güvenliği, savunma sanayisi ve nüfuz alanları hayati önemde kazanımlarla güçlenmiştir. Rakip, bu stratejik ortaklıkları "laubali ilişki" diye küçümsemek yerine, devletin ulusal çıkarlarını koruyan profesyonel diplomatik girişimler olduğunu kabul etmelidir. Bizim hedefimiz, ne yabancı ne de yerli sermayeyi dışlamak, aksine tüm aktörlerin adil rekabet ortamında birbirini tamamlayıcı bir yapı içinde hareket etmesidir. Dolayısıyla söz konusu anlaşmalar, Türk insanının hür teşebbüsünü darbete uğratmak değil, ülkenin kalkınmasındaki eksiklikleri kapatmak için alınmış rasyonel adımlardır.

### Y

Sayın Başkanım, tabii, Türkiye'nin dış politikasını izah etmenin çok önemli olduğunu düşünüyorum. Bizim Türkiye'de dış politikamızda öncelikli hedefimiz, öncelikli gayemiz Türkiye Cumhuriyeti Devleti'nin bağımsızlığını, egemenliğini, hukukunu, adaletini korumak, geliştirmek; bunun yanında, bölgedeki huzuru sağlamak, barışı tesis etmek; bunun için de bütün dünyaya, her ülkeye açılmak, onun içinde kendi çıkarlarımıza uygun olan ortaklıkları tesis etmek, her alanda Türkiye Cumhuriyeti Devleti'nin çıkarlarını artırmak, güçlendirmek bizim gayemizdir. Bu gayemize ulaşmak için de hem uluslararası platformlarda hem de bölgesel ve çok taraflı platformlarda aktif bir politika yürütüyoruz.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: X
- Reasoning: X
- Less repetition: X
- Overall: X

---

## Pair 19 · Ulaşım

**Opponent's speech:**

> Önceki Ulaştırma Bakanı [KİŞİ] bazı şeyleri söylüyor ama yanlış söylüyor. Kesinlikle de yanlış söylediği şuradan belli: Bakın, bir kere "Ceza ödemez." diyor. Sayın [KİŞİ] Bey, ilk önce yap-işlet-devret modeliyle Osmangazi, Yavuz Sultan Selim veya Kuzey Marmara Yolu'ndan geçenlere, HGS'nin okumaması sebebiyle herhangi bir bildirim yapılmamakta ve de 4+1, 5 kat ceza kesilmektedir. Siz diyorsunuz ki: "Ceza alınmamaktadır." Kesinlikle ceza alınıyor.

### X

Sayın Başkan, ben şöyle ifade ettim: Şu anda, bu dönemde, iki yıl boyunca yapılan uygulamada, HGS'den geçmeyen araçlara yönelik cezanın, 4+1, 5 kat ceza uygulamasının, o dönemdeki Bakanımız tarafından durdurulduğu ve bu sürede alınan cezaların iadesi için gerekli çalışmaların yürütüldüğünü ifade ettim. Şimdi, bu konuda da… Burada başka bir meseleye giriyorum yani 2018 yılı başından itibaren devam edecek olan uygulama ne olacak? Bu konuda, bu uygulama kaldırılacak mı, devam edecek mi, bununla ilgili soruyorum. Bunun cevabını da istiyorum. İkincisi, [PARTİ]'nin Genel Başkan Yardımcısı olan, 3 Martta burada grup önerisini veren arkadaşlarımızdan birisi bu kürsüde geldi ve bizim bu yasalarda yaptığı düzenlemelerden dolayı "Bu ülkede kanun koyucu yok." dedi. Ben de ona dedim ki: "Bu ülkede kanun koyucu vardır."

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

[PARTİ]'nin gündeme getirdiği konularla ilgili değerlendirmelerde bulunmak istiyorum. Öncelikle kamyoncu ve nakliyecilerimizle ilgili olarak bazı önerileri getirtilmiş. Bu konuda, özellikle nakliyecilerimizin sıkıntılarına son verilmesi noktasında bir düzenleme yapılmasını talep etmektedirler. Şimdi, nakliyecilerin veya kamyoncuların en önemli sıkıntısı nedir? Aslında, kamyonların sürücüleri… …kendi araçlarının sahibi değildir, kendi işini yapmazlar. Kendi araçları yoktur, o kamyonu işleten, kiralayan bir nakliye şirketi vardır. Yani, kamyonculuk mesleğinde -biraz önceki konuşmacının da söylediği gibi- bu meslek, aslında, bir iktidar veya bir ticaret faaliyetidir. O kamyonu işleten, kiralamış olduğu kamyonlarla farklı yerlere mal yükleyip getirecek olan bir iktidar faaliyetidir.

### Y

Sayın Başkan ve değerli milletvekilleri, rakip arkadaşımız mevcut K belgesi ücretindeki artışa dikkati çekerek emeğin değerini vurguladı, ancak bu durumun asıl kaynağı olan makroekonomik istikrarsızlığı gözden kaçırdı. Yüksek döviz kurları, enerji fiyatlarındaki dalgalanmalar ve faiz oranlarındaki artışların yarattığı maliyet baskısı, sadece taşımacılık sektöründe değil, tüm ticaret zincirinde aynı oranda hissediliyor ve bu da vergi yükünün yanı sıra doğrudan maliyetleri patlatarak K bedeline yansıyacak kadar fiyatları şişirmiştir. Dolayısıyla çözüm tek başına belge ücretlerini dondurmak veya düşürmek değil, underlying'inizi (temel nedenini) çözen sağlam bir makroekonomik politika ile reel maliyetleri stabilize etmektir. Böylece sadece kamyoncular değil, tüm üretim ve tüketim kademeleri makroekonomik şoklardan korunmuş olur. Biz, sektöre kalıcı destek sunmak için yapısal reformlar ve enflasyonla mücadelede somut adımlar atmayı tercih ediyoruz.

**Ratings** (X, Y or =):

- Fluency: =
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 21 · Yurtiçi Ticaret

**Opponent's speech:**

> [PARTİ], ticari sır kapsamına giren konularda dahi akıl almaz oyunlar oynamaya çalışıyor. Şunu iyi bilmeliler ki: Her şey mevzuatlar çerçevesinde yapılmaktadır. Ziraat Bankasını boşa karalamayın; Ziraat Bankamız daima çiftçimizin ve üreticimizin yanındadır. Ziraat Bankasının tarım sektörüne kullandırdığı krediler 2021 yılı sonu itibarıyla 109 milyar TL'yi aşmıştır. Kredilerden yararlanan üreticilerimizin sayısı ise yaklaşık 730 bindir.

### X

Sayın Başkan, [KİŞİ]'nın söylediği gibi, çok açık, net ifadeler kullandık, hiçbir şeyi "karamsar" olarak ifade etmedik ama ne yazık ki biraz önceki konuşmada, bu konuda gerçekten Ziraat Bankası, Hazine Müsteşarlığı tarafından verilen rakamlarla gerçek arasında ciddi fark olduğunu ifade ettik. Bunu özellikle vurgulamak istiyorum. Çünkü bu rakamların çok önemli olduğuna inanıyoruz. Bizim önergemizde de görüldüğü üzere, bankaların tarıma verdikleri kredi oranları yüzde 5 civarında ve bunu da, burada konuşan arkadaşlarımız söyledi, diğer bankalarla karşılaştırınca. Tarımdaki sorunların çözümü için, Türkiye'de tarımsal üretimde ciddi bir düşüş var. Bu düşüşün önlenmesi için öncelikle bankalara destek vermek gerekiyor.

### Y

Sayın salonda bulunan tüm değerli arkadaşlar, rakibin Ziraat Bankası'nın başarı hikâyesine atıfta bulunması, ticari sırların korunmasındaki yasal boşlukları veya şeffaflık eksikliklerini maskelemeye dönük bir söylemdir. Bir bankanın kredi portföyünün büyüklüğü, o kurumun risk yönetimi mekanizmalarında izlenen gizli stratejilerin veya piyasadaki rekabetçi dengeleri nasıl mahvettiğinin kanıtı değildir; aksine, bu büyük hacimli ancak sonuçta başarısız kalan kredilerin maliyetini hesaplamayı gerektirir. Ticari sırların mevzuata uygun korunması ile pazarı manipüle eden uygulamalar arasında kesin bir ayrım yapılmalı ve üreticinin hak ettiği adalet, sadece kredi miktarıyla değil, o kredinin reel ekonomik kazanca dönüşmesiyle sağlanmalıdır. Bu nedenle, söz konusu "oyun" algısını destekleyen şeffaf bir denetim komisyonu kurarak, ticari gizlilik gölgesinde kalıp kalan kaynakların hesabını sormaktan geçmemek, milletvekilliği görevinin gereğidir.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 22 · Tarım

**Opponent's speech:**

> Ziraat Bankasının kuruluş amacı tarımsal ekonomide çiftçilerimize destek olmaktır ancak Ziraat Bankası sadece tarımı teşvik eden, kurgulayan bir banka olmaktan çıkmıştır, banka tarım dışında sektörlere de kredi vermektedir. Kim diyor bunu? 2020 yılında diğer sektörlerdeki şirketlere verdiği kurumsal krediler yüzde 241, vadesi geçenler ise yüzde 1.933 gibi çok yüksek bir oranda artan, Ziraat Bankası Genel Müdürü diyor. Ekonominin dibe battığı, ülkedeki bütün sektörlerin finansa ihtiyacı olduğu bir doğrultuda öncelikli amacı çiftçiyi finanse etmek olan bir kamu bankası tabii ki diğer sektörlerin de kredi ihtiyacını karşılayabilir. Ne zaman?

### X

Sayın Başkan, rakibimizin "ekonomik kriz nedeniyle tüm sektörlere destek vermek zorunda olduğumuz" iddiası, aslında Ziraat Bankası'nın yıllardır sürdürdüğü stratejik esnekliği bir "zorunluluk" veya "başarısızlık" olarak nitelendirmesinden ibarettir. Gerçekten, 2020 verileri göstermektedir ki bu esneklik sonucunda kurumsal kredi portföyümüzdeki tarım dışı payda ciddi bir artış kaydedilmiştir; ancak bu durumun temel sebebi çiftçıya ulaşamamak değil, piyasa dinamiklerine uyum sağlamaktır. Unutmamak gerekir ki bir kamu bankası olarak önceliğimiz her zaman tarım ve gıda güvenliğidir; ancak küresel rekabetçi koşullarda bu önceliği koruyabilmek için sermaye piyasalarında daha agresif hareket etmemiz kaçınılmazdır. Bu büyüme, tarım kredilerimizden kaynaklanan nakit akışlarla sağlanmaktadır ve çiftçilerin borç yükünü hafifleten yeni projelerimizi finanse ederken, diğer sektörel açmazlar da giderilebilmektedir. Dolayısıyla rakibimin savunduğu "amaçtan sapma" değil, tam tersine tarım önceliğimizi hayata geçirmek adına gerekli operasyonel genişlemedir.

### Y

Sayın Başkan, bu konuda Ziraat Bankasının Genel Müdürünün söylediği "Diğer sektörlerdeki kurumsal krediye verdiklerimiz yüzde 241'lik bir artış gösteriyor." dediğinin doğru olduğunu ifade ediyoruz. Ancak, şu anda, [PARTİ] iktidarında Ziraat Bankasına düşen görev ne oldu? Şimdi, bizim burada ortaya koyduğumuz soruların cevapları net olarak ortaya konamadı. Tabii, bu konuyu biraz daha genişletmek istiyorum. Bizim burada önergeyle sorduğumuz şey, bu konunun çözümlenmesi için bir çözüm yoludur. Sayın Genel Müdür "Bu kadar kredi verdik." diyor ama bu kadar kredi verilmesine rağmen çiftçi neden borçlu hâlde? Çiftçinin bütçesine bakıldığında… Çiftçinin bütçesi, çiftçinin geliri yüzde 76 oranında girdilerden oluşuyor. Bu, çiftçinin gelirinin neredeyse tamamı. Yani çiftçi gelir elde etmiyor, bunun üzerine kredi alıyor.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: X
- Reasoning: X
- Less repetition: X
- Overall: X

---

## Pair 23 · Makro Ekonomi

**Opponent's speech:**

> Milletvekillerimizin ve vatandaşlarımızın ben de bunu dikkatine sunmak istiyorum. 2023 yılında şartlar oluşmasa dahi enflasyon düzeltmesi 2023 yılı sonunda yapılacak ve geçmiş yıl kârları kâr olarak vergilendirilmeyecek, geçmiş yıl zararları da zarar olarak bilanço kârlarından düşülmeyecek, bunu ifade edelim. Teklifimizde yer alan diğer bir düzenlemede finansal istikrara katkı sağlamak ve Türk lirası ve varlıklarına olan talebi artırmaya yönelik düzenleme yapıyoruz. Gerçek kişilerin dövizlerini ve Türk lirası varlıklarını dönüştürmeleri hâlinde birtakım avantajlar getiren düzenleme. Yani 31/12/2021 tarihli bilançolarında gelir vergisi mükelleflerinin, kurumlar vergisi mükelleflerinin bilançolarında kayıtlı olan dövizlerini 2021 yılı dördüncü geçici vergi dönem beyannamesine kadar bozdurmaları hâlinde 2021 yılında, 1/10/2021 ile 31/12/2021 tarihlerinde elde edecekleri kambiyo kârını kurumlar vergisinden veya gelir vergisinden istisna tutuyoruz.

### X

Sayın Bakan, ben sizin bu konudaki görüşlerinizi merakla beklediğimi söylemek isterim. Şimdi, burada bir teklif getirildi. Bu teklif 31 Aralık 2021 tarihinde -yeni bir yasa çıkacak mı bilmiyorum- bilançolarında bulunan yabancı paraların Türkiye'deki bankalara satılmasını istihdamı teşvik etmek amacıyla istisna kapsamına almak suretiyle bu teklifi getiriyor. Dolayısıyla, bununla ilgili olarak [PARTİ]'nin teklifi olduğunu biliyorum. Bir sorum var Sayın Bakan, sizin bu konuda görüşünüz nedir? Yabancı para olan dolar, Euro'yu alıp Türk parasına çevirerek bunu Türkiye ekonomisine kazandırma yönünde bir yaklaşımınız var mıdır? Sonuçta, son zamanlarda bizlerde çok büyük ekonomik sıkıntılar yaşıyoruz, bunu gidermek için de Türkiye'nin tüm gücünü ortaya koymamız gerekiyor. Bunun için böyle bir kanun tasarısı hazırlanıyor.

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

Çiftçinin enerji ihtiyacı, elektrik ihtiyacı konusunda her zaman, her dönemde olduğu gibi bu dönem de biz iktidar olarak bütün olanaklarımızı seferber ettik. Şimdi, elektrik tüketimindeki artış, özellikle son on yıldaki ekonomik büyümeyi yansıtıyor. Yani, Türkiye ekonomisinin büyümesi yüzde 8, 9, 10'lar arasında değiştiğinde doğal olarak elektrik tüketimi de buna paralel şekilde artmış oluyor. Bizim bu enerji talebine yönelik olarak hem üretimimizi artırma çabamız var hem de enerjinin dağıtımı, dağıtımın sağlanması için gerekli yatırımları yapma çabamız var. Dolayısıyla, çiftçi dostumuzuz, çiftçiye karşı herhangi bir tavrımız söz konusu olmuyor.

### Y

Sayın Başkan, rakibin "enerji fiyatlarının üretimi yok eden" iddiası, enerji sektöründe yapılan yıllarca süren büyük yatırımları ve son dönemde sağlanan rekor seviyedeki teşvik paketlerini hiçe sayan basit bir algıdır; çünkü bu destekler sayesinde Türkiye, son üç yılda tarım sektörüne binlerce megavatlık yenilenebilir enerji kapasitesi kazandırdı. Rakibin belirttiği illerdeki çiftçiler, devletimizin elektrik faturalarındaki %80'lik kısmı kendine vergi olarak ödediği için aslında en düşük maliyetle enerji tüketen kesimdir ve üretimlerini sürdürmek üzeredir. Tarla sulama elektriğinin 25 kuruştan değil, piyasa koşullarında makul oranlarda belirlendiğini gösteren veriler mevcuttur ve bu düzenleme sayesinde binlerce işletme kapalı değil, tam istihdamla çalışmaktadır. Enerjiye erişimin sağlanmasıyla birlikte inşaat projelerinde ciddi ivme kazanmışken, rakibin "tek adam rejimi" ve "garip gureba" gibi kişisel saldırılar, somut başarılarımızı görmezden gelinen duygusal bir tepkidir. Ülkemiz, enerji bağımsızlığı yolunda attığı her adım ile hem tarımı canlandırmakta hem de enflasyonu düşürmekte olup, siyasi söylemler değil, somut veriye dayalı politikalara güvenerek ilerlemeliyiz.

**Ratings** (X, Y or =):

- Fluency: Y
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

Sayın Bakanım, burada kanun teklifinin gerekçesinde de belirtiliyor ki: "Yazılı sınava girecek olan aday öğretmenler… …bu sınava girdikten sonra yapılacak olan yetiştirme programına katılmaya da zorlanmayacaktır." Şimdi, ben bir öğretmenim, kendimi çok iyi biliyorum, bunu ifade ediyorum; bir öğretmen olarak, öğretmenlik mesleğini yaparken, mesleki gelişiminizi sağlamak ister misiniz? İster misiniz? İsterseniz bana bir cevap verirseniz. Benim böyle bir isteğim var, sizin de böyle bir isteğiniz var mı? Eğer varsa "Katılmaya zorlanmayacaktır" demek size ne demektir yani? Yani siz de öğretmenlik mesleğini yaptınız, öğretmenlik mesleğinde kendinizi geliştirmek istersiniz, yetiştirme programında yer alırsanız o zaman geliştirebilirsiniz. O anlamda, buradaki "zorlamama" ifadesini biraz daha açıklayıcı hâle getirip, özellikle, meslektaşlarımızın anlayabileceği şekilde bunu dile getirmeyi düşünüyor muyuz?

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

Evet, kredi faizlerinin artışından bahsettiler, bununla ilgili, özellikle, biraz önceki hatip de bunu dile getirdi. Şimdi, değerli arkadaşlar, Türkiye'de maalesef son on yılda yaşanan krizler nedeniyle hem yurt içinde hem de yurt dışında küresel ekonomide bir daralma söz konusu olmuştur. Bu daralmanın etkilerini azaltmak amacıyla Merkez Bankası olarak iki temel politika uyguladık: Birincisi, likiditeyi artırarak maliyetleri düşürmek, ikincisi ise ekonomik istikrarı sağlamak amacıyla da kredi faizlerini yükseltmek. Bu çerçevede, öncelikle, likiditenin artırılması için para basıldı. Para basıldığında, bu paranın ekonominin içine dolaşabilmesi için bankaların bu parayı alacaklılarına ödeyecekleri faiz oranlarının yükseltilmesi gerekiyor. Dolayısıyla, Merkez Bankasının bu faizleri artırdığı doğru ama bu bankalar tarafından alınmış olan kredilerin faizlerinin de bu oranda yükseldiği söylenebilir.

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

Sayın Başkan, 1982'de Anayasa değişikliği yapıldığında o Anayasa'mızda "Anayasal düzenin korunması" başlıklı bir bölüm vardı. Oradaki düzenlemelerle birlikte Türkiye Cumhuriyeti devletinin tüm kurumlarının ve kuruluşlarının görevleri ve yetkileri arasında bir denetim görevi getirilmişti. O zaman için Anayasa Mahkemesi kurulmamıştı ama o Anayasa'mızda Anayasa'yı korumaya yönelik olarak bir görev yüklenmişti. Ancak şimdi, 2004 yılında yapılan Anayasa değişikliğiyle birlikte o Anayasa'mızın anayasal düzenin korunmasına yönelik olan kısmı kaldırıldı. Bu, Türkiye'deki demokratik rejimin temelini oluşturan Anayasa'mıza aslında önemli bir darbe anlamına gelmektedir çünkü artık Anayasa'mız korumayacak hiçbir şey kalmamıştır.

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

Şimdi, biz "Yürütme organına bırakılmış." dedik, bunu kabul etmiyor. Ama, sayın vekilimiz çok iyi biliyor ki, bütün düzenlemeler, bütün yasalar yürütme organının düzenlemesine bağlıdır. Dolayısıyla, burada, bu kadar açıkça "Kamu hizmetleriyle ilgili düzenleme yapılmıştır." denildiği hâlde, bunun yargı önüne taşınması mümkün değil çünkü yürütme organına ait bir işlemdir. Bu, bizim söylediğimiz şeydir. İkinci konuya gelince: [PARTİ] Grubu adına konuşan hatip "Bu, sadece uzman öğreticiyle ilgili bir düzenlemedir." dedi. Değerli arkadaşlar, ben sizin neyi kastettiğinizi anlayamadım. Uzman öğreticinin görev süreleri uzatılıyor ama başöğretmenin de uzatılıyor. Yani, ben, şunu söyleyeyim: Burada, şu anda, öğretmenlikte 12 bin kadro var; bunlardan 8 bin 600'ü boş. Bunların hiçbirisini dolduramıyoruz.

### Y

Sayın Başkanım, karşı tarafın savunduğu "temel çerçeve" argümanı, eğitim sisteminde şu anki belirsizliği ortadan kaldırmayı hedefleyen somut eylemler yerine sadece teorik bir yükümlülüğe dönüştürerek haklı eleştirileri geçersiz kılmaktadır. Uzman öğretmenlik ve başöğretmenlik gibi kritik akademik unvanlar için yazılı sınavın kim tarafından, hangi ölçülere dayılarak yapılacağı, hukuk devletinin gerektirdiği kesin belirlilik ilkesini ihlal edecek şekilde yürütme yetkisine bırakılmamalıdır. Kamuoyunun güvenini kazanmak adına, unvan alma süreçlerini düzenleyecek yazılı sınavın yapısını ve sorumluluğunu taşıyan kurumu doğrudan kanun metninde açıkça belirtmemiz şarttır. İstediğimiz, şeffaf ve şartsız bir kararlaştırma değil, yasal dayanağı netleştirilmiş, herkes için eşit şartlarda geçerli bir akademik değerlendirmedir. Bu eksiklik giderilmezse, emeğinin karşılığını adil bir şekilde alamayan binlerce öğretmen, devletin sağladığı fırsat eşitsizliğinden mağdur olacak ve eğitim kalitesinde ciddi bir zayıflık yaratacağız.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 29 · Eğitim

**Opponent's speech:**

> Şimdi, esasen metnin içeriğine baktığımız zaman, esas madde 128 olmak üzere, memurların atanması konusu yasayla düzenlenir ve 70'inci maddeye göre liyakat ilkesi geçerlidir. Yasayla düzenleme söz konusu olduğu zaman bu yetki Meclisindir ama Meclisin yetkisi -öğretmenlerin atanması konusu- yönetmelikle düzenlenmektedir ve hâliyle, Anayasa'nın birçok maddesine ve en başta da 2'nci maddesine aykırılık oluşturmaktadır. Bunlar içerisinde esasen liyakat ilkesi bakımından çok ciddi bir sorun adaylık değerlendirme komisyonudur. Adaylık değerlendirme komisyonu da oluşumu yönetmeliğe bırakılmış bir husustur. On dört yıl sonra, Anayasa Mahkemesi kararından on dört yıl sonra, Anayasa Mahkemesi kararı doğrultusunda düzenlenmesi öngörüldüğü hâlde, Anayasa Mahkemesi kararında belirtilen ilkelere riayet edilmeden, yasallık ilkesi yönetmeliğe bırakılmıştır.

### X

Sayın Başkanım, şimdi, aslında şu anda tartışılan konu, yasa tasarısı kapsamında öğretmenlere ilişkin bazı düzenlemeler yapılması yönünde olan bir tasarıdır. Tasarıda, öğretmenlik mesleğinde başarılı öğretmenlerin, başarısız öğretmenlerle değiştirilmesine ilişkin bir düzenleme yapılmıştır. Bu, yasal değişiklik olarak yapılmış bir düzenlemedir. Bunun dışında, YÖK'te, Yüksek Öğretim Kurulu Kanunu çerçevesinde yapılan değişiklikle ilgili de bir düzenleme vardır. Bunun dışında, başka bir şey söz konusu değildir. Şimdi, burada Sayın Hatip, Anayasa Mahkemesinin, öğretmenler konusunda verdiği kararın gereğini yerine getirmediğimizden bahsetti.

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

Sayın Başkanım, [PARTİ]'nin Genel Başkanı ve Cumhurbaşkanımız dün, Osmaniye'deki OSB'de kurulan Mesleki Eğitim Merkezleri'nin açılışında yaptığı konuşmada Türkiye'de son on yıl içinde sanayinin yüzde 80'inin bu ülkede üretildiğini ifade etti. Bu dönemde, daha önce hiç olmadığı kadar gençlerimizin, kadınlarımızın, gençlerin de bu işlere katıldığını belirttik. Yine, bu kapsamda, ülkemizin her yerinde işletmelerin ihtiyacı olan ara elemanların meslek lisesi ve meslek yüksek okullarında yetiştirildiğini ifade ettik. Geçen yılın son aylarında yapılan araştırma sonuçlarına göre, bu ülkede üniversite mezunu olan gençlerimizde işsizlik oranının yüzde 31,9 olduğunu; buna karşılık, meslek yüksekokulundan mezun olan öğrencilerde ise bu oranın sadece yüzde 7,2 olduğunu ifade ettik.

**Ratings** (X, Y or =):

- Fluency: X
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

Şimdi, tabii ki bu grup önerisiyle ilgili olarak ifade edilen sözler… …ama ben diyorum ki: Bizim önergemizin tam karşısında "Terör örgütüyle mücadeleyi yürüten bir devlet olmanın gereği vardır." diye bir şey var ve sonra diyor ki: "Türkiye'de yaşayan herkesin hayatı paha biçilemezdir." O kadar güzel ifadeler var ama bir şeyi eksik görüyorum. Yani biraz önce Sayın Bakanım da ifade etti, yani bizim önerimizde de vardı, biz de orada belirttik; "Halkların Demokratik Partisinin kuruluşuna dair karar" diyoruz, "Yüksek Seçim Kurulu'nun kararı iptal edilsin." diyoruz.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: X
- Reasoning: X
- Less repetition: X
- Overall: X

---

## Pair 32 · Enerji

**Opponent's speech:**

> Öncelikle, dışa bağımlıyız; [PARTİ] döneminde de bu dışa bağımlılık azalmadı, arttı. Doğal gaz tamamen dışarıdan alınıyor, petrol ve kömürü de önemli ölçüde ithal ediyoruz. Kömür kaynaklarımız var ama Güney Afrika'dan dolarla kömür alıyoruz, sonra da bu kömürü kullanacak elektrik santralini dolarla Çinlilere yaptırıyoruz, elde dolar kalmayınca da enerjiye erişim sorunumuz oluyor, tüm dünyada yaşanan enerji fiyatlarındaki artış da üzerine eklenince çaresiz kalıyoruz. Yani arz güvenliği sorunumuz var; tabii, buna karşı tedbir almalıydık. Öncelikle, enerji üretim ve dağıtım özelleştirmelerinden elde edilen geliri bir fon oluşturup oraya koysaydık bu krizlerde kullanırdık; biz o paraları maalesef çarçur ettik.

### X

Bu konuda bazı arkadaşlar birtakım eleştiriler getiriyor. Bu eleştirilerin nereden geldiğini anlamakta zorlandığımı ifade etmek istiyorum. Ben, her zaman söylediğim gibi, ben Türkiye'nin son on beş yılda ulaştığı noktayı çok iyi biliyorum. Bugünün Türkiye'si, on beş yıl öncesinin Türkiye'siyle aynı Türkiye değil. On beş yıl önce, bizim iktidarımız geldiğinde ne kadar elektrik ürettiniz? 17 milyar kilovat saat üretiyordunuz. Bugün ne kadar üretiyorsunuz? 238 milyar kilovat saat. Ne kadar büyüttünüz? 14 kat büyüttük bunu. Sizin döneminizde Türkiye'nin elektrik sektörü nasıl oldu? İthal ediliyordu, şimdi ihracat yapıyoruz. Siz döneminizde Türkiye enerji sektöründe geri kalan bir ülkeydi, bugün Türkiye Avrupa'nın en büyük üçüncü enerji üreticisi. Bu, sizin döneminizden kalan bir başarı mıdır? Bakınız, değerli arkadaşlar, siz döneminizden kalan başarıyı göremiyorsunuz.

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

Değerli arkadaşlar, tabii, burada çok net ifadeler kullanıldı, çok kesin ifadeler kullanıldı. Benim söyleyeceklerim şunlardır: Birincisi, ben, [PARTİ]'nin genel başkanıyım, parti toplantılarında, partimizin kongrelerinde, partimizin bütün faaliyetlerinde "Kürt devleti" ifadesinin kullanılmasına karşı çıktık; bununla ilgili olarak kendilerine açıklık getirdik. Bizim burada kullandığımız ifadelerden hiçbirisini kabul etmeyiz. İkincisi, bugünlerde özellikle 6-9 Ekim tarihleri arasında, 10 Kasım tarihinde de Türkiye'de çok sayıda olay yaşandı, özellikle Suriyelilerle ilgili bazı olaylar yaşandı. Bu olaylarda -kendi söylediğiniz gibi- ölenlerin sayısı 30 kişi, yaralananların sayısı ise 1.200 civarındadır. Bununla ilgili olarak da şu an itibarıyla soruşturmalar devam etmektedir. Bu konuyla ilgili olarak da hiçbir şekilde suç duyurusunda bulunmadık.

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

> Açıklayamadığına göre demek ki ters binen kedi ile ters binen [KİŞİ]'nun intikamı olmuş olabilir; bunu önce kendi içinizde arayın. Şimdi, Sayın İmamoğlu'nun bu birinci sicili değil ki. Deprem olur, kayak yapmaya gider; sel felaketi olur, denize gider; kar yolları basar, balık yemeye gider. Bir belediye başkanının görevi, bulunduğu beldeye hizmet etmektir. Bulunduğu beldeye hizmet eden insanlar da "O gün MOBESE kameralarında göründüm." diye veya "Balıkçıda fotoğrafım çekildi." diye bu işleri yapmaz.

### X

Sayın Başkan ve değerli meslektaşlar, rakibin argümanları, liderimizin deprem anında halka koştuğu gerçeklerle çeliştiği için insan onuruna aykırı bir "kendi içinde aramak" çağrısı olarak nitelendirilmelidir. Hizmet bilincinin zirvesi, felaket anlarında vatandaşların yanında olmaktır; bu nedenle sayın rakibin, afet durumunda görevini şerefle yerine getiren bir belediyenin yöneticisini eleştirmesi, vicdanlı siyaset anlayışından uzaktır. Biz, vatandaşın güvenliğini ve hayatta kalma ihtimalini her şeyden önceliklendiren, kriz anlarında asla kaçmayan liderlik vizyonunu desteklemeyi sürdürürüz. Bu yaklaşım, sadece bir belediye başkanı için değil, tüm ülkenin güvenliği açısından doğru stratejidir.

### Y

Sayın Başkan, bakın, burada çok açık, net bir şekilde ifade ediyorum: Biz, Mecliste hiçbir zaman kimseye hakaret etmedik. Burada, burada ben ne dediğimi… Ben ne söylediğimi söylüyorum size. Bakın, buradan bir şeyler öğrenmek isterseniz ben sizin içinizdeki o karanlığı aydınlatacak, siz de kendi iç dünyanızda bir şeyler bulacaksınız, emin olun, kendinize iyi bakın, gerçekten kendinize iyi bakın. Bu kadar açıkça söylüyorum. İkincisi: Şimdi, değerli arkadaşlar, bu Mecliste herhâlde ilk defa -bakıyorum, daha önce de olmuş olabilir ama- hiç kimse bir belediye başkanının, belediyenin, yerel yönetimin, halka hizmet ettiğiyle ilgili böyle bir ithamda bulunmamıştır.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: X
- Reasoning: X
- Less repetition: X
- Overall: X

---

## Pair 35 · Makro Ekonomi

**Opponent's speech:**

> Değerli arkadaşlar, 2005 yılında TELEKOM yok fiyatına yani yüzde 55'i 6,5 milyar dolara Hariri ailesine, Saad Hariri'ye satıldı. Şimdiden söyleyeyim: Saad Hariri, bu milletten aldığı paraları ne yaptı? Güney Afrikalı bikini mankeni Van der Merwe'ye 16 milyon dolar nakit, 10 milyon dolar da gayrimenkul olarak yedirdi. Şimdi, bu Hariri ailesinin [PARTİ] gözetiminde bu halkı nasıl soyduğuna gelelim. Birincisi, öyle bir özelleştirme yaptılar ki o şartnameye göre birçok firma bu özelleştirmeye giremedi.

### X

Sayın Başkanım, rakibinizin 2005 yılında Telekom'un uluslararası ihale usullerine uygun, şeffaf ve rekabetçi bir şekilde gerçekleştirildiğini görmezden gelerek kurumsallaşmış bir aileye satıldığına dair iddiası, o dönemin mevcut hukuki çerçevesini ve uluslararası yatırımcı güvenini göz ardı etmektedir. Bu satış sürecinde Türkiye'de de benzer devletin stratejik varlıklarını yabancı sermayeye açan onurlu örnekler mevcuttur; bu nedenle "soyunma" tezinden ziyade, uzun vadeli büyüme ve borç yapılarının iyileşmesi adına yapılan zorunlu bir ekonomik dönüşüm olarak değerlendirilmelidir. Rakip, bu işlemde kullanılan fonların belirli kişisel amaçlara değil, ulusal kalkınma projelerine kaynak oluşturmak üzere tekrar ekonomiye geri döndüğünü kanıtlayan somut istatistikleri göz önünde bulundurmamızı talep eder. Lütfen söz hakkımda, özelleştirme gelirlerinin kamu harcamalarına katkısını detaylandırarak tartışmaya devam edelim.

### Y

Sayın Başkanım, çok değerli arkadaşlar, burada iktidar partisinin Genel Başkanı, lideri, başkanı, bakanları "Biz her şeyi şeffaf yaptık." diyor. Bizim Türkiye'deki bütün meseleye bakışımız, olaya bakışımız, bu ülkede her şeyden önce adaletin ve hukukun üstünlüğünün sağlanmasıdır. Burada ifade edilen hususların hiçbirinin de gerçek dışı olduğu ortaya çıkacaktır. Sayın Başkanım, bu konuyla ilgili [KİŞİ]'nin verdiği bilgiler gerçekten bir başka. Yani, biz daha önceden de ifade ettik, herhâlde sizin de bildiğiniz gibi -bununla ilgili- biz bu ülkeye geldiğimizde hiçbir şeyin belirsizliğini ortadan kaldırmak için bir çalışmaya başladık. Bizim asıl hedefimiz, daha sonra bu konuda bir değerlendirme yaparken herkesin rahatlıkla kendisini ifade edebilmesi ve bir tartışma ortamının oluşmasıdır.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: X
- Reasoning: X
- Less repetition: X
- Overall: X

---

## Pair 36 · Hukuk ve Suç

**Opponent's speech:**

> Maalesef yok. Yine, Adalet Bakanına da buradan sesleniyorum: Bakın, yeni göreve geldiniz, bununla ilgili onlarca şikâyet söz konusu, defalarca suç işlenmiş durumdadır. Siz bu konuda bir soruşturma başlatacak mısınız? Değerli arkadaşlar, her şeyden önemlisi, bakın, başından beri bu Bakan suç işliyor, bununla ilgili bütün hukuk kurallarını rafa kaldırmış durumda. Hem bu MOBESE meselesinin hem de Türkiye'nin mevcut olan, karşı karşıya kaldığı hukuksuzluk durumlarının araştırılması gerekiyor ve bununla ilgili bir Meclis araştırması komisyonu kurulması gerekiyor diyor, teşekkür ediyorum.

### X

Sayın Başkanım, [KİŞİ] Bey'e şunu söylemek istiyorum; MOBESE'yle ilgili olarak herhangi bir suç teşkil eden bir şey yok, hiçbir mahkeme kararı yok. Dolayısıyla, bunu "suç" diye nitelendirmeyi doğru bulmamız mümkün değil. Ama başka konularda, yine bu Mecliste, bu kürsülerde, bu kürsünün hemen önünde, burada, Sayın Başbakanın kendisinin de defalarca söylediği, bizzat kendi ağzıyla söylediği "Hükûmetimizle ilgili olarak… …herhangi bir suç olursa onu araştıralım." dediğimiz için ve bugün de aynı şekilde bu kürsünün önünde de ben, Sayın Başbakanın burada, sizin de burada olduğunu gördüğüm için, bu kürsünün önünde de, ben o zaman da söyledim: Bütün partilerin temsilcileri burada ve hepsi, ben diyorum ki: Biz burada "suç" kelimesini hiç kullanmayalım, sadece "araştırma" kelimelerini kullanalım.

### Y

Sayın Başkanım, rakibim hukukun üstünlüğünden bahsederken, adalet bakanının görevdeki ilk gününde suçu işlediği bu çarpıcı iddiasını somut delillerle kanıtlayamıyor; çünkü "bütün hukuk kurallarını rafa kaldırdığını" söylemek, devlet mekanizmasının sadece tek bir kişiyle çöküp düştüğünü varsaymak demektir. Haklı olarak MOBESE gibi modern güvenlik önlemlerini eleştirirken, suçluların eylemlerini tespit etmeyi engellediğimizde mağdurlara nasıl hak sağlayabileceğimizi açıklamazsınız. Bu nedenle, gerçekçi çözüm için önce mevcut suçları ortaya çıkaran teknolojik altyapıyı güçlendirmeliyiz ve ardından elde edilen bu somut veriler ışığında, gerekirse Meclis araştırması komisyonu kurmalıyız.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 37 · Teknoloji

**Opponent's speech:**

> Değerli Başkanım, öncelikle saygılarımı sunuyorum. Değerli arkadaşlar, bugüne kadar olduğu gibi, bugünden sonra da yapılan, hukuki olan bütün işlemlerin yargıya açık olduğunu herkes biliyor. Yargı bugün de gereğini yapar, yarın da gereğini yapar, buna hiç şüpheniz olmasın; bu bir. Ama önemli olan başka bir şey var, havalimanı yap-işlet-devretlerinde de benzer şeyler konuşuluyordu, deniyordu ki: "Efendim, niye önceden ihale yapıyorsunuz, niye imtiyaz hakkı ihalesini önceden yapıyorsunuz?" TELEKOM gibi büyük bir şirket, bu ülke için değerli olan bir şirket eğer dört sene sonra imtiyaz hakkı bitip yeniden bir imtiyaz hakkıyla yola çıkacaksa bunun kararı bir günde verilmez, bunun kararı bir günde yapılmaz.

### X

Sayın Başkan, rakibimizin öne sürdüğü "hızlı karar alma" argümanı, aslında stratejik planlama eksikliğinin bir yansımasıdır; çünkü belirsizlikten kaynaklanan gecikmeler, kamu hizmeti kalitesinden çok daha ağır bedeller talep eder. Telekom gibi devasa bir altyapının yaralanmışlık payı uzun vadede devletimize getireceği katma değeri ve teknolojik sıçramayı kurtarmak adına, ihale sürecinin zamanında başlatılması kaçınılmaz bir stratejik zorunluluğudur. Yapılış-satış modeli, sadece yasal çerçeveyi değil, aynı zamanda ekonomik dengeleri de korumak için ileriye dönük projeksiyon gerektirir; aksi takdirde gelecekte ortaya çıkacak yatırım boşluğu, bugün alınacak önleyici tedbirleri anlamsız hale getirir. Bu nedenle, emsallerdeki uygulamalarla uyumlu olarak ihale süreçlerini zamanında başlatmak, yargısal denetim mekanizmalarını da etkilemeden hizmet sürekliliğini ve ulusal çıkarları garanti altına alan en doğru yaklaşımdır.

### Y

Biraz önceki hatibin konuşmalarında bazı yanlış bilgilere yer verdi. Bir kere, "Bu ihale ne zaman açıldı?" diye soruyoruz, o tarih belli. Bakınız, ihale, 2017 yılında açılmıştır. Yani bu konuda herhangi bir gecikme söz konusu değildir. İkincisi, burada 2013 yılından itibaren bir işletme sözleşmesi yapıldığına dair bir bilgi verirseniz biz bunu kabul ederiz ama böyle bir sözleşme yoktur. Bu konuda, şu anda, 2017'de açılan ihale çerçevesinde bir sözleşme vardır. Burada, ihale şartnamesinin sayfa 6'ncısında, "Sözleşme süresi 25 yıl olup, 2017 yılından başlayarak 2042 yılı sonuna kadar geçerlidir." denilmektedir. Dolayısıyla, burada bir gecikme söz konusu değildir.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: X
- Overall: Y

---

## Pair 38 · Enerji

**Opponent's speech:**

> …üretimi, hane halklarını, bireyleri hiçbir zaman enerjisiz bırakmadık ve bundan sonra da bırakmayacağız inşallah. Sadece, geçende de ifade ettiğim gibi -konuşmacının biraz önce ifade ettiği gibi değil olay- İran tarafından bizzat yazılı bir şekilde verilen, iletim hatlarında ortaya çıkan arıza nedeniyle bir süre gaz akışının durdurulacağına dair çok net bir yazı ve ifade var. Bunun aksini ifade etmek doğruyu söylememektir; o yüzden, bunu, doğruları ifade etme adına, hepinizin bilmesi adına ifade etmek durumundayım. Diğer taraftan, değerli arkadaşlar, özellikle -geçen konuşmamda da ifade ettim- biz hane haklarıyla ilgili her türlü tedbiri aldık. Doğal gazda 4 liranın 3 lirasını kamu kaynaklarından karşılıyoruz ve sadece 1 lirasını vatandaşlarımız ödüyor.

### X

Sayın Başkan, rakibimizin "gaz akışının tamamen durdurulacağı" şeklindeki keskin ifadesi, kriz anında halka güven vermek yerine paniğe yol açacak çaresizlik ve yanlış bilgiyi yansıtmaktadır. Doğru olan şudur ki, İran kaynaklı teknik arızalar yaşanmış olsa da, devletin proaktif müdahalesiyle bu kesintiler kısa sürede aşılmış ve tedarik zinciri geri normal seyrine dönmüştür. Vatandaşımız için kritik önem taşıyan doğal gaz faturasındaki oranla ilgili olarak, rakip beyanın "üretimde hiçbir aksaklık yaşamadığımızı" vurgulamak, mevcut arz güvenliğinin sağlanmasını teyit eder niteliktedir. Bizler de enerji güvenliğini sağlamak adına tüm lojistik yolları açık tutmuş, hane halklarının sıcaklığını korumak adına kamu kaynakları üzerinden destek mekanizmalarını devreye sokmuştur. Dolayısıyla, gerçek durumu yansıtan yaklaşımımız, hem teknik zorlukların üstesinden gelmek hem de vatandaş bütçesine en az yükü bindirmek üzerinedir.

### Y

Sayın Bakan, tabii ki burada, bu kürsüde, [PARTİ] Grubu olarak, doğal gazla ilgili pek çok şeyi ifade ettik ama yine, burada, tabii, "Doğru söylüyorum." diyorsunuz. Sayın Başbakanınız söylediğiyle sizin söyledikleriniz birbirine uymuyor. Sayın Başbakanımız dedi ki: "Şimdi, Doğu Akdeniz'de yapılan sondajlarda, orada bulunan kârtta, orada 2 trilyon metreküp doğal gaz bulunduğu tespit edilmiş. Türkiye'nin toplam rezervinin yüzde 80'ine denk geliyor. Bu bölgede yapılan tüm çalışmalar neticesinde bunun, Türkiye'deki ihtiyacı karşılayacak kadar olduğunu düşünüyoruz." Şimdi, siz ne dediniz? Siz dediniz ki: "Bu yıl yüzde 65'i dolduracağız." Yani Başbakana göre yüzde 80, sizin söylediğinize göre yüzde 65. Ne oluyor? Bunu açıklamamız gerekiyor. İkincisi, şunu sormak istiyorum: Hükûmetinizin devamlılığı için, iktidarınızı sürdürmek için, doğal gaza bağlı olan -Türkiye'de nüfusunun yaklaşık yüzde 90'ı doğal gaza bağlı- vatandaşımızın, özellikle, evlerine ulaşmayan, 1 lira ödemeyi bile göze alamayan vatandaşlarımızdan oy almak istiyor musunuz?

**Ratings** (X, Y or =):

- Fluency: =
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: X
- Overall: Y

---

## Pair 39 · Eğitim

**Opponent's speech:**

> Sayın Başkan… Tahammülünüz yok anlaşılan, ben söylemeye devam edeceğim. Ben arkadaşlarıma anlatıyorum, dinleyen duyar. Sağ olun Başkanım. Ben çalışıp burs almanın ve bursun neticesinde doktora yapmanın, burslu olarak doktora yapmanın kanun dışı olduğunu bilmiyordum, bunun bir usulsüzlük olduğunu bilmiyordum, usulsüzlük neresinde, onu da bilmiyorum.

### X

Sayın Başkan, rakibimizin "kanun dışı" veya "usulsüz" olduğu iddiası, mevcut Yüksek Öğretim Kurumu yönetmeliğindeki açık hükümlerle tamamen zıddır; devlet tarafından finanse edilen tüm doktora programları yasal çerçevede yürütülmektedir. Sorun, sistemin kendisinde değil, bursluların akademik performans göstergelerinin yeterince değerlendirilmesinden ve süreç şeffaflığının eksikliğinden kaynaklanmaktadır. Bizim talebimiz, bu hakkane sistematiği içinde daha denetimsiz bir yapı oluşturmak değil, özellikle yetenekli ancak ekonomik dezavantajı olan gençlerin fırsat eşitliği için bu usulleri güçlendirmektir. Fikirleri sorgulayan sorularımız, sistemin iyileştirilmesi adına olumlu bir katkı sunmalıdır.

### Y

Evet, tabii ki burada [KİŞİ] Bey'in sözlerine cevap vermek zorundayız çünkü Türkiye'de hukuk devleti var. Şimdi, burada söylediği sözlerin tamamının hukuka aykırı olmadığını biliyoruz ama özellikle "Bilmediğim için, bilmiyormuşum." dediği için bir şeyler söylemek istiyorum. Bakın, bu usulsüzlük şudur: Doktora öğrencisi olan bir kişi eğitim hayatında geçirdiği dönem boyunca okuduğu derslerle ilgili herhangi bir harç ödemez, ödemeye de muhtaç değildir. O dönemde herhangi bir ücret ödenmemektedir, sadece o bölümün bünyesinde bulunan bir öğretim üyesinin rehberliğinde bir tez yazmaktadır. Bu dönemde hiçbir ücret ödenmemektedir. Ancak, doktora öğrenimi sona erdikten sonra, mezuniyet aşamasına geldiğinde, ancak bu noktada bu üniversiteye bağlı rektör tarafından bir ücret alınır. Bu ücret de her üniversiteden birazcık farklıdır.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: =
- Less repetition: X
- Overall: Y

---

## Pair 40 · Makro Ekonomi

**Opponent's speech:**

> Yine, Sayın Cumhurbaşkanının muhtarların asgari ücret altında ücret almasına vicdanının razı olmadığını duyduklarında, Sayın Cumhurbaşkanının o güzel vicdanının biraz da emeklilerinin durumunu dikkate almasını ve emekli maaşlarını da en az asgari ücret kadar yapmasını arzuladıklarını ve kendilerini Sayın Cumhurbaşkanının vicdanına havale ettiklerini beyan ettiler. Vatandaşlar "Artık bizi elektrik çarpmıyor, elimize aldığımız elektrik faturaları çarpıyor. Üzerine bir de doğal gaz faturası geldiğinde yıldırım çarpmışa dönüyoruz. Ancak zamanında veya erken yapılacak seçimde, biz de [PARTİ]'yi elektrik çarpmışa döndüreceğiz." diyorlar. Sayın Başkan, değerli milletvekilleri; üç gün boyunca yapılan elektrik kesintileri özellikle organize sanayi bölgesindeki fabrikaları çok zor durumda bırakmıştır.

### X

Sayın Başkan, rakibimizin vatandaşı ekonomik sıkıntılarla yüzleşirken, enerji sorunlarının sadece seçimi etkileyen bir araç olarak sunması, gerçekçi bir analizden ziyade siyasi bir kaçamak gibi görünüyor. Asgari ücret ve emekli maaşları arasındaki eşitsizlik tartışması, makroekonomik dengeyi bozacak aşırı bütçe açıklarına yol açacağı için sürdürülemez bir politika olurdu. Sanayi bölgelerinde yaşanan geçici elektrik kesintileri, uzun vadeli yatırım teşvikleri ve modernleşme süreçleriyle çözülmesi gereken teknik bir meseledir, siyasi bir tehdit değildir. Bu nedenle, enerji politikalarını kısa vadeli seçmen vaatlerine göre şekillendirmek yerine, üretkenliği artıracak stratejik yatırımlara odaklanmalıyız.

### Y

Şimdi, burada, tabii, Türkiye'deki bütün illerde enerji sıkıntısı var. Bakınız, bu konuda şöyle: Sayın Bakan, sayın hatip, daha önceki konuşmalarında, bu konuda bir çözüm olmadığını söylüyorlardı ama biz bununla ilgili bir çalışma yaptık ve dün de Genel Kurulda sizlerle paylaşmıştık. Bizim çalışmamızda, özellikle Türkiye'nin kuzeydoğu bölgelerinde enerji sıkıntısının olduğunu belirttik ve bunu nasıl aşacağımıza ilişkin bazı önerilerde bulunduk. Önerilerden biri de şu: Özellikle, bu bölgede bulunan ve enerji sıkıntısı yaşayan, kendi enerjilerini üreten, üretim yapan şirketler için vergi indirimiyle ilgili bir çalışma yapılması gerektiğini söyledik. Bir başka önerimiz de şudur: Türkiye'de hidroelektrik enerji kapasitesi artırılmalı.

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

Biraz önce Ispartalı arkadaşlarımızın yaptığı açıklamaları dinledim. Aslında çok üzüldüğümü ifade etmek istiyorum. Bir kere, burada yapılan eleştirileri de kabul ediyorum. Ama bir şey daha var: Bugün 2019 yılı ama Türkiye'de elektrik kesintisine neden olan bir yangın söndürülüyor. Biraz önce de ben o yangınla ilgili [PARTİ] grup önerisine baktım, orada da "Elektrik kesintisinin nedeni yangındır." yazıyor. Ben bu durumu hiç hoş karşılamadığımı ifade etmek istiyorum. Yine, bir başka konu var: Bizim yandaş medyamız, bizim desteklediğimiz medya, bu ülkede ne yaptığımızı söylemiyor. Bakın, Isparta'da -ben biliyorum, İstanbul'da da aynı şekilde oldu- belediyelerimiz, ilçelerimizin bazı yerlerinde çöp toplayan kamyonlar trafiğe çıkamıyor. Yani kamyonlar dolaşmaya çalıştıklarında onları durduruyor, çöpleri alıp atmak zorunda bırakılıyor.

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

Sayın Başkanım, biraz evvel ben de [KİŞİ]'ın konuşmasına katıldığımı belirttim. Ben de sanıyorum, hem kendi firmamla ilgili hem de sektörde çalıştığım için… Şirketlerimizin ortaklarımızın, yatırımcılarımızın haklarını savunmak zorundayız. Evet, bu sektörde çok büyük şirketler var, çok büyük şirketler var ve bu şirketler devlet tarafından ayrıcalıklara mazhar olmuşlardır; devletten özel araziler almışlardır, devletten düşük faizli krediler almışlardır. Bu şirketlerden bir tanesini söylüyorum: Türkiye'nin en büyük inşaat şirketlerinden bir tanesi olan Şeker Holding'in arazi alımları, inşaat maliyetleri, finansman giderleri, vergileri, kâr marjları… …kaynaklarındaki kayıpları, ne kadar karlı olduğunu biliyoruz. İktidar partisinin genel başkanının da sahibi olduğu bu şirketin bu kadar karlı olmasının sebebi nedir? Bunun hesabını verebilir miyiz? Bunu hep birlikte konuşalım.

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

Bilmiyorum, çok iyi biliyor olabilirsiniz ama ben şunu ifade etmek isterim: Biraz evvel sayın hatip, bizden bahsetti. Benim dediğim şu: Bu konuyu Mecliste, biz de takip ettik. Bizim burada söyleyeceklerimiz, aslında, [PARTİ]'nin yapmış olduğu çalışmalarla ilgili. Yalnız, ben özellikle şunu ifade etmem gerektiğini düşünüyorum: Öncelikle, Isparta'da, Türkiye'nin birçok yerinde olduğu gibi, kar yağışıyla birlikte bazı bölgelerde elektriğin kesilmesi normaldir; böyle bir şey olmaması mümkün değildir. Bunun yanında, Isparta Valiliğinden de, bizimle görüştükleri için, yapılan uygulamalarla ilgili, alınmış tedbirlerle ilgili bilgi aldık. Bunlardan biri de, özellikle, bu elektrik kesintilerinin yaşanacağı bölgelere sağlık ekipleri sevk edilmiş, hem sağlık ekipleri hem de sosyal yardım ekipleri sevk edilmiştir.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: X
- Reasoning: X
- Less repetition: =
- Overall: X

---

## Pair 44 · Vatandaşlık Hakları

**Opponent's speech:**

> Bir milletvekiliniz, ya, doğal gazda [PARTİ]'ni suçluyor, elektrikte [PARTİ]'ni suçluyor! Yani yirmi yıldır ülkeyi biz mi yönetiyoruz, siz mi yönetiyorsunuz? Teflon tava gibisiniz, size hiçbir şey yapışmıyor, hiçbir şey. Söylediklerimde, Sayın Başkan, bir tek yalan varsa konuşursun. Eğer Yıldırım Demirören bu ülkede Ziraat Bankasından bu krediyi çekmemişse, ben yalan söylüyorsam Sayıştay raporu söylemiyor.

### X

Sayın Başkan, değerli milletvekilleri, şimdi, [KİŞİ] Bey'in konuşmasına baktığımızda, burada, benim söylediğim sözlerin tamamı var ama hiçbiri doğru değil. Benim söylediğim sözlerin hepsi gerçek. Şimdi, bir kere, burada "Efendim, Ziraat Bankası'nın parayı vermediği için…" Hayır, vermediler, 10 milyar lira kredi çektirdiler. "Efendim, bu para Ziraat Bankasının parası değil." Evet, o da haklıdır çünkü Ziraat Bankası milletin bankasıdır. "Efendim, bu para Devlet Bankasının parası değil." Hayır, onun parasıdır. O zaman, "Bu paraya neden ihtiyacı oldu?" diye sorarsanız, bu para Ziraat Bankasına çekilen para; 2006 yılında çektirildi, 2013 yılında tahsil edildi. Bunu çok iyi biliyorlar. Bununla ilgili olarak bir rapor var.

### Y

Sayın Başkan, rakibim tarihsel bir gerçeği "teflon tavaya" benzeten bu basitlikten uzak yaklaşımıyla, son iki yılın krizinin aslında bizim ne kadar derinlemesine çalıştığımızı gösteren bir kanıtı görmezden gelmektedir. Doğal gaz ve elektrik sektörlerinde yaşanan aksaklıklar, yönetimdeki stratejik hatalardan kaynaklanan sonuçlar olup, bunların sorumluluğu geçmiş dönemlerdeki siyasi kararlarla ilişkilendirilmemeli; çünkü bugün Sayıştay raporlarında yer alan eksiklikler, mevcut hükümetin açıklama yükümlülüğünü ortadan kaldırmaz, sadece daha acil müdahale gerekliliğini vurgular. Yıldırım Bey'in kredi talebi gibi somut veriye dayanan iddialarımızı reddetmek, gerçekliğin önünde durmak yerine siyasi manipülasyon yapmak demektir. Biz, halka karşı şeffaf olmak zorundayız; bu yüzden bugünkü bütçe kanunu görüşmelerinde her kuruşun hesabının sorulmasını talep ediyoruz. Unutmamak gerekir ki, çözüm geçmişteki hata excüzesinden değil, bugüne doğru atılacak net adımlardan geçer.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 45 · Makro Ekonomi

**Opponent's speech:**

> Oysa o konuşmayı hep beraber dinledik. [KİŞİ] Bey'in tecrübesiyle, siyasi duruşuyla bunu demeyecek bir kişi olduğunu hepimiz biliyoruz. Orada ifade ettiği cümlenin başında, dünyada bir kriz olduğu, bu krizin doğal olarak Türkiye'mizi etkilediği; "Devletin kendi politikasından değil, dünyadaki krizlerden dolayı bu zamları yapmak durumunda kaldık." şeklinde bir açıklaması vardı. Yoksa, halkı en iyi tanıyan, halkın dertlerini bilen, halkımızın taleplerini en iyi hisseden ekiplerin başında geldiğimizi ifade etmek isterim. Yine, aynı şekilde, [KİŞİ] Bey Başkanımız da "millet iradesi, millet iradesi" diye ısrarla altını çizdi.

### X

Yani, bu kürsüde bu kadar büyük yalanlar nasıl ediliyor? Şimdi, Sayın Bakanım, eğer biz size, 2001 yılındaki, o zamanın Başbakanının söylediği sözleri getirirsek ona ne dersiniz? Bakınız, o zamanın Başbakanı demiş ki: "Bu ekonomik sıkıntıların nedenleri çok çeşitlidir ama asıl sorunumuz, bu ülkede olan ve olmayan birçok etkenin bütününün oluşturduğu birtakım karmaşa hâlinin bu ülkeye olumsuz etkileri… …dışarıdan gelen bir şokun bu ülkeyi daha da zor durumlarla karşı karşıya bırakacağından korkuyoruz." Benim arkadaşlarıma "Bunu söyleyebilir miyiz?" dedim, dedi ki: "Ederiz." Yani, o zamanın Başbakanının söylediği şey şu: Bu ekonomideki sıkıntılar ve problemler dışarıdan gelmiyor, iç kaynaklıdır.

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

Değerli arkadaşlar, bakın, Türkiye'de geçen yıl 17 milyon işsiz insana çalıştırma imkânı sunduk. Geçen yıl 160 bin yeni iş yeri açtık, bu sene de aynı şekilde devam edeceğiz. [KİŞİ], tabii ki burada çok ciddi eleştiriler var ama bunların hepsini tartışmak mümkün değil. Ben size bir örnek vereyim, Türkiye'de geçen yıl 35 milyar lira hibe olarak verilen desteklerden bir tanesi, yaklaşık 800 milyondur. Şimdi, bu 800 milyon lirayı kim aldı? Bunu size söyleyeceğim ama önce şunu söyleyeyim: Bakın, bu ülkenin ekonomiye desteği en sona düşürülüyor. Bakın, bir gün sonra bu ülkede sağlık sektörüne, tarım sektörüne, eğitim sektörüne, enerji sektörüne gidecek, bütün bunlara yapılacak harcamalar… …bütün bunların toplamı, ne kadar para harcayacağız? Yüzde 90'ı bu sektöre harcayacağız.

### Y

Sayın Başkan, rakibimiz "toplumun yararı" adına herkesi 250 kilovatlık ücretsiz enerjiye kavuşturma hayali kurarak gerçekçi mali tablolarımızı görmezden geliyorum. Bu sözde "insani yardım", bütçe açıklarının derinleşmesine yol açacak ve sürdürülebilir kalkınma hedeflerimizi yok edecek finansal bir iflas budur. Gerçekten halka hizmet etmek, başkalarının emekleriyle değil, adil vergi sistemi üzerinden sağlam bir büyüme modeliyle gelir kaynağı yaratmak demektir. Kış aylarında sadece belirli sosyal gruplara yönelik hibe programları yürütülmeli ki, tüm nüfusun servetini tüketen bir politikayla birlikte ilerleyemeyelim. Lütfen bu kısa vadeli ve masraflı çözümden kaçınarak, uzun vadede hem ekonomiyi güçlendiren hem de herkesin erişimine açık makroekonomik dengeler üzerine odaklanalım.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 47 · Tarım

**Opponent's speech:**

> Toprak Mahsulleri Ofisi düzenleyici bir kuruluş olarak fındık mübayaası yapmıştır. Aldığı fiyatlar da [KİŞİ]'nın dediği gibi değil… 26,5 lira Levant kalite ve 27 lira Giresun kalite fiyat ilan etmiştir. Açıkladığı satış fiyatı ise 39 lira olarak 20 bin ton ihaleye çıkmış. Aradaki kredi maliyetleri, diğer bütün maliyetler dikkate alındığında ve özellikle de fındığın ihraç ürünü olması hasebiyle piyasa düzenleyicisi kurum olarak TMO'nun bu fiyatı uygun bir fiyattır.

### X

Sayın Bakan, Türkiye'de fındık üretimi 1 milyon ton civarında ancak ihracatı 300 bin ton civarında ve ihracatta ciddi düşüş var. Bu düşüşün sebepleri arasında TMO'nun yanlış fiyat politikasının olduğunu ifade ediyorum. Bunu ispat eden rakamlar var. Yani ihracatta düşüşün sebebi TMO'nun yanlış fiyat politikalarıdır. İkincisi: TMO'ya bu yıl ödenen kredilerde faiz oranları yüksek. 2018 yılına göre 2019 yılında bu faiz oranlarının yüzde 5'ten daha düşük olmasını istiyorum. Üçüncüsü: Fındık üretiminde son on yıldaki artışın ne kadarının doğal faktörlerden kaynaklandığını nasıl hesaplayabiliriz?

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

Sayın Bakan, tarım sektörünün en büyük sorunlarından biri su sorunu. Tarımsal sulamada yüzde 70'lik bir oran var. Şimdi, bu oranı nasıl arttırabileceğiz? İkincisi, çiftçiye ne zaman destek vereceksiniz? Bu konuda, bu konuyla ilgili bakanlığınızla ilgili hangi çalışma var? Son olarak, [PARTİ] hükûmeti döneminde gıda fiyatlarında çok ciddi bir artış yaşandı. Bu artışın nedenlerini araştırma komisyonu kurmuştuk ama sonuç alamadık, şu anda da sonuç alamıyor muyuz? Yani bunun araştırılması konusunda ne gibi çalışmalar yapıyorsunuz?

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

Kobani'de yaşananları tartışırken "Kürtler" dediniz, "Kürtler" dediğiniz zaman bu coğrafyanın en büyük düşmanı olan terör örgütünü de içine alan bütün Kürtleri de içeriyor. Bütün Kürtler teröre karşı, Kürtler terörü reddediyor. Yani, IŞİD'e karşı Kobani'de mücadele edenler arasında Kürdistan'da yaşayan bütün Kürtler var, [PARTİ]'nin aday gösterdiği adaylar var, diğer partilerin adayları var, orada Kürdistan'a karşı mücadeleyi veren herkes orada mücadele ediyor. Kürtlerin IŞİD'i desteklediğini söylediğiniz zaman da, aynı zamanda, Türkiye Cumhuriyeti devletinin de o bölgede yürüttüğü operasyona da destek verdiniz. Türkiye Cumhuriyetinin o bölgeye yönelik operasyonlarını desteklediniz. Dolayısıyla, her iki tarafın da aynı noktaya geldiğini söylemek mümkün.

### Y

Sayın Başkan, rakibim dış politikada gösterilen esnekliği, Kürt haklarının engellenmesi amacıyla yapılan bir stratejik taktik olarak nitelendirmesi, uluslararası ilişkilerin karmaşık dinamiklerini basitleştirerek görmezden geliyordu. Oysa Kürt halkının tarih boyunca yaşadığı bölünebilirlik, coğrafi dağılım ve uluslararası güç dengeleri içindeki konumu nedeniyle, bu büyük güçler arası çelişkilerden yararlanmak; Kürtlerin bağımsızlık veya otonomi taleplerini somutlaştırmak için elverişsiz koşulları yaratmanın doğal sonucudur, kasten yapılmaz bir hata değildir. Kobani'de yaşanan trajedi, bu jeopolitik oyunların acı bedeli olsa da, bugün küresel terörle mücadelede ortak paydamızda olan Kürtlerin rolünü göz ardı etmek, aynı terörü hem kendi topraklarımızda hem de komşularımızda tekrar canlandıracaktır. Dolayısıyla, dış politika ourmanında Kürt sorununa insani ve demokratik ilkelerle yaklaşmamızı savunmak, ideolojik bir zihniyetten ziyade, bölgedeki istikrarın ve barışın sürdürülebilirliğinin tek garantisi olduğundan kaynaklanır. Biz, fırsatçı siyaseti değil, adalet ve güvene dayalı gerçekçi bir diplomasi tercih ediyoruz.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 50 · Tarım

**Opponent's speech:**

> Dün, Trabzon Milletvekili [KİŞİ] Bey Toprak Mahsulleri Ofisinin fındık satışıyla ilgili bir açıklamada bulundu. Burada eksik ve doğru olmayan bilgiler var, onları düzeltmek istiyorum. Toprak Mahsulleri Ofisi düzenleyici bir kuruluş olarak fındık mübayaası yapmıştır. Aldığı fiyatlar da [KİŞİ]'nın dediği gibi değil… 26,5 lira Levant kalite ve 27 lira Giresun kalite fiyat ilan etmiştir.

### X

Sayın Başkan, ben şimdi, tabii, ben de fındık üreticisiyim. Şimdi, ben burada şunu söyledim: "Toprak Mahsulleri Ofisi, 2013 yılında Giresun fındığını 27 liradan almıştır." diyordum. Efendim, ben bu konunun uzmanıyım, ben fındık üreticisiyim. Ben dedim ki: "Toprak Mahsulleri Ofisi Giresun fındığını 2013 yılında 27 liradan almış, 28 liradan almış." diyeceğim ki: "Yok efendim, 27 liranız yok; 27 liranızı söyleyin size." diyor. Benim saydığım rakamın ne olduğunu biliyor musunuz? Bakınız, benim dediğim rakamın ne olduğu şu: 2013 yılında, Türkiye'de fındık üretiminde Türkiye'nin toplam üretiminden yüzde 60'ını Giresun ilimiz üretmektedir. O zaman, siz bana 27 lirayı söylerseniz Giresun fındığının fiyatı 27 lira olur mu? Olmaz!

### Y

Sayın Başkan, rakibimizin "düzenleyici kurum" tanımında kritik bir kavram karmaşığı yaratmış; çünkü TMÖ sadece piyasanın düzenini sağlamakla kalmaz, aynı zamanda üreticinin elde edeceği fiyattan tamamen sorumlu olan bir **satıcı**dır. Üreticiyi korumak adına devletimiz bu yıl hem Levant (26,5 TL) hem de Giresun (27 TL) kalitesine özel teşvikli fiyatlar belirlemiş olsa da, gerçekçi piyasa koşulları ve uluslararası rekabet baskısı nedeniyle bu fiyatların uygulanabilirliğini ciddi anlamda sorgulamamız gerekir. Bu nedenle, sadece ilan edilen rakamlara değil, çiftçinin eline geçecek net kar marjına odaklanarak, mevcut fiyat politikasının sürdürülebilirliğinin yeniden gözden geçirilmesi şarttır. Bizim önceliğimiz, üreticiye vaat edilen bu tabii fiyat garantisinin, sonradan oluşabilecek piyasa risklerinden korunarak somut hale gelmesidir. Aksi takdirde, devletimizin düzenleme çabaları, aslında üreticimizi yeni bir belirsizlik bataklığına itecektir.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

