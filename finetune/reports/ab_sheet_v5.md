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

Tasarı, Anayasa'nın 102'nci maddesine aykırı olarak, Anayasa Mahkemesinin denetimini ortadan kaldırmaktadır. Tasarıyla, yargılama sürecinde, Anayasa Mahkemesinin denetimi kaldırılmakta, yerine ise sadece Cumhurbaşkanının takdirine bağlı birtakım merciler getirilmektedir. Bunlar, hiçbir şekilde Anayasa Mahkemesinin kararlarına bağlanmamaktadır. Yani, bugün için, Anayasa Mahkemesinin kararı dahi olsa Cumhurbaşkanının o torba yasaya ilişkin bu mercilerde aldığı kararlar çerçevesinde onaylanması gerekmektedir. İkincisi, İçtüzük 38'inci maddeye aykırıdır. Komisyonlarda görüşülen işlerin önce Anayasa'ya uygunluğunu içeren bir inceleme yapılması gerekiyor ancak bu tasarıda böyle bir düzenleme yoktur. Ayrıca, Anayasa'ya uygunluk ilkesi sadece İçtüzükte değil, Meclis çalışmalarında da göz önünde bulundurulmalıdır.

### Y

Sayın Başkan, rakibinizin "demokrasi çoğunluk" argümanı, Meclis'in Anayasal denetim fonksiyonlarını zayıflatmak için kullanılan yanıltıcı bir kavramsal kaçınmadır; çünkü İçtüzüğün 38. maddesi zaten açıkça belirtmektedir ki, komisyon kararları sadece o anki sayısal çoğunluka göre değil, öncelikli olarak Anayasa uyumluluğu açısından da katı bir süzgeçten geçirilmelidir. Bizim talebimiz, bu eksik denetim mekanizmasının giderilmesi ve tüm içtüzük değişikliklerinin usulüne uygun olarak Meclis Genel Kurulu'nda görüşülerek kabul edilmesini gerektirir. Siyasi partilerin kendi grup içindeki hakimiyetinin, kurumsal denetim araçlarının önünde engel teşkil etmesine izin vermeyiz; demokrasi çoğunluğa dayalı oy çokluğu ile değil, hukukun üstünlüğüne ve Anayasa'nın bütünlüğüne dayanan sağlam bir süreçtir. Dolayısıyla, mevcut uygulama sadece bir "demokratik tercih" değil, Meclis'teki denetim dengesini bozan ve yetki dağılımında çarpıklık yaratan ciddi bir ihmal durumudur.

**Ratings** (X, Y or =):

- Fluency: X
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

Tabii, ben de grup adına bir şey söylemek istemiyorum ama bu konuda -hakkında konuşulan- bir milletvekili varsa onun adına da şunu söyleyebilirim: Hiçbir zaman, hiç kimsenin bir partinin, bir siyasi parti yöneticisinin, milletvekili olan ya da olmayan, bir Bakanımızın üzerine saldırmaması gerekir. Bu açıdan bakıldığında, tabii, maalesef, milletvekillerimizin, onların nasıl konuştuğuna, hangi dilde konuştuğuna bütünüyle bağlı olarak hepimizin vicdanlarına bırakmak lazım. Biz, birileri üzerine saldırırken bunu kabul etmek zorunda değiliz. O nedenle, bizler için bu şekilde bir yaklaşımın ne kadar yanlış olduğunu ifade etmek isterim.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: X
- Reasoning: X
- Less repetition: X
- Overall: X

---

## Pair 03 · Yurtiçi Ticaret

**Opponent's speech:**

> [KİŞİ] aynı zamanda bizim KİT Komisyonumuzun da bir üyesidir, her zaman Komisyon toplantılarında da böyle ateşli konuşmaları vardır, o ateşli konuşmalarına hep tanıklık ederiz, böyle iddialı konuşmalar yapar ama biz konuştuktan sonra, ilgili arkadaşlarımız konuştuktan sonra bir daha o iddiasını tekrar dile getirmez. Şimdi, [KİŞİ], 128 milyarla ilgili olarak da biliyorsunuz, Twitter hesabımda gerekçeleriyle tek tek açıkladım. Ardından, hemen akabinde 128 milyarla ilgili, nereye gittiğine dair siz açıklama yaptınız ama çok somut bilgi, belgeye dayanmıyordu. Biz oradaki açıklamalarımızla 128 milyarı tek tek, kalem kalem açıkladık. Siz, şu anda, burada iddialı bir şekilde konuşuyorsunuz; lütfen elinizde somut bilgi varsa bunları yüce Genel Kurulumuzun önünde paylaşın.

### X

Sayın Başkan, ben de KİT Komisyonu üyesi olarak sizin yaptığınız gibi her defasında bu komisyonlarda "Ben bir şey söylemedim." demeden önce kendi sözümleri doğrultusunda yapılan konuşmalara da şahitlik ettim. Örneğin, bu [PARTİ]'nin 2019 yılında açıklanan gelirlerinin 128 milyon lira olduğunu ifade ettiğinizde, şimdi, buraya bir gelip, "Bunu çalan var." diyerek bir açıklama yapmak yerine, bunu da açıklamasını beklemek lazım. Siz, burada, benzer bir durumu yaşıyoruz. Siz, iktidar partisi olduğunuz için, muhalefet partileri adına sorular sorduğunuzda, o soruları cevaplamak zorunda kalıyorsunuz ama benzer şekilde, sizin de aynı sorunlarla karşı karşıya kaldığınızı görüyoruz. Dolayısıyla, "Yok, bu haramzadeyi çalan yok." demek yerine, bu haramzadenin paralarının nereye gittiğini açıklamak lazım.

### Y

Sayın Başkan, rakibimizin "somut bilgi" talebi aslında siyasi bir kaçamak değil, şeffaflığın gereği ile tam tersine, biz 128 milyonluk kalemi detaylıca, kalem kalem Genel Kurul'a sunduk. Rakip beyanların aksine, bu fonun dağılımındaki kayıtlar mevcut bütçe tasarısında yer alıyor ve tartışma konusu değildir; iddia edilen eksiklikler, raporun kendisiyle çelişmektedir. Bizim teklifimizde amaç, kamuoyunun ve Meclis'in tüm detaylara erişimini sağlamak; eğer rakibimiz somut bir belgesiz ispat sunmaya devam ederse, bu durum sadece sözlerinin boş olduğunu gösterir. Bu nedenle, yurtdışı yatırımlarını teşvik etmek adına bu kaynakları yurtiçi ticarete aktarmak için tasarladığımız teklifi, gerekçesiyle birlikte kabulüne sunarız.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: X
- Reasoning: Y
- Less repetition: Y
- Overall: X

---

## Pair 04 · Makro Ekonomi

**Opponent's speech:**

> Size sordu Grup Başkan Vekili, bir tek cevap vermiyorsunuz. Size sordu Sayın Grup Başkan Vekili. "Manipülasyon" deyip o kadar adama dava açtınız. Beyler, bayanlar; [KİŞİ]'a inandı millet. [KİŞİ] -bak, tekrarlıyorum- "Faizi düşüreceğim." diyor, enflasyonu patlatıyor, üstüne, üstelik "İhracat bizim için önemli, kur önemli değil." deyip o gece çıkıp piyasalar kapandıktan sonra "kur garantili mevduat" diye şapkadan tavşan çıkarıyor.

### X

Sayın Başkan, rakibimizin bahsettiği "manipülasyon" iddiası, piyasa dinamiklerine müdahale etmek yerine makroekonomik dengeleri koruma çabası olarak değerlendirilmeli; çünkü kur garantisi, döviz kurlarındaki aşırı dalgalanmaların ihracatçı sektörü ve cari açık üzerindeki yıkıcı etkisini önlemek adına gerekli bir stabilite aracıdır. Düşük faiz ortamının enflasyonu tetiklemesi riskini taşıdığı halde, bu politika seçeneğinin enflasyon beklemesiyle doğru orantılı bir fiyat stabilitesine ulaşmak için vazgeçilmez olduğu unutulmamalıdır. Rakibimiz, bu stratejik hamlenin kısa vadeli maliyetini görüp uzun vadeli büyüme potansiyelini gözden kaçırmış bulunuyor. İhracatımız için hem rekabetçi bir döviz kuru hem de istikrarlı bir iç talep ortamı şarttır; mevcut politika tam da bu iki unsuru aynı anda sağlamayı hedeflemektedir. Dolayısıyla söz konusu tedbir, piyasaları manipüle etmekten ziyade, ekonomik sistemin toparlanmasını sağlayacak gerçekçi bir müdahaledir.

### Y

Siz de, hepimiz de iyi biliyoruz ki bu konularda çok fazla manipülasyon olmuştur. Şimdi, bu manipülasyonları yapanların adı, soyadı neyse bilmezlikten gelebiliriz ama bizden istendiği takdirde bunlara dava açabiliriz, yargıya taşıyabiliriz. Bakın, şimdi ben size şunu söylemek istiyorum: Geçen hafta baktım, "Bakanlar Kurulu Toplantısı." yazıyordu, o zaman da başbakanımdan dinlemiştim. O gün "Enflasyonun yüzde 1'in altına ineceğiz." demişti. Sonra "Faizi düşürürüz." demişti. Faiz düşürmüş, enflasyon yüzde 6'lara varmış. O zamandan beri "Yani, faiz düşürürük, enflasyon düşer." demiş ve şu anda "Düşmedi." diyor. Bu bir, ikinci olarak da: İhracatçıları zorluyorsunuz, kurda boğuyorsunuz, kur garantili mevduatla bir de şapkadan tavşan çıkarıyorsunuz. Bakın, bunu ben size söylüyorum, yapmayın.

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

2019'un ilk gününde Mecliste bir kez daha [PARTİ] iktidarının, ülkemizin genel ekonomik duruşuna ve yurttaşlarımızın mağdur edildiği konulara değinmek istiyorum. Değerli arkadaşlarım, yılın ilk günü için bütün vatandaşlarımız birbirlerine iyi dilekler gönderiyorlardı. Hükûmet de "Yılbaşınız kutlu olsun, sağlıklı, mutlu ve huzurlu geçsin." diyerek bizlere iyi dilekler gönderdi ama vatandaşlar nezdinde bu iyi dilekler sanki başka bir dünyadan geliyormuş gibi algılanmıştı çünkü insanlar krizden rahatsız olmuş, ülkeye büyük sıkıntılar gelmiş gibi düşünmüşlerdi. Bu nedenle de yılbaşı mesajlarını okuduklarında biraz da "Peki ya, gerçekten de kriz var mıdır?" diye düşünüyorlardı. Bu yüzden, yılın ilk günü, vatandaşlar için hayati önem taşıyan enerji, benzin, LPG, elektrik, su ve doğalgaz gibi konularda zammın olduğu ortaya çıktıktan sonra vatandaşlarımız hem hükûmetten, hem de Meclisten yardım bekliyorlardı.

### Y

Sayın Başkanım, rakibimin "yılın ilk gününde şok zamlarla karşılanma" vurgusu, aslında krizin derinliklerinin sadece görünür kısmını gösteren bir yüzey okumasıdır. Kriz, bu ani fiyat artışlarından ibaret değil; uzun süredir erimiş bütçe disiplini, aşırı borçlanma politikaları ve üretimde yaşanan tıkanıklıkların doğal bir sonuçtur. Bu ekonomik acı, vatandaşa yöneltilmiş bir saldırıdan ziyade, yıllarca sürdürülen makroekonomik dengesizliklerin birikimlerinden kaynaklanan kaçınılmaz bir tedbirdir. Dolayısıyla çözüm, geçici panik yatıştırıcıları yerine, istikrar odaklı bir maliye politikası ve stratejik üretim planlamasıyla mümkündür. Biz, bu zorlu süreci aşmak için felsefi değil, somut ve disiplinli ekonomi yönetimi talep ediyoruz.

**Ratings** (X, Y or =):

- Fluency: X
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

Genel Başkanım, sizin "sıfırla" dediğiniz, öbür türlü bu ülkeyi yönetemeyeceğinizi gösteren her türlü çarpık yapıyı sıfırladınız. Bakın, General Binali Yıldırım'la da konuşuyoruz bugün, "Yeter artık, bu işten vazgeçin, orada da bir haksızlık var." diyorlar. Ben de şunu diyorum: "Bu işi kendiniz yapın, benden bir şey istemeyin." diyorsunuz, bu doğru değil çünkü siz bütün Türkiye'de ne kadar para varsa onu bölüşmek istiyorsunuz. Siz "Sıfırla." dediniz ama siz başka yerde yeni bir şeyler üretip başka yerlere dağıtmak istiyorsunuz. Örneğin, bir montaj yeri var. Oraya gittiniz, montajın oğluyla konuşuyorsunuz, "Buradan kaç para alıyorsunuz?" diye soruyorsunuz. Oğul, "Bundan 10 milyon alıyorum." diyor, "Peki, buradan kaç para alıyorsunuz?" diye tekrar soruyorsunuz, "20 milyon." diyor.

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

Bugün, KPSS'ye giren 10 binlerce gençimizden biri, Türkiye Cumhuriyeti'nin en yüksek puanıyla derecesi olan bir gençimiz, KPSS puanıyla öğretmen olamadı, istediği mesleğe giremedi. Aynı zamanda, Türkiye'deki doğal gazı olmayan milyonlarca vatandaşımızdan birisi, yine aynı şekilde, "Eskimo" diye adlandırılan doğal gaz yokluğu nedeniyle hayatını kaybetmek üzere. Bu genç, o garip vatandaşın yanında ne kadar mağdur olduğunu görmüyor mu? Bakınız, bu, bizim yaşadığımız mağduriyetlerden değildir, bu bir başka mağduriyettir. Biz, iktidar olduğumuz on dokuz yıldır asla kendimizi mağdur etmedik, hep mağdurlara yardım ettik. Bir yıl önce, İstanbul'un Kartal ilçesinde, elektriksizlik nedeniyle iki kardeşimiz intihar etti.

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

Değerli milletvekilleri, ben şunu söyleyeyim: Bir defa, FETÖ'nün yandaşlarına, onların sözcülerine, onların ağzıyla söylendiğini düşünenlere dikkat etsinler. Değerli arkadaşlarım, biz de burada çok iyi biliyoruz ki FETÖ'yle ilgili yapılan her şeyi -bunların ne kadar gerçek olduğunu sizlerle paylaşmak istemiyorum- aslında Türkiye'de herkes biliyor ama özellikle iktidar partisinin yandaşlarının da bildiği bir gerçektir. Bununla ilgili zaten şu anda hiçbir tartışma konusu olmadığını da belirtmek isterim. Oysaki, bu konuda bizim yaptığımız açıklamalar, o konuda ortaya koyduğumuz bilgiler, yaptığımız çalışmalara baktığınızda bunları bir kumpas olarak algılamanız mümkün değildir. Biz bunun gerçekten yalan olduğunu, kumpas olduğu gibi bir durum olmadığını hepimiz biliyoruz.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: X
- Overall: Y

---

## Pair 09 · Enerji

**Opponent's speech:**

> Ve yine aynı sıralarda, yine buralarda yer alacaksınız. Değerli arkadaşlar, kanun teklifimizle… Dünya ticaretinin farklı boyut kazandığı, lojistik ve taşımacılığın her geçen gün öneminin arttığını görmekteyiz. Bu hızlı değişim sürecinde oluşan fırsatları değerlendirme kabiliyeti olan ülkeler gelecek yıllarda dünya ticaretinde söz sahibi olacaktır. Bu amaç doğrultusunda özelleştirme kapsamında olan liman işletmelerimizin işletme yatırımlarının hızlı değişen ve büyüyen dünya ticareti karşısında kapasite artışının sağlanması ve bu ticaret genişliğine hazır olması gerekmektedir.

### X

İstanbul'da dünyanın dört bir yanından gelen milyonlarca insanı ağırlamakta olan İstanbul Havalimanı'nın açılışından sonra, Türkiye'yi daha da dünyaya açacak olan ikinci büyük proje İstanbul Limanıdır. İstanbul Limanı, İstanbul'un en önemli ulaşım noktalarından biridir. Ancak şu anda, özelleştirilen İstanbul Limanı'nın mevcut durumu ve planlanan yenileme çalışmaları hakkında çok az bilgiye sahibiz. 2013 yılı Ocak ayında [PARTİ] iktidarı tarafından Özelleştirme İdaresi Başkanlığına devredilen İstanbul Limanı'nın işletmesi de özelleştirilmiştir. Şimdi, değerli arkadaşlar, burada, özellikle Meclis Genel Kurulunda bu işi yürütenlerin kimler olduğuyla ilgili bilgilendirmeleri beklemekteyiz. Çünkü, İstanbul'daki limanların işletmecisi, istihdam edilen personelin sayısı itibarıyla 6 bin civarındadır.

### Y

Sayın Başkan, rakibin "hızlı değişime uyum sağlamak için limanların özelleştirilerek büyütüleceği" argümanı, küresel krizler karşısında stratejik bağımsızlığımızı riske atan tehlikeli bir yanılgıdır; çünkü özel sektörün kâr odaklı yapısı, enerji güvenliği gibi ulusal önceliklerde uzun vadeli planlama yerine kısa vadeli getiriye odaklanarak kritik altyapı yatırımlarını ihmal etmektedir. Limanlarımız, sadece yük taşımakla kalmaz, aynı zamanda stratejik enerji depolama ve dağıtım noktalarıdır; bu hassas mekanizmaların devlete ait olmaması, enerji arz-zarar dengesindeki denetimi zayıflatarak ülkeyi dış kaynaklara bağımlı hale getirir. Dolayısıyla, hızı ve esneklik adına özelleştirmenin yolu, gelecekte enerji güvenliğini tehdit eden bir yolculuktur ve biz bu riski göze almaya çalışmayacağız. Yerini doldurmak isteyenlere, özelleştirme yerine devletin tam güvencesindeki kamu yatırımlarıyla daha sürdürülebilir ve ulusal çıkarları koruyan modeller öneriyoruz.

**Ratings** (X, Y or =):

- Fluency: X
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

Bakın, şu anda iktidarın 5'li çetesinin üzerinde çok güzel bir film çekiliyor. O filmin adı da "Katar". Bu filmin senaryosunu da ben yazmışım. Şimdi, biz, [PARTİ] olarak, her zaman vicdanla hareket ederiz. Vicdanımız var. Bizi bu ülkenin insanları vicdanlarıyla tutuyorlar. Onun için, şimdi, bu, 10 tane iktidarı deviren insanlar, bugün, bu adamla, Fuat Erol ile Katar'ın arası açıldı, onunla anlaşmalar yapıldı, böyle bir şey yok. Yani burada, bizim iktidarımızda, iktidarlarımızda yapılan hiçbir şeyde bu kadar haksızlık yoktur. Bir başka örnek vereyim size. Biz, burada, bir işadamının -beni dinleyin- 23 yıl boyunca, 49 yıllık bir sözleşme imzalamış.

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

Değerli arkadaşlar, asgari ücret 4 bin 253 liraya çıkarıldı, bunun yüzde 76'ı zam anlamına geliyor. Emeklilerin maaşlarına yüzde 22 zam yapıldı, bunun yüzde 86'ı zammı ifade ediyor. Şu anda Türkiye'de yüzde 10 büyüme var, 2021 yılının ortalarına kadar yüzde 11 büyüme hedefleniyor. Asgari ücretliler, emekliler, işsizler, öğrenciler hepimizin yüzünü güldürecek böyle güzel gelişmeler yaşayacağız inşallah. Bunların hepsini de iktidarımız döneminde başarıyla gerçekleştirdik. Bu konuda kendimize güvenelim, bu konularda kendimizi olumlu değerlendirip karşı tarafa da saygıyla yaklaşalım lütfen.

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

Milyonlarca insanın geçim sıkıntısı yaşadığı bugünlerde ülkemizde memur zammından işçi zammına, emekli maaşlarından sosyal yardımlara kadar milyonlarca kişinin derdi var. Enflasyonla mücadele adı altında çalışanlara maaş zammı yapılmıyor. "Enflasyonun üzerinde" diye çalışanların ücretlerini düşürmeye çalışılıyor. Emeklilerimiz, 65 yaş üstü vatandaşlarımız aylıklarının yüzde 78'i tahrip edilmiş durumda. Maaşlarının yarıya yakın kısmını ödemek zorunda kalan esnafımız, sanayicimiz ve çiftçimiz borç batağına saplanmış durumda. Yoksulluk sınırı 2019 yılına doğru 1.093 liraya çıkacak. İktidarınız, "Daha iyi günler gelecek." diyerek bu çılgınca ekonomik politikalarından vazgeçmiyor. Ülkede çalışan genç sayısı ise son on iki ayda yaklaşık 1 milyon kişi artmış durumda. İşsizlik bu ülkeye ve insanımıza çok büyük bir zarar veriyor.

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

Bir kez daha vatanın ve milletin birliğinin yüce değerini hatırlamamız gereken bir gün. Bugün, Adana'nın düşman işgali altındaki o acı günlerinin üzerinden tam yüz yıl geçti. 5 Ocak 1922'de Adana'da kurtuluş mücadelesine katılan bütün torunlarımız, çocuklarımız, gençlerimizin hepsi orada var. Bugün onların ruhlarına saygıyla baş eğiyoruz. Şehitlerin, gazilerin ailelerine de daimâ rahmet diliyoruz. Bu ülkenin geleceğini, milletini, vatanını düşünen bütün insanlara şükranlarımı sunuyorum. Türkiye Cumhuriyeti'ni kurduktan sonra, 1925 yılında Adana il merkezi statüsüne kavuştu. Adana, yaklaşık 3 milyon nüfusuyla Türkiye'nin 6'ncı büyük kentidir. Türkiye'nin en önemli tarım, hayvancılık, tekstil ve sanayi merkezlerinden biridir. Tarım ürünleri, hayvan besleme, deri ve ipek elbiselerinin imalatında ön plana çıkmaktadır.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: X
- Reasoning: X
- Less repetition: X
- Overall: X

---

## Pair 14 · Makro Ekonomi

**Opponent's speech:**

> Plan ve Bütçe Komisyonumuzda görüşülerek kabul edilen ve bugün Genel Kurulda görüştüğümüz Bireysel Emeklilik Tasarruf ve Yatırım Sistemi Kanun Teklifi, her kesimden milyonlarca vatandaşımızı yakından ilgilendirmektedir. Bu kanun teklifi, memur ve emekli aylıklarına yapılacak ek zamdan Türk lirası finansal araçlara, kademeli doğal gaz satışından bireysel emeklilik sistemine varıncaya kadar pek çok düzenlemeyi içermektedir. Bireysel Emeklilik Kanunu'nda yapılacak değişiklikle vatandaşlarımız sistemden ayrılmadan kısmen ödeme alabileceklerdir. Hâlen yüzde 25 olan devlet katkısı oranı yüzde 30'a yükselirken 45 yaş üstü katılımcılar da talep etmeleri hâlinde otomatik katılım sistemine dâhil olacaklardır. Yapacağımız yasal düzenlemeyle, vatandaşlarımızın mevduat hesaplarının getirileri kur artışlarına karşı desteklenirken emeklilerimizin aylık asgari ödeme tutarı 2.500 liraya yükseltilerek bu rakam altında aylık alan emeklilerimiz olmayacaktır.

### X

Değerli arkadaşlarım, Plan ve Bütçe Komisyonu gündeminden çıkarılan ve bugün görüşmeye alınmış olan kanun teklifinde, özellikle 45 yaş üzerinde çalışan emeklilerimizi ve memurlarımızı ilgilendiren maddeler yer alıyor. Değerli arkadaşlarım, bu maddeyle emeklilerin 1999 öncesi aldıkları emekli maaşları artırılmakta ancak 6.800 lira civarındaki asgari emekli maaşı 5.250 liraya indirilmektedir. Ayrıca, bu maddede, vatandaştan alınan gelir vergisi ile primlerin de bireysel emekliliğe aktarılması öngörülmektedir. Vatandaşımız hem emekli maaşının azaltıldığı hem de kendi maaşlarından daha fazla para kesilerek bireysel emeklilikte hazineye aktarılacağı için mağdur edilmektedir. Bunun yanında, bu kanunda yapılan düzenlemeler sonucunda, vatandaşlarımızın banka hesaplarında bulunan paranın faiz getirisinin kur artışına bağlı olarak artması beklenmektedir.

### Y

Sayın Başkanım, rakip beyanın "memurlara ve emeklilere ek zammın" yanı sıra "vatandaşların mevduat getirisinin kur artışına karşı korunması" şeklindeki ikna edici anlatımı, aslında makroekonomik istikrarsızlığı ve yüksek enflasyon riskini göz ardı eden tehlikeli bir basitleştirmedir. Gerçekten de şu anki ekonomik tabloda, devlet katkısının %30'a çıkarılması ve otomatik katılım uygulamasının yaygınlaştırılması, makro para politikasını bozarak enflasyonu daha da tetikleyecek ve tasarruf fonlarını aşırı derecede şişirecektir. Bu tür teşvikler, düşük faizli dönemlerde bile reel getiriyi sıfıra indiren kur baskısını artırırken, 45 yaş üstü grup için otomatik katılım zorlaması, emekliliğe hazırlanan vatandaşları kendi geleceğinden mahrum edecek acımasız bir müdahaledir. Dolayısıyla, bu teklifin yaratacağı likidite artışı ve bütçe açığı riskleri nedeniyle, mevcut sistemi sabit tutup sadece gelir dağılımında sosyal güvenlik payını korumayı hedefleyen alternatif bir yol izlememiz elzemdir.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 15 · Uluslararası Ticaret

**Opponent's speech:**

> Teşekkür ederim [KİŞİ] Tamamlıyorum. Dolayısıyla bu anlamda ortaya koymuş olduğunuz düşünceler de kendi kendisiyle çelişki içerisindedir. Ve şunu dile getirmek isterim ki: Bakın, Türkiye Cumhuriyeti devleti terörle mücadele etmektedir. Teröre karşı hiçbir şekilde müsamahasız, en üst şekilde mücadele etmektedir. Türkiye'nin terörle mücadelesinde ve teröre karşı verdiği şehitlerinde sesi çıkmayanlar, uluslararası terör örgütlerine karşı hiçbir şekilde geri durmaksızın bu aziz milletin evlatları mücadele ederken gelip milletin kürsüsünden bununla alakalı tek kelimeyi ortaya koyamazken bizden hesap sorma hakkına sahip değildirler, bunu reddediyorum çünkü Türkiye Cumhuriyeti uluslararası anlamda terör örgütü olarak nitelendirilmiş bütün terör örgütlerine karşı mücadele etmektedir.

### X

Saygıdeğer milletvekilleri, değerli arkadaşlarım, ben son sözümü söylemek istiyorum. Şimdi, Türkiye'de "FETÖ" denilen, "PKK" denilen bir terör örgütünün mensubu olduğu Hükûmetin, Cumhurbaşkanı ve Cumhurbaşkanının -ben size söylüyorum- sesini çıkarmadığı, kimseyi suçlamadığı, kimseyi cezalandırmadığı, kimseyi yargılamadığı, FETÖ'cülerin terör örgütünü örgütleyecek olan kişileri bile bu kürsüden konuşamadığı, FETÖ'cüleri yargılayacak mahkeme başkanı bile bulunmadığı bir ortamda, sizler FETÖ'cülerle ilgili sözler söylediğiniz zaman bu Kürsünün sahibi ve kurucusu olan Cumhurbaşkanınız, milletimizin gözü önünde utanma ihtiyacı duyuyorsunuz. Bu, benim için kabul edilebilir bir durum değildir. Ben bunu söylüyorum. Sizler bugün bu kürsüde "PKK", "PKK'yla mücadele ediyoruz." diyorsunuz.

### Y

Sayın Başkan ve değerli milletvekilleri, rakibimizin "terörle müsamahasız mücadele" ifadesinin, uluslararası ticaret konusundaki kurgusuyla birbiriyle tutarsız olduğu açıktır; çünkü dış ticareti sürdürülebilir kılmak için terör örgütlerinin de kabul edildiği çok taraflı pazarlık masaları, esasen söz konusu terör örgütleriyle diplomatik diyalog kurmayı gerektirir. Bu diyalog, terörü desteklemek değil, ancak terörün siyasi etkisini kırıp güvenli bir ortamda ticari işbirliği yapabilmemizi sağlayan stratejik bir zordur. Biz, terörle mücadelede şehit verdiğimiz aziz vatandaşlarımızı asla unutmuyoruz, fakat ekonomik kalkınma ve istihdam yaratmak adına bazen acı ama gerekli olan bu pragmatizm adı altında karşılıklı güven inşa etmek zorundayız. Rakibimiz, güvenlik risklerini görmezden gelerek sadece ideolojik tutarlılığına odaklanarak, milletimize potansiyel kayıplar getirecek katı bir yaklaşım önermemektedir. Bu nedenle, terörle mücadele ile ticaret arasındaki dengeyi korumak adına, esnek ve sonuç odaklı bir dış politika benimsemeyi savunmaya devam edeceğiz.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 16 · Makro Ekonomi

**Opponent's speech:**

> Benim için mahzuru yok. Detayları Cumhurbaşkanımız [KİŞİ] tarafından kamuoyuyla paylaşılan Türkiye Ekonomi Modeli, yatırım, üretim, istihdam ve ihracatın artırılmasına dayanıyor. Türkiye, küresel çapta üretim ve tedarik merkezi olma potansiyelini öne çıkarmayı; ülkemizin lojistik altyapısından, üretim kapasitesinden, ihracat ve doğrudan yabancı yatırım çekme kabiliyetinden yararlanmayı hedeflemektedir. Amaçlanan bu hedeflere ulaşmak için öncelikli olarak makroekonomik istikrarı sağlayacak yüksek katma değerli yatırımların teşvik edilip üretimin, ihracatın ve istihdamın artırılması gerekiyor. Bu suretle, cari açık sorununun kalıcı olarak çözülmesi, orta gelir tuzağından uzaklaşılması, küresel değer zincirlerinde üst sıralara çıkarılması mümkün olabilecektir.

### X

Sayın Başkan, rakibimizin "yükselen yıldız" söylemi, gerçekçi olmayan makroekonomik varsayımlara dayalı hayalperestlikten ibarettir; mevcut aşırı genişleyici para politikası ve yüksek faiz maliyetleri, dış borç servisiyle boğuşan ekonomiye bu kadar agresif bir sermaye girişi getirmeden önce temel istikrarsızlığı gidermemiz şarttır. Önerilen modelde ihmal edilen yapısal reformlar ve esnek kur politikası olmadan, sözünü ettiği "yüksek katma değerli yatırımları" çekmek imkansızdır; çünkü mevcut döviz kısıtlılığı ve sanayi ham madde darboğazı, global tedarik zinciri yerine sadece ithalat bağımlılığını derinleştirir. Küresel ölçekte rekabet edebilmek için önce iç piyasanın tüketim gücünü canlandırıp enflasyonu kontrol altında tutmalıyız; aksi takdirde, düşük ücretli ve vergiden kaçınan yatırımcılarla dolu bir pazar, orta gelir tuzağından çıkış için değil, daha da gerileme yolunda ilerler. Bu nedenle, önceki dönemdeki yanlışların yarattığı makroekonomik şoklardan tamamen temizlenmeden, bahsedilen büyüme hikayesinin masrafının halka devredilmesini reddediyoruz.

### Y

Türkiye'de bugün başlatılan ve önümüzdeki onlarca yıl içerisinde de devam edecek olan ekonomik reform sürecinin temelinde, Cumhurbaşkanımızın açıkladığı "Türkiye Ekonomisi"nde var olan yanlışların düzeltilmesine yönelik reformlar bulunmaktadır. Dolayısıyla, ekonomideki tüm sorunların köküne inmek, Türkiye'nin bugün karşılaştığı ekonomik sıkıntılarla ilgili çözüm üretmek istiyorsanız Türkiye Ekonomisi'ndeki değişime baktığınızda Türkiye'nin ekonomik sorunlarının çözümünü bulacaksınız. Bu nedenle, bu Türkiye modeliyle ilgili yapılan eleştirileri dikkate almamakta hiç mahzurum yoktur. Özellikle, Türkiye'nin yaşadığı ekonomik sıkıntıların çözümünde önemli bir konuma sahip olan cari açığın nasıl giderileceği hususu üzerinde durulmalıdır. Cari açığın giderilmesinde, önceki dönemde olduğu gibi dışa bağımlılık politikasıyla çözüm aranmamalıdır. Bunun yerine, cari açığın giderilmesi için üretime, ihracata ve istihdama yönelerek bu sorun da çözülmelidir.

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

Biliyorsunuz, geçen hafta sonu da Suriye'deki Barış Pınarı Harekâtı'nda üç askerimizin şehit olmasıyla ilgili bir açıklama yapmıştım. Bugün tekrar yine bu konuyla ilgili bir gelişme var. Üç askerimiz şehit oldu ama ben burada yine aynı şekilde "Bu aracı kim vurdu?" sorusuyla başlayarak yine benzer açıklamaları yapacağım. Artık bu kadar öne çıkmış olmanın verdiği bir gurur hissiyle oradan gelen her şeyi takip ediyoruz. Askerimizin karşılaştığı zorluklara hep birlikte ortak oluyoruz. Biz bunu "Aman ne güzel, böyle olsa iyi olur." diye düşünmeyelim. Bu konuda açık bir şekilde söyleyebilirim ki, bu tür olaylarda hep birlikte duruyoruz. Herkesin gözü kulağı orada, herkes bir şekilde bu askerlerin yanında. Sizler de buraya gelip söyleyin ki bu askerlerimizin karşı karşıya kaldığı tehlike gerçekten ortadan kalkmış olsun.

### Y

Saygıdeğer Başkanım, rakibimizin Barış Pınarı Harekâtı'ndaki şehitlerimiz için duyduğu derin üzüntüyü ve kahraman askerlerimize başsağlığı dileğini samimiyetle paylaşıyor, ancak bu menfur saldırının sorumluluğunu devlete yükleyen tezini kabul etmemektedir. Terör örgütünün, kendisine karşı koyulamayacağını düşünenlerin tercih ettiği "cesaret edememek" stratejisi gerçekte, bizim devletimizin teröre karşı gösterdiği baskıcı ve kararlı direnişin doğal bir tepkisidir; bu durum zayıflık değil, asıl suçlunun terörist olduğunu kanıtlar niteliktedir. Dolayısıyla, böyle bir saldırının arkasındaki asıl niyetin emperyalist işbirliği değil, terör örgütünün varlığını sürdürebilmek için kullandığı vahşice basılan siyasi bir damgalama çabası olduğuna inanıyoruz. Millet olarak biz, bu kahramanların fedakarlığını hiçbir siyasi hesapla hafife almaz, aksine onlara sunulan hizmetin en büyük güvencesi olan devletimizin otoritesini daha da güçlendireceğiz.

**Ratings** (X, Y or =):

- Fluency: X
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

Değerli arkadaşlar, bugün burada konuşmamızın konusu "Katar." diyerek başlıyor ama aslında konumuz "Türkiye'nin dış politikası." Türkiye'nin dış politikasının ne olduğuyla ilgili tartışma yürütüyoruz. Değerli arkadaşlar, ben de bir önceki konuşmacı gibi yabancı sermayeyle ilgili herhangi bir sorun olmadığını düşünmüyorum. Yabancı sermayeyi ülkeye getirmenin her zaman iyilik olduğu bir şey değildir. Bunları dikkate alarak, özellikle şu anda, son on yedi ay içinde [PARTİ] iktidarı döneminde Katar'la yapılan iş birliklerini konuşmak istiyorum. Bizim için önemli olan Türkiye'ye ne kazandırıyor? Türkiye'nin menfaatleri göz önünde bulunduruluyor mu yoksa tam tersine, sadece Katar'ın çıkarları mı esas alınmaktadır?

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: X
- Reasoning: X
- Less repetition: X
- Overall: X

---

## Pair 19 · Ulaşım

**Opponent's speech:**

> Önceki Ulaştırma Bakanı [KİŞİ] bazı şeyleri söylüyor ama yanlış söylüyor. Kesinlikle de yanlış söylediği şuradan belli: Bakın, bir kere "Ceza ödemez." diyor. Sayın [KİŞİ] Bey, ilk önce yap-işlet-devret modeliyle Osmangazi, Yavuz Sultan Selim veya Kuzey Marmara Yolu'ndan geçenlere, HGS'nin okumaması sebebiyle herhangi bir bildirim yapılmamakta ve de 4+1, 5 kat ceza kesilmektedir. Siz diyorsunuz ki: "Ceza alınmamaktadır." Kesinlikle ceza alınıyor.

### X

Değerli arkadaşlar, Türkiye'nin ulaşımında gerçekten büyük sorunlar var, bunları hep birlikte çözmek durumundayız. Bunlardan biri de HGS'nin çalışmadığı yerler. Şimdi, HGS'nin çalışmadığı yerlerde vatandaşlarımız ceza ödemiyor çünkü biz bunu, yap-işlet-devret modelinde yaptığımız için kendimize yükledik. Örneğin, Yavuz Sultan Selim Köprüsünden geçerken HGS'nizin çalışmadığını düşününce ne oluyor? Hiçbir şey olmuyor yani, bu işi yapan firma HGS'den para almayı kabul etmiyor; ceza da biz vermiyoruz, siz vermeyecekmişsiniz. Yine, Osmangazi Köprüsünün geçiş ücretlerini düşürdüğümüz zaman da aynı şekilde, firmalarla yaptığı anlaşmanın süresi bitmeden daha düşük ücret almak istemiyorlar.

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

Değerli arkadaşlar, Türkiye'nin dört bir yanından gelen kamyoncuların kamyonlarının durdurulup malları el konuluyor, kamyoncular tutuklanıyor. Bu durumun sebebi nedir? Sorunun kaynağı ne? Kamyonların sürücülerinin SRC belgeleri var, ondan kaynaklı bir sorun yok. Kamyonların sürücülerinin SRC belgesini kontrol etmek için kamyonların muayenesi yapılıyor. Muayene yapılmıyor diye kamyonları durdurup malları el koyuyorlar. Bu da bir suç teşkil ediyor. Öte yandan, kamyonlara K belgesi şartı uygulanıyor. Oysa K belgesi 2017 yılında kaldırılmıştı, sonradan tekrar getirilmişti. İki ay önce 8 bin TL olan ücret 23 bin TL'ye çıkarıldı. Kamyoncular bu süreçte işsiz kaldılar, kamyonlarına el konuldu. Değerli arkadaşlar, ben bir gün önce Ankara'daki bir otogar önünde 6 yaşındaki bir çocuğun ölümüne şahit oldum.

### Y

Sayın Başkan ve değerli milletvekilleri, rakip arkadaşımız mevcut K belgesi ücretindeki artışa dikkati çekerek emeğin değerini vurguladı, ancak bu durumun asıl kaynağı olan makroekonomik istikrarsızlığı gözden kaçırdı. Yüksek döviz kurları, enerji fiyatlarındaki dalgalanmalar ve faiz oranlarındaki artışların yarattığı maliyet baskısı, sadece taşımacılık sektöründe değil, tüm ticaret zincirinde aynı oranda hissediliyor ve bu da vergi yükünün yanı sıra doğrudan maliyetleri patlatarak K bedeline yansıyacak kadar fiyatları şişirmiştir. Dolayısıyla çözüm tek başına belge ücretlerini dondurmak veya düşürmek değil, underlying'inizi (temel nedenini) çözen sağlam bir makroekonomik politika ile reel maliyetleri stabilize etmektir. Böylece sadece kamyoncular değil, tüm üretim ve tüketim kademeleri makroekonomik şoklardan korunmuş olur. Biz, sektöre kalıcı destek sunmak için yapısal reformlar ve enflasyonla mücadelede somut adımlar atmayı tercih ediyoruz.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 21 · Yurtiçi Ticaret

**Opponent's speech:**

> [PARTİ], ticari sır kapsamına giren konularda dahi akıl almaz oyunlar oynamaya çalışıyor. Şunu iyi bilmeliler ki: Her şey mevzuatlar çerçevesinde yapılmaktadır. Ziraat Bankasını boşa karalamayın; Ziraat Bankamız daima çiftçimizin ve üreticimizin yanındadır. Ziraat Bankasının tarım sektörüne kullandırdığı krediler 2021 yılı sonu itibarıyla 109 milyar TL'yi aşmıştır. Kredilerden yararlanan üreticilerimizin sayısı ise yaklaşık 730 bindir.

### X

Tarım sektörünün sorunları çoktur ama bunlardan biri de bankaların kredi vermeyip çiftçiyi borcunun altında ezmesidir. Çiftçilerimiz artık yeter, bir daha onlara para bulmaya çalışmayın çünkü çiftçi artık bu ülkenin can damarıdır. Tarımda kullanılan tohumların yüzde 68'i ithal edilirken zehirli gübreler de yüzde 70 oranında ithal edilmektedir. Ülkemiz tarım alanında 4 milyar dolar dış borçla karşı karşıyadır. Bu durumun çözümü için bir an önce devletin tarıma yönelik politikaları değişmelidir. Çiftçilerimize destek olacak bir politika geliştirmeliyiz. Ayrıca, tarım kredileri konusunda da bazı düzenlemeler yapılmalıdır. Ziraat Bankası ve diğer bankalar çiftçinin yanında olmalı, krediye ihtiyacı olan çiftçilere uygun koşullarla kredi vermelidir. Son günlerde Ziraat Bankası, çiftçilerin tarlada çalışırken çektiği zehirli ilaçlarla ilgili olarak ticari sırlar kapsamında söz konusu ürünlerin isimlerini açıklamamıştır.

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

Ülkemizde çiftçilerimiz için birçok kamu kurumunun görev alanı var. Bunlardan biri de ülkemizin ilk modern bankası olarak 1863 yılında kurulmuş olan Ziraat Bankasıdır. Ülkemizin kalkınmasında önemli rol oynayan bu bankanın temel işlevi çiftçiye hizmet vermektir. Ülkemizdeki çiftçilerin sorunlarına çözüm üreterek onları destekleyip gelecekte daha da gelişmiş hâle getirmek zorundayız. Ancak maalesef durum böyle değil. Ziraat Bankası ne yazık ki tarım dışındaki sektörlerde de kredi kullanımına izin veren bir yapıya dönüştürüldü. 2020 yılı sonunda Ziraat Bankası tarafından diğer sektörlerdeki şirketlere verilen kurumsal krediler yüzde 241 oranında artış gösterirken vadesi geçen krediler yüzde 1.933'e ulaşmıştır. Bu tabloya baktığımızda, Ziraat Bankasının asıl amacının çiftçiyi finanse etmek olmadığını açıkça görmekteyiz.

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

Şimdi, burada yaptığınız bu düzenlemeyle ne oluyor? Şu anda bir yandan, bir taraftan [KİŞİ] diyor ki: "Enflasyonda yapılan düzeltme 2023'te olacak." Bir yandan da, bir başka düzenlemenizle de "Bundan önceki yıllarda kâr ettiysen vergisini ödeyeceksiniz." diyorsunuz ama "Zarar ettiysen, zararınızın tamamını hesaba yazmayacaksınız." diyor, yani siz de aslında bu konuda bir şey yapmadınız. Yine, bir başka düzenlemenizle de şunu yapıyorsunuz: "Eğer bir şirketin 2021'de döviz borcu varsa ya da döviz parası varsa ve o parayı Türkiye'ye dönmek zorunda kalacaksa, 1 Kasım 2021 ile 31 Aralık 2021 arasında o kârı kurumlar vergisinden muaf tutacağız." diyor. Oysaki Türkiye'de dolar 8 bin lira seviyelerindeyken, bugün 6 bin lirada ve bu para zaten değerini kaybetmiş durumda. Siz bu parayı bir yerde kalmış gibi görüp vergiden muaf tutuyorsunuz ama gerçekten değerini kaybetmiş, bir şey olmamış gibi görüyorsunuz.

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

Çiftçinin borcu 16 milyar doların üzerindedir. Gerekli olan, çiftçinin bu borcunun hemen ödenmesidir, bunun için de çiftçiye elektrik faturasının hemen kesilmemesi gerekiyor. Aksi takdirde çiftçinin borcu artarak devam edecektir. Eğer çiftçinin borcu ödenmez ise yine çiftçi üretimi bırakacaktır. Çiftçimizin borcunun ödenmemesi nedeniyle çiftçimizin zarar göreceğini düşünmeyelim. Bizim için önemli olan çiftçimizi korumaktır. Ayrıca, çiftçilerin tarla sulamasında kullandıkları suyun tamamı tarlaya gitmiyor. Tarlalarda kullanılan suyun tamamı toprağa emilmek yerine havaya uçuyor; yani verimsizliği engellemek gerekiyor. Aynı zamanda çiftçimizle ilgili başka sorunlar var. Çiftçimize verdiğimiz destekler 2002 yılında yüzde 90, 2013 yılında yüzde 72'ye düşmüş durumda.

### Y

Sayın Başkan, rakibin "enerji fiyatlarının üretimi yok eden" iddiası, enerji sektöründe yapılan yıllarca süren büyük yatırımları ve son dönemde sağlanan rekor seviyedeki teşvik paketlerini hiçe sayan basit bir algıdır; çünkü bu destekler sayesinde Türkiye, son üç yılda tarım sektörüne binlerce megavatlık yenilenebilir enerji kapasitesi kazandırdı. Rakibin belirttiği illerdeki çiftçiler, devletimizin elektrik faturalarındaki %80'lik kısmı kendine vergi olarak ödediği için aslında en düşük maliyetle enerji tüketen kesimdir ve üretimlerini sürdürmek üzeredir. Tarla sulama elektriğinin 25 kuruştan değil, piyasa koşullarında makul oranlarda belirlendiğini gösteren veriler mevcuttur ve bu düzenleme sayesinde binlerce işletme kapalı değil, tam istihdamla çalışmaktadır. Enerjiye erişimin sağlanmasıyla birlikte inşaat projelerinde ciddi ivme kazanmışken, rakibin "tek adam rejimi" ve "garip gureba" gibi kişisel saldırılar, somut başarılarımızı görmezden gelinen duygusal bir tepkidir. Ülkemiz, enerji bağımsızlığı yolunda attığı her adım ile hem tarımı canlandırmakta hem de enflasyonu düşürmekte olup, siyasi söylemler değil, somut veriye dayalı politikalara güvenerek ilerlemeliyiz.

**Ratings** (X, Y or =):

- Fluency: X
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

Bu maddeyle ilgili bazı düşüncelerimi paylaşmak istiyorum. Birincisi, bu maddeyi okuduğumda ve dikkatlice incelediğimde, burada uzman öğretmenlik, başöğretmenlik eğitim programının nasıl olacağı, bu unvanlara sahip olmak isteyenlerin neler yapmaları gerektiği, bunu yapmak isterse hangi şartlarda ne tür bir muafiyete tabi olacakları, bunların hepsinin bu metinde yer almadığını görüyorum. Ayrıca, yazılı sınava girecek olanların kimler olduğunu da belirtmiyor. Oysa, bu madde kamu çalışanlarını ilgilendiren bir madde. Kamu çalışanlarının hak ve yükümlülükleri kanunla belirlenmeli. İkinci olarak, bu maddeye baktığımızda "Aday öğretmen yetiştirme programı"ndan bahsediyor ama bunun nasıl oluşacağı, aday öğretmenlik süresince nelerin gerçekleşeceği, bu süreçte nasıl değerlendirileceği, bu değerlendirme için kurulacak komisyonun nasıl oluşturulacağı, o kuruluşa kimlerin üye olarak gidebileceği… Bunların hiçbiri bu metnin içinde yer almıyor. Bunlar, kanunla düzenlenmek zorunda olan konular.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: X
- Reasoning: X
- Less repetition: X
- Overall: X

---

## Pair 26 · Makro Ekonomi

**Opponent's speech:**

> Ya, sizin bu kadar çok faiz sever olduğunuzu bilmiyorduk. Hani vaktiyle çok söylenirdi ya "Faiz sevici bir iktidarımız var, Hükûmetimiz var." Sadece devletin borçlanma faizleri değil, bir bakıyoruz, vatandaşın en doğal ihtiyacını karşılamak için aldığı kredilerdeki faizleri bile fırlattılar. Bakın, ihtiyaç kredisi faizi yüzde 23'ten 29'a çıktı. Kredili mevduat faizi yüzde 24'ten yüzde 26'ya çıktı yani bu Hükûmetin politikalarıyla çıktı.

### X

Evet, Türkiye'de bir faiz krizi söz konusu değil. Bu faiz krizi sadece yabancı bankaların faizi, dış borçların faizi, devletlerin faizi, Türkiye'nin kendi borcunun faizi. Vatandaşın kredi alıp hayatını sürdürdüğü, evini yaptırdığı, işine girmeye çalıştığı, çocuklarını okutacağı, eğitim aldığı kredi faizlerinde bir yükseliş söz konusu değil. Bu konuda, özellikle [PARTİ] olarak sürekli gündeme getirdiğimiz ve Bakanlık tarafından da takip edilen ve gerekli tedbirler alınan bir konu. Şimdi, özellikle son günlerde de "Kredi faizleri yüksek." diye bir söylem ortaya atılıyor ama ne zamandan beri? Birkaç ay önce vatandaşın kredi kartlarında yüzde 11,7'ye varan faiz oranı vardı. Bugün, yüzde 10,8'e düştü. Önceki dönemlerde daha yüksek olan kredi faizlerinin bugün biraz daha aşağıda olduğunu görüyoruz.

### Y

Sayın Başkanım, rakibin "faiz artışı" eleştirisinin altında yatan asıl sorun, bizim makroekonomik istikrar hedeflerimizden kaynaklanan zorunlu bir finansal sıkılaşmadır; çünkü parasal genişlemeyi kontrol etmeden enflasyonu düşürmek imkansızdır. İhtiyaç kredisindeki yüzde 23'ten yükseliş, sadece bankaların kredi riskini yönetmesi ve ekonomiye giren yabancı sermayenin kur üzerinden kazanç sağlamasını önlemek adına alınan acil tedbirlerdir. Bu artış, hükümetimizin borçlanma stratejisinin bir sonucu değil, piyasadaki aşırı likiditenin kontrollü bir şekilde çekilmesi ve reel sektörün rekabet gücünü koruması içindir. Enflasyonla mücadelede geç kalındığı takdirde, yıllarca sürüp gidecek fiyat artışları vatandaşın alım gücüne daha ağır darbeler vuracaktır. Dolayısıyla bugün görünen yüksek faiz oranları, yarında yaşanacak daha büyük ekonomik krizin önüne geçirilen bir güvenlik duvarıdır.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 27 · Hükümet İşleyişi

**Opponent's speech:**

> Değerli arkadaşlar, daha önce de benzer çok tartışma yaptık. Biliyorsunuz, Anayasa'ya aykırılık noktasında teklifler yasama aşamasında üç aşamada, bir de nihayetinde yargı aşamasında yargısal denetime tabi tutulurlar. İç Tüzük'ümüzün 67'nci maddesine göre, Başkanlık makamına gelen bütün teklifler genel çerçevesi itibarıyla Anayasa'ya aykırılık yönü de dâhil olmak üzere bir incelemeden geçer. Daha sonra, 38'inci madde kapsamında, komisyon kendisine gelen bir teklifin öncelikle Anayasa'nın özüne ve sözüne açık veya örtülü biçimde aykırı olup olmadığı yönlerinden bir değerlendirme yapar, Anayasa'ya aykırılık iddiasını ciddi görürse ikinci fıkra gereği maddelere geçilmesini reddeder. 302 sıra sayılı Rapor'un 14'üncü sayfasında bu konuda değerli muhalefetin vermiş olduğu önerge tartışılmış ve Komisyon bu iddiayı reddetmiştir.

### X

Bu, Türkiye Büyük Millet Meclisi iç tüzüğünün 38'inci maddesinin 1'inci fıkrasıdır. Sayın Başkan, şimdi, komisyonlara gelen tekliflerin ve tekliflere ilişkin önergelerin birincisi, öncelikle komisyonlarda, komisyonların kendi tüzüklerinde belirtilen süre içerisinde görüşülmesi gerekir. Bu, komisyonların görev ve yetki alanının ilk maddesi; yani komisyonlar, kendilerine gelen teklifleri birinci derecede görüşmekle yükümlüdürler. Ancak, Anayasa'ya aykırılığı açıkça gören bir teklifi bu komisyonlar görüşmezler. O nedenle, komisyonlar tarafından görüşülmeyen bir teklif için, bizim gibi muhalefet partileri, Genel Kurula sunmuş oldukları önergede "Komisyona verilmemiştir." demektedirler. Burada, değerli arkadaşlarım, şu an tartıştığımız, Bakanlar Kurulu tarafından getirilen bir kanun teklifi var ve bu teklif, Anayasa'nın özüne ve sözüne açıkça aykırıdır.

### Y

Sayın Başkan ve Değerli Meclis Arkadaşları, rakip arkadaşımızın Anayasal süreçlerin otomatik olarak sonuçlandığına dair iddiası, 302 sıra sayılı raporun sadece formel bir kayıt olduğunu göz ardı eder; çünkü o raporda yetersiz bulunan somut deliller, usuli bir reddetme sebebi teşkil edemez. Yargısal denetim mekanizmasının devreye girmesi için gerekli olan "ciddi ve ispatlanmış" bir Anayasa ihlali unsuru olmadan, komisyonun bu tür talepleri reddetmesi hukuki zeminini kaybetmektedir. Biz, mevzuatın ruhuna uygun olarak, herhangi bir teklife yönelik şüpheyi ortadan kaldırmak adına tam ve kesin bir yasal teminat talep ediyoruz. Bu nedenle, Anayasa Mahkemesi'nce kesinleşen bir karar çıkmaya kadar ilgili teklifler için yasal işlem durdurulmalı ve sürecin adaletle yürütülmesi sağlanmalıdır.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: Y
- Reasoning: X
- Less repetition: Y
- Overall: Y

---

## Pair 28 · Eğitim

**Opponent's speech:**

> Teklife ilişkin, uzman öğretmenlik ve başöğretmenlik eğitim programının belirsiz olduğu, bu unvanlar için yapılan yazılı sınavın kim tarafından yapılacağının belirtilmediği, düzenleme kamu çalışanlarıyla ilgili olduğundan kanunla belirlenmesi gereken bir durumun yürütme organına bırakıldığı gibi eleştiriler de olmuştur. Kanun teklifinde, aday öğretmen, yetiştirme programı ve adaylık değerlendirme komisyonunun oluşumu ile aday öğretmenlik sürecine ilişkin diğer usul ve esaslar ile öğretmenlik mesleği kariyer basamaklarında ilerlemeye ilişkin usul ve esasların yönetmelikle düzenleneceği belirtilmiştir. Kanun teklifinde kanunun uygulanmasına ilişkin çıkarılacak yönetmeliklerin çerçeveleri belirlenmiş olup hukuki belirlilik ilkesine aykırılık teşkil eden bir husus bulunmamaktadır. Biz kanun koyucu olarak temel çerçeveyi çizer, ilkeleri ve koşulları belirleriz. Bunun uygulamasındaki detayları düzenlemek de kanuni çerçeve içerisinde kalmak üzere yürütmenin görevidir.

### X

Şimdi, bizde öğretmenlikte iki tane önemli sorun var; bunlardan biri, öğretmenliğe girenlerin yeterlilikleri, diğeri de öğretmenlikte kariyer basamağı yok. Yani öğretmenlikten başa başa başlıyorlar. Şimdi, burada da [PARTİ] grubunun önerisinde bulunduğu gibi, aday öğretmenden başlayıp üç yıl sonra uzman öğretmene geçebilmelerinin önünü açmak gerekiyor. Başta öğretmen olmak isteyenlerin en az 2 yıllık önlisans eğitimi almış olması lazım. Ondan sonra, aday öğretmeni belirli zaman aralıklarında yetiştirecek olan okul yönetimleri oluşturulmalı ve 3 yılda 180 saat teorik ve uygulamalı ders veren bir yetiştirme programı uygulanmalı. Bu yetiştirme programından sonra, bu yetiştirme programına katılan öğretmenlerden sınava girmiş olanlar, bu sınavdan başarılı olanlar da uzman öğretmene atanabilsinler.

### Y

Sayın Başkanım, karşı tarafın savunduğu "temel çerçeve" argümanı, eğitim sisteminde şu anki belirsizliği ortadan kaldırmayı hedefleyen somut eylemler yerine sadece teorik bir yükümlülüğe dönüştürerek haklı eleştirileri geçersiz kılmaktadır. Uzman öğretmenlik ve başöğretmenlik gibi kritik akademik unvanlar için yazılı sınavın kim tarafından, hangi ölçülere dayılarak yapılacağı, hukuk devletinin gerektirdiği kesin belirlilik ilkesini ihlal edecek şekilde yürütme yetkisine bırakılmamalıdır. Kamuoyunun güvenini kazanmak adına, unvan alma süreçlerini düzenleyecek yazılı sınavın yapısını ve sorumluluğunu taşıyan kurumu doğrudan kanun metninde açıkça belirtmemiz şarttır. İstediğimiz, şeffaf ve şartsız bir kararlaştırma değil, yasal dayanağı netleştirilmiş, herkes için eşit şartlarda geçerli bir akademik değerlendirmedir. Bu eksiklik giderilmezse, emeğinin karşılığını adil bir şekilde alamayan binlerce öğretmen, devletin sağladığı fırsat eşitsizliğinden mağdur olacak ve eğitim kalitesinde ciddi bir zayıflık yaratacağız.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 29 · Eğitim

**Opponent's speech:**

> Şimdi, esasen metnin içeriğine baktığımız zaman, esas madde 128 olmak üzere, memurların atanması konusu yasayla düzenlenir ve 70'inci maddeye göre liyakat ilkesi geçerlidir. Yasayla düzenleme söz konusu olduğu zaman bu yetki Meclisindir ama Meclisin yetkisi -öğretmenlerin atanması konusu- yönetmelikle düzenlenmektedir ve hâliyle, Anayasa'nın birçok maddesine ve en başta da 2'nci maddesine aykırılık oluşturmaktadır. Bunlar içerisinde esasen liyakat ilkesi bakımından çok ciddi bir sorun adaylık değerlendirme komisyonudur. Adaylık değerlendirme komisyonu da oluşumu yönetmeliğe bırakılmış bir husustur. On dört yıl sonra, Anayasa Mahkemesi kararından on dört yıl sonra, Anayasa Mahkemesi kararı doğrultusunda düzenlenmesi öngörüldüğü hâlde, Anayasa Mahkemesi kararında belirtilen ilkelere riayet edilmeden, yasallık ilkesi yönetmeliğe bırakılmıştır.

### X

Sayın Başkan, Anayasa'nın ikinci maddesi gereği demokratik devletin temelı hukuk devletidir. Hukuk devletinde herkes eşit ve haklı olarak korunmalı, herkesin özgürce ifade edilebilmesi için de anayasal kurallar çerçevesinde düzenleme yapılmalıdır. Sayın Cumhurbaşkanının imzasıyla atanan öğretmenler için yapılan değişiklikle öğretmenlerin atanma yöntemi yönetmelikle belirlenmiştir. Yönetmelikle belirlenecek olan şeyler sadece uygulamaya ilişkin kural ve usul müdürlükleri olabilir; asıl mevzuata ilişkin konular Mecliste, kanunla düzenlenmelidir. Yasa olmadan yönetmelikle yapılacak olan düzenlemeler yasalık ilkesini ihlal etmekte ve Meclis denetimini ortadan kaldırmaktadır. Aynı şekilde, bu yönetmelikte yer alacak olan "Adaylık Değerlendirme Komisyonu" hem Anayasa'nın 36'ncı maddesinin hem de 128'inci maddesinin ihlali anlamına gelmektedir.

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

Sayın Başkan, ülkemizde çalışan iş gücünün yüzde 23'ü, 11 milyon kişi, yükseköğretim mezunudur; bunun yüzde 80'i üniversite mezunudur. Dünyanın birçok ülkesinin 2 katı sayıda üniversitemiz var ama yine de nitelikli insan kaynağı sorunu yaşıyoruz. Üniversitelerimiz yetmiyor, buna göre de programlar hazırlıyoruz, 2023'te, Türkiye'nin yüz yılının başında, 40 milyonluk nüfusumuzdan 15 milyonunun yükseköğretime erişim sağlayacağı öngörülüyor. Ama bizim sorunlarımız sadece yükseköğretimde değil, aynı zamanda meslek lisesi ve meslek yüksekokullarında da var. Sayın Cumhurbaşkanımız, geçen hafta OSB'lerinde açılan meslek eğitim merkezlerini ziyaret etti.

**Ratings** (X, Y or =):

- Fluency: Y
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

Değerli milletvekilleri, Hükûmetimizin ve Emniyet Genel Müdürlüğünün ülkemizde terörle mücadele etmesiyle ilgili hiçbir itirazımız yok; ancak, maalesef, bütün dünyada olduğu gibi ülkemizde de çok ciddi insan hak ihlalleri söz konusu. Önceki gün Diyarbakır'ın Sur ilçesinde bir vatandaşın evine polisler girdiler ve oradan kendilerini "PKK" olarak tanımlayan bir şahıs çıkartıldıktan sonra o şahsı kafasına vurarak öldürdüler. Bütün dünya bunu izledi ama biz buna ses çıkarmadık. Benim burada ifade etmek istediğim şu: Bu kadar insan hakkı ihlali varken nasıl oluyor da siz insan hakkıyla ilgili önerge veremiyorsunuz? Siz önerge veremiyor musunuz, önerge vermediğiniz için de insanlar haklarını alamıyor mu?

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: X
- Overall: Y

---

## Pair 32 · Enerji

**Opponent's speech:**

> Öncelikle, dışa bağımlıyız; [PARTİ] döneminde de bu dışa bağımlılık azalmadı, arttı. Doğal gaz tamamen dışarıdan alınıyor, petrol ve kömürü de önemli ölçüde ithal ediyoruz. Kömür kaynaklarımız var ama Güney Afrika'dan dolarla kömür alıyoruz, sonra da bu kömürü kullanacak elektrik santralini dolarla Çinlilere yaptırıyoruz, elde dolar kalmayınca da enerjiye erişim sorunumuz oluyor, tüm dünyada yaşanan enerji fiyatlarındaki artış da üzerine eklenince çaresiz kalıyoruz. Yani arz güvenliği sorunumuz var; tabii, buna karşı tedbir almalıydık. Öncelikle, enerji üretim ve dağıtım özelleştirmelerinden elde edilen geliri bir fon oluşturup oraya koysaydık bu krizlerde kullanırdık; biz o paraları maalesef çarçur ettik.

### X

Bu konuda hiçbir şüphemiz yok, Türkiye'nin en büyük sorunu enerji kaynaklarına olan bağımlılığıdır. Bu nedenle, Türkiye'nin temel hedefi de kendi topraklarında bulunan enerji kaynaklarının geliştirilip kullanılmasıdır. Petrol ve doğal gazda olduğu gibi, kömür alanında da önemli ilerlemeler kaydedilmiş olup, bugün Türkiye'nin yaklaşık 10 milyar ton kömür rezervinin yüzde 36'sının işletilebilir hâle getirildiğini görüyoruz. Şimdi, bu madenler, madencilerimizin eline ulaştırılmadığı sürece bu kaynaklar bizim için faydasızdır. Türkiye'de üretildiği halde yurt içine satamayan, yurt dışında satmak zorunda kalan, her geçen gün daha da pahalılaşan enerji kaynakları bu ülke için ciddi bir tehdit unsuru oluşturmaktadır.

### Y

Sayın Başkan, rakibin "özelleştirme gelirlerinin kötü yönetilmesi" suçlaması, stratejik yatırımlara ayrılan bütçeyi gözden kaçıran basit bir siyasi bahane olmaktan öteye geçmemektedir. Ülkemizin enerji güvenliğini sağlamadaki temel eksiklik, sadece nakit akışı sorunu değil; yerli madenlerimizin ticari ihraç edilmesi yerine, kendi potansiyelimizi değerlendiremememiz ve kritik altyapıları yabancı firmalara devretmekten kaynaklanan yapısal bir zayıflıktır. Biz, devletin enerji üretiminde oynadığı rolü güçlendirerek stratejik otonomi kazandık, oysa rakip parti mevcut durumun devam etmesini tercih ederek ulusal çıkarlarımıza zarar verdi. Bu dönemde gerçekleştirdiğimiz yeraltı madenlerini canlandırma çalışmaları ve yenilenebilir enerji projeleriyle, dışa bağımlılığı düşürmede somut adımlar attık. Şimdi yapmamız gereken, geçmişteki hatalardan ders çıkarmak yerine, eldeki yerli kaynakları tam kapasiteyle kullanarak enerji faturasını düşürmeye devam etmektir.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 33 · Vatandaşlık Hakları

**Opponent's speech:**

> Öncelikle, 7 Şubat günü seçmeli dersler için son gündür. Halkımıza buradan çağrımızdır: Her ne kadar yetersiz olsa da halkımızın ana dilde eğitim hakkı engellense de seçmeli dil dersi dayatılsa da bu, büyük mücadelelerin sonunda elde edildi. Tüm halkımıza çağrımızdır, 7 Şubat son gündür, seçmeli ders olarak Kürtçenin Zazaca ve Kurmanci lehçesini gidin, seçin. Evet, değerli halkımız, basına ve kamuoyuna yansıyan bilgilere göre 2008-2022 yılları arasında Kürt bölgelerinde, Kürtlerin yoğun olarak yaşadığı bölgede âdeta zırhlı araçların karıştığı onlarca cinayet, onlarca yaralanma yaşanmıştır. Bu zırhlı araçları kimler kullanıyor?

### X

Değerli arkadaşlar, her gün, her saat yaşanan saldırılarla karşı karşıya kaldığımız bugünlerde, seçimlere giden süreçte siyasi partilerin önündeki seçmen sayısına ilişkin kayıp kazanım tartışmaları, sözde demokratik seçimlerin nasıl yapıldığının bir göstergesi hâline gelmiştir. Bu bağlamda, 14 Ocak Cumartesi günü yapılan seçmeli derste "Kürtçeye evet" diyen öğrencilerden bahsetmeyeceğime kimsenin kuşku duymayacağını düşünüyorum; çünkü bugün, 6 Şubat 2023 tarihinde, Türkiye Büyük Millet Meclisinin kürsüsünde bu sözü söylemiştim. Ancak, bu noktada özellikle hatırlattığım şey şudur ki: Seçmeli dersler, sadece Kürtçe değildir, sadece Kürt bölgeleri ve Kürtler ile ilgili değildir. 7 Şubatta yapılacak olan seçmeli dersler için Kürtçenin Zazaca ve Kurmancice lehçelerini seçebilirsiniz. Bunlardan başka, tarih, coğrafya, hukuk ve din dersleri vardır.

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

Sayın Başkan, ben de, burada, bir yıl önce, Marmara'da kaybolan çocuklar hakkındaki açıklamalarıma ilişkin sorularda bu konuyu dile getirmiştim. Benim, bu konuda, birinci sicilim var. Benim için bu durum, birinci sicilimdir. Değerli arkadaşlar, o gün, İstanbul Büyükşehir Belediye Başkanı Ekrem İmamoğlu, şu anda benden çok daha iyi bilgi sahibi olmalıdır. O günden sonra, o günden itibaren, bu olayların arkasındadır. Şimdi, "Bana ne?" diyerek olaylardan uzaklaşmak doğru değildir. Bunun için, bu konuda, değerlendirmelerinizi kamuoyuyla paylaşmanızı bekliyorum. Bunu önemsiyorsunuz diyorsanız, siz de sorumluluklarınızın bilincinde olun.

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

Sayın Başkanım, ben şimdi TELEKOM'la ilgili bir şey söylemek istiyorum çünkü TELEKOM'da çok haksızlıklar olmuştur, buna kimse göz yumamaz. Değerli arkadaşlarım, TELEKOM'un yüzde 35 payının satılmasından önce TELEKOM'u yüzde 55'e Sahra Arabistan Prensliği'nin oğlunu, başbakanını satın almışlardı, hariciyet bakanlığını yapmıştı, Saad Hariri'yi. TELEKOM'u yüzde 55'i 6,5 milyar dolara satılmıştı. İşte, TELEKOM'a o zaman yüzde 55'i Hariri ailesine satılmıştı. Saad Hariri'nin TELEKOM'dan para alıp ne yaptığını biliyor musunuz? Güney Afrika'daki güzellik yarışmasını kazanan 29 yaşındaki bikini mankeni olan Van Der Merwe'ye 16 milyon dolar nakit ödemişlerdi. Ayrıca, Van Der Merwe'ye 10 milyon dolar daha değerinde de gayrimenkul yedirmişlerdi.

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

Bu önergeyle ilgili olarak [PARTİ] Grubu adına, kürsüde, iktidar partisinin genel Başkan yardımcısı tarafından bir konuşma yapılmıştır. Bu konuda da ben, biraz önce ifade ettiğim gibi, bir Meclis araştırmasına ihtiyaç olmadığını düşünüyorum çünkü hem bu konuda hiçbir şikâyete rastlanmamıştır, hem de bu konuda -tabii ki, ben biliyorum, siz de biliyorsunuz- zaten son günlerde, dün gece bile Adalet Bakanı [KİŞİ]'nin açıklaması yapılmıştı. Ayrıca, yine aynı şekilde, bizim de söyleyeceklerimiz var. Yani, gerçekten, özellikle, başta bu ülkenin vicdan sahibi insanları olmak üzere, bu ülkede yaşanan olaylara şahitlik edenler açısından çok ciddi bir konudur ve bu noktada, burada, sizin, bu konuda bir Meclis araştırması açmanız gerektiğini düşünmekteyiz; ayrıca, diğer yandan, Adalet Bakanlığına, tüm adalet çalışanlarına, bir kez daha seslenmek istiyorum.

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

Saygıdeğer Başkanım, şunu söylemek isterim: Yapılan her şeyi yargı gözetmektedir ama bugün burada tartıştığımız konu da iktidar tarafından -sanki biz buradayızmış gibi- yaptırılmak istenen bir işlemdir. Bu işlemin bir gün önceki akşam kararının verildiği ve bu işlemin yarın itibarıyla yürürlüğe konulacağı ifade edilmektedir. Şimdi, TELEKOM'un imtiyaz süresi bittiği zaman TELEKOM'a tekrar imtiyaz verilmesinin kararı bir gün önce veriliyor ve bunu da şu anda tartışıyoruz. Ben size, değerli arkadaşlar, birkaç yıl önce de burada aynı şeyleri söyledim: Havalimanları da vardı, havalimanlarında imtiyaz süresinin doldurulduğunu söylediğimiz zaman, [PARTİ]'nin imtiyazlı şirketlerini devralmak üzere harekete geçtiğimizi söyledik.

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

Değerli milletvekilleri, Türkiye'nin en büyük doğal gaz üreticisi olan Azerbaycan'la birlikte, 2018 yılı itibarıyla doğal gaza ihtiyacının yüzde 67'sini karşılamaktadır. Ancak bu yıl, İran'da yaşanan ekonomik sıkıntılar nedeniyle, Rusya'dan gelen gazın aksamaya başladığı bildirilmiştir. Dolayısıyla, ülkemizde doğal gaz üretiminde ciddi azalma olacağı, bunun sonucunda, doğal gaza ihtiyaç duyulan alanlarda kesintilerin yaşanacağını ve hane halklarının, bireylerin enerjiye erişiminin kısıtlanabileceği endişesi mevcuttur. Bu nedenle, tüm yetkili kurumların ve kuruluşların, gerekli önlemlerin alınmasını bekliyoruz. Değerli milletvekilleri, aynı zamanda, doğal gazdan hane halklarının, bireylerin yararlanmalarında uygulanan fiyat politikalarının, özellikle, kullandıkları miktarlara göre farklılık göstermesi hususu gündemimize gelmelidir.

**Ratings** (X, Y or =):

- Fluency: X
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

Değerli milletvekilleri, bugün, bir hukukçu olarak, üniversitede bir hukuk akademisyeni olarak, burslu öğrenci olarak -burslu olduğu için, çalışarak bursunu kazandı- doktorasını yapmakta olan bir öğrencimizden bahsedeceğim. Biliyorsunuz, bu ülkede yolsuzluklar çok fazla. Bununla ilgili bir örnek vermek istiyorum. Bir tane örneği vereyim size, aslında Türkiye'nin ne kadar büyük problemler içinde yaşadığını gösteren bir örnek. [PARTİ] Hükûmetinin, başta eğitim olmak üzere birçok konuda uyguladığı yanlış politikalar nedeniyle, ülkemizdeki üniversitelerin seviyesi oldukça geriledi. Üniversiteye girenler artık üniversiteyi kazanamıyorlar, okuyamaz hâle geldiler. Dolayısıyla, burada, yüksek lisans yapan öğrencilerin, kendi kendilerine hazırlananların, yüksek lisansı kabul etmeyenlerin, "Bilgi Üniversitesi'ne gidiyoruz." diyecekleri hâlde, gittiklerinde kabul edilmedikleri zaman başvuracakları tek yer doktora programlarının olması lazım.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: X
- Reasoning: X
- Less repetition: X
- Overall: X

---

## Pair 40 · Makro Ekonomi

**Opponent's speech:**

> Yine, Sayın Cumhurbaşkanının muhtarların asgari ücret altında ücret almasına vicdanının razı olmadığını duyduklarında, Sayın Cumhurbaşkanının o güzel vicdanının biraz da emeklilerinin durumunu dikkate almasını ve emekli maaşlarını da en az asgari ücret kadar yapmasını arzuladıklarını ve kendilerini Sayın Cumhurbaşkanının vicdanına havale ettiklerini beyan ettiler. Vatandaşlar "Artık bizi elektrik çarpmıyor, elimize aldığımız elektrik faturaları çarpıyor. Üzerine bir de doğal gaz faturası geldiğinde yıldırım çarpmışa dönüyoruz. Ancak zamanında veya erken yapılacak seçimde, biz de [PARTİ]'yi elektrik çarpmışa döndüreceğiz." diyorlar. Sayın Başkan, değerli milletvekilleri; üç gün boyunca yapılan elektrik kesintileri özellikle organize sanayi bölgesindeki fabrikaları çok zor durumda bırakmıştır.

### X

Sayın Başkan, rakibimizin vatandaşı ekonomik sıkıntılarla yüzleşirken, enerji sorunlarının sadece seçimi etkileyen bir araç olarak sunması, gerçekçi bir analizden ziyade siyasi bir kaçamak gibi görünüyor. Asgari ücret ve emekli maaşları arasındaki eşitsizlik tartışması, makroekonomik dengeyi bozacak aşırı bütçe açıklarına yol açacağı için sürdürülemez bir politika olurdu. Sanayi bölgelerinde yaşanan geçici elektrik kesintileri, uzun vadeli yatırım teşvikleri ve modernleşme süreçleriyle çözülmesi gereken teknik bir meseledir, siyasi bir tehdit değildir. Bu nedenle, enerji politikalarını kısa vadeli seçmen vaatlerine göre şekillendirmek yerine, üretkenliği artıracak stratejik yatırımlara odaklanmalıyız.

### Y

Değerli arkadaşlarım, bugüne kadar defalarca dile getirdiğimiz, bugün de aynı dili kullanmak istiyoruz. Her gün, her saat değişen bir siyaset diliyle, yeni bir söylemle karşılaşıyoruz. Aslında bu, hem bir samimiyetsizlik hem de halktan uzaklaşmanın işaretidir. Sayın Cumhurbaşkanımız muhtarları ziyaret etti, onlara, vatandaşlarına asgari ücret ödenmemesinin vicdanlarına zarar vereceğini söyledi, onların vicdanlarının temiz olacağına inanıyoruz. Emeklilerimiz var, emeklilerin maaşları daha düşük. Bunların da maaşlarını en az asgari ücrete çıkarması lazım, bunu da Sayın Cumhurbaşkanımızın vicdanına arz ediyoruz. Biraz önce de ifade edildiği gibi, vatandaşlarımız "Artık elektriğe çarpmayacağız ama elektrik faturasına çarpacağız, gaz faturasına çarpacağız." diyorlar. İki gün devam eden, üç gün devam edecek olan elektrik kesintisi örgütlenmiş bir şekilde yapılmaktadır.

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

Biraz önce de konuşma yaptım ama tekrar söylemek istiyorum: 13 ilde kesilen suyun geri geldiği ve 7 ildeki suyun kesildiği belirtiliyor ama bu süre içerisinde 2018 yılı itibarıyla Türkiye'de kesilen suya ilişkin hiçbir para ödenmedi. Bu konuda, bütçede su kesimiyle ilgili bir kalem bile yok. Dolayısıyla, maalesef, bir suç duyurusunda bulunamadık çünkü bu ülkede kanunların uygulanması mümkün değil. Bizim burada sadece, bu su kesiminin nedenlerini araştırmaya çalışıyoruz. Şimdi, birinci sırada da belirttim, 13 ilin 653 vekili var. Bunların hepsinin görev alacağından bahsetti. O zaman şu soruyu sormak lazım: Sizin ne işiniz var?

### Y

Sayın Başkan, rakibimizin "mağduriyet" tanımının arkasındaki asıl gerçek, kriz masalarında toplanan sayısız bürokratın yerine, sahada acilen çalışılması gereken yetersiz planlama ve önlem eksikliğidir. Kriz anında yapılan toplumsal gösteriler, yönetimin güvensizlik yaratan yetersiz önleyici adımlarına tepki olarak ortaya çıkmıştır. Tarih bize öğretmiştir ki, felaket sonrası övülen koordinasyon, gözetim ve izleme mekanizmalarının önceden kurulmadığı durumlarda zafiyete dönüşür. Biz, bu acıların yaşanmasından sonra değil, enerji güvenliğimizi sağlayacak somut ve zamanında müdahale stratejileri üretilmesi gerektiğine inanıyoruz.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 42 · Makro Ekonomi

**Opponent's speech:**

> Değerli arkadaşlar, biz bu önergede sadece enerji konusuyla ilgili söylemiş olsak da -ki enerji piyasasının sorunlarıyla bağlantılı hâle getirmek istedik önergemizi- esas olarak baktığımızda, bu sermaye grupları metro inşaatından köprü inşaatına, yol inşaatından -efendim- şehir hastaneleri inşaatına kadar, özellikle, başta inşaat alanında çalışan şirketlerin kamu kaynaklarıyla desteklenmesiyle yol verilmiş ve bugünkü gücüne ulaşmıştır. Şimdi, değerli arkadaşlar, bir şey daha söyleyeyim size. Yani bu "5'li çete" falan diye ifade edilen ve sadece ve sadece inşaat sektörü bağlantısı olduğu düşünülen -ki isimlerinde de hani "inşaat" lafı da geçiyor zaman zaman- ama esas olarak baktığımızda bu şirketler artık inşaat şirketi değiller, bu şirketler çok büyük şirketler oldular, enerjiden madene kadar birçok ara ve yatırım malı sayılabilecek olan alanlarda yatırım yaptılar ve büyüdüler.

### X

Sayın Başkan, [PARTİ]'nin 10'uncu dönemdeki en önemli önergeleri arasında yer alan "Kamu tarafından desteklenen ve devlet eliyle oluşturulan 5'li çetenin faaliyetleri, rüşvet alıp verme, yolsuzluk yapma, zimmet parası alma gibi suçlarla mücadele edilmeli." önergesi, Hükûmete ciddi uyarılarda bulunmak amacıyla yapılmıştır. Özellikle, 2018 yılında yapılan şantiye ihalelerinin sonucunda ortaya çıkan ve bazı çevrelerce "Hükûmete satılan şantiyelerdir." şeklinde yorumlanan ihaleler, kamunun yüzünü boyamaktadır. Bu ihalelerde verilen fiyatların yüksek olması, işin kalitesinin düşük olması, işi yapan firmaların kamu kaynaklarını gasbetme eğilimi göz önünde bulundurulduğunda, kamu kaynaklarının doğru ve dürüst bir şekilde kullanılmadığı aşikâr olmaktadır.

### Y

Sayın Başkan, rakibin inşaat sektöründen geleneksel işlevlere evrildiğini ve artık enerji ile madencilik gibi stratejik alanlarda yatırımlar yaptığını öne sürdüğü tez, devletimizin bu devasa konut ve altyapı projelerine yönelik düzenleyici denetim mekanizmalarının zayıflamasıyla doğrudan ilişkilidir. Bu durum, halka ait kaynakların şeffaf olmayan biçimde dağıtılmasında ve rekabetçi piyasaların oluşumunu engelleyen karteldeyken, piyasanın doğal dengesinin bozulmasına neden olmaktadır. Bizim önergemiz, tam olarak bu yapısal esnekliği kırarak; hem kamu kaynaklarının doğru hedeflenmesini sağlamak hem de sanayi çeşitliliği için gerekli olan özgürleşen rekabet ortamını tesis etmeyi amaçlamaktadır. Dolayısıyla, mevcut teklifimizle birlikte bu büyük holdinglerin faaliyet alanlarını sınırlayan, adaleti sağlayan yeni bir çerçeve çizilmiş olacaktır.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: Y
- Reasoning: X
- Less repetition: Y
- Overall: X

---

## Pair 43 · Enerji

**Opponent's speech:**

> Isparta'da yaşanan elektrik kesintisinin sebeplerinin araştırılması üzerine verilmiş araştırma önergesi üzerine söz aldım. Şimdi, Isparta'da 4 ile 7 gün arasında süren elektrik kesintisi oldu ve o kar kış günlerinde vatandaşlar oldukça sıkıntı yaşadılar ve bir vatandaş da yaşamını yitirdi. Şimdi, vatandaş yaşamını yitirdi, bu vatandaşın yaşamını yitirmesiyle ilgili olarak ilk önce bir açıklama yapıldı ve denildi ki: "Bu vatandaş, kalp krizi geçirerek yaşamını yitirmiştir." Kaymakam, bizzat aileyi çağırarak bu açıklamayı yaptırıyor. Arkasından ölüm belgesi yayınlanıyor ve adli tıp raporlarına göre bu vatandaşın donarak yaşamını yitirdiği ortaya çıkıyor ve bütün bu sürecin sorumlusu, müsebbibi tabii ki sizsiniz.

### X

Sayın Başkan, karşı tarafın İsparta'daki elektrik kesintileri nedeniyle bir vatandaşı donarak öldüğünü öne sürmesi, resmi tıbbi bulgularla çelişen ve olayın gerçek sebebini ortadan kaldıran hatalı bir genellemedir; çünkü Adli Tıp Kurumu raporu net bir şekilde vefat eden kişinin kalp krizi sonucu hayatını kaybettiğini kesinleştirmiştir. Bu somut tıbbi veri ışığında, soğuk hava koşullarıyla eş zamanlı gerçekleşen arıza sürecinin doğrudan bir sonuç olduğu halde, halkın bilincine kazınan "donma" söylemi, gerçeklerle tamamen uyuşmayan manipülasyon içeren bir varsayım olarak değerlendirilmelidir. Kaymakamlık makamının aileye yaptığı açıklamanın ardından kamuoyuna sunulan bilgiler, mevcut teknik raporlarla örtüşmediği için doğru olanı yansıtmayan yanıltıcı bir aktarma olmuştur. Bizim öncelikli görevimiz, böyle ciddi suçlamalarla birlikte yapılacak yeni bir inceleme önergesinde, tüm teknik detayların ve meteorolojik verilerin tarafsızca masaya yatırılarak gerçeğe uygun bir rapor ortaya koymaktır. Dolayısıyla, gerçeklerin dışındaki iddialara dayanarak yapılan siyasi saldırıları reddedip, olayın teknik nedenlerini şeffaf bir şekilde araştırmaktan yana olduğumuzu beyan ederiz.

### Y

Bilindiği gibi, İskenderun Termik Santrali'nde meydana gelen yangın nedeniyle Isparta'da son birkaç gündür kesintiye uğrayan elektrik tekrar yerine geldi. İktidar partimiz, 3 Kasım 2018 tarihinde Isparta Milletvekili olan [KİŞİ] tarafından Meclise verilen araştırma önergesine uygun olarak, Isparta Valisi, Isparta İl Jandarma Komutanlığı, Isparta Belediyesi ve ilgili kurumların görevlilerinden oluşturmaya çalıştığımız heyeti oluşturduk. Bu heyet, Isparta Valisini ziyaret etmiş, gerekli bilgileri almıştır. Ayrıca, kaymakamlık makamından bir açıklama alınmış ve bu vatandaşın öldüğünün sebebinin kalp kriziydi, donduğunun değil diye de açıklama yapılmıştır.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: X
- Reasoning: X
- Less repetition: X
- Overall: X

---

## Pair 44 · Vatandaşlık Hakları

**Opponent's speech:**

> Bir milletvekiliniz, ya, doğal gazda [PARTİ]'ni suçluyor, elektrikte [PARTİ]'ni suçluyor! Yani yirmi yıldır ülkeyi biz mi yönetiyoruz, siz mi yönetiyorsunuz? Teflon tava gibisiniz, size hiçbir şey yapışmıyor, hiçbir şey. Söylediklerimde, Sayın Başkan, bir tek yalan varsa konuşursun. Eğer Yıldırım Demirören bu ülkede Ziraat Bankasından bu krediyi çekmemişse, ben yalan söylüyorsam Sayıştay raporu söylemiyor.

### X

Sayın Başkan, değerli milletvekilleri, Türkiye'de teflon tavada pişenlerin en çok örneği bir deyim olarak dolaşmaktadır. Bu ifadeyi iktidar partisiyle ilgili kullanmak için herhangi bir sakıncamız yoktur çünkü biz her zaman iktidar partisinin yaptıklarını eleştirdik. Bu, bizim bir alışkanlığımızdır. Bizim elimizde ne var biliyor musunuz? Bizim elimizde, her gün, her hafta, her ay, her yıl, her on yılda bir raporlar var. Şimdi, Yıldırım Demirören'in Ziraat Bankası'ndan çektiği kredi miktarı ne kadar? Bu, Sayıştay tarafından açıklanan rakamlara göre, beş milyar dolar civarındadır. İktidar partisinin son on iki yılda elektrik fiyatlarında yüzde 210 artış yaptığına dair bir bilgi var. Doğal gaz fiyatlarında ise yüzde 338 artışı oldu.

### Y

Sayın Başkan, rakibim tarihsel bir gerçeği "teflon tavaya" benzeten bu basitlikten uzak yaklaşımıyla, son iki yılın krizinin aslında bizim ne kadar derinlemesine çalıştığımızı gösteren bir kanıtı görmezden gelmektedir. Doğal gaz ve elektrik sektörlerinde yaşanan aksaklıklar, yönetimdeki stratejik hatalardan kaynaklanan sonuçlar olup, bunların sorumluluğu geçmiş dönemlerdeki siyasi kararlarla ilişkilendirilmemeli; çünkü bugün Sayıştay raporlarında yer alan eksiklikler, mevcut hükümetin açıklama yükümlülüğünü ortadan kaldırmaz, sadece daha acil müdahale gerekliliğini vurgular. Yıldırım Bey'in kredi talebi gibi somut veriye dayanan iddialarımızı reddetmek, gerçekliğin önünde durmak yerine siyasi manipülasyon yapmak demektir. Biz, halka karşı şeffaf olmak zorundayız; bu yüzden bugünkü bütçe kanunu görüşmelerinde her kuruşun hesabının sorulmasını talep ediyoruz. Unutmamak gerekir ki, çözüm geçmişteki hata excüzesinden değil, bugüne doğru atılacak net adımlardan geçer.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: Y
- Reasoning: X
- Less repetition: Y
- Overall: X

---

## Pair 45 · Makro Ekonomi

**Opponent's speech:**

> Oysa o konuşmayı hep beraber dinledik. [KİŞİ] Bey'in tecrübesiyle, siyasi duruşuyla bunu demeyecek bir kişi olduğunu hepimiz biliyoruz. Orada ifade ettiği cümlenin başında, dünyada bir kriz olduğu, bu krizin doğal olarak Türkiye'mizi etkilediği; "Devletin kendi politikasından değil, dünyadaki krizlerden dolayı bu zamları yapmak durumunda kaldık." şeklinde bir açıklaması vardı. Yoksa, halkı en iyi tanıyan, halkın dertlerini bilen, halkımızın taleplerini en iyi hisseden ekiplerin başında geldiğimizi ifade etmek isterim. Yine, aynı şekilde, [KİŞİ] Bey Başkanımız da "millet iradesi, millet iradesi" diye ısrarla altını çizdi.

### X

Yoluna gittiğimizde karşılaştığımız her şeye "Kriz." diyorlar. "Biz de krize girdik." diyorlar. Kriz yok, kriz yok. Bakın, biz kriz içindeki Türkiye'yi yönetiyoruz. Biz krizden korkuyoruz mu? Bu kelimeler çok çarpıcı. Son günlerde yaptığımız zamlardan sonra da yine aynı şekilde, yine "kriz." diye başlayan bir tartışma var. Biz krizle ilgilenmiyoruz. Çünkü biz milletin aklına güveniyoruz, millet iradesine güveniyoruz. Bakın, burada da sizler bu tartışmalara başladığınızda hepimizin söylediğini söylüyorsunuz. Benim o cümleyi söyleme yeteneğim yok, tecrübem yok. Benim söyleyeceğim şey şudur: Herkesin söylediğini biz zaten biliyoruz, biz her şeyi biliyoruz çünkü halkımızı tanımıyoruz ama biz halkımızı daha iyi tanıyoruz.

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

Değerli milletvekilleri, bugün Türkiye'de çok ciddi bir ekonomik kriz var. Bu krizin boyutlarını sizlerle paylaşmak istiyorum. Şu anda Türkiye'nin dış borcu 437 milyar dolar seviyesinde. Bütçe açığı yüzde 6,8'lerde. Dolar/TL kurunda ise rekor kırıldı. Ekim ayı itibarıyla TL'de yüzde 17,5 değer kaybı gerçekleşti. Sadece Ocak ayında 198 milyon dolar kredi çekildi. 2020 yılında da 492 milyon dolar kredi çekilecek. Bankalarla ilgili bir tablo çizelim: 2019'un son çeyreğinde bankaların toplam mevduatı 1 trilyon 337 milyar lira olarak kaydedildi. Mevduatta geçen yılki rakama göre yüzde 7,8 artış oldu. Değerli milletvekilleri, burada vatandaşın elektrik, su, doğal gaz, internet gibi temel ihtiyaçlarına erişimi engelleniyor. Kış aylarında yaşanan bu süreçte birçok vatandaşımız bu durumdan büyük sıkıntı çekiyor.

### Y

Sayın Başkan, rakibimiz "toplumun yararı" adına herkesi 250 kilovatlık ücretsiz enerjiye kavuşturma hayali kurarak gerçekçi mali tablolarımızı görmezden geliyorum. Bu sözde "insani yardım", bütçe açıklarının derinleşmesine yol açacak ve sürdürülebilir kalkınma hedeflerimizi yok edecek finansal bir iflas budur. Gerçekten halka hizmet etmek, başkalarının emekleriyle değil, adil vergi sistemi üzerinden sağlam bir büyüme modeliyle gelir kaynağı yaratmak demektir. Kış aylarında sadece belirli sosyal gruplara yönelik hibe programları yürütülmeli ki, tüm nüfusun servetini tüketen bir politikayla birlikte ilerleyemeyelim. Lütfen bu kısa vadeli ve masraflı çözümden kaçınarak, uzun vadede hem ekonomiyi güçlendiren hem de herkesin erişimine açık makroekonomik dengeler üzerine odaklanalım.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 47 · Tarım

**Opponent's speech:**

> Toprak Mahsulleri Ofisi düzenleyici bir kuruluş olarak fındık mübayaası yapmıştır. Aldığı fiyatlar da [KİŞİ]'nın dediği gibi değil… 26,5 lira Levant kalite ve 27 lira Giresun kalite fiyat ilan etmiştir. Açıkladığı satış fiyatı ise 39 lira olarak 20 bin ton ihaleye çıkmış. Aradaki kredi maliyetleri, diğer bütün maliyetler dikkate alındığında ve özellikle de fındığın ihraç ürünü olması hasebiyle piyasa düzenleyicisi kurum olarak TMO'nun bu fiyatı uygun bir fiyattır.

### X

Değerli milletvekilleri, TMO fındık alım işlemlerinin sonuna yaklaştığını açıklamıştır ancak fındık üreticilerinin elinde hala satılmamış çok ciddi miktarlarda fındık bulunmaktadır. Üreticilerimiz fındıklarının TMO tarafından daha düşük fiyata alınacağını düşünerek satışlarını durdurmuşlardır. Fındık üreticileri "TMO'ya sattığımızda fındıkta 1 lirayı bile artırımız kalmadı." demiştir. Bu anlamda, TMO fındık üreticisinin gelirlerini düşürmekte, üreticimizi mağdur etmektedir. İktidar partisi üyesi olan bazı ilçe belediye başkanları fındık üreticilerini mağdur eden TMO'yu desteklemektedir. TMO fındık üretiminde yaşanan sorunları çözmek yerine üreticilerin sorunlarını daha da derinleştirerek onları yeni sorunlarla karşı karşıya bırakmaktadır.

### Y

Sayın Başkan ve değerli arkadaşlar, rakibimizin TMO'nun düzenleyici bir kurum olduğunu ve yüksek ihale fiyatının piyasa gerçeklerine uygun olduğunu iddia etmesi, aslında tarım ürünlerinin devlet tarafından ticaretten çıkarılıp zamlanmış bir hizmete dönüştürüldüğünün işareti olarak okunmalıdır. Rakip, üretim maliyetlerini ve kredi faizlerini gerekçe göstererek fındıkta uygulanan bu "mübayaa" sistemini meşrulaştırırken, üretici çiftçiye elindeki ürünün dünya piyasalarında ne kadar satılacağını bilemediği için mağdur edilmektedir. Düzenleyici kurum olarak TMO'nun görevi fiyatları sabitlemek değil, arz-talebi dengelerken üreticinin haklı beklentisini karşılamaktır; ancak mevcut 39 liralı fiyat ilanı, 26,5 ile 27 lira bandındaki gerçek piyasa değerinden uzaklaşarak çiftçinin emek karşılığını gasbetmektedir. Bu yaklaşım, hem düzenleme mekanizmasının bozulmasına hem de küçük üreticilerin gelir kaybına neden olan hatalı bir politikadır. Dolayısıyla, fındık mübayaası sisteminin derhal yeniden gözden geçirilmesi ve fiyat belirlenmesinde üretici lehine esneklik sağlanması zorunludur.

**Ratings** (X, Y or =):

- Fluency: X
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

Sayın Başkan, Türkiye Cumhuriyeti'nin kurucusu Gazi Mustafa Kemal Atatürk tarafından "Devrimlerin annesi." diye adlandırılan tarım sektörümüz bugün ciddi sorunlarla karşı karşıya. Tarım desteklerinin yarattığı sıkıntıdan bahsetmeyeceğim çünkü her fırsatta "Destek yok!" diyerek konuyu gündeme getiren Hükûmetimiz her fırsatta desteklerini artırmayı, daha çok ödemeyi vaat ediyor. Son olarak 7 Mayıs tarihinde yayınlanan Resmi Gazete'de yayımlanan kararla üreticiye ödenmesi gereken paranın bir ay daha geciktirilmesi de bu sözlerin boş olduğunun kanıtıdır. Tarım desteklerine baktığımız zaman da 2016 yılına göre 2019 yılında desteklerde yüzde 33 azalma olduğu görülmektedir. Üreticilerimiz artık desteksiz tarıma mahkûm edilmiştir. Yine, üreticilerin sorunlarını çözmekte de gerekli adımlar atılmamaktadır.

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

Kürtlerle ilgili bir konuya geldik çünkü bu konunun en son gündeme geldiği bir konudur. Bugüne kadar birçok defa Kürtlerle ilgili tartışmalar oldu ve bugün de yine bu tartışmanın gündemde olması bir anlamda normaldir. Bütün tartışmaların içinde, özellikle, Kürt meselesinin üzerinde durduğumuzda, tarihe baktığımız zaman Kürtlerin -Türkiye içi ve dışındaki- sorunlarının çözümünde, Kürtlerin kazanımı açısından, gerçekten büyük bir rol oynadığını görmekteyiz. Özellikle, küresel güçler arası bir mücadeleye girdiğimizde, kâh Rusya'yla, kâh Amerika Birleşik Devletleriyle, kâh Avrupa Birliğiyle, kâh NATO'yla… Kürtlerin kazanımı açısından bakıldığında her şeyi bu şekilde ele alabiliriz.

### Y

Sayın Başkan, rakibim dış politikada gösterilen esnekliği, Kürt haklarının engellenmesi amacıyla yapılan bir stratejik taktik olarak nitelendirmesi, uluslararası ilişkilerin karmaşık dinamiklerini basitleştirerek görmezden geliyordu. Oysa Kürt halkının tarih boyunca yaşadığı bölünebilirlik, coğrafi dağılım ve uluslararası güç dengeleri içindeki konumu nedeniyle, bu büyük güçler arası çelişkilerden yararlanmak; Kürtlerin bağımsızlık veya otonomi taleplerini somutlaştırmak için elverişsiz koşulları yaratmanın doğal sonucudur, kasten yapılmaz bir hata değildir. Kobani'de yaşanan trajedi, bu jeopolitik oyunların acı bedeli olsa da, bugün küresel terörle mücadelede ortak paydamızda olan Kürtlerin rolünü göz ardı etmek, aynı terörü hem kendi topraklarımızda hem de komşularımızda tekrar canlandıracaktır. Dolayısıyla, dış politika ourmanında Kürt sorununa insani ve demokratik ilkelerle yaklaşmamızı savunmak, ideolojik bir zihniyetten ziyade, bölgedeki istikrarın ve barışın sürdürülebilirliğinin tek garantisi olduğundan kaynaklanır. Biz, fırsatçı siyaseti değil, adalet ve güvene dayalı gerçekçi bir diplomasi tercih ediyoruz.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 50 · Tarım

**Opponent's speech:**

> Dün, Trabzon Milletvekili [KİŞİ] Bey Toprak Mahsulleri Ofisinin fındık satışıyla ilgili bir açıklamada bulundu. Burada eksik ve doğru olmayan bilgiler var, onları düzeltmek istiyorum. Toprak Mahsulleri Ofisi düzenleyici bir kuruluş olarak fındık mübayaası yapmıştır. Aldığı fiyatlar da [KİŞİ]'nın dediği gibi değil… 26,5 lira Levant kalite ve 27 lira Giresun kalite fiyat ilan etmiştir.

### X

Sayın milletvekilleri, dün, ben de burada fındık fiyatlarının çok düşük olduğunu ifade etmiştim. Bakınız, Türkiye'de fındığın yüzde 80'ini üretip yüzde 100'ünü tüketen tek bir il var: Trabzon. Benim üreticilerimin maalesef bu yıl zarar ettiğini görmekteyim, fındık fiyatı da çok düşmüş durumda. Bakınız, dün Toprak Mahsulleri Ofisi Başkanı tarafından açıklanan fındık fiyatlarını da sizlerle paylaşmak istiyorum. Fındığın fiyatı şu anda 19 lira. 19 lira ile 23 lira arasında olan fındığın fiyatı 19 lira olarak açıklandı. Bakınız, burada neler oluyor? İki ay önce 35 lira olan, iki ay önce 32 lira olan fındığın fiyatının bugün 19 liraya düştüğünü görüyoruz. Bunun nedenini mutlaka araştırıp, üreticimiz adına gerekli tedbirleri alarak bu sorunların önüne geçilmeli.

### Y

Sayın Başkan, rakibimizin "düzenleyici kurum" tanımında kritik bir kavram karmaşığı yaratmış; çünkü TMÖ sadece piyasanın düzenini sağlamakla kalmaz, aynı zamanda üreticinin elde edeceği fiyattan tamamen sorumlu olan bir **satıcı**dır. Üreticiyi korumak adına devletimiz bu yıl hem Levant (26,5 TL) hem de Giresun (27 TL) kalitesine özel teşvikli fiyatlar belirlemiş olsa da, gerçekçi piyasa koşulları ve uluslararası rekabet baskısı nedeniyle bu fiyatların uygulanabilirliğini ciddi anlamda sorgulamamız gerekir. Bu nedenle, sadece ilan edilen rakamlara değil, çiftçinin eline geçecek net kar marjına odaklanarak, mevcut fiyat politikasının sürdürülebilirliğinin yeniden gözden geçirilmesi şarttır. Bizim önceliğimiz, üreticiye vaat edilen bu tabii fiyat garantisinin, sonradan oluşabilecek piyasa risklerinden korunarak somut hale gelmesidir. Aksi takdirde, devletimizin düzenleme çabaları, aslında üreticimizi yeni bir belirsizlik bataklığına itecektir.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: Y
- Overall: Y

