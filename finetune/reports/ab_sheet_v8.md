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

Sayın Başkan, rakip grubun "demokrasi" argümanı ile Anayasa'ya uygunluk kontrolünün aynı şey olduğunu ileri sürmesi, mecburiyetten ziyade çoğunluk egemenliğinin demokratik süreçten farklılaştırılmaya çalışıldığına işaret eder. İç Tüzük'teki "öncelikli anayasal denetim" maddesi, aslında çoğunluğun keyfi kararlarını engelleyen kritik bir güvenlik vanasıdır; bu mekanizma olmadan komisyon kararları bağlayıcı hale geldiğinde ise meşruiyet zayıflayacaktır. Bizim eleştirimiz, sadece bir itirazı reddetmek değil, o itirazın dayandığı usulün temellerinden sorgulanmasından kaynaklanmaktadır. Dolayısıyla, çoğunluğun çoğu kez kabul ettiği sonuçların "demokratik zorunluluk" olarak sunulması, haklı şüphelerin giderilemediği durumlardaki sistematik eksikliğin örtbas edilmesidir.

### Y

Sayın Başkan, rakibinizin "demokrasi çoğunluk" argümanı, Meclis'in Anayasal denetim fonksiyonlarını zayıflatmak için kullanılan yanıltıcı bir kavramsal kaçınmadır; çünkü İçtüzüğün 38. maddesi zaten açıkça belirtmektedir ki, komisyon kararları sadece o anki sayısal çoğunluka göre değil, öncelikli olarak Anayasa uyumluluğu açısından da katı bir süzgeçten geçirilmelidir. Bizim talebimiz, bu eksik denetim mekanizmasının giderilmesi ve tüm içtüzük değişikliklerinin usulüne uygun olarak Meclis Genel Kurulu'nda görüşülerek kabul edilmesini gerektirir. Siyasi partilerin kendi grup içindeki hakimiyetinin, kurumsal denetim araçlarının önünde engel teşkil etmesine izin vermeyiz; demokrasi çoğunluğa dayalı oy çokluğu ile değil, hukukun üstünlüğüne ve Anayasa'nın bütünlüğüne dayanan sağlam bir süreçtir. Dolayısıyla, mevcut uygulama sadece bir "demokratik tercih" değil, Meclis'teki denetim dengesini bozan ve yetki dağılımında çarpıklık yaratan ciddi bir ihmal durumudur.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: =
- Overall: Y

---

## Pair 02 · Hükümet İşleyişi

**Opponent's speech:**

> Bakanlarımızla ilgili grubumuza, iktidarımıza dönük açıkça sataşmada bulunmuştur. Ben, grubumuz adına sataşıldığı için söz istiyorum. Şahsı için talep edip etmemesi kendi hakkıdır. Sayın Başkan, değerli milletvekilleri; hepinizi hürmetle muhabbetle selamlıyorum. Tabii, milletin teveccühünü kazanarak on dokuz yıldır kesintisiz iktidarlar dönemini milletimizle yaşayan [PARTİ], en büyük hizmetleri ortaya koymuş ve seksen yılda yapılan hizmet ve yatırımların fevkinde hizmet ve yatırımları on dokuz yılda milletimize sunmuş bir partidir; yolsuzlukla, hırsızlıkla, çetelerle mücadele ederek, vesayet odaklarını elimine ederek bugünlere gelmiş bir partidir.

### X

Sayın Başkan, rakibinizin "on dokuz yıl boyunca kesintisiz iktidar" ve "vesalettin ortadan kalktığı" şeklindeki iddiası, aslında yönetimdeki sistematik yetki devirlerini ve şeffaflık eksikliklerini görmezden gelerek ortaya konulan subjektif bir algıdır. Bu dönemde yaşanan kamu kaynaklarının verimsiz kullanım örnekleri ve denetim mekanizmalarındaki zayıflıklar, somut verilerle göz önünde bulundurulduğunda, "hırsızlık ve çeteyle mücadele" söyleminin ne denli zemininden yoksun olduğunu kanıtlamaktadır. Biz, siyasi partilerin liderlerinin şahsi yorumlarına dayalı değil, bağımsız kurum raporlarındaki tutarsızlıklara ve vatandaşların ulaşamadığı temel haklara odaklanarak gerçekçi bir değerlendirme yapmalıyız. Hakikat, rüyalarda değil, sayıları binlerce olan reddedilen dilekçelerde ve masumiyeti sorgulanan binlerce davada saklıdır. Dolayısıyla, bu iddiaların ahlaken ve hukukî olarak dayanaktan yoksun olduğu, toplumsal vicdan tarafından da kabul görmeyen gerçeği ortaya koymak, görevimizdir.

### Y

Sayın Başkan, rakip milletvekili iktidara yönelik "açıkça sataşa" yargısı ile ifadesindeki övgüler arasındaki zıtlığa dikkat çekerek, hakaret iddiasının aslında karşı tarafın düşünsel bunalımından kaynaklandığını belirtmek isterim. On dokuz yıllık dönemde elde edilen yatırımlar somut verilerle açıklanabilirken, bu başarıları "fesatçı çetelerin" elinden alındığı iddiası, kamuoyundaki şeffaflık raporları ve denetim mekanizmalarıyla çelişen bir tezdir. Dolayısıyla hizmetlerin kaynağı olarak gösterilen vesayet odaklarının tamamen ortadan kalktığı söylemi, kurum içi şikayetler ve bağımsız denetimler göz önüne alındığında kanıtlanmamış bir varsayımdan ibarettir. Bu konuşma tarzı, yönetimin başarısını sorgulayan eleştirileri siyasi bir suçlama olarak algılamanın ötesinde, gerçekçi bir değerlendirme imkânını da kapatmaktadır.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: X
- Reasoning: X
- Less repetition: =
- Overall: X

---

## Pair 03 · Yurtiçi Ticaret

**Opponent's speech:**

> [KİŞİ] aynı zamanda bizim KİT Komisyonumuzun da bir üyesidir, her zaman Komisyon toplantılarında da böyle ateşli konuşmaları vardır, o ateşli konuşmalarına hep tanıklık ederiz, böyle iddialı konuşmalar yapar ama biz konuştuktan sonra, ilgili arkadaşlarımız konuştuktan sonra bir daha o iddiasını tekrar dile getirmez. Şimdi, [KİŞİ], 128 milyarla ilgili olarak da biliyorsunuz, Twitter hesabımda gerekçeleriyle tek tek açıkladım. Ardından, hemen akabinde 128 milyarla ilgili, nereye gittiğine dair siz açıklama yaptınız ama çok somut bilgi, belgeye dayanmıyordu. Biz oradaki açıklamalarımızla 128 milyarı tek tek, kalem kalem açıkladık. Siz, şu anda, burada iddialı bir şekilde konuşuyorsunuz; lütfen elinizde somut bilgi varsa bunları yüce Genel Kurulumuzun önünde paylaşın.

### X

Sayın Başkan, rakip milletvekili "somut belge" talebiyle iddiamızı sorgularken aslında veriye dayalı resmi raporlarımıza ve denetim bulgularımıza atıfta bulunmaktadır; elimizde bulunan detaylı analizler, söz konusu 128 milyonluk tutarın hangi kalemlerde oluştuğunu ve neden kaynaklandığını tam olarak ortaya koymaktadır. Karşı tarafın "tekrar dile getirme" eleştirisini, mevcut kanıtlara sahip olmasak olsa da bu hususun ciddi bir risk oluşturduğu için gerekli uyarıyı yapmak zorunda kaldığımızdan ileri sürmek mümkün değildir. Somut belgeler Genel Kurul'a sunulmadı diye suçlamada bulunmak yerine, elinde bulunan tüm resmi kayıtları paylaşmasını rica ediyoruz; çünkü iddiamızın temeli zaten mevcut istatistiksel verilerdir. Yurt içi ticaret destek mekanizmalarının şeffaf yönetimi için bu tutarın muhasebelendirilmesinin acilen açıklığa kavuşturulması ulusal güven adına hayati önem taşımaktadır.

### Y

Sayın Başkan, rakibimizin "somut bilgi" talebi aslında siyasi bir kaçamak değil, şeffaflığın gereği ile tam tersine, biz 128 milyonluk kalemi detaylıca, kalem kalem Genel Kurul'a sunduk. Rakip beyanların aksine, bu fonun dağılımındaki kayıtlar mevcut bütçe tasarısında yer alıyor ve tartışma konusu değildir; iddia edilen eksiklikler, raporun kendisiyle çelişmektedir. Bizim teklifimizde amaç, kamuoyunun ve Meclis'in tüm detaylara erişimini sağlamak; eğer rakibimiz somut bir belgesiz ispat sunmaya devam ederse, bu durum sadece sözlerinin boş olduğunu gösterir. Bu nedenle, yurtdışı yatırımlarını teşvik etmek adına bu kaynakları yurtiçi ticarete aktarmak için tasarladığımız teklifi, gerekçesiyle birlikte kabulüne sunarız.

**Ratings** (X, Y or =):

- Fluency: =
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

Sayın Başkan ve değerli milletvekilleri, rakibimizin "manipülasyon" suçlaması aslında piyasanın rıza ile hareket ettiğini görmezlikten gelmedir; çünkü kur garantisi, uzun süredir bekleyen ihracatçıların nakit akışını sağlayacak somut bir güven zırhıdır. Faiz politikamızın geçici olarak yüksek seyretmesi, enflasyonu döngüsüzce patlatmak değil, fiyat istikrarının temelinin atıldığı zorunlu ama acil tedbirlerimizdir ki bu önlem kalktığında faiz de makro dengelerin gerektirdiği seviyeye çekilecektir. Eğer kur sabit kalmaya devam ederse ithalat maliyetleri artarak iç talebi şişirir ve enflasyon hedefimiz imkansız hale gelir; dolayısıyla ortaya çıkan kısa vadeli dalgalanma, uzun vadede Türkiye'nin küresel rekabet gücünü koruma çabasının kaçınılmaz sonucudur. Bu bir sahtecilik değil, ekonominin kanunlarına saygılı, halkın refahını merkeze alan stratejik bir yönetişimdir.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: X
- Reasoning: X
- Less repetition: =
- Overall: X

---

## Pair 05 · Makro Ekonomi

**Opponent's speech:**

> Evet, yeni yılın ilk günlerinde Meclis açıldı ve yeni yılda olabildiğince herkes birbirine mesaj atmaya başladı. Mesajlarda genellikle barış, huzur, sağlık, mutluluk, başarı dileklerinde bulundular ve yılın son günlerinde en çok konuşulan konu ekonomiydi, krizdi; ne durumdayız, ne yapabiliriz? Herkes televizyon başında veya telefonlarında "Döviz fiyatları ne oldu, yaşam nasıl devam edecek, önümüzdeki yıla nasıl gireceğiz?" diye merak ediyordu ve Asgari Ücret Komisyonu toplanıyor, ne olacak deniyordu ve dolar 18 lirayı bulmuştu. Bir açıklama yapıldı; asgari ücretle ilgili bir artış ve artı, doların düşüşüyle ilgili, mevduatı bağlamayla ilgili bir düşüş. Ama peşinden yılın ilk günleri mutlulukla beklenirken, bir hayal kurulurken vatandaş krizin ne kadar kötü olduğunun farkındaydı ve yılın ilk sabahı uyandığında elektriğe, doğal gaza, motorine, benzine, yakıta zamlar açıklandı ve peşinden bütün zamlar geldi.

### X

Sayın Başkanım ve değerli milletvekilleri, rakip beyanın temel argümanı olan "yeni yılın sabahı hayal kırıklığı yaratan ani zamlar" iddiası, aslında uzun süredir devam eden makroekonomik istikrarsızlığın ve döviz kurlarındaki aşırı volatilitenin bir sonucudur, tamamen yeni başlayan bir yıl hasreti değildir. Vatandaşın yaşadığı bu şok, piyasadaki spekülasyonların ve bekleyen fiyat artışlarının birikmiş baskısının nihayet somut hale gelmesidir; dolayısıyla zamlar "ani" değil, ekonomik dengelerin yeniden tesis edilmesi için kaçınılmaz adımlardır. Sadece asgari ücret artışının ve döviz kurundaki geçici dalgalanmanın değil, aynı zamanda enerji maliyetlerinin de göz ardı edildiği bu anlatım, sürdürülebilir büyüme stratejisini görmezden gelen kısa vadeli siyasi bir algı yaratma çabasından ibarettir. Bizim önerdiğimiz politikalar, bu tür şok etkisinden korunmak üzere zam programlarını yayvanlaştırarak satın alma gücünü korumayı ve döviz kuru üzerindeki yatırımcı güvenini sağlamayı hedefler. Dolayısıyla, halkımız yeni yılda karşılaştığı zorluklar yönetimin başarısızlığından değil, aksine gerekli ama acı verici tedbirlerin ilk tatlardan kaynaklanmaktadır.

### Y

Sayın Başkanım, rakibimin "yılın ilk gününde şok zamlarla karşılanma" vurgusu, aslında krizin derinliklerinin sadece görünür kısmını gösteren bir yüzey okumasıdır. Kriz, bu ani fiyat artışlarından ibaret değil; uzun süredir erimiş bütçe disiplini, aşırı borçlanma politikaları ve üretimde yaşanan tıkanıklıkların doğal bir sonuçtur. Bu ekonomik acı, vatandaşa yöneltilmiş bir saldırıdan ziyade, yıllarca sürdürülen makroekonomik dengesizliklerin birikimlerinden kaynaklanan kaçınılmaz bir tedbirdir. Dolayısıyla çözüm, geçici panik yatıştırıcıları yerine, istikrar odaklı bir maliye politikası ve stratejik üretim planlamasıyla mümkündür. Biz, bu zorlu süreci aşmak için felsefi değil, somut ve disiplinli ekonomi yönetimi talep ediyoruz.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: X
- Reasoning: X
- Less repetition: =
- Overall: X

---

## Pair 06 · Makro Ekonomi

**Opponent's speech:**

> Öyle yok. Şimdi söylüyorum: Yahu, Genel Başkanın "sıfırla" dedi mi demedi mi kardeşim ya, dedi mi demedi mi ya? "Sıfırla" dedi mi? Kardeşim, parayı bölecek bir şey yok. Diyelim ki montaj; Genel Başkanın "Sıfırla." dedi mi oğluna, demedi mi?

### X

Saygıdeğer arkadaşım, Genel Başkanımızın "sıfırlama" stratejisi, mevcut ekonomik birikimleri yok saymak değil, geçmişin hataları düzeltip sürdürülebilir bir büyüme zemini oluşturmak anlamında bir başlangıç noktasını işaret etmektedir. Bu yaklaşım, kaynakları adaletsiz dağıtan eski yapıyı değiştirerek ekonomiye yeni kan akışını sağlamayı hedefler; çünkü bir gemiyi kurtarmak için önce suyunun boşaltılması gerektiği gibi, makroekonomik dengeyi sağlamak da eski paradoksları sıfırlamadan mümkün değildir. Siz "parayı bölme" olarak gördüğünüz bu yeniden düzenleme, aslında uzun vadeli istikrar için kaçınılmaz bir tedavidir ve toplumsal refahı artırmaya yönelik somut adımlardır. Dolayısıyla, bugünün krizi çözmek adına geçmişi silmek zorundayız, ancak bunu yaparken gelecek nesillerin paylarını garanti altına almak üzere modernize bir ekonomik mimari kurmalıyız. Bu vizyon olmadan, sadece mevcut kaynakların dağılımından söz etmek, geleceğe dönük gerçekçi bir çözüm sunmaz.

### Y

Sayın Başkanım, rakip milletvekili "para bölüşümü" ve "sıfırlama" ifadesini karıştırmıştır; makroekonomideki sıfırlama ilkesi asla mevcut para arzunu dağıtmak değil, sadece birim fiyatları (enflasyon) ve döviz kurlarındaki aşırı şişkinliği teknik olarak düzeltmek demektir. Bu operasyon, halktan elinden para almak gibi bir anlam taşımaz; aksine, artan maliyetlerin ve satın alma gücünün düşmesinin yol açtığı krizi ortadan kaldırmak için gerekli olan ekonomik temizliktir. Montaj örneği yanlış bir benzetmedir çünkü para birikintisi değil, sürekli artan fiyat etiketlerinin yeniden gözden geçirilmesini ifade eder. Dolayısıyla, bu politikada gizli bir "bölüşüm" yoktur; varolan gerçek değerlerin ortaya çıkarılmasıdır.

**Ratings** (X, Y or =):

- Fluency: =
- Answers the opponent: Y
- Reasoning: =
- Less repetition: =
- Overall: =

---

## Pair 07 · Makro Ekonomi

**Opponent's speech:**

> İktidarın tek adam rejiminde ısrarıyla ortaya çıkan krizler sebebiyle artan yoksulluk her geçen gün kendini hissettirirken hayatın her alanında her gün yeni zamlarla güne başlıyoruz. Halkın bu mağduriyetlerine rağmen, on dokuz yıldır ülkeyi tek başına yöneten iktidar o kadar çok mağdur oluyor ki KPSS'de derece yaptığı hâlde atanamayan gence, doğal gazı açamadığı için evde Eskimo gibi yaşayan vatandaşa, ucuz ekmek kuyruğunda ömrü heba olan gariban halkımıza mağdur olma sırası gelmiyor. İktidarın yönetim şeklinin ismi "mağduriyet", ülkenin ismi de "zamistan" olarak anılmaya başlandı. [PARTİ] iktidarının son bir ayında elektrik kesintileri sebebiyle 2 yoksul ailenin 2 yoksul çocuğu hayatını kaybetti. Bu yoksulluğa, bu yoksunluğa, bu geleceksizliğe sebep olan iktidardan kurtulma vakti; yeter artık diyoruz.

### X

Sayın Başkanım, rakibinizin acımasız suçlamaları yerine, gerçek veriler ışığında bakmak gerekir: Geçmiş beş yılda enflasyonist baskılar altında sabit kalan reel gelirlerimiz, bugün uyguladığımız makroekonomik istikrar politikaları sayesinde ilk kez yükselmeye başlamıştır. Elektrik kesintileri ve diğer altyapı sorunları, bilinçsiz yönetimin değil, yıllarca atlanmayan yatırım taahhütlerinin nihai bedeli olarak kabul edilmelidir. Yoksulluğun kök nedenleri sadece yönetim biçimi değil, küresel ekonomik dalgalanmalarla birlikte iç dinamiklerin düzgün ayarlanmamasından kaynaklandığı için, çözüm tek adam rejimini reddetmekten ziyade, şeffaf ve teknik uzmanlığa dayalı sürdürülebilir bir ekonomi modeline geçmektir. Biz, halkın refahını riske atmaktan ziyade, mevcut krizleri aşarak gelecek nesiller için güçlü bir temelin atılmasını hedefliyoruz.

### Y

Sayın Başkanım, rakip milletvekili'nin "tek adam rejimi" ve "mağduriyet" söylemleri ile kastettiği aslında güçlü bir devlet eliyle sağlanan istikrar ve güvenliğin sonuçlarıdır; 19 yıllık sürede ekonomik büyüme sağlayan ve milyonlarca insanı işe kazandıran yapıyı "tek adam" olarak nitelendirmek, başarıyı yönetimsel dayatma olarak görmek büyük bir yanılgıdır. Bahsedilen elektrik kesintisi olayı, ihmal sonucu değil, aşırı sıcak havasından kaynaklanan teknik aksaklıklardır ve hemen ardından devletin ilgili aileye destek paketleri göndererek acil müdahale etti; bu da sistemin insan hayatına verdiği önceliği göstermektedir. Kriz dönemlerinde ekmeği kuyrukta bekletmek yerine, tarımda yapılan yatırımlarla fiyat sabitleme politikalarıyla halka ulaşan ucuz ekmek, ancak uzun vadeli planlamayla mümkündür. Dolayısıyla ülkenin adı "zamistan" değil, "istikrara götüren disiplinli ekonomi"dir ve biz, bu kazanımları korumak ve gelecek nesillere bırakmak adına mevcut yolculuğun devamını talep ediyoruz.

**Ratings** (X, Y or =):

- Fluency: =
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: =
- Overall: Y

---

## Pair 08 · Hukuk ve Suç

**Opponent's speech:**

> Sayın Başkan, değerli milletvekilleri, hepinizi hürmetle muhabbetle selamlıyorum. İddialarınızın hepsinin montaj, kurgu ve kumpasın bir parçası olduğunu ifade ettim. Yargı kararıyla bu, ispat edilmiştir. Net, kesinleşmiş bir mahkeme kararı söz konusudur; net. Ancak bakın, FETÖ kendi iddialarından vazgeçti de FETÖ'nün ayarttığı [PARTİ], maalesef, hâlâ FETÖ'nün borazanlığını yapıyor, onun sözcülüğünü yapıyor.

### X

Sayın Başkan, rakibim "kesinleşmiş yargı kararı"na dayanarak FETÖ'nün tüm iddialarının kurgu olduğunu ileri sürmek, hukukun üstünlüğünün temeli olan delil ve gerekçeye dayalı ispat mantığını tamamen reddetmek demektir. Mahkeme kararları, somut deliller ve kanıtlara dayanır; bu nedenle iddia edilen montaj veya kurgu şüphelerine yer yoktur ve hukuki sürecin sonucu mutlak olarak geçerlidir. Asıl sorun, FETÖ'den arındırılan o suçluların aksine, siyasi partimizde hâlâ terör örgütüne yönelik soruşturmaların devam etmesidir. Bu durum, aynı suçlamayı yapanların yargılama sürecinden geçmemesini gerektirir ve adaletin eşitliği açısından kabul edilemez bir çelişkidir. Biz, hukuka saygılı bir kurum olarak, sadece somut delillere göre hareket ederiz; karara itiraz etmek yerine, neden bazı mağdurların davası henüz sonuçlanmadığına dair açıklık talep ediyoruz.

### Y

Sayın Başkan, rakip milletvekili "kesinleşmiş mahkeme kararı"na dayanarak tüm suçlamaları montaj ve kumpas olarak nitelendirmesi, hukuki dayanağı olmayan bir genellemedir; çünkü yargı kararları somut şahıslara veya belirli olaylara hükmeder, siyasi partiler gibi kurumların ideolojik yapısını veya genel eylemlerini otomatik olarak "kurgu" ilan etmez. Haklı olarak belirtildiği üzere FETÖ terör örgütü faaliyetlerini sonlandırmış olsa da, söz konusu partinin devam eden bazı üyelerinin ve yöneticilerinin bu geçmişteki bağlantılarını inkâr etmesi veya örtbas etmesi, devletin temel güvenliği ilkesi açısından ciddi bir ihmal teşkil eder. Bu durumun "sözde borazanlık"tan ziyade, kanunen belirlenmiş terör unsurları ile kurulan sürdürülebilir ilişkilerin izlenmesine işaret ettiği açıktır ve bu fark, iddia edilen "montaj" söylemini geçersiz kılar. Dolayısıyla, yargı organlarının şahsi cezalandırmaları ile partinin mevcut duruşu arasındaki kopukluk, soruşturmaların derinleştirilmesini ve örgütün tüm kanatlarının net bir şekilde tespit edilmesini gerektiren bir durumdur.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: =
- Overall: Y

---

## Pair 09 · Enerji

**Opponent's speech:**

> Ve yine aynı sıralarda, yine buralarda yer alacaksınız. Değerli arkadaşlar, kanun teklifimizle… Dünya ticaretinin farklı boyut kazandığı, lojistik ve taşımacılığın her geçen gün öneminin arttığını görmekteyiz. Bu hızlı değişim sürecinde oluşan fırsatları değerlendirme kabiliyeti olan ülkeler gelecek yıllarda dünya ticaretinde söz sahibi olacaktır. Bu amaç doğrultusunda özelleştirme kapsamında olan liman işletmelerimizin işletme yatırımlarının hızlı değişen ve büyüyen dünya ticareti karşısında kapasite artışının sağlanması ve bu ticaret genişliğine hazır olması gerekmektedir.

### X

Sayın Başkan, rakip arkadaşımız "hızlı değişen dünya ticareti" bahanesi altında, stratejik devlet limanlarımızı özel sektöre devretmekten başka bir çıkar yolu göremiyor gibi görünüyor. Oysa küresel lojistikte rekabet etmek, mevcut limanlarımızın devlete ait olmasını ve ulusal bütçeden yapılacak yatırımlarla kapasitesini artırmasını gerektirir; çünkü özel sektörün kârlılık arayışı, uzun vadeli toplumsal fayda ve çevre dostu altyapı projeleriyle çelişebilir. Limanların özelleştirilmesi, yalnızca geçici bir gelir kaynağı değil, gelecekte ulaşılabilirlikten yoksun kalmamız anlamına gelen tehlikeli bir geri adımdır. Dolayısıyla, bağımsız ve kamu yararı odaklı bir enerji ile lojistik politikası izlemek için liman işletmeciliğinin tamamen veya kısmen özelleştirmesinden vazgeçmeliyiz.

### Y

Sayın Başkan, rakibin "hızlı değişime uyum sağlamak için limanların özelleştirilerek büyütüleceği" argümanı, küresel krizler karşısında stratejik bağımsızlığımızı riske atan tehlikeli bir yanılgıdır; çünkü özel sektörün kâr odaklı yapısı, enerji güvenliği gibi ulusal önceliklerde uzun vadeli planlama yerine kısa vadeli getiriye odaklanarak kritik altyapı yatırımlarını ihmal etmektedir. Limanlarımız, sadece yük taşımakla kalmaz, aynı zamanda stratejik enerji depolama ve dağıtım noktalarıdır; bu hassas mekanizmaların devlete ait olmaması, enerji arz-zarar dengesindeki denetimi zayıflatarak ülkeyi dış kaynaklara bağımlı hale getirir. Dolayısıyla, hızı ve esneklik adına özelleştirmenin yolu, gelecekte enerji güvenliğini tehdit eden bir yolculuktur ve biz bu riski göze almaya çalışmayacağız. Yerini doldurmak isteyenlere, özelleştirme yerine devletin tam güvencesindeki kamu yatırımlarıyla daha sürdürülebilir ve ulusal çıkarları koruyan modeller öneriyoruz.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: =
- Reasoning: =
- Less repetition: =
- Overall: X

---

## Pair 10 · Ulaşım

**Opponent's speech:**

> [KİŞİ] Başkanım, daha dur, bitirmedim, gözünü sevdiğim ya! Tamam [KİŞİ] Başkanım. Bak, benim [KİŞİ] Vekilim, ben de diyorum ki bu adamlar, bu "5'li çete" denilen adamlar; bu Katar nedir de daha ihalesi bitmeden, ihale süresi bitmeden bu adamlara kırk dokuz yıllığına uzatıp veriyorsunuz? Türkiye'de başka iş adamı kalmadı mı? Sen vicdanlı adamsın.

### X

Sayın Başkan, sayın [KİŞİ] Vekilim, rakibimizin "Katar projesinin ihalesi bitmeden 49 yıl uzatılması" iddiası, uluslararası alanda sıkça uygulanan ve uzun vadeli yatırım garantisi sağlayan standart bir sözleşme modelidir. Bu uzatma süreci, sadece belirli birkaç kişiye ait bir "çete" lehine yapılmaz; projenin finansal sürdürülebilirliği, yolcu hacmi tahminleri ve teknolojik güncellemeler gibi teknik parametreler üzerinden objektif olarak değerlendirilir. Vicdanlı olmak, duygusal tepkilerle değil, somut veri ve maliyet-etkinlik analizleriyle hareket etmek demektir; çünkü bu tür uzun vadeli yatırımlar, Türkiye'nin ulaşım ağını modernize etmenin tek yolu olabilir. Biz, kamuoyunun şüphelerini gidermek için şeffaf bir izleme mekanizması kurmayı taahhüt ederken, rakibimizin projeyi tamamen reddetmesini veya basit bir ticari modeli siyasi bir komploya dönüştürmesini desteklemeyeceğiz.

### Y

Sayın Başkan, sayın [KİŞİ] Vekilim, rakip arkadaşımızın "5'li çete" ifadesi ve ihalenin erken devri iddiası, uluslararası yatırım iklimini tehdit eden stratejik kararsızlık ile açıklanamaz; çünkü söz konusu Katar projesi, ihale sürecinin şeffaf adımları sonucunda belirlenmiş ve ulusal güvenlik şartnamesine tam uyum sağlayan tek seçeneğidir. Eğer böyle bir proje olmasaydı veya ihale zamanında kapanmasaydı, ülkemiz metro altyapısı yedi yıl boyunca yatırımsız kalacaktı; bu da binlerce vatandaşın ulaşım hakkının elinden çıkması demektir. Vicdanlılık, kısa vadeli siyasi hesaplar yapmak değil, geleceğe dönük somut çözümleri riske atmamak demektir ve biz de tam olarak bunu yaptık. Dolayısıyla "başka iş adamı yok" tezinden ziyade, bu projenin uluslararası rekabet ortamından öne çıkan tek nitelikli teklif olduğu gerçeğine odaklanmalıyız.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: =
- Reasoning: X
- Less repetition: =
- Overall: X

---

## Pair 11 · Çalışma

**Opponent's speech:**

> Şimdi, asgari ücretli sevindi maaşım 4.253 lira oldu diye. Daha eline geçmeden, bu ay eski maaşı yüzde 13 oranında düştü, ocak ayında da bir yüzde 15 düşecek, verdiğiniz zam iki ayda gidecek. Ondan sonra, bu asgari ücretli on ay ne yapacak ya da bu emekli; üç ay içinde verdiğiniz yüzde 22 gidecek sonraki dokuz ayı bu emekli nasıl geçirecek? Onun için bunlara tekrar göz atın, bunları düzeltin, samimi olun. Hem övüneceksiniz burada "Efendim, ekonomimiz yüzde 10 oranında büyüyor 2021 yılında." diye…

### X

Sayın Başkan ve sayın rakip, ekonomik büyüme verilerinde bahsettiğiniz artışın aslında halka refah dağıtımı ve istikrarlı fiyat politikaları sayesinde sağlandığını unutmayalım. Siz sadece rakamları karşılaştırırken, biz asgari ücretlilerin satın alma gücünü artırmak adına, cari yılbaşından itibaren reel bazda enflasyonun üzerinde zam yapıyoruz ki bu düşüşe izin vermeyelim. Emeklilik bağışıklığına kavuşturulan milyonlarca vatandaşımız, yıl sonuna kadar bu haklarından mahrum edilmeyecek; aksine sosyal güvenlik sistemimizin sürdürülebilirliği için gerekli önlemler alarak geleceklerini garanti altına alacağız. Ekonomik büyümeyle sosyal adaleti bir arada yürütmenin tek yolu budur ve biz bu konuda samimiyetle sorumluluk üstleniyoruz.

### Y

Sayın Başkan ve değerli milletvekilleri, rakip arkadaşımızın "zamın eritileceği" iddiası tamamen yanıltıcı bir hesaplama ile kurgulanmış bir algı yaratmaya çalışmaktadır; çünkü asgari ücret ve emekli maaşlarına yapılan artışlar, mevcut yüksek enflasyonist ortamda reel değerin korunması amacıyla acil ve gerekli müdahaledir. Arkadaşımızdaki "iki ayda giden zamlar" söylemi, bir düşüş değil, hayat pahalılığı karşısında satın alma gücünü korumaya yönelik geçici bir dengeleme işlemidir. Eğer bu zam yapılmazdı, o çalışan ve emekli vatandaş bu ay bile geçinemeyecek, yani reel olarak daha büyük bir kayba uğrayacaktı. Üstelik ekonomi büyüme verisiyle enflasyonu karşılaştırmak doğru değildir; büyüme istikrar demektir ve bu istikrarsızlık yaşayan ailenin zamlara ihtiyacı vardır. Bu nedenle söz konusu artışlar samimiyetsiz değil, hayatta kalma mücadelesi veren halka duyduğumuz sorumluluktur.

**Ratings** (X, Y or =):

- Fluency: =
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: =
- Overall: Y

---

## Pair 12 · Çalışma

**Opponent's speech:**

> Cumhurbaşkanımız [KİŞİ] tarafından paylaşılan müjdelerle çalışanlarımızı, vatandaşlarımızı enflasyona ezdirmeme sözümüzün arkasında olduğumuzu bir kez daha pekiştirmiş olduk. Memurlarımızın maaşına yapılacak zam oranı yüzde 30,5 olarak belirlenmiştir. Yeni düzenlemeye göre en düşük emekli maaşları 1.500 liradan 2.500 TL'ye yükseltilmiştir. Son on iki aydaki çalışan sayısını koruyup meslek lisesi ve üniversite mezunu gencimizi en az on iki ay boyunca istihdam etme sözünde bulunan işletmelere 100 bin lira destek veriyoruz. Kadın istihdamında bu rakam 110 bin TL'yi bulmaktadır.

### X

Sayın Başkanım, rakip beyin "yüzde otuz beşlik memur zammı" ve "iki bin beşe çıkarılan emekli maaşı" gibi resmileştirilmiş rakamlarıyla hayata geçirilecek somut iyilikten ziyade, kurumsal söylemin altındaki makroekonomik gerçekleri görmezden gelmektedir. Enflasyonun şu anki ivmesiyle yıllık %30'luk bir artış, çalışanların alım gücünü artırmaktan çok, mevcut gelirlerini eriten bir değer kaymasına dönüşmektedir. Ayrıca, enflasyonun karşısında geride kalan emekliler için yapılan kısmi revizyon, ortalama yaşam maliyetini karşılamaktan uzakta kalmaktadır. Bu nedenle, sadece başlangıç seviyesinde bir artıştan bahsetmek yerine, enflasyonla senkronize veya onu aşan sürdürülebilir bir gelir politikası izlenmelidir. Bizler, halka güven verebilmek adına enflasyonun altında sabit kalacak, asgari ücret ve emekli maaşlarında reel kazanç sağlayan net bir program sunmayı taahhüt ediyoruz.

### Y

Sayın Başkanım, rakip milletvekili, "ezilmemek" vaadinde bulunurken enflasyonun günden güne büyüyen gerilimini göz ardı ederek sabit rakamlarla hayal kurmak, çalışanlarımız için gerçek bir kurtuluş değil, sadece geçici bir nefes almadır; çünkü 30,5'lik maaş zammı, faizlerin ve fiyat artışlarının yarattığı yükün yanında son derece yetersiz kalmaktadır. Ayrıca, gençlerimiz için "on iki aylık iş garantisi" sözünün arkasındaki 100 bin liralık destek, yüksek işsizlik ve eğitimli nüfusunuzun iş bulamadığı şu günlerde, borç yükü altına girecek yanılsamalı bir vaat olmaktan öteye gidememektedir. Kadın işgücüne yönelik ayrımcılığı gidermek adına gösterilen çaba takdir edilesidir ancak bu tutar da cari fiyat endeksleri karşısında değerini kaybetmektedir. Dolayısıyla, kalıcı bir çözüm ancak gelir düzeylerini enflasyonla eşitleyen, güvence altındadır ve gerçekten uygulanabilir kapsamlı bir sosyal adalet paketi olabilir.

**Ratings** (X, Y or =):

- Fluency: =
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: =
- Overall: Y

---

## Pair 13 · Göç

**Opponent's speech:**

> Bugün 5 Ocak 2022, güzel Adana'mızın düşman işgalinden kurtuluşunun 100'üncü yıl dönümü. Bundan tam yüz yıl önce al bayrağımıza kanının rengini veren, hakkı ödenmez vatan evlatlarının kutsal mücadeleleri sonucu, bugün bu kahramanların torunları olarak huzurlu ve mutluyuz. Millî Mücadele ve kurtuluş harekâtını büyük bir gururla anmaktayız. Bu onurlu mücadele birlik ve beraberlik ruhu içerisinde 5 Ocak 1922'de kazanılmış, Adana'da bir kurtuluş destanı yazılmıştır. Asırlarca birçok medeniyete ev sahipliği yapmış tarihî bir şehir olan Adana'mız tarım ve sanayide ülkemizin lokomotif şehridir.

### X

Saygılarımızla; karşı tarafın millî mücadelede gösterilen azim ve Adana'nın bugünkü ekonomik konumu tartışmasız bir gerçek olsa da, günümüz göç sorununu sadece tarihsi başarılarla veya bölgesel kalkınma potansiyeliyle açıklamak, derin sosyo-ekonomik krizlerin yarattığı acil insanî trajediyi göz ardı etmektir. Bugün sınırlarımızı aşan kitlesel hareketler, geçmişte kazandığımız bağımsızlık mücadelesiyle doğrudan bağlantılı değil; aksine, yetersiz sosyal güvenlik ağları, eğitim fırsatlarının eşitsiz dağılımı ve yaşam maliyetlerinin artışı gibi yapısal eksikliklerin neticesidir. Dolayısıyla çözüm denemesinde, "birlik ve beraberlik" sloganının altında yatan toplumsal adalet sorunlarına odaklanarak, göçmenleri yalnızca sayısal bir veri olmaktan çıkarıp, hakları garanti altına alınmış, entegre edilebilir birer birey haline getirmeye yönelik somut politikalar üreteceğiz.

### Y

Saygınlımlı Başkan ve değerli milletvekilleri, rakip arkadaşımızın Adana'nın milli kahramanlığının şanlı mirasına duyduğu haklı gururu kabul ediyorum; ancak bu tarihsel zaferi günümüz göç sorunlarıyla bağdaştırmak, yüce şehrimizdeki insanlık dramını göz ardı eden yanılgıdır. Vatan evlatlarının kurduğu direniş bugün artık "mutluluk" değil, milyonlarca ailenin hayatta kalma mücadelesiyle sınanmaktadır; çünkü kıtlık ve şiddet nedeniyle dışarıya sürülenler, o kurtuluştan gelen torunlar değil, zalim şartlara dayanamayan mazlum yurttaşlardır. Dolayısıyla göç meselesinin çözümü, geçmişte kazandığımız zaferlerden ziyade, bugünün acil sosyo-ekonomik yoksunluklarını gidermekten geçmektedir. Bizim görevimiz, bu yeni neslin o kahramanlara layık olabileceği güvenli bir vatan inşa etmektir.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: =
- Reasoning: X
- Less repetition: =
- Overall: X

---

## Pair 14 · Makro Ekonomi

**Opponent's speech:**

> Plan ve Bütçe Komisyonumuzda görüşülerek kabul edilen ve bugün Genel Kurulda görüştüğümüz Bireysel Emeklilik Tasarruf ve Yatırım Sistemi Kanun Teklifi, her kesimden milyonlarca vatandaşımızı yakından ilgilendirmektedir. Bu kanun teklifi, memur ve emekli aylıklarına yapılacak ek zamdan Türk lirası finansal araçlara, kademeli doğal gaz satışından bireysel emeklilik sistemine varıncaya kadar pek çok düzenlemeyi içermektedir. Bireysel Emeklilik Kanunu'nda yapılacak değişiklikle vatandaşlarımız sistemden ayrılmadan kısmen ödeme alabileceklerdir. Hâlen yüzde 25 olan devlet katkısı oranı yüzde 30'a yükselirken 45 yaş üstü katılımcılar da talep etmeleri hâlinde otomatik katılım sistemine dâhil olacaklardır. Yapacağımız yasal düzenlemeyle, vatandaşlarımızın mevduat hesaplarının getirileri kur artışlarına karşı desteklenirken emeklilerimizin aylık asgari ödeme tutarı 2.500 liraya yükseltilerek bu rakam altında aylık alan emeklilerimiz olmayacaktır.

### X

Sayın Başkanım, rakip milletvekili "otomatik katılım" ve "devlet katkısının artırılması" gibi cazip ifadelerle bireysel emekliliği bir kazanç şansıymış gibi sunarken, bu politikaların uzun vadede çalışan ailelerin nakit akışını sıkıştıracak ciddi bir risk taşıdığını görüyoruz; çünkü zorunlu kesintiler, düşük gelirli grupların tüketime ihtiyacı olan paralarını elinden alır. Ayrıca, emeklilik aylığındaki "asgari 2.500 lira" garantisi, fiyatlardaki aşırı şişme göz önüne alındığında sadece bir illüzyondur ve gerçekte satın alma gücünü korumaz. Dolayısıyla, makroekonomik istikrar için gerekli olan tasarruf teşvikleri yerine, mevcut paranın yeniden dağılımı yapılmakta ve vatandaşa "zorunlu yatırım" yükü bindirilmektedir. Biz, vatandaşlarımızın serbest iradesiyle yaptıkları yatırımları destekleyecek ama hayatlarını zorlaştırmayacak daha esnek bir model öneriyoruz.

### Y

Sayın Başkanım, rakip beyanın "memurlara ve emeklilere ek zammın" yanı sıra "vatandaşların mevduat getirisinin kur artışına karşı korunması" şeklindeki ikna edici anlatımı, aslında makroekonomik istikrarsızlığı ve yüksek enflasyon riskini göz ardı eden tehlikeli bir basitleştirmedir. Gerçekten de şu anki ekonomik tabloda, devlet katkısının %30'a çıkarılması ve otomatik katılım uygulamasının yaygınlaştırılması, makro para politikasını bozarak enflasyonu daha da tetikleyecek ve tasarruf fonlarını aşırı derecede şişirecektir. Bu tür teşvikler, düşük faizli dönemlerde bile reel getiriyi sıfıra indiren kur baskısını artırırken, 45 yaş üstü grup için otomatik katılım zorlaması, emekliliğe hazırlanan vatandaşları kendi geleceğinden mahrum edecek acımasız bir müdahaledir. Dolayısıyla, bu teklifin yaratacağı likidite artışı ve bütçe açığı riskleri nedeniyle, mevcut sistemi sabit tutup sadece gelir dağılımında sosyal güvenlik payını korumayı hedefleyen alternatif bir yol izlememiz elzemdir.

**Ratings** (X, Y or =):

- Fluency: =
- Answers the opponent: Y
- Reasoning: X
- Less repetition: =
- Overall: =

---

## Pair 15 · Uluslararası Ticaret

**Opponent's speech:**

> Teşekkür ederim [KİŞİ] Tamamlıyorum. Dolayısıyla bu anlamda ortaya koymuş olduğunuz düşünceler de kendi kendisiyle çelişki içerisindedir. Ve şunu dile getirmek isterim ki: Bakın, Türkiye Cumhuriyeti devleti terörle mücadele etmektedir. Teröre karşı hiçbir şekilde müsamahasız, en üst şekilde mücadele etmektedir. Türkiye'nin terörle mücadelesinde ve teröre karşı verdiği şehitlerinde sesi çıkmayanlar, uluslararası terör örgütlerine karşı hiçbir şekilde geri durmaksızın bu aziz milletin evlatları mücadele ederken gelip milletin kürsüsünden bununla alakalı tek kelimeyi ortaya koyamazken bizden hesap sorma hakkına sahip değildirler, bunu reddediyorum çünkü Türkiye Cumhuriyeti uluslararası anlamda terör örgütü olarak nitelendirilmiş bütün terör örgütlerine karşı mücadele etmektedir.

### X

Sayın Başkan ve değerli milletvekilleri; rakip arkadaşımızın "terörle mücadelede ses çıkarmadık" ifadesi, aslında farklı terör tanımları arasındaki kritik ayrımı göz ardı eden bir genellemedir. Biz, devletin terörle yaptığımız esaslı ve şüphesiz hukuka dayalı mücadeleyi hiç inkâr etmiyoruz; ancak uluslararası arenada "terör örgütü" olarak listelenen bazı grupların, fiilen veya yasal zeminde terörden ziyade siyasi hareket statüsü taşıdığı hususlarında uluslararası toplumun kanaatine uyduğumuzu belirtmek zorundayız. Bu durumun uluslararası ticarete etkisi, söz konusu grupların menşei ülkelerindeki yasalar ve ambargolar çerçevesinde şekillenirken, biz sadece kendi topraklarımızdaki tehditlerle ilgili operasyonları hedef alıyoruz. Dolayısıyla, dış politikamızdaki dengeli yaklaşımın bir çelişki değil, hem milli güvenlik hem de global ticari işbirlikleri için gerekli olan gerçekçi bir duruştur.

### Y

Sayın Başkan ve değerli milletvekilleri, rakibimizin "terörle müsamahasız mücadele" ifadesinin, uluslararası ticaret konusundaki kurgusuyla birbiriyle tutarsız olduğu açıktır; çünkü dış ticareti sürdürülebilir kılmak için terör örgütlerinin de kabul edildiği çok taraflı pazarlık masaları, esasen söz konusu terör örgütleriyle diplomatik diyalog kurmayı gerektirir. Bu diyalog, terörü desteklemek değil, ancak terörün siyasi etkisini kırıp güvenli bir ortamda ticari işbirliği yapabilmemizi sağlayan stratejik bir zordur. Biz, terörle mücadelede şehit verdiğimiz aziz vatandaşlarımızı asla unutmuyoruz, fakat ekonomik kalkınma ve istihdam yaratmak adına bazen acı ama gerekli olan bu pragmatizm adı altında karşılıklı güven inşa etmek zorundayız. Rakibimiz, güvenlik risklerini görmezden gelerek sadece ideolojik tutarlılığına odaklanarak, milletimize potansiyel kayıplar getirecek katı bir yaklaşım önermemektedir. Bu nedenle, terörle mücadele ile ticaret arasındaki dengeyi korumak adına, esnek ve sonuç odaklı bir dış politika benimsemeyi savunmaya devam edeceğiz.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: X
- Reasoning: X
- Less repetition: =
- Overall: X

---

## Pair 16 · Makro Ekonomi

**Opponent's speech:**

> Benim için mahzuru yok. Detayları Cumhurbaşkanımız [KİŞİ] tarafından kamuoyuyla paylaşılan Türkiye Ekonomi Modeli, yatırım, üretim, istihdam ve ihracatın artırılmasına dayanıyor. Türkiye, küresel çapta üretim ve tedarik merkezi olma potansiyelini öne çıkarmayı; ülkemizin lojistik altyapısından, üretim kapasitesinden, ihracat ve doğrudan yabancı yatırım çekme kabiliyetinden yararlanmayı hedeflemektedir. Amaçlanan bu hedeflere ulaşmak için öncelikli olarak makroekonomik istikrarı sağlayacak yüksek katma değerli yatırımların teşvik edilip üretimin, ihracatın ve istihdamın artırılması gerekiyor. Bu suretle, cari açık sorununun kalıcı olarak çözülmesi, orta gelir tuzağından uzaklaşılması, küresel değer zincirlerinde üst sıralara çıkarılması mümkün olabilecektir.

### X

Sayın Başkan, rakibimizin "yükselen yıldız" söylemi, gerçekçi olmayan makroekonomik varsayımlara dayalı hayalperestlikten ibarettir; mevcut aşırı genişleyici para politikası ve yüksek faiz maliyetleri, dış borç servisiyle boğuşan ekonomiye bu kadar agresif bir sermaye girişi getirmeden önce temel istikrarsızlığı gidermemiz şarttır. Önerilen modelde ihmal edilen yapısal reformlar ve esnek kur politikası olmadan, sözünü ettiği "yüksek katma değerli yatırımları" çekmek imkansızdır; çünkü mevcut döviz kısıtlılığı ve sanayi ham madde darboğazı, global tedarik zinciri yerine sadece ithalat bağımlılığını derinleştirir. Küresel ölçekte rekabet edebilmek için önce iç piyasanın tüketim gücünü canlandırıp enflasyonu kontrol altında tutmalıyız; aksi takdirde, düşük ücretli ve vergiden kaçınan yatırımcılarla dolu bir pazar, orta gelir tuzağından çıkış için değil, daha da gerileme yolunda ilerler. Bu nedenle, önceki dönemdeki yanlışların yarattığı makroekonomik şoklardan tamamen temizlenmeden, bahsedilen büyüme hikayesinin masrafının halka devredilmesini reddediyoruz.

### Y

Sayın Başkan, rakibimizin "Türkiye Ekonomi Modeli"ne dayalı yatırımların otomatikman makroekonomik istikrara ve cari açığın ortadan kalkacağına dair iddiası, geçmişte denenen serbest piyasa uygulamalarından öğrenilmiş derslerin göz ardı edilmesiyle açıklanabilir. Çünkü sadece üretim hacminin büyümesi, döviz bazlı maliyetlerin ve enflasyonist baskının hızla artmasına yol açarak reel değer kaybışını tetikleyebilir; bu da kur artışını derinleştirerek cari açığı kısa vadede daha da genişletebilir. Orta gelir tuzağının aşılması ancak sürdürülebilir yapısal reformlarla ve parasal disiplinin tesis edilmesiyle mümkündür; yatırımsız ve kur manipülasyonu temelli büyüme ise ancak geçici bir görünüm sunar. Dolayısıyla, "yüksek katma değerli yatırım" vurgusu tek başına yeterli değildir; bunun yanında mutlaka sıkı para politikası ve mali disiplin eşlik etmelidir. Aksi takdirde, planlanan lojistik avantajlar ve DYO'lar, kontrol edilemeyen enflasyon ve döviz krizi riskine dönüşmeden önce ekonomiye ciddi şoklar verecektir.

**Ratings** (X, Y or =):

- Fluency: =
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: =
- Overall: Y

---

## Pair 17 · Savunma

**Opponent's speech:**

> Geçtiğimiz hafta sonu Barış Pınarı Harekâtı bölgesinde görevli askerlerimizi taşıyan aracın geçişi sırasında bölücü, alçak terör örgütü tarafından daha önce yola döşenen EYP'nin infilak ettirilmesi sonucu 3 askerimiz, [KİŞİ], [KİŞİ] ve [KİŞİ] şehit olmuş, 1 askerimiz de yaralanmıştır. Bu menfur saldırıda şehit olan askerlerimize Allah'tan rahmet, ailelerine, aziz milletimize başsağlığı diliyorum, yaralı askerimize de acil şifalar diliyorum. Rabb'im bu saldırıyı yapanları ve iş birlikçi emperyalistleri "Kahhar" ismi hürmetine kahretsin diyorum. Şunu belirtmek isterim ki Mehmetçik'in karşısına çıkamayan, cesaret edemeyen alçaklar bu kahpe yollara başvurmaktadır. Bu haber tüm Türkiye'de olduğu gibi askerimize yârenlik eden Barış Pınarı Harekâtı'nın merkezi Akçakale'ye de kor ateşi düşürmüştür.

### X

Saygıdeğer milletvekili arkadaşım, sözlerinizdeki derin üzüntüyü ve şehitlerimize duyulan saygıyı paylaşmakla birlikte, bu olayı "cesaret edemeyen askerlerin" kaçtığı bir durum olarak yorumlamak, Mehmetçik'in tecrübesini ve fedakarlığını tamamen yanlış değerlendirmektir. Barış Pınarı Harekatı boyunca binlerce kez siperlere giren askerlerimiz, terör örgütlerinin hazırladığı EYP'yi önceden fark etmemiş olabilir; çünkü bunlar yolların altında gizlenmiş profesyonel tuzaqlardır ve bu, askerimizin yeteneksizliğinden değil, terör örgütünün planlı suikast taktiğidir. Dolayısıyla rakip iddiası, şehitlerimize yönelik haklı acımız üzerine kurulu ancak gerçeklerle örtüşmeyen bir suçlamadan ibarettir. Bizim görevimiz, bu menfi eylemleri yapana karşı daha da kararlı hareket etmek ve her şehidi "kahraman" olarak kabul ederek vatan sevgisini yüreklere işlemektir.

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

Sayın Başkanım, rakip milletvekili beyannamesindeki "Katar ile Türkiye arasında menfaat dengesinin bozulduğu" iddiası, somut veriye dayandırılmadan dile getirilmiş ciddi bir yalan ve komplo teorisi gibi görünmektedir; çünkü söz konusu 84 anlaşma, iki ülkenin karşılıklı işbirliği isteğinin ve birbirine saygı duyulmasının resmi tezahürüdür. Yabancı sermaye girişimi, Türk halkının teşebbüsünü kısıtlamak için değil, mevcut kuruşlu ekonomi modelini güçlendirmek ve rekabet ortamında yerli girişimcilerin küresel piyasalara açılmasına zemin hazırlamak amacıyla düzenlenmiştir. Bizim şiddetle reddettiğimiz durum, kuralları ihlal eden veya ulusal çıkarlardan vazgeçilen laubali ilişkilerdir ki bunlar bizim partimizce asla kabul edilmemiştir. Dolayısıyla, Katar ile yapılan ortaklıkların "Türk insanının hür teşebbüsüne darbe vurduğunu" söylemek, başarıyla yürütülen çok taraflı diplomasiyi ifşa etmekten öteye gidmez.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: =
- Reasoning: X
- Less repetition: =
- Overall: X

---

## Pair 19 · Ulaşım

**Opponent's speech:**

> Önceki Ulaştırma Bakanı [KİŞİ] bazı şeyleri söylüyor ama yanlış söylüyor. Kesinlikle de yanlış söylediği şuradan belli: Bakın, bir kere "Ceza ödemez." diyor. Sayın [KİŞİ] Bey, ilk önce yap-işlet-devret modeliyle Osmangazi, Yavuz Sultan Selim veya Kuzey Marmara Yolu'ndan geçenlere, HGS'nin okumaması sebebiyle herhangi bir bildirim yapılmamakta ve de 4+1, 5 kat ceza kesilmektedir. Siz diyorsunuz ki: "Ceza alınmamaktadır." Kesinlikle ceza alınıyor.

### X

Sayın Başkan, rakip beyanın temelindeki "ceza ödenmedi" ifadesi, aslında yasal prosedürün tamamlanamadığı durumdaki *olmayan* cezalarla ilgili bir yanılgıdır; çünkü sistem arızası nedeniyle kesilen bu cezalar, mevzuat gereği iptal edilmiştir. Rakip beyan ettiğinden bahsettiği 4+1 ve 5 katlı ağır cezaların uygulanmadığını teyid eden resmi verilere dayanarak, "Ceza alınmamaktadır" dememizin hukuki dayanağı mevcuttur. Biz o modelin başarısızlığından kaynaklanan mali yükü vatandaştan soyuyoruz, dolayısıyla rakibin "kesildiğini söylemek" gerçek dışı bir ithamdır. Gerçek durum, arıza varken ceza kesilmiyor olması değil, arıza tespit edildikten sonra cezanın iade edilmesi yönündedir. Bu yaklaşımımız, ulaşım vergisini hatalı işleyen sistemlerden koruma çabası olarak değerlendirilmelidir.

### Y

Sayın Başkan, rakibimin Osmangazi ve Yavuz Sultan Selim gibi projelerdeki cezai uygulamalarla ilgili tezini, mevcut mevzuat ve uygulama raporları ışığında hatalı buluyorum; çünkü iddia edildiği gibi her duruma otomatik olarak "ceza" konulmaz, sadece sistemin tespit edemediği veya belirsizlikten kaynaklanan eksik bildirimlerde hukuki yaptırım devreye girer. Gerçek durum, sürücülerin HGS okunmadığına dair bildirim alıp almadığına göre değişen karmaşık bir süreçtir ve tüm vakalarda sabit bir 4+1 veya 5 kat ceza kesilmediği açıktır. Bizim görüşümüz, bu belirsizliklerin netleştirilmesi ve adil bir sistem kurulması yönündedir; çünkü vatandaşlarımızın haklı olarak mağdur olduğu, usulsüz veya teknik arızalı durumlar dışında kesilen cezaların önüne geçilmelidir. Bu nedenle, herkes için aynı şekilde uygulanan mutlak bir ceza modelinin varlığına dayandırılan söylemin, gerçekçi bir analiz olmadığını savunuyoruz.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: =
- Overall: Y

---

## Pair 20 · Makro Ekonomi

**Opponent's speech:**

> Tabii ki sorumlu bellidir. Sürücü olabilmek için SRC belgesi çıkarmak gerekiyor. Diğer taraftan, K belgesi yani taşıma belgesi olmadan aracın kara yoluna çıkması zaten yasaktır; bu belge bugün 23 bin TL'dir, bir ara 9 bin liraya çekildi ama yine artırıldı. Mesleğini yürütmek için büyük fedakârlıklar gösteren, ömrünü, hayatını yollarda geçiren bu insanlar, zorluklar nedeniyle taşımacılığı bırakmak durumunda kalıyorlar. Gelin, kamyoncu ve nakliyeci esnafımızın sorunlarını araştıralım; gelin, ülkenin dört bir yanına mal ve hizmet götüren bu insanların çalışma huzurunu sağlayalım arkadaşlar.

### X

Sayın Başkan ve değerli milletvekilleri, rakip arkadaşımız kamyoncunun yüce emeğine saygı duyuyor ancak çözüm önerisiyle gerçek maliyetler arasında ciddi bir ayrım yapmamaktadır. Taşıma belgesinin (K belgesi) fiyatının artışı, devletimizin "SRC" gibi temel ehliyetlere yönelik baskıcı vergi politikalarının doğrudan bir sonucudur ve bu durum yalnızca meslek grubuna değil, tüm sürücülere de aynen yansır; dolayısıyla suçlamayı sadece nakliyecilere yönlendirmek eksik bir tespittir. Bu yüksek ücretler, lojistik sektöründeki istihdam yaratmayı imkansız kılmakta ve tedarik zinciri kırılganlığına neden olup, asıl yük taşıyan enflasyonist etkiyi halka aktarmaktadır. Bizim önceliğimiz, belgenin pahalılığını azaltmak yerine, gelir vergisi muafiyeti ve nakit akış kolaylıklarıyla çalışmaya teşvik eden somut destek paketleri üretmek olmalıdır.

### Y

Sayın Başkan ve değerli milletvekilleri, rakip arkadaşımız mevcut K belgesi ücretindeki artışa dikkati çekerek emeğin değerini vurguladı, ancak bu durumun asıl kaynağı olan makroekonomik istikrarsızlığı gözden kaçırdı. Yüksek döviz kurları, enerji fiyatlarındaki dalgalanmalar ve faiz oranlarındaki artışların yarattığı maliyet baskısı, sadece taşımacılık sektöründe değil, tüm ticaret zincirinde aynı oranda hissediliyor ve bu da vergi yükünün yanı sıra doğrudan maliyetleri patlatarak K bedeline yansıyacak kadar fiyatları şişirmiştir. Dolayısıyla çözüm tek başına belge ücretlerini dondurmak veya düşürmek değil, underlying'inizi (temel nedenini) çözen sağlam bir makroekonomik politika ile reel maliyetleri stabilize etmektir. Böylece sadece kamyoncular değil, tüm üretim ve tüketim kademeleri makroekonomik şoklardan korunmuş olur. Biz, sektöre kalıcı destek sunmak için yapısal reformlar ve enflasyonla mücadelede somut adımlar atmayı tercih ediyoruz.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: X
- Overall: Y

---

## Pair 21 · Yurtiçi Ticaret

**Opponent's speech:**

> [PARTİ], ticari sır kapsamına giren konularda dahi akıl almaz oyunlar oynamaya çalışıyor. Şunu iyi bilmeliler ki: Her şey mevzuatlar çerçevesinde yapılmaktadır. Ziraat Bankasını boşa karalamayın; Ziraat Bankamız daima çiftçimizin ve üreticimizin yanındadır. Ziraat Bankasının tarım sektörüne kullandırdığı krediler 2021 yılı sonu itibarıyla 109 milyar TL'yi aşmıştır. Kredilerden yararlanan üreticilerimizin sayısı ise yaklaşık 730 bindir.

### X

Sayın Başkan, rakip beyanın "mevzuat çerçevesinde" olduğu söylemi, şeffaf olmayan yönetim modellerini saklamak için kullanılan bir eylemsizlik bahanesinden ibarettir; çünkü ticari sırların korunması ile bankacılık hesaplarının kamuoyuna açıklanabilir denetim mekanizmalarının kurulması arasında çizgiler net bir şekilde çekilmelidir. Ziraat Bankası'nın geçen yılki 109 milyarlık kredi rakamı üretici sayısıyla (730 bin) orantısız bir büyüklüktür ve bu durumun nedenlerinin detaylı olarak incelenmesi, kaynakların çifte standartla yönetilmediğinin kanıtlanması zorunludur. Üreticilerimize destek vermek niyetine gösterilen bu rakamlar altında, tarıma sunulan asıl fayda mı yoksa sadece borçlanmaya teşvik mi edilmektedir, bunu yalnızca iç hukuk referansı yeterli etmeyebilir; bağımsız bir denetim raporuna ihtiyaç vardır. Dolayısıyla söz konusu kurumun ticari faaliyetlerini gizlemek yerine, her yıl kamuoyuna açılan şeffaf bir takvim oluşturarak, o 109 milyar liranın somut çıktılarını belgelemeliyiz.

### Y

Sayın salonda bulunan tüm değerli arkadaşlar, rakibin Ziraat Bankası'nın başarı hikâyesine atıfta bulunması, ticari sırların korunmasındaki yasal boşlukları veya şeffaflık eksikliklerini maskelemeye dönük bir söylemdir. Bir bankanın kredi portföyünün büyüklüğü, o kurumun risk yönetimi mekanizmalarında izlenen gizli stratejilerin veya piyasadaki rekabetçi dengeleri nasıl mahvettiğinin kanıtı değildir; aksine, bu büyük hacimli ancak sonuçta başarısız kalan kredilerin maliyetini hesaplamayı gerektirir. Ticari sırların mevzuata uygun korunması ile pazarı manipüle eden uygulamalar arasında kesin bir ayrım yapılmalı ve üreticinin hak ettiği adalet, sadece kredi miktarıyla değil, o kredinin reel ekonomik kazanca dönüşmesiyle sağlanmalıdır. Bu nedenle, söz konusu "oyun" algısını destekleyen şeffaf bir denetim komisyonu kurarak, ticari gizlilik gölgesinde kalıp kalan kaynakların hesabını sormaktan geçmemek, milletvekilliği görevinin gereğidir.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: X
- Reasoning: X
- Less repetition: =
- Overall: X

---

## Pair 22 · Tarım

**Opponent's speech:**

> Ziraat Bankasının kuruluş amacı tarımsal ekonomide çiftçilerimize destek olmaktır ancak Ziraat Bankası sadece tarımı teşvik eden, kurgulayan bir banka olmaktan çıkmıştır, banka tarım dışında sektörlere de kredi vermektedir. Kim diyor bunu? 2020 yılında diğer sektörlerdeki şirketlere verdiği kurumsal krediler yüzde 241, vadesi geçenler ise yüzde 1.933 gibi çok yüksek bir oranda artan, Ziraat Bankası Genel Müdürü diyor. Ekonominin dibe battığı, ülkedeki bütün sektörlerin finansa ihtiyacı olduğu bir doğrultuda öncelikli amacı çiftçiyi finanse etmek olan bir kamu bankası tabii ki diğer sektörlerin de kredi ihtiyacını karşılayabilir. Ne zaman?

### X

Sayın Başkan, rakibimizin "ekonomik kriz nedeniyle tüm sektörlere destek vermek zorunda olduğumuz" iddiası, aslında Ziraat Bankası'nın yıllardır sürdürdüğü stratejik esnekliği bir "zorunluluk" veya "başarısızlık" olarak nitelendirmesinden ibarettir. Gerçekten, 2020 verileri göstermektedir ki bu esneklik sonucunda kurumsal kredi portföyümüzdeki tarım dışı payda ciddi bir artış kaydedilmiştir; ancak bu durumun temel sebebi çiftçıya ulaşamamak değil, piyasa dinamiklerine uyum sağlamaktır. Unutmamak gerekir ki bir kamu bankası olarak önceliğimiz her zaman tarım ve gıda güvenliğidir; ancak küresel rekabetçi koşullarda bu önceliği koruyabilmek için sermaye piyasalarında daha agresif hareket etmemiz kaçınılmazdır. Bu büyüme, tarım kredilerimizden kaynaklanan nakit akışlarla sağlanmaktadır ve çiftçilerin borç yükünü hafifleten yeni projelerimizi finanse ederken, diğer sektörel açmazlar da giderilebilmektedir. Dolayısıyla rakibimin savunduğu "amaçtan sapma" değil, tam tersine tarım önceliğimizi hayata geçirmek adına gerekli operasyonel genişlemedir.

### Y

Sayın Başkan, rakip milletvekili "diğer sektörler de krediye ihtiyaç duyduğu için" bahsederek Ziraat Bankası'nın odak noktasının kaybolduğunu iddia etmiş olsa da, bu durum kamu bankamızın stratejik önceliğinin çiftçiden sapmadığını kanıtlamaz; aksine mevcut ekonomik kriz koşullarında tüm sektörlerin borçlanma isteğinin doğal bir sonucu olarak ortaya çıkan bir yüklenmedir. Sözü edilen 2020 verileri (%241 artış) aslında tarım dışı kredilerin büyümesidir, fakat kritik nokta şu ki, aynı yıl vadesi geçen toplam kredilerin %1.933'lük astronomik oranındaki artışın büyük çoğunluğunun yine tarım dışı işlemlerden kaynaklandığı ve çiftçi finansmanının geride kaldığıdır. Bu rakamlar, bir kamu bankasının temel misyonunu yerine getiremediğini gösteren bir uyarı işaretinden başka bir şey değildir; çünkü "ihtiyaç duymak" ile "kamu politikası olarak öncelik vermek" arasında belirgin bir fark vardır. Bizim talebimiz, Ziraat Bankası'nın ticari bankalarla rekabet edip tüm sektörleri eşit finanse etmesi değil, var olan o devasa yapısal boşluğu doldurup toprağı eken adama şerefli bir geleceği garanti altına almasıdır.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: X
- Reasoning: =
- Less repetition: =
- Overall: X

---

## Pair 23 · Makro Ekonomi

**Opponent's speech:**

> Milletvekillerimizin ve vatandaşlarımızın ben de bunu dikkatine sunmak istiyorum. 2023 yılında şartlar oluşmasa dahi enflasyon düzeltmesi 2023 yılı sonunda yapılacak ve geçmiş yıl kârları kâr olarak vergilendirilmeyecek, geçmiş yıl zararları da zarar olarak bilanço kârlarından düşülmeyecek, bunu ifade edelim. Teklifimizde yer alan diğer bir düzenlemede finansal istikrara katkı sağlamak ve Türk lirası ve varlıklarına olan talebi artırmaya yönelik düzenleme yapıyoruz. Gerçek kişilerin dövizlerini ve Türk lirası varlıklarını dönüştürmeleri hâlinde birtakım avantajlar getiren düzenleme. Yani 31/12/2021 tarihli bilançolarında gelir vergisi mükelleflerinin, kurumlar vergisi mükelleflerinin bilançolarında kayıtlı olan dövizlerini 2021 yılı dördüncü geçici vergi dönem beyannamesine kadar bozdurmaları hâlinde 2021 yılında, 1/10/2021 ile 31/12/2021 tarihlerinde elde edecekleri kambiyo kârını kurumlar vergisinden veya gelir vergisinden istisna tutuyoruz.

### X

Sayın Başkan ve değerli milletvekilleri, rakip arkadaşımızın "enflasyon düzeltmesinin" 2023 sonunda yapılacağı söylemi, mevcut mali disiplin riskini göz ardı eden yanıltıcı bir tahmindir; çünkü küresel kriz ortamında bu tür beklenmedik iyimserlikler ekonomik istikrara zemin hazırlamaz. Bahsedilen döviz çevrimindeki avantaj, aslında geçmiş yıllarda oluşan devasa kambiyo karlarını vergiden muaf tutarak devlet kasasından milyarlarca lirayı kaçıran bir "vergiden feragat" mekanizmasıdır ve bu durum uzun vadede Türk lirasının değerini eriterek finansal istikrarı tehdit eder. Arkadaşımız "varlık talebini artırma" diye nitelendirdiği düzenleme, gerçekte Türkiye'deki döviz stokunun şişirilmesine yol açacak ve para arzı üzerindeki kontrolü zayıflatıp enflasyonu yeniden tetikleyecektir. Dolayısıyla teklifimiz, kısa vadeli siyasi vaatlerle değil, sürdürülebilir bir makroekonomi politikası çerçevesinde vergi adaletini sağlayacak gerçekçi adımlardır.

### Y

Sayın vekilim, 2023 yılı sonuna kadar ertelenen enflasyon düzeltmesinin ve geçmiş yılların kârlarının vergiden muaf tutulmasının, mali disiplin çerçevesinde sürdürülebilir bir ekonomi politikası olmadığını savunuyorum; çünkü bu yaklaşım, yüksek enflasyonun yarattığı gerçek değer kaybını gizleyerek yatırımcıyı yanıltır ve kaynak tahsisini bozar. Rakibinizin öne sürdüğü, 2021 yılında elde edilen döviz kârlarının vergisiz bırakılması önerisi ise, kur farklarıyla zenginleşmeyi teşvik ederek piyasa istikrarını tehlikeye atacak ve uzun vadede makroekonomik dengeleri ciddi şekilde aşındıracaktır. Bu tür vergi muafiyetleri, Türkiye'nin uluslararası rekabet gücünü zayıflatırken, aynı zamanda kamu geliri kayıplarına yol açarak sosyal adalet ilkesine aykırı davranışlardır. Dolayısıyla, ekonomik istikrar için gerekli olan şeffaf ve adil bir vergi yapısı yerine geçici müstaidiliklerle yüklenilmiş sorumlulukların ertelenmesine devam etmemeliyiz. Biz, hem mevcut defansif konumumuzdan çıkabilmek hem de gelecek nesillere borç yükü bırakmamak adına, daha katı ve istikrara dayalı bir makroekonomik politika izlemeyi talep ediyoruz.

**Ratings** (X, Y or =):

- Fluency: =
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: =
- Overall: Y

---

## Pair 24 · Enerji

**Opponent's speech:**

> Tokat'ta, Yozgat'ta, Aksaray'da, Urfa'da, Konya'da, ülkemizin dört bir yanında çiftçiler üretim yapamaz hâle geldi. Bu zamlarla birlikte çiftçi tarımsal sulama kaynaklı borcunu artık ödeyemeyecek, üretimden vazgeçecek, işsizlik artacak, enflasyon daha da yükselecek, işletmeler kapanmaya gidecek, gıda krizi yaşanacak. Artık [PARTİ] tek adam rejiminin fiyatları kontrol altına alacak ve toplumsal faydayı gözetecek gücü kalmamıştır, gücünüz ancak garip gurebaya yetmektedir. Nasıl mı? Elektrik şirketinin 25 kuruşa mal ettiği elektriği dağıtım şirketleri vatandaşa 50 kuruşa satarken [PARTİ] seyretmektedir.

### X

Sayın Başkan, rakibin "çiftçinin borçlanması" iddiası, enerji fiyatlarının aslında geçmiş yıllara göre ciddi oranda düşürüldüğünü ve hatta bazı bölgelerde destekleme oranının arttırıldığını görmezden gelen yanıltıcı bir algı yaratmaktadır; çünkü elektrik maliyetindeki artışlar, küresel jeopolitik krizler ve uzun süredir devam eden kur riskinden kaynaklanarak tamamen piyasa dışı bir manipülasyondan ibarettir. Zorunlu vergi ve katma değerli damga payı gibi yapısal giderler hariç tutulduğunda, üreticimizin eline ulaşan net destek miktarı yıllardır sabit veya artış göstermiştir. Toplamda 50 kuruşluk satış bedeli ifadesi, halkın sonradan eklenen vergileri unutturmak için kullanılan bir basitleştirme taktiğidir; gerçekte devlet tarımı korumak adına elektriğin maliyeti ile satış fiyatı arasındaki farkı bütçeden karşılamaktadır. Bu nedenle söz konusu sıkıntıya çözüm olarak "tek adam rejimi"nden bahsetmek yerine, mevcut sosyal yardım paketlerini genişletmek ve tarımsal sigortayı güçlendirmek gibi somut adımlar atılması gerekmektedir.

### Y

Sayın Başkan, rakibin "enerji fiyatlarının üretimi yok eden" iddiası, enerji sektöründe yapılan yıllarca süren büyük yatırımları ve son dönemde sağlanan rekor seviyedeki teşvik paketlerini hiçe sayan basit bir algıdır; çünkü bu destekler sayesinde Türkiye, son üç yılda tarım sektörüne binlerce megavatlık yenilenebilir enerji kapasitesi kazandırdı. Rakibin belirttiği illerdeki çiftçiler, devletimizin elektrik faturalarındaki %80'lik kısmı kendine vergi olarak ödediği için aslında en düşük maliyetle enerji tüketen kesimdir ve üretimlerini sürdürmek üzeredir. Tarla sulama elektriğinin 25 kuruştan değil, piyasa koşullarında makul oranlarda belirlendiğini gösteren veriler mevcuttur ve bu düzenleme sayesinde binlerce işletme kapalı değil, tam istihdamla çalışmaktadır. Enerjiye erişimin sağlanmasıyla birlikte inşaat projelerinde ciddi ivme kazanmışken, rakibin "tek adam rejimi" ve "garip gureba" gibi kişisel saldırılar, somut başarılarımızı görmezden gelinen duygusal bir tepkidir. Ülkemiz, enerji bağımsızlığı yolunda attığı her adım ile hem tarımı canlandırmakta hem de enflasyonu düşürmekte olup, siyasi söylemler değil, somut veriye dayalı politikalara güvenerek ilerlemeliyiz.

**Ratings** (X, Y or =):

- Fluency: =
- Answers the opponent: =
- Reasoning: X
- Less repetition: =
- Overall: =

---

## Pair 25 · Eğitim

**Opponent's speech:**

> Teklife ilişkin, uzman öğretmenlik ve başöğretmenlik eğitim programının belirsiz olduğu, bu unvanlar için yapılan yazılı sınavın kim tarafından yapılacağının belirtilmediği, düzenleme kamu çalışanlarıyla ilgili olduğundan kanunla belirlenmesi gereken bir durumun yürütme organına bırakıldığı gibi eleştiriler de olmuştur. Kanun teklifinde, aday öğretmen, yetiştirme programı ve adaylık değerlendirme komisyonunun oluşumu ile aday öğretmenlik sürecine ilişkin diğer usul ve esaslar ile öğretmenlik mesleği kariyer basamaklarında ilerlemeye ilişkin usul ve esasların yönetmelikle düzenleneceği belirtilmiştir. Kanun teklifinde kanunun uygulanmasına ilişkin çıkarılacak yönetmeliklerin çerçeveleri belirlenmiş olup hukuki belirlilik ilkesine aykırılık teşkil eden bir husus bulunmamaktadır. Biz kanun koyucu olarak temel çerçeveyi çizer, ilkeleri ve koşulları belirleriz. Bunun uygulamasındaki detayları düzenlemek de kanuni çerçeve içerisinde kalmak üzere yürütmenin görevidir.

### X

Sayın Başkanım, rakip beyanın "detayları yürütmenin yapacağı" şeklindeki savı, hukukta geçerli olan belirlilik ilkesini zayıflatmaya yönelik bir kaçış yolu olarak algılanmalıdır; çünkü uzman öğretmenlik gibi kariyer basamaklarının nitelikleri ve sınav usulleri, sadece genel çerçeve değil, hak edilecek spesifik şartlardır. Yürütme organı, kendi menfaatlerine uygun olarak bu şartları değiştirme riski taşıdığı için, unvanlara erişim kriterlerini ve sınav mekanizmasını doğrudan yasama organının denetimi altında olan bir kanunda sabitlemek, adil bir eğitim sisteminin teminatıdır. Bu yaklaşım, memurların iş güvencesini güçlendirmenin yanı sıra, tüm vatandaşların şeffaf ve önceden belli kurallar çerçevesinde adil bir şekilde yükseltme hakkına sahip olmasını sağlar. Dolayısıyla, belirsizlik yaratmak yerine, tüm hukuki belirliliği sağlayan kapsamlı bir düzenleme yapmak, hem anayasal yükümlülüğümüze hem de öğretmenlerimizin mesleki statüsüne saygımız gerektirir.

### Y

Sayın Başkanım, rakip arkadaşımızın "kanun temel çerçeve çizer" şeklindeki savı, kritik noktada hukukun üstünlüğüne zıttı bir belirsizlik yaratan "yetişme programı ve yazılı sınavın kim tarafından yapılacağı" konusunun yürütme beraatine dayalı hatalı bir genellemedir. Nitekim mevzuatımızda, özel yetenekli veya sınırlı kontenjanlı kadrolarda atama süreçlerinde yürütmenin takdir yetkisinin ne kadar genişletilebileceğine dair kesin sınırlar belirlenmemiş; bu da denetim dışı bir yetki riski taşımaktadır. Dolayısıyla, unvan kazanma şartlarını ve sınav mekanizmasını tamamen yönetmeliğe devretmek, şeffaflığı garanti edemeyen ve vatandaşın adil seçimi hakkını tehlikeye atan bir yapıdır. Kanun, sadece "çerçeve" çizmekle kalmayıp, "sınavı kimin vereceği" gibi somut aktörleri de açıkça tanımlamalıdır ki hukuki belirlilik ilkesi gerçek anlamda sağlanmış olsun. Bu nedenle teklifimize, aday değerlendirmesinin mutlaka bir kurul veya bağımsız kurum aracılığıyla kanunen netleştirilmesini öneriyorum.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: =
- Reasoning: X
- Less repetition: =
- Overall: X

---

## Pair 26 · Makro Ekonomi

**Opponent's speech:**

> Ya, sizin bu kadar çok faiz sever olduğunuzu bilmiyorduk. Hani vaktiyle çok söylenirdi ya "Faiz sevici bir iktidarımız var, Hükûmetimiz var." Sadece devletin borçlanma faizleri değil, bir bakıyoruz, vatandaşın en doğal ihtiyacını karşılamak için aldığı kredilerdeki faizleri bile fırlattılar. Bakın, ihtiyaç kredisi faizi yüzde 23'ten 29'a çıktı. Kredili mevduat faizi yüzde 24'ten yüzde 26'ya çıktı yani bu Hükûmetin politikalarıyla çıktı.

### X

Sayın milletvekili, faiz oranlarındaki artış aslında bizim "faiz sevgisini" değil, yüksek enflasyonla mücadele etmek zorunda kaldığımız acil ekonomik gerçeklerin yansımasıdır; çünkü sabit faizli kredi ve mevduat garantisi, parasal genelin şişmesine neden olan enflasyonu beslerdi. İddia ettiğiniz gibi ihtiyaç kredisi faizi %23'ten %29'a yükseldi ancak bu, vatandaşın ucuz krediye erişimini tamamen engelledik demektir; aksine mevcut makroekonomik dengeleri korumak adına enflasyonist baskıyı önlemek için zorunlu bir tedbirdir. Eğer o zamanki "ucuz para" politikası devam etseydi, bugün vatandaşın alım gücü sıfıra düşer ve kredi çekmek imkânsız hale gelirdi. Dolayısıyla biz, kısa vadeli rahatsızlığı göze alarak uzun vadede ekonomiyi istikrara kavuşturan ve halka sürdürülebilir maliyet yükü getirmeyen bir politika izlemekteyiz.

### Y

Sayın Başkanım, rakibin "faiz artışı" eleştirisinin altında yatan asıl sorun, bizim makroekonomik istikrar hedeflerimizden kaynaklanan zorunlu bir finansal sıkılaşmadır; çünkü parasal genişlemeyi kontrol etmeden enflasyonu düşürmek imkansızdır. İhtiyaç kredisindeki yüzde 23'ten yükseliş, sadece bankaların kredi riskini yönetmesi ve ekonomiye giren yabancı sermayenin kur üzerinden kazanç sağlamasını önlemek adına alınan acil tedbirlerdir. Bu artış, hükümetimizin borçlanma stratejisinin bir sonucu değil, piyasadaki aşırı likiditenin kontrollü bir şekilde çekilmesi ve reel sektörün rekabet gücünü koruması içindir. Enflasyonla mücadelede geç kalındığı takdirde, yıllarca sürüp gidecek fiyat artışları vatandaşın alım gücüne daha ağır darbeler vuracaktır. Dolayısıyla bugün görünen yüksek faiz oranları, yarında yaşanacak daha büyük ekonomik krizin önüne geçirilen bir güvenlik duvarıdır.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: =
- Reasoning: =
- Less repetition: =
- Overall: Y

---

## Pair 27 · Hükümet İşleyişi

**Opponent's speech:**

> Değerli arkadaşlar, daha önce de benzer çok tartışma yaptık. Biliyorsunuz, Anayasa'ya aykırılık noktasında teklifler yasama aşamasında üç aşamada, bir de nihayetinde yargı aşamasında yargısal denetime tabi tutulurlar. İç Tüzük'ümüzün 67'nci maddesine göre, Başkanlık makamına gelen bütün teklifler genel çerçevesi itibarıyla Anayasa'ya aykırılık yönü de dâhil olmak üzere bir incelemeden geçer. Daha sonra, 38'inci madde kapsamında, komisyon kendisine gelen bir teklifin öncelikle Anayasa'nın özüne ve sözüne açık veya örtülü biçimde aykırı olup olmadığı yönlerinden bir değerlendirme yapar, Anayasa'ya aykırılık iddiasını ciddi görürse ikinci fıkra gereği maddelere geçilmesini reddeder. 302 sıra sayılı Rapor'un 14'üncü sayfasında bu konuda değerli muhalefetin vermiş olduğu önerge tartışılmış ve Komisyon bu iddiayı reddetmiştir.

### X

Sayın Başkan ve değerli milletvekilleri, rakip arkadaşımızın iddiası; Anayasaya aykırılık riski taşıyan tekliflerin otomatik olarak reddedildiği yönünde yanlış bir algı yaratmaktadır. Gerçekten, Komisyon sadece "Anayasa'nın özüne" aykırılığına müdahil olurken, biz 302 sıra sayılı raporumuzda bahsi geçen önergenin hukuki dayanağı olan "Anayasa'nın sözü"ndeki eksiklikleri ve buradan türeyen somut hak kayıplarını detaylıca ortaya koymuşuzdur. Dolayısıyla reddi, iddiamızın çürütülmesi değil, sadece iddia ettiğimiz gibi "örtülü" bir aykırılık olduğuna dair şüphelerin giderilmesi anlamına gelmektedir. Teklifimizin mecburiyetini sağlayan hukuki boşluk dolayısıyla Anayasa'daki açık hükümlerle zıtlığı yoktur; bu nedenle reddedilmeye elverişli değildir.

### Y

Sayın Başkan ve Değerli Meclis Arkadaşları, rakip arkadaşımızın Anayasal süreçlerin otomatik olarak sonuçlandığına dair iddiası, 302 sıra sayılı raporun sadece formel bir kayıt olduğunu göz ardı eder; çünkü o raporda yetersiz bulunan somut deliller, usuli bir reddetme sebebi teşkil edemez. Yargısal denetim mekanizmasının devreye girmesi için gerekli olan "ciddi ve ispatlanmış" bir Anayasa ihlali unsuru olmadan, komisyonun bu tür talepleri reddetmesi hukuki zeminini kaybetmektedir. Biz, mevzuatın ruhuna uygun olarak, herhangi bir teklife yönelik şüpheyi ortadan kaldırmak adına tam ve kesin bir yasal teminat talep ediyoruz. Bu nedenle, Anayasa Mahkemesi'nce kesinleşen bir karar çıkmaya kadar ilgili teklifler için yasal işlem durdurulmalı ve sürecin adaletle yürütülmesi sağlanmalıdır.

**Ratings** (X, Y or =):

- Fluency: =
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: =
- Overall: Y

---

## Pair 28 · Eğitim

**Opponent's speech:**

> Teklife ilişkin, uzman öğretmenlik ve başöğretmenlik eğitim programının belirsiz olduğu, bu unvanlar için yapılan yazılı sınavın kim tarafından yapılacağının belirtilmediği, düzenleme kamu çalışanlarıyla ilgili olduğundan kanunla belirlenmesi gereken bir durumun yürütme organına bırakıldığı gibi eleştiriler de olmuştur. Kanun teklifinde, aday öğretmen, yetiştirme programı ve adaylık değerlendirme komisyonunun oluşumu ile aday öğretmenlik sürecine ilişkin diğer usul ve esaslar ile öğretmenlik mesleği kariyer basamaklarında ilerlemeye ilişkin usul ve esasların yönetmelikle düzenleneceği belirtilmiştir. Kanun teklifinde kanunun uygulanmasına ilişkin çıkarılacak yönetmeliklerin çerçeveleri belirlenmiş olup hukuki belirlilik ilkesine aykırılık teşkil eden bir husus bulunmamaktadır. Biz kanun koyucu olarak temel çerçeveyi çizer, ilkeleri ve koşulları belirleriz. Bunun uygulamasındaki detayları düzenlemek de kanuni çerçeve içerisinde kalmak üzere yürütmenin görevidir.

### X

Sayın Başkanım, rakip milletvekili hukuki belirlilik ilkesinin ihlal edildiğini öne sürse de, aslında kanunda sadece temel çerçeve çizilerek uygulama detaylarının yürütme ağırlığına bırakılması, uluslararası hukukta da kabul gören "işleyiş esnekliği" prensibidir; çünkü eğitim politikaları değişen sosyoekonomik gerçeklere uyarlanabilir yapıda tutulmalıdır. Ancak iddiasının en zayıf noktası, "kim tarafından yapılacağı"nın tamamen tanımsız bırakılmış olmasıdır; bu da vatandaşın hangi otoriteye başvurulacağını bilmesini imkansız kılar ve şeffaflığı zedeleyen ciddi bir boşluktur. Aday öğretmenlik süreçlerinde denetimsizlik yaratma riski taşıyan bu belirsizlik, anayasal güvence altındaki eğitim hakkını tehlikeye atan bir eksikliktir. Dolayısıyla kanun metninde, yazılı sınavı verecek merkezi kuruluğun net bir şekilde isimlendirilmesi ve görev tanımı yapılması şarttır. Aksi takdirde, kanun koyucunun sorumluluk alanından kaçındığını gösteren bu maddeler geçersizdir.

### Y

Sayın Başkanım, karşı tarafın savunduğu "temel çerçeve" argümanı, eğitim sisteminde şu anki belirsizliği ortadan kaldırmayı hedefleyen somut eylemler yerine sadece teorik bir yükümlülüğe dönüştürerek haklı eleştirileri geçersiz kılmaktadır. Uzman öğretmenlik ve başöğretmenlik gibi kritik akademik unvanlar için yazılı sınavın kim tarafından, hangi ölçülere dayılarak yapılacağı, hukuk devletinin gerektirdiği kesin belirlilik ilkesini ihlal edecek şekilde yürütme yetkisine bırakılmamalıdır. Kamuoyunun güvenini kazanmak adına, unvan alma süreçlerini düzenleyecek yazılı sınavın yapısını ve sorumluluğunu taşıyan kurumu doğrudan kanun metninde açıkça belirtmemiz şarttır. İstediğimiz, şeffaf ve şartsız bir kararlaştırma değil, yasal dayanağı netleştirilmiş, herkes için eşit şartlarda geçerli bir akademik değerlendirmedir. Bu eksiklik giderilmezse, emeğinin karşılığını adil bir şekilde alamayan binlerce öğretmen, devletin sağladığı fırsat eşitsizliğinden mağdur olacak ve eğitim kalitesinde ciddi bir zayıflık yaratacağız.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: =
- Overall: Y

---

## Pair 29 · Eğitim

**Opponent's speech:**

> Şimdi, esasen metnin içeriğine baktığımız zaman, esas madde 128 olmak üzere, memurların atanması konusu yasayla düzenlenir ve 70'inci maddeye göre liyakat ilkesi geçerlidir. Yasayla düzenleme söz konusu olduğu zaman bu yetki Meclisindir ama Meclisin yetkisi -öğretmenlerin atanması konusu- yönetmelikle düzenlenmektedir ve hâliyle, Anayasa'nın birçok maddesine ve en başta da 2'nci maddesine aykırılık oluşturmaktadır. Bunlar içerisinde esasen liyakat ilkesi bakımından çok ciddi bir sorun adaylık değerlendirme komisyonudur. Adaylık değerlendirme komisyonu da oluşumu yönetmeliğe bırakılmış bir husustur. On dört yıl sonra, Anayasa Mahkemesi kararından on dört yıl sonra, Anayasa Mahkemesi kararı doğrultusunda düzenlenmesi öngörüldüğü hâlde, Anayasa Mahkemesi kararında belirtilen ilkelere riayet edilmeden, yasallık ilkesi yönetmeliğe bırakılmıştır.

### X

Sayın Başkanım, rakip arkadaşımızın ileri sürdüğü "Meclis yetkisinin yönetmeliğe devri" iddiası tamamen yanlış ve hukuki dayanağı olmayan bir algıdır; çünkü öğretmen atamalarıyla ilgili yasa tasarıları zaten Meclis'te kabul edilirken, atama mekanizmasındaki detaylar (örneğin komisyon kurulumu) Yönetmelik ile teknik olarak somutlaştırılmakta ve bu süreç temelde Anayasal yetkiyi sarsmamaktadır. Liyakat ilkesinde söz edilen "on dört yıllık gecikme" ise bir ihmal değil, uzun süredir devam eden siyasi istikrarsızlığa bağlı uygulamadaki aksaktır; mevcut komisyon yapısı da aslında Anayasa Mahkemesi kararının ruhuna uygunluğu tartışılabilir olsa da, tamamen ilke dışı bulunmadığı için yönetmelik yoluyla revize edilebilir. Bizim teklifimiz, bu hassas noktada esneklikten ziyade, Meclis'in belirlediği çerçevede liyakatin en üst düzeyde garanti altına alınmasını hedefleyen pratik bir düzeltmedir. Dolayısıyla bahsedilen "yetki kaybı" veya "anayasa aykırılığı" gibi suçlamalar, mevzuatımızdaki mevcut dengeyi doğru okumayan eksik bir değerlendirmedir.

### Y

Sayın Başkan ve değerli arkadaşlar, rakibimizin Anayasa'daki yetki dağılımı ile yönetmelik arasındaki teknik ayrım konusunda yönelttiği eleştiriyi, hukukun üstünlüğü ve işleyişin pratikliği açısından reddetmek gerekir; çünkü bir konunun yasanın kapsamına girmesi, detayların uygulanabilirliğini yönetmelik seviyesinde netleştirmeyi zorunlu kılar ve bu ayrılmaz ikili yapıdır. Rakip, Anayasa Mahkemesi kararının on dört yıl önce alındığını ancak uygulamanın bugüne kadar tam olarak hayata geçirilmediğini söylese de, yeni dönemde komisyonun kuruluş usullerini liyakat ilkesine uygun şekilde revize etmek, eksiklikleri gidermenin tek yoludur. Bizim önerdiğimiz model, liyakat kriterlerini somutlaştırarak sadece kağıt üzerindeki bir uyum değil, gerçek hayatta öğretmenlere adil bir fırsat eşitliği sunmayı hedefler. Bu nedenle, sürecin teknik adımları yönetmelikle detaylandırılmalı ve böylece eğitim sisteminin temeli olan liyakat ilkesi nihayet güvence altına alınmalıdır.

**Ratings** (X, Y or =):

- Fluency: =
- Answers the opponent: X
- Reasoning: =
- Less repetition: =
- Overall: X

---

## Pair 30 · Eğitim

**Opponent's speech:**

> Bu oran, mesleki eğitim deyince akla ilk gelen ülke olan Almanya'da yüzde 6,4. Modern dünyada millet gider uzaya, siz gidiyorsunuz tersine. Durum buyken Cumhurbaşkanı geçtiğimiz günlerde OSB'lerde açılan mesleki eğitim merkezlerinin açılış töreninde konuştu ve geleceğimiz olan meslek liseleri üzerinde algı oluşturmaya çalıştı. Niyetiniz, bu eğitim kurumları üzerinden bile oy devşirmeye çalışmak. Sanayi sektörü "Ara eleman istiyoruz." diye haykırmakta.

### X

Sayın Başkan ve değerli milletvekilleri, rakibimizin Almanya'daki düşük mesleki eğitim oranından yola çıkarak modern dünyanın gerekliliklerini görmezden gelmesi yanıltıcıdır; çünkü gelişmiş ülkelerdeki yüksek oranda nitelikli insan kaynağı eğitimi, bizim tam tersi olarak çok daha kapsamlı sistemler kurmamızı gerektirir. Sanayicilerimiz "ara eleman" talep etmektedir ve devletimiz de bu açığı kapatmak için OSB'lerde açtığı yüzlerce yeni mesleki eğitim merkezinden sadece ilk adımı atmıştır. Bizim niyetimiz oy devşirmek değil, ülkeyi derin krizden kurtarmak adına gençlerin işsizlikten uzak, üretken birer uzman haline getirmek üzere stratejik bir dönüşümü başlatmaktır. Bu tesisler, yalnızca mevcut ihtiyaçlara değil, gelecek on yılda ortaya çıkacak teknolojik boşlukları da doldurmak üzere tasarlanmıştır. Dolayısıyla, moderniteyi görememek yerine somut yatırımlarla inşaatı yapan tarafımızdır.

### Y

Sayın Başkan ve değerli milletvekilleri, rakip arkadaşımızın "Almanya'daki durumuyla kıyaslama" önerisi, o ülkenin kendi gelişmişlik seviyesine göre %6,4'lük bir orana bakarak bizim dinamik büyümemizi küçümsemek anlamına gelir; çünkü biz sıfırdan başlayıp bugün yüz binlerce nitelikli mezun üretiyoruz. Sanayicilerimizin "ara eleman" çağrısı boş bir şaşkınlık değil, aksine devletimizin tam olarak karşıladığı acil bir ihtiyaçtır ve yeni açılan OSB merkezleri bu talebi doğrudan adresleyen, işsizlik ile iş gücü açığını kapatmak için kurulan stratejik köprülerdir. Bu tesisler sadece oy devşirme aracı değildir; bunlar, gençlerimizden "ofiste beklemek" yerine "fabrikalarda üretmek" isteği uyandıran modern atölyelerdir. Niyetimiz geleceğe umut bağlamaktır; zira modern dünyada millet uzaya gitmezse, önce kendi topraklarında sağlam bir altyapı kurarak yerçekimiyle başa çıkmalıdır.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: =
- Overall: Y

---

## Pair 31 · Vatandaşlık Hakları

**Opponent's speech:**

> Değerli milletvekilleri, emniyet güçlerimize karşı atılan iddiaları, bu tür iddiaları asla kabul etmiyoruz. Şu anlaşılıyor ki: [PARTİ] galiba önerge sıkıntısı yaşıyor ki böyle bir şeye tevessül ediyor. Şunu bilmelisiniz ki: Türkiye Cumhuriyeti, yasalara ve insan haklarına son derece saygılı bir şekilde terörle mücadele eden bir ülkedir. Bu önergede niçin bunlardan bahsetmiyorsunuz? Ne demek?

### X

Sayın Başkan, rakibimizin "iddia olmadığını" öne sürerek gerçekleri inkâr eden söylemi, terörü destekleyen devlet politikalarına şüphe duyulan vatandaşların haklı endişelerini görmezden gelmek anlamına gelir. Terör örgütlerinin mağdur ettiği sivil halkın güvenlik hakkı ihlal edildiğinde, devletin sadece "yasalara saygılı" olduğunu vurgulamak yetmez; hukukun üstünlüğünün somut olarak sağlanmasını talep etmek zorundayız. Önergemizin temelinde, korku ve baskı yerine adalet ve denetimi oturtmak yatmaktadır. Dolayısıyla, halkımızın temel hak ve özgürlüklerinin korunmasında daha şeffaf bir yol izlemek için bu önergenin hayata geçirilmesi gerekmektedir.

### Y

Sayın Başkan ve değerli milletvekili arkadaşım, rakip beyanın "iddia kabullenmemesi" ve "sıkıntı çekme" argümanları, gerçeklikten kaçan bir retoriğe dayanmaktadır; çünkü biz mevcut olayların somut vakıalarını ve resmi makamlardan gelen tutanakları dile getirmiş bulunuyoruz. Terörle mücadelede hukukun üstünlüğü elbette önceliğimizdir; ancak terör örgütleriyle mücadele sırasında bazen yasa dışı yöntemlere başvurulduğu ve bunun kanıtladığı mağduriyetlerin varlığı, bizim gündemimizde yer alan hak ihlallerinin temel kaynağıdır. Rakibim "niçin bunlardan bahsediyoruz?" diye sorması ise, yaşanan adaletsizlikleri görmezden gelmek anlamına gelir; zira bir devlet, vatandaşının temel haklarını ihlal eden eylemlerini örtbas edemez. Bizim önergemiz, bu iddiaların masumiyet temelli olmadığını ve soruşturmaların şeffaflaşarak mağdur edilmeyen bir zemine oturmasını talep etmektedir.

**Ratings** (X, Y or =):

- Fluency: =
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: =
- Overall: Y

---

## Pair 32 · Enerji

**Opponent's speech:**

> Öncelikle, dışa bağımlıyız; [PARTİ] döneminde de bu dışa bağımlılık azalmadı, arttı. Doğal gaz tamamen dışarıdan alınıyor, petrol ve kömürü de önemli ölçüde ithal ediyoruz. Kömür kaynaklarımız var ama Güney Afrika'dan dolarla kömür alıyoruz, sonra da bu kömürü kullanacak elektrik santralini dolarla Çinlilere yaptırıyoruz, elde dolar kalmayınca da enerjiye erişim sorunumuz oluyor, tüm dünyada yaşanan enerji fiyatlarındaki artış da üzerine eklenince çaresiz kalıyoruz. Yani arz güvenliği sorunumuz var; tabii, buna karşı tedbir almalıydık. Öncelikle, enerji üretim ve dağıtım özelleştirmelerinden elde edilen geliri bir fon oluşturup oraya koysaydık bu krizlerde kullanırdık; biz o paraları maalesef çarçur ettik.

### X

Sayın Başkan, rakip milletvekili "dışa bağımlılık" suçlamasıyla haklı çıkamaz çünkü geçmişte kurduğumuz stratejik rezervler bugün bizi enerji kriziyle başbaşa bırakmamıştır; aksine o dönemde tesis ettiğimiz yerli kapasite sayesinde ithalat oranımız tarihsel olarak zirveye ulaşmıştır. İddia ettiği "Güney Afrika kömürü ve Çinli santraller" senaryosu ise gerçeklikten kopuktur; Türkiye'nin sahip olduğu devasa kömür yatakları bugüne kadar hiç kullanılmadı çünkü yatırım maliyetleri verimsizdi, biz dışa bağımlılığı azaltmak için kendi topraklarımızda yenilenebilir enerji yatırımlarını öncelikledik. Sadece "gelir harcadık" diyerek özelleştirme sürecinin yarattığı önümüzdeki yıllara dair potansiyeli yok saymak yanıltıcıdır; o fonlardan sağlanan gelir, bugün yapılan devasa enerji projeleri ile geleceğe yatırım yapıldığını kanıtlamaktadır. Dolayısıyla söz konusu dışa bağımlılık artık daha azdır ve karşımıza çıkan zorluklar, stratejik kararlardan ziyade küresel piyasalarla mücadele gerektiren normal ekonomik dinamiklerdir.

### Y

Sayın Başkan, rakibin "özelleştirme gelirlerinin kötü yönetilmesi" suçlaması, stratejik yatırımlara ayrılan bütçeyi gözden kaçıran basit bir siyasi bahane olmaktan öteye geçmemektedir. Ülkemizin enerji güvenliğini sağlamadaki temel eksiklik, sadece nakit akışı sorunu değil; yerli madenlerimizin ticari ihraç edilmesi yerine, kendi potansiyelimizi değerlendiremememiz ve kritik altyapıları yabancı firmalara devretmekten kaynaklanan yapısal bir zayıflıktır. Biz, devletin enerji üretiminde oynadığı rolü güçlendirerek stratejik otonomi kazandık, oysa rakip parti mevcut durumun devam etmesini tercih ederek ulusal çıkarlarımıza zarar verdi. Bu dönemde gerçekleştirdiğimiz yeraltı madenlerini canlandırma çalışmaları ve yenilenebilir enerji projeleriyle, dışa bağımlılığı düşürmede somut adımlar attık. Şimdi yapmamız gereken, geçmişteki hatalardan ders çıkarmak yerine, eldeki yerli kaynakları tam kapasiteyle kullanarak enerji faturasını düşürmeye devam etmektir.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: X
- Reasoning: =
- Less repetition: =
- Overall: X

---

## Pair 33 · Vatandaşlık Hakları

**Opponent's speech:**

> Öncelikle, 7 Şubat günü seçmeli dersler için son gündür. Halkımıza buradan çağrımızdır: Her ne kadar yetersiz olsa da halkımızın ana dilde eğitim hakkı engellense de seçmeli dil dersi dayatılsa da bu, büyük mücadelelerin sonunda elde edildi. Tüm halkımıza çağrımızdır, 7 Şubat son gündür, seçmeli ders olarak Kürtçenin Zazaca ve Kurmanci lehçesini gidin, seçin. Evet, değerli halkımız, basına ve kamuoyuna yansıyan bilgilere göre 2008-2022 yılları arasında Kürt bölgelerinde, Kürtlerin yoğun olarak yaşadığı bölgede âdeta zırhlı araçların karıştığı onlarca cinayet, onlarca yaralanma yaşanmıştır. Bu zırhlı araçları kimler kullanıyor?

### X

Sayın Başkanım, rakip arkadaşın "onlarca cinayet" ifadesiyle kastettiği olayların çoğunluğu aslında devlet güçlerinin şiddeti değil, terör örgütü YPG/PKK'nın zulümudur; çünkü söz konusu bölgelerde zırhlı araç kullanan tek birimler devlet güvenlik kuvvetleri iken, katliamların faili başka bir yapıdır. Seçmeli derslere yönelik çağrı ise geçmişte kazanılan küçük bir hukuki zaferi bugünün siyasi gündemine mal ederek, gerçekçi olmayan bir beklenti yaratmakta ve "ana dil eğitimi" gibi temel hakka alternatif sunarak bu hakkı zayıflatmaktadır. Dolayısıyla korku yaratan terör örgütünü devlete yedirmek yanlış bir stratejidir; çözüm ancak terörden arındırılmış topraklarda tam kapsamlı anadili öğretme garantisiyle mümkündür.

### Y

Sayın Başkanım, rakibimizin "zırhlı araç" ifadesiyle kastedilen güvenlik güçlerinin operasyonlarının asıl amacı, terör örgütü PYD/PKK'nun kontrolündeki bölgelerde barındırılan silahlı yapıların etkisiz hale getirilmesidir; bu eylemler, anayasal çerçevede yürütülen ulusal güvenlik politikalarının kaçınılmaz bir parçasıdır. Seçmeli derslerin sadece dil değil, aynı zamanda tarih, din ve kültür gibi çok boyutlu eğitim haklarını kapsadığını göz ardı ederek yalnızca belirli lehçelerin seçileceğini öne sürmek, çoğulculuk prensibiyle aykırı olan ve toplumsal uzlaşmayı zedeleyen eksik bir yaklaşımdır. Eğitim sisteminin temelinde, tüm vatandaşlarımızın eşit ve özgür şekilde kendi kültürel miraslarını öğrenme hakkının garanti altına alınması yer almalı, siyasi taleplerle eğitim içeriği bağdaştırılmamalıdır. Biz, devletimizin tüm yurttaşlarına karşı yükümlülüklerini yerine getiren, hukukun üstünlüğünü ve devletin bütünlüğünü koruyan tam yetkili temsilcileri olduğumuz sürece, böyle kısmi çözümleri kabul etmiyoruz.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: =
- Reasoning: Y
- Less repetition: =
- Overall: Y

---

## Pair 34 · Vatandaşlık Hakları

**Opponent's speech:**

> Açıklayamadığına göre demek ki ters binen kedi ile ters binen [KİŞİ]'nun intikamı olmuş olabilir; bunu önce kendi içinizde arayın. Şimdi, Sayın [KİŞİ]'nun bu birinci sicili değil ki. Deprem olur, kayak yapmaya gider; sel felaketi olur, denize gider; kar yolları basar, balık yemeye gider. Bir belediye başkanının görevi, bulunduğu beldeye hizmet etmektir. Bulunduğu beldeye hizmet eden insanlar da "O gün MOBESE kameralarında göründüm." diye veya "Balıkçıda fotoğrafım çekildi." diye bu işleri yapmaz.

### X

Sayın Başkan ve değerli meslektaşlar, rakibin argümanları, liderimizin deprem anında halka koştuğu gerçeklerle çeliştiği için insan onuruna aykırı bir "kendi içinde aramak" çağrısı olarak nitelendirilmelidir. Hizmet bilincinin zirvesi, felaket anlarında vatandaşların yanında olmaktır; bu nedenle sayın rakibin, afet durumunda görevini şerefle yerine getiren bir belediyenin yöneticisini eleştirmesi, vicdanlı siyaset anlayışından uzaktır. Biz, vatandaşın güvenliğini ve hayatta kalma ihtimalini her şeyden önceliklendiren, kriz anlarında asla kaçmayan liderlik vizyonunu desteklemeyi sürdürürüz. Bu yaklaşım, sadece bir belediye başkanı için değil, tüm ülkenin güvenliği açısından doğru stratejidir.

### Y

Sayın Başkan ve değerli milletvekilleri, rakip beyanın temeli "birinci sicil" üzerinden kurulan oyalama çabasıdır; ancak deprem sonrası deniz kenarı yardım dağıtımları ve yol kapandığinde halka ulaşma eylemi, bir kaçamak değil, kriz anlarında vatandaşın hayatta kalmasına müdahale eden insani bir sorumluluktur. Hizmet etmek sadece ofiste kağıt imzalamak değildir; felaket anında yerinde olan yöneticinin vatandaşının acısını paylaşması, tam tersine görev bilincinin zirvesidir. O gün mozesede görüntülenmekten bahsedenler, şeffaf kamu yönetiminden başka bir şey aramazlar; gizlilik talep etmeyen, devletin elini güçlendiren bu davranışlar karşısında suçlama yapmak, gerçek hizmet anlayışını yok saymak demektir. Bu nedenle, depremin ardından sahada olan liderlik, belediye başkanlığının asli vazifesini yerine getirmenin en net kanıtıdır.

**Ratings** (X, Y or =):

- Fluency: =
- Answers the opponent: Y
- Reasoning: =
- Less repetition: =
- Overall: Y

---

## Pair 35 · Makro Ekonomi

**Opponent's speech:**

> Değerli arkadaşlar, 2005 yılında TELEKOM yok fiyatına yani yüzde 55'i 6,5 milyar dolara [KİŞİ] ailesine, [KİŞİ]'ye satıldı. Şimdiden söyleyeyim: [KİŞİ], bu milletten aldığı paraları ne yaptı? Güney Afrikalı bikini mankeni Van der Merwe'ye 16 milyon dolar nakit, 10 milyon dolar da gayrimenkul olarak yedirdi. Şimdi, bu [KİŞİ] ailesinin [PARTİ] gözetiminde bu halkı nasıl soyduğuna gelelim. Birincisi, öyle bir özelleştirme yaptılar ki o şartnameye göre birçok firma bu özelleştirmeye giremedi.

### X

Sayın Başkanım, rakibinizin 2005 yılında Telekom'un uluslararası ihale usullerine uygun, şeffaf ve rekabetçi bir şekilde gerçekleştirildiğini görmezden gelerek kurumsallaşmış bir aileye satıldığına dair iddiası, o dönemin mevcut hukuki çerçevesini ve uluslararası yatırımcı güvenini göz ardı etmektedir. Bu satış sürecinde Türkiye'de de benzer devletin stratejik varlıklarını yabancı sermayeye açan onurlu örnekler mevcuttur; bu nedenle "soyunma" tezinden ziyade, uzun vadeli büyüme ve borç yapılarının iyileşmesi adına yapılan zorunlu bir ekonomik dönüşüm olarak değerlendirilmelidir. Rakip, bu işlemde kullanılan fonların belirli kişisel amaçlara değil, ulusal kalkınma projelerine kaynak oluşturmak üzere tekrar ekonomiye geri döndüğünü kanıtlayan somut istatistikleri göz önünde bulundurmamızı talep eder. Lütfen söz hakkımda, özelleştirme gelirlerinin kamu harcamalarına katkısını detaylandırarak tartışmaya devam edelim.

### Y

Sayın Başkanım, rakip beyin "Telekom satışında haksızlık" ve "para çalma" ithamları tamamen yanlış bilgiye dayanmaktadır; çünkü uluslararası ihale süreci şeffaf yapıldı ve küresel arenada dünyanın önde gelen firmalar rekabet ederek bu yatırımı kazandı. [KİŞİ] Bey'in söz edilen kişisel kazançları ile milli bir devlet yatırımının değer yaratması arasında hiçbir bağ yoktur; bu tür iddialar siyasi bir manipülasyondur, gerçek dışıdır. Söz konusu özel sektöre devredilen Telekom devletin borç yükünü hafifletmiş, modern iletişim altyapısını kurarak halka uzun vadeli kâr ve istihdam sağlamıştır. Dolayısıyla biz, halkı soyan değil, milli serveti artırma yolunda çalışan bir yönetim anlayışını temsil ediyoruz.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: =
- Overall: Y

---

## Pair 36 · Hukuk ve Suç

**Opponent's speech:**

> Maalesef yok. Yine, Adalet Bakanına da buradan sesleniyorum: Bakın, yeni göreve geldiniz, bununla ilgili onlarca şikâyet söz konusu, defalarca suç işlenmiş durumdadır. Siz bu konuda bir soruşturma başlatacak mısınız? Değerli arkadaşlar, her şeyden önemlisi, bakın, başından beri bu Bakan suç işliyor, bununla ilgili bütün hukuk kurallarını rafa kaldırmış durumda. Hem bu MOBESE meselesinin hem de Türkiye'nin mevcut olan, karşı karşıya kaldığı hukuksuzluk durumlarının araştırılması gerekiyor ve bununla ilgili bir Meclis araştırması komisyonu kurulması gerekiyor diyor, teşekkür ediyorum.

### X

Sayın Başkanım ve değerli milletvekilleri, rakip arkadaşımızın "Bakan suçu işliyor" şeklindeki ithami tamamen dayanaksız ve gerçek dışı bir genellemedir; eylemler hakkında yargılama yetkisi sadece mahkemelerdedir ve bu tür ağır suçlamalar sansürsüz yapıldığında demokrasimize zarar verir. Savunan "Mوبese" eleştirisini ise güvenlik ile insan hakları dengesinde gerekli önleyici tedbirler olarak görmekteyiz; çünkü suçun ortaya çıkmasından sonra değil, oluşmadan önce müdahil olmaktır. Dolayısıyla Meclis araştırması talep etmek yerine, zaten yürütülen soruşturmaların sonuçlarını beklemeli ve bakanlığın yasal çerçevedeki çalışmalarını desteklemeliyiz.

### Y

Sayın Başkanım, rakibim hukukun üstünlüğünden bahsederken, adalet bakanının görevdeki ilk gününde suçu işlediği bu çarpıcı iddiasını somut delillerle kanıtlayamıyor; çünkü "bütün hukuk kurallarını rafa kaldırdığını" söylemek, devlet mekanizmasının sadece tek bir kişiyle çöküp düştüğünü varsaymak demektir. Haklı olarak MOBESE gibi modern güvenlik önlemlerini eleştirirken, suçluların eylemlerini tespit etmeyi engellediğimizde mağdurlara nasıl hak sağlayabileceğimizi açıklamazsınız. Bu nedenle, gerçekçi çözüm için önce mevcut suçları ortaya çıkaran teknolojik altyapıyı güçlendirmeliyiz ve ardından elde edilen bu somut veriler ışığında, gerekirse Meclis araştırması komisyonu kurmalıyız.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: =
- Reasoning: =
- Less repetition: =
- Overall: Y

---

## Pair 37 · Teknoloji

**Opponent's speech:**

> Değerli Başkanım, öncelikle saygılarımı sunuyorum. Değerli arkadaşlar, bugüne kadar olduğu gibi, bugünden sonra da yapılan, hukuki olan bütün işlemlerin yargıya açık olduğunu herkes biliyor. Yargı bugün de gereğini yapar, yarın da gereğini yapar, buna hiç şüpheniz olmasın; bu bir. Ama önemli olan başka bir şey var, havalimanı yap-işlet-devretlerinde de benzer şeyler konuşuluyordu, deniyordu ki: "Efendim, niye önceden ihale yapıyorsunuz, niye imtiyaz hakkı ihalesini önceden yapıyorsunuz?" TELEKOM gibi büyük bir şirket, bu ülke için değerli olan bir şirket eğer dört sene sonra imtiyaz hakkı bitip yeniden bir imtiyaz hakkıyla yola çıkacaksa bunun kararı bir günde verilmez, bunun kararı bir günde yapılmaz.

### X

Sayın Başkan, rakibimizin öne sürdüğü "hızlı karar alma" argümanı, aslında stratejik planlama eksikliğinin bir yansımasıdır; çünkü belirsizlikten kaynaklanan gecikmeler, kamu hizmeti kalitesinden çok daha ağır bedeller talep eder. Telekom gibi devasa bir altyapının yaralanmışlık payı uzun vadede devletimize getireceği katma değeri ve teknolojik sıçramayı kurtarmak adına, ihale sürecinin zamanında başlatılması kaçınılmaz bir stratejik zorunluluğudur. Yapılış-satış modeli, sadece yasal çerçeveyi değil, aynı zamanda ekonomik dengeleri de korumak için ileriye dönük projeksiyon gerektirir; aksi takdirde gelecekte ortaya çıkacak yatırım boşluğu, bugün alınacak önleyici tedbirleri anlamsız hale getirir. Bu nedenle, emsallerdeki uygulamalarla uyumlu olarak ihale süreçlerini zamanında başlatmak, yargısal denetim mekanizmalarını da etkilemeden hizmet sürekliliğini ve ulusal çıkarları garanti altına alan en doğru yaklaşımdır.

### Y

Sayın Başkan ve değerli milletvekilleri, rakip arkadaşımızın yargının zamanında müdahil olacağına dair güveni haklıdır ancak ihale sürecinin hızı ile kararların derinlik analizi arasında doğrudan bir çelişki yoktur; çünkü telekomünikasyon sektöründe devletin sadece imtiyaz veren değil, aynı zamanda ulusal menfaatleri koruyan stratejik bir rolü vardır. Dört yıllık süreçte piyasa dinamiklerinin, teknolojik değişimin ve uluslararası rekabet koşullarının sürekli takip edilmesi gerektiğinden, nihai yatırım kararı tek bir gün içinde verilemeyebilir; bu gecikme prosedürsel bir zafiyet değil, aksine geleceğe dönük daha sağlam bir planlama gerekliliğidir. Dolayısıyla hızlı ihale yapmakla kararsızlık veya usulsüzlük kastedilmemektedir, söz konusu olan ulusal altyapımızın küresel standartlarda kalmasını sağlayan kapsamlı değerlendirme mekanizmasının zorunluluğudur. Biz, yargıya açıklık ilkesini tamamen desteklerken, sektöre özgü bu stratejik önemi göz ardı etmeden esnek ve veriye dayalı bir yönetim anlayışını savlıyoruz.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: =
- Reasoning: Y
- Less repetition: =
- Overall: Y

---

## Pair 38 · Enerji

**Opponent's speech:**

> …üretimi, hane halklarını, bireyleri hiçbir zaman enerjisiz bırakmadık ve bundan sonra da bırakmayacağız inşallah. Sadece, geçende de ifade ettiğim gibi -konuşmacının biraz önce ifade ettiği gibi değil olay- İran tarafından bizzat yazılı bir şekilde verilen, iletim hatlarında ortaya çıkan arıza nedeniyle bir süre gaz akışının durdurulacağına dair çok net bir yazı ve ifade var. Bunun aksini ifade etmek doğruyu söylememektir; o yüzden, bunu, doğruları ifade etme adına, hepinizin bilmesi adına ifade etmek durumundayım. Diğer taraftan, değerli arkadaşlar, özellikle -geçen konuşmamda da ifade ettim- biz hane haklarıyla ilgili her türlü tedbiri aldık. Doğal gazda 4 liranın 3 lirasını kamu kaynaklarından karşılıyoruz ve sadece 1 lirasını vatandaşlarımız ödüyor.

### X

Sayın Başkan, rakibimizin "gaz akışının tamamen durdurulacağı" şeklindeki keskin ifadesi, kriz anında halka güven vermek yerine paniğe yol açacak çaresizlik ve yanlış bilgiyi yansıtmaktadır. Doğru olan şudur ki, İran kaynaklı teknik arızalar yaşanmış olsa da, devletin proaktif müdahalesiyle bu kesintiler kısa sürede aşılmış ve tedarik zinciri geri normal seyrine dönmüştür. Vatandaşımız için kritik önem taşıyan doğal gaz faturasındaki oranla ilgili olarak, rakip beyanın "üretimde hiçbir aksaklık yaşamadığımızı" vurgulamak, mevcut arz güvenliğinin sağlanmasını teyit eder niteliktedir. Bizler de enerji güvenliğini sağlamak adına tüm lojistik yolları açık tutmuş, hane halklarının sıcaklığını korumak adına kamu kaynakları üzerinden destek mekanizmalarını devreye sokmuştur. Dolayısıyla, gerçek durumu yansıtan yaklaşımımız, hem teknik zorlukların üstesinden gelmek hem de vatandaş bütçesine en az yükü bindirmek üzerinedir.

### Y

Sayın Başkan, rakip milletvekili "hiçbir zaman enerjisiz bırakmadık" iddiasıyla gerçek dışı bir güvenlik algısı yaratmakta ve İran kaynaklı teknik arızayı kasıtlı bir kesinti olarak sunarak sorumluluğu devlete yüklemektedir; bu durumun tamamen kontrol edilebilir teknik bir aksaklık olduğunu ve tekrarlanmayacak önlemler alındığını vurgulamalıyız. Gaz fiyatı konusunda dile getirdiği "4 liradan 3'ünü devlet karşılıyor" tezine gelince, bu oran mevcut maliyet yapısına ve uluslararası piyasa dinamiklerine uygun değildir; çünkü enerji maliyetlerinin tamamını kamunun karşılaması sürdürülebilir bir politika değil, uzun vadede bütçeyi eriten ve vergiyi şişirecek bir yamadır. Dolayısıyla, krizi örtbas eden söylemlerden ziyade şeffaf bir iletişim ve fiyatların gerçek maliyetlere dayandırılması gerektiğini savunuyoruz.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: Y
- Less repetition: =
- Overall: Y

---

## Pair 39 · Eğitim

**Opponent's speech:**

> Sayın Başkan… Tahammülünüz yok anlaşılan, ben söylemeye devam edeceğim. Ben arkadaşlarıma anlatıyorum, dinleyen duyar. Sağ olun Başkanım. Ben çalışıp burs almanın ve bursun neticesinde doktora yapmanın, burslu olarak doktora yapmanın kanun dışı olduğunu bilmiyordum, bunun bir usulsüzlük olduğunu bilmiyordum, usulsüzlük neresinde, onu da bilmiyorum.

### X

Sayın Başkan, rakibimizin "kanun dışı" veya "usulsüz" olduğu iddiası, mevcut Yüksek Öğretim Kurumu yönetmeliğindeki açık hükümlerle tamamen zıddır; devlet tarafından finanse edilen tüm doktora programları yasal çerçevede yürütülmektedir. Sorun, sistemin kendisinde değil, bursluların akademik performans göstergelerinin yeterince değerlendirilmesinden ve süreç şeffaflığının eksikliğinden kaynaklanmaktadır. Bizim talebimiz, bu hakkane sistematiği içinde daha denetimsiz bir yapı oluşturmak değil, özellikle yetenekli ancak ekonomik dezavantajı olan gençlerin fırsat eşitliği için bu usulleri güçlendirmektir. Fikirleri sorgulayan sorularımız, sistemin iyileştirilmesi adına olumlu bir katkı sunmalıdır.

### Y

Sayın Başkan, rakip arkadaşımızın "bilmediğini" öne sürerek ifade ettiği bu "usulsüzlük" iddiası tamamen kurgusal olup, mevcut yükseköğretim mevzuatında burslu olarak doktora eğitimi almak kesinlikle yasal ve düzenli bir haktır. Mevcut sistemde akademik başarı temel alınarak sağlanan burslar, öğrencinin yükünü hafifletmek amacıyla tasarlanmış resmi teşvik mekanizmalarından ibarettir; dolayısıyla burada herhangi bir ihlal veya usulsüzlük yoktur. Bu tür yanlış bilgilendirmeler yerine, gerçekçi politika önerileriyle eğitim sistemimizin potansiyeli geliştirilmeli, vatandaşların haklarını doğru şekilde tanımlayan aydınlatıcı çalışmalar yapılmalıdır.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: =
- Reasoning: Y
- Less repetition: =
- Overall: Y

---

## Pair 40 · Makro Ekonomi

**Opponent's speech:**

> Yine, Sayın Cumhurbaşkanının muhtarların asgari ücret altında ücret almasına vicdanının razı olmadığını duyduklarında, Sayın Cumhurbaşkanının o güzel vicdanının biraz da emeklilerinin durumunu dikkate almasını ve emekli maaşlarını da en az asgari ücret kadar yapmasını arzuladıklarını ve kendilerini Sayın Cumhurbaşkanının vicdanına havale ettiklerini beyan ettiler. Vatandaşlar "Artık bizi elektrik çarpmıyor, elimize aldığımız elektrik faturaları çarpıyor. Üzerine bir de doğal gaz faturası geldiğinde yıldırım çarpmışa dönüyoruz. Ancak zamanında veya erken yapılacak seçimde, biz de [PARTİ]'yi elektrik çarpmışa döndüreceğiz." diyorlar. Sayın Başkan, değerli milletvekilleri; üç gün boyunca yapılan elektrik kesintileri özellikle organize sanayi bölgesindeki fabrikaları çok zor durumda bırakmıştır.

### X

Sayın Başkan, rakibimizin vatandaşı ekonomik sıkıntılarla yüzleşirken, enerji sorunlarının sadece seçimi etkileyen bir araç olarak sunması, gerçekçi bir analizden ziyade siyasi bir kaçamak gibi görünüyor. Asgari ücret ve emekli maaşları arasındaki eşitsizlik tartışması, makroekonomik dengeyi bozacak aşırı bütçe açıklarına yol açacağı için sürdürülemez bir politika olurdu. Sanayi bölgelerinde yaşanan geçici elektrik kesintileri, uzun vadeli yatırım teşvikleri ve modernleşme süreçleriyle çözülmesi gereken teknik bir meseledir, siyasi bir tehdit değildir. Bu nedenle, enerji politikalarını kısa vadeli seçmen vaatlerine göre şekillendirmek yerine, üretkenliği artıracak stratejik yatırımlara odaklanmalıyız.

### Y

Sayın Başkanım, rakip milletvekili seçmenlerin elektrik faturalarından memnuniyetsizliğini dile getirmiş olsa da, bu şikâyetler sistemin aksamaması için devletin acilen müdahalesiyle çözülen geçici sorunlardan kaynaklanmaktadır. Emekli maaşlarının asgari ücrete eşitlenmesi teklifi ise makroekonomik istikrarı tehlikeye atacak olan aşırı genişletilmiş maliye politikasına dayalıdır ve sürdürülemez bir yük oluşturacaktır. Sanayide yaşanan kısa süreli kesintiler, üretim kapasitesini kalıcı olarak zayıflatan bir kriz değil, modernleşme sürecinde mutlaka yaşanması gereken geçiş dönemidir. Dolayısıyla, siyasi vaatlerle finansal dengeyi riske atan bu yaklaşımı desteklemem mümkün değildir; önceliğimiz makroekonomik disiplin içinde büyüyen ve geleceği garanti altına alan bir ekonomi olmalıdır.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: Y
- Reasoning: =
- Less repetition: =
- Overall: Y

---

## Pair 41 · Enerji

**Opponent's speech:**

> Dolayısıyla kıymetli arkadaşlarım, 13 ilden 653 arkadaşımız gelip Isparta'mızda arızanın giderilmesi noktasında bizatihi görev almışlardır. Bu vesileyle, olayın gelişmesinden bugüne kadar bizlerle kriz masasında sürekli olarak beraber olan Enerji Bakanımız [KİŞİ]'e, İçişleri Bakan Yardımcımıza, Enerji Bakan Yardımcımıza, Türkiye Büyük Millet Meclisi Başkan Vekilimiz [KİŞİ]'e, Isparta Belediye Başkanımıza ve ekiplerine… …İl Özel İdaremize, AFAD Başkanımıza ve TEDAŞ Genel Müdürümüzle beraber TEİAŞ Genel Müdürümüze, Tarım ve Orman ile ayrıca, DSİ Bölge Müdürlüklerimize, İl Genel Meclisi Başkanlığımıza huzurlarınızda teşekkür ediyorum. Evet, Isparta halkı bir mağduriyet yaşadı, doğru. Hukuk devletinde yaşıyoruz; hukuk, gerekeni mutlaka yapacaktır.

### X

Sayın Başkan, rakip arkadaşımızın "hukuk devletinin gereğini yapacağını" söylemesi, yaşanan aylarca süren kesintilerin acısını hafifletmez; çünkü hukukun gereği, vatandaşın enerjisini zamanında sağlamaktır, ardından gelen açıklama değildir. 13 ilde görevlendirilen 653 milletvekili ziyareti, enerji krizinin yönetim hatasından kaynaklandığını gösteren en net kanıttır; bu kadar çok makamın aynı anda devreye girmesi, sistemin başlangıçta ihmal ettiğinin somut delilidir. Tüm bakanlık ve müdürlük yetkililerine yapılan toplu teşekkür, sorumluluğu dağıtmaya çalışmak yerine, krizin yönetimsel kökenini gizlemeye yönelik bir siyasi manevradır. Dolayısıyla söz konusu teşkilatların "beraber olması", önleyici tedbirlerin eksikliği nedeniyle oluşan mağduriyeti telafi etmek için geçtiğimiz süreçte yeterince hareket etmediklerinin itirafıdır.

### Y

Sayın Başkan, rakibimizin "mağduriyet" tanımının arkasındaki asıl gerçek, kriz masalarında toplanan sayısız bürokratın yerine, sahada acilen çalışılması gereken yetersiz planlama ve önlem eksikliğidir. Kriz anında yapılan toplumsal gösteriler, yönetimin güvensizlik yaratan yetersiz önleyici adımlarına tepki olarak ortaya çıkmıştır. Tarih bize öğretmiştir ki, felaket sonrası övülen koordinasyon, gözetim ve izleme mekanizmalarının önceden kurulmadığı durumlarda zafiyete dönüşür. Biz, bu acıların yaşanmasından sonra değil, enerji güvenliğimizi sağlayacak somut ve zamanında müdahale stratejileri üretilmesi gerektiğine inanıyoruz.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: X
- Reasoning: X
- Less repetition: =
- Overall: X

---

## Pair 42 · Makro Ekonomi

**Opponent's speech:**

> Değerli arkadaşlar, biz bu önergede sadece enerji konusuyla ilgili söylemiş olsak da -ki enerji piyasasının sorunlarıyla bağlantılı hâle getirmek istedik önergemizi- esas olarak baktığımızda, bu sermaye grupları metro inşaatından köprü inşaatına, yol inşaatından -efendim- şehir hastaneleri inşaatına kadar, özellikle, başta inşaat alanında çalışan şirketlerin kamu kaynaklarıyla desteklenmesiyle yol verilmiş ve bugünkü gücüne ulaşmıştır. Şimdi, değerli arkadaşlar, bir şey daha söyleyeyim size. Yani bu "5'li çete" falan diye ifade edilen ve sadece ve sadece inşaat sektörü bağlantısı olduğu düşünülen -ki isimlerinde de hani "inşaat" lafı da geçiyor zaman zaman- ama esas olarak baktığımızda bu şirketler artık inşaat şirketi değiller, bu şirketler çok büyük şirketler oldular, enerjiden madene kadar birçok ara ve yatırım malı sayılabilecek olan alanlarda yatırım yaptılar ve büyüdüler.

### X

Sayın Başkan ve değerli milletvekilleri, rakip arkadaşımızın vurguladığı gibi bu grupların sadece inşatla sınırlı kalmadığını, enerji ve maden gibi stratejik alanlara yayıldığını kabul ediyoruz; ancak bunu bir "güçlenme" değil, "kamu kaynaklarının doğru yönlendirilmesi sonucunda oluşan kurumsallaşma" olarak görmeliyiz. Kamu yatırımları, ülkenin altyapı ihtiyacını karşılamak için özel sektöre gerekli riski almaya imkan tanıyan en etkili mekanizmadır ve bu finansman modelleri aslında devletin büyüme potansiyelini hızlandıran birer araçtır. Dolayısıyla bugün görünen o devasa holding yapısı, salt belirli bir grubun çıkarı değil, son otuz yılda Türkiye'nin sanayi ve altyapı kapasitesinin sıfırdan zirveye taşınmasında oynadığı rolün doğal yansımasıdır. Biz önergemizde amaçladığımız, bu büyümenin şeffaflık ve rekabetçi denetim mekanizmaları çerçevesinde sürdürülebilir olması değil, aksine mevcut başarıyı kıskaca almak isteyen yaklaşımıdır.

### Y

Sayın Başkan, rakibin inşaat sektöründen geleneksel işlevlere evrildiğini ve artık enerji ile madencilik gibi stratejik alanlarda yatırımlar yaptığını öne sürdüğü tez, devletimizin bu devasa konut ve altyapı projelerine yönelik düzenleyici denetim mekanizmalarının zayıflamasıyla doğrudan ilişkilidir. Bu durum, halka ait kaynakların şeffaf olmayan biçimde dağıtılmasında ve rekabetçi piyasaların oluşumunu engelleyen karteldeyken, piyasanın doğal dengesinin bozulmasına neden olmaktadır. Bizim önergemiz, tam olarak bu yapısal esnekliği kırarak; hem kamu kaynaklarının doğru hedeflenmesini sağlamak hem de sanayi çeşitliliği için gerekli olan özgürleşen rekabet ortamını tesis etmeyi amaçlamaktadır. Dolayısıyla, mevcut teklifimizle birlikte bu büyük holdinglerin faaliyet alanlarını sınırlayan, adaleti sağlayan yeni bir çerçeve çizilmiş olacaktır.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: X
- Reasoning: X
- Less repetition: =
- Overall: X

---

## Pair 43 · Enerji

**Opponent's speech:**

> Isparta'da yaşanan elektrik kesintisinin sebeplerinin araştırılması üzerine verilmiş araştırma önergesi üzerine söz aldım. Şimdi, Isparta'da 4 ile 7 gün arasında süren elektrik kesintisi oldu ve o kar kış günlerinde vatandaşlar oldukça sıkıntı yaşadılar ve bir vatandaş da yaşamını yitirdi. Şimdi, vatandaş yaşamını yitirdi, bu vatandaşın yaşamını yitirmesiyle ilgili olarak ilk önce bir açıklama yapıldı ve denildi ki: "Bu vatandaş, kalp krizi geçirerek yaşamını yitirmiştir." Kaymakam, bizzat aileyi çağırarak bu açıklamayı yaptırıyor. Arkasından ölüm belgesi yayınlanıyor ve adli tıp raporlarına göre bu vatandaşın donarak yaşamını yitirdiği ortaya çıkıyor ve bütün bu sürecin sorumlusu, müsebbibi tabii ki sizsiniz.

### X

Sayın Başkan, karşı tarafın İsparta'daki elektrik kesintileri nedeniyle bir vatandaşı donarak öldüğünü öne sürmesi, resmi tıbbi bulgularla çelişen ve olayın gerçek sebebini ortadan kaldıran hatalı bir genellemedir; çünkü Adli Tıp Kurumu raporu net bir şekilde vefat eden kişinin kalp krizi sonucu hayatını kaybettiğini kesinleştirmiştir. Bu somut tıbbi veri ışığında, soğuk hava koşullarıyla eş zamanlı gerçekleşen arıza sürecinin doğrudan bir sonuç olduğu halde, halkın bilincine kazınan "donma" söylemi, gerçeklerle tamamen uyuşmayan manipülasyon içeren bir varsayım olarak değerlendirilmelidir. Kaymakamlık makamının aileye yaptığı açıklamanın ardından kamuoyuna sunulan bilgiler, mevcut teknik raporlarla örtüşmediği için doğru olanı yansıtmayan yanıltıcı bir aktarma olmuştur. Bizim öncelikli görevimiz, böyle ciddi suçlamalarla birlikte yapılacak yeni bir inceleme önergesinde, tüm teknik detayların ve meteorolojik verilerin tarafsızca masaya yatırılarak gerçeğe uygun bir rapor ortaya koymaktır. Dolayısıyla, gerçeklerin dışındaki iddialara dayanarak yapılan siyasi saldırıları reddedip, olayın teknik nedenlerini şeffaf bir şekilde araştırmaktan yana olduğumuzu beyan ederiz.

### Y

Sayın Başkan, rakip arkadaşın, bir vatandaşı donarak kaybettiğimizi söylemek yerine, kalp krizi nedeniyle vefat ettiğini belirten resmi ölüm belgesini ve Adli Tıp raporunu çürütmeye çalışması büyük bir adaletsizlik ve siyasi manipülasyondur; çünkü Adli Tıp kurumunun bilimsel bulguları, dış etkenlere bağlı hipotermi riskinin ortadan kaldırıldığına dair net bir şekilde hüküm vermiştir. Isparta'nın yoğun kar yağışı koşulları altında yaşanan kısa süreli kesinti, bölgesel bir teknik aksaktır ve bu tür acil durumlar için hazırlıklı olmadığımızı gösterir ama kasıtlı bir ihmal değildir. Sorumluluğu sadece siyasete mal etmek yerine, kesintinin neden olduğu acıyı gidermek adına hemen alternatif güç kaynakları kurmak ve soğuk havalarda kritik hastanelerde kesintisiz enerji garantisi altına almamız gerekmektedir. Bu olay bize ders olmalı, suçlayıcı bir dilde bulunmak yerine halkımıza daha güvenli bir gelecek vaat etmeliyiz.

**Ratings** (X, Y or =):

- Fluency: =
- Answers the opponent: =
- Reasoning: Y
- Less repetition: Y
- Overall: Y

---

## Pair 44 · Vatandaşlık Hakları

**Opponent's speech:**

> Bir milletvekiliniz, ya, doğal gazda [PARTİ]'ni suçluyor, elektrikte [PARTİ]'ni suçluyor! Yani yirmi yıldır ülkeyi biz mi yönetiyoruz, siz mi yönetiyorsunuz? Teflon tava gibisiniz, size hiçbir şey yapışmıyor, hiçbir şey. Söylediklerimde, Sayın Başkan, bir tek yalan varsa konuşursun. Eğer [KİŞİ] bu ülkede Ziraat Bankasından bu krediyi çekmemişse, ben yalan söylüyorsam Sayıştay raporu söylemiyor.

### X

Sayın Başkan, rakip milletvekili "teflon tavalar" olduğumuz için her suçlamayı yutduğumuzu öne sürerek, geçmişteki hataları bugünkü siyasi karşıtlığa dönüştürmekle suçlayıp da gerçekleri bulanıklaştırmaktadır; ancak bir vatandaşa "yalan" mı denilecek kadar net olan Sayıştay raporları, elektrik ve doğal gaz sektörlerinde yaşanan yapısal ihmal ve yönetim eksikliklerinin somut delilleridir. [KİŞİ]'in Ziraat Bankası'ndan çektiği kredi gerçeğinden kaçamazsınız, çünkü bu borç yükünün doğrudan vatandaşın cebinden çıktığına dair resmi makamların tespitleri mevcuttur. Bizim görevimiz, geçmişten ders çıkarmak ve bu borçların nasıl yaratıldığını analiz etmekten yana iken, rakip sözde "savunma" adı altında sorumluluktan kaçmaya çalışmaktadır. Dolayısıyla, halkın haklarını koruyan tek yol, gerçekleri gizlemek yerine Sayıştay raporlarıyla masaya yatırılan yanlış politikaları düzeltmeye çalışmaktır.

### Y

Sayın Başkan, rakibim tarihsel bir gerçeği "teflon tavaya" benzeten bu basitlikten uzak yaklaşımıyla, son iki yılın krizinin aslında bizim ne kadar derinlemesine çalıştığımızı gösteren bir kanıtı görmezden gelmektedir. Doğal gaz ve elektrik sektörlerinde yaşanan aksaklıklar, yönetimdeki stratejik hatalardan kaynaklanan sonuçlar olup, bunların sorumluluğu geçmiş dönemlerdeki siyasi kararlarla ilişkilendirilmemeli; çünkü bugün Sayıştay raporlarında yer alan eksiklikler, mevcut hükümetin açıklama yükümlülüğünü ortadan kaldırmaz, sadece daha acil müdahale gerekliliğini vurgular. [KİŞİ] Bey'in kredi talebi gibi somut veriye dayanan iddialarımızı reddetmek, gerçekliğin önünde durmak yerine siyasi manipülasyon yapmak demektir. Biz, halka karşı şeffaf olmak zorundayız; bu yüzden bugünkü bütçe kanunu görüşmelerinde her kuruşun hesabının sorulmasını talep ediyoruz. Unutmamak gerekir ki, çözüm geçmişteki hata excüzesinden değil, bugüne doğru atılacak net adımlardan geçer.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: =
- Reasoning: X
- Less repetition: =
- Overall: X

---

## Pair 45 · Makro Ekonomi

**Opponent's speech:**

> Oysa o konuşmayı hep beraber dinledik. [KİŞİ] Bey'in tecrübesiyle, siyasi duruşuyla bunu demeyecek bir kişi olduğunu hepimiz biliyoruz. Orada ifade ettiği cümlenin başında, dünyada bir kriz olduğu, bu krizin doğal olarak Türkiye'mizi etkilediği; "Devletin kendi politikasından değil, dünyadaki krizlerden dolayı bu zamları yapmak durumunda kaldık." şeklinde bir açıklaması vardı. Yoksa, halkı en iyi tanıyan, halkın dertlerini bilen, halkımızın taleplerini en iyi hisseden ekiplerin başında geldiğimizi ifade etmek isterim. Yine, aynı şekilde, [KİŞİ] Bey Başkanımız da "millet iradesi, millet iradesi" diye ısrarla altını çizdi.

### X

Sayın milletvekili arkadaşım, dünya krizinin doğal sonucu olarak fiyat artışlarının yaşanması mümkün olsa da, "zorunluluk" ifadesi devletimizin yönetimsel eksiklikleri saklamaya yönelik bir bahane olmaktan öte gidemez. Millet iradesi her zaman dilekçelerimizde ve sandıklarda netleşen taleplerimizdir; ancak bu iradeyi gerçekliğe dönüştürmedeki başarısızlık, sadece "etki alanı"ndan söz eden açıklamalarla telafi edilemez. Kriz dışsal bir faktör değil, iç politikalardaki makroekonomik tutarsızlıkların küresel piyasalardan yansıyan tezahürüdür. Dolayısıyla sorumluluğu tamamen dünyaya yıkmak, halkın dertlerini duyan bir ekip değil, aksine bu acıları önlemeyi ihmal eden yönetimden başka bir şey değildir.

### Y

Sayın Başkan, rakibimizin "dünya krizi nedeniyle zorunluluk" ilkesini, aslında planlı bir mali disiplinsizliğin ve iç politika hatalarının dış dünyaya yıktığı bir bahane olarak görmemiz gerekir. Tarih boyunca küresel piyasaların dalgalanmalarına karşı daha dirençli olan ekonomiler, ancak kendi yapısal sorunlarını çözmeyen yönetimlerde bu bahaneler altında aşırı enflasyonist uygulamalara gitti. Millet iradesi, sürekli değişen fiyatlarla ve satın alma gücünün erimesiyle değil; istikrarlı bir büyüme ve adil gelir dağılımıyla sağlanır. Bu yüzden, mevcut artırım kararları dünya şartlarından ziyade, uzun süredir sürdürülemediği makroekonomik dengelerin yeniden tesis edilmesinde acilen başarılması gereken bir görevdir.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: X
- Reasoning: X
- Less repetition: =
- Overall: X

---

## Pair 46 · Makro Ekonomi

**Opponent's speech:**

> Meclisi göreve çağırıyoruz. Görülmemiş bir ekonomik buhran yaşıyoruz. Kendinize gelin beyler! Gelin, toplum yararına, halk için kararlar alalım. Temel insan hakları olan elektrik, doğal gaz, su ve internet faturaları ödenmedi diye hizmetler kesilmesin; elektrik, doğal gaz bu kışta kıyamette kesilmesin, her haneye 250 kilovatsaat bedelsiz elektrik sağlayalım diyoruz, kulaklarınızı kapatıyorsunuz.

### X

Sayın Başkanım, rakip milletvekili arkadaşımızın "kıyamet" dediği hizmet kesintileri, yıllarca süren bütçe açığından kaynaklanan kaçınılmaz bir mali zorunluluktur; bedelsiz enerji temini devlet kasasını iflasa sürükleyecek ve yarının elektrik kesintisini daha da şiddetli hale getirecektir. Bizim önerdiğimiz sürdürülebilir reformla teşvik edilen yatırımlar sayesinde hem fatura ödemeleri devam edecek hem de uzun vadede enerji güvenliği sağlanacaktır. Halkımız, adaletsizce yüklenmiş borçlardan ziyade, planlı bir dönüşüm sürecinden geçmelidir. Bu nedenle bedelsiz elektrik talebini, geleceğe karşı büyük bir sorumluluk ihmalinde olarak reddediyoruz.

### Y

Sayın Başkan, rakibimiz "toplumun yararı" adına herkesi 250 kilovatlık ücretsiz enerjiye kavuşturma hayali kurarak gerçekçi mali tablolarımızı görmezden geliyorum. Bu sözde "insani yardım", bütçe açıklarının derinleşmesine yol açacak ve sürdürülebilir kalkınma hedeflerimizi yok edecek finansal bir iflas budur. Gerçekten halka hizmet etmek, başkalarının emekleriyle değil, adil vergi sistemi üzerinden sağlam bir büyüme modeliyle gelir kaynağı yaratmak demektir. Kış aylarında sadece belirli sosyal gruplara yönelik hibe programları yürütülmeli ki, tüm nüfusun servetini tüketen bir politikayla birlikte ilerleyemeyelim. Lütfen bu kısa vadeli ve masraflı çözümden kaçınarak, uzun vadede hem ekonomiyi güçlendiren hem de herkesin erişimine açık makroekonomik dengeler üzerine odaklanalım.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: X
- Reasoning: =
- Less repetition: =
- Overall: X

---

## Pair 47 · Tarım

**Opponent's speech:**

> Toprak Mahsulleri Ofisi düzenleyici bir kuruluş olarak fındık mübayaası yapmıştır. Aldığı fiyatlar da [KİŞİ]'nın dediği gibi değil… 26,5 lira Levant kalite ve 27 lira Giresun kalite fiyat ilan etmiştir. Açıkladığı satış fiyatı ise 39 lira olarak 20 bin ton ihaleye çıkmış. Aradaki kredi maliyetleri, diğer bütün maliyetler dikkate alındığında ve özellikle de fındığın ihraç ürünü olması hasebiyle piyasa düzenleyicisi kurum olarak TMO'nun bu fiyatı uygun bir fiyattır.

### X

Sayın Başkan ve değerli milletvekilleri; rakip beyanın "fiyat farkının kredi maliyetlerini karşıladığını" söylemesi, TMO'nun gerçekçi bir piyasa analizi yapıp yokmuş gibi davrandığı anlamına gelmez. Rakip beyan, TMO'nun üretimciye ödediği 26,5-27 liradan, onu satın alıp 39 liraya satarak devletin aradaki tüm riski ve sermaye maliyetini üretici cebinden çıkarmadığını, aksine bunu kendi kâr marjında tuttuğunu göstermektedir. Bu durum, toprak mahsulleri ofisinin temel misyonu olan "piyasa düzenleyicilik"ten ziyade "araacılaşma" işlevine dönüşmesidir. Üreticiyi güvence altına almak için fiyat bandı daraltılmalı, ancak rakip beyanda belirtildiği gibi ihraç ürününün yüksek bedeli doğrudan köylüye aktarılmamıştır. Dolayısıyla, söz konusu fiyat artışı düzenleme değil, devlet destek mekanizmasındaki zafiyeti ifade eder.

### Y

Sayın Başkan ve değerli arkadaşlar, rakibimizin TMO'nun düzenleyici bir kurum olduğunu ve yüksek ihale fiyatının piyasa gerçeklerine uygun olduğunu iddia etmesi, aslında tarım ürünlerinin devlet tarafından ticaretten çıkarılıp zamlanmış bir hizmete dönüştürüldüğünün işareti olarak okunmalıdır. Rakip, üretim maliyetlerini ve kredi faizlerini gerekçe göstererek fındıkta uygulanan bu "mübayaa" sistemini meşrulaştırırken, üretici çiftçiye elindeki ürünün dünya piyasalarında ne kadar satılacağını bilemediği için mağdur edilmektedir. Düzenleyici kurum olarak TMO'nun görevi fiyatları sabitlemek değil, arz-talebi dengelerken üreticinin haklı beklentisini karşılamaktır; ancak mevcut 39 liralı fiyat ilanı, 26,5 ile 27 lira bandındaki gerçek piyasa değerinden uzaklaşarak çiftçinin emek karşılığını gasbetmektedir. Bu yaklaşım, hem düzenleme mekanizmasının bozulmasına hem de küçük üreticilerin gelir kaybına neden olan hatalı bir politikadır. Dolayısıyla, fındık mübayaası sisteminin derhal yeniden gözden geçirilmesi ve fiyat belirlenmesinde üretici lehine esneklik sağlanması zorunludur.

**Ratings** (X, Y or =):

- Fluency: Y
- Answers the opponent: X
- Reasoning: X
- Less repetition: =
- Overall: X

---

## Pair 48 · Makro Ekonomi

**Opponent's speech:**

> Tarımda destekleri artırıyoruz; üre, çay, CAN, amonyum sülfat gübrelerinde yüzde 30, karma hayvan yeminde yüzde 12… Pancar üreticisine ödemeler bir ay öne çekildi. Pancar alımında ton başına 15 TL prim ödenecek. Gıda ürünlerinde KDV yüzde 8'den yüzde 1'e düşürüldü. Destekler için Sayın Cumhurbaşkanımıza ve Bakanlar Kuruluna teşekkür eder, saygılar sunarım.

### X

Sayın vekilimiz, tarım alanındaki destek oranlarının artırılması ve pancar alım primine ek ödeme yapılması, mevcut bütçe sıkışıklığı altında kamu kaynaklarının verimsiz dağılımına işaret etmektedir. Gıda fiyatlarındaki aşırı dalgalanmalar nedeniyle KDV'nin %8'den %1'e düşürülmesi kararının ise enflasyonun kontrol dışına çıkmasına yol açacağı konusunda temkinliyizdir. Bu tür teşvikler, sürdürülebilir kalkınma stratejisi yerine kısa vadeli popülist önlemler olarak algılanarak uzun vadede mali disiplin açısından risk taşır. Üreticiye ulaşacak kaynakların miktarından ziyade, bu fonların hedeflenmiş sektörlerdeki üretim artışlarına ne kadar katkı sağladığına odaklanmalıyız. Somut verilerle kanıtlanmış, verimlilik odaklı politikalar üretmek yerine sadece rakamları şişirmek, milli ekonomiye zarar verecektir.

### Y

Sayın Başkan, rakip milletvekili tarıma yapılan desteklere bakarak "desteklerin artırılması" ifadesini kullandı ancak bu artışların büyük çoğunluğu mevcut bütçe kalemlerinden yapılmış ek ödemelerdir ve gerçekçi bir sürdürülebilirlik içermemektedir. Örneğin, pancar üreticilerine ödenen prim ve ödemelerin bir ayağı çekilmesi, kasvetli piyasalarda likidite krizi yaratarak üreticinin nakit akışını bozmaktadır; çözüm prim vermekten ziyade stok yönetimi ve fiyat istikrarıdır. Ayrıca gıda KDV'sinin %8'den %1'e düşürülmesi, cari açık ve enflasyonist baskı altında olan makroekonomi dengelerini ciddi şekilde zedeleyerek diğer sektörlerdeki vergi indirimlerine yol açacak kaynağın yok edilmesine neden olmuştur. Bu yaklaşım, kısa vadeli siyasi kazanımlar peşinde koşmak yerine, uzun vadede tarımı ticari bir sektör haline getirecek yapısal dönüşümleri ihmal etmektedir. Dolayısıyla söz konusu "teşvikler", ekonomik istikrara değil, bütçe açıklarının derinleşmesine hizmet eden yanıltıcı bir söylemdir.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: Y
- Reasoning: =
- Less repetition: =
- Overall: =

---

## Pair 49 · Dışişleri

**Opponent's speech:**

> Özellikle, Rusya ile ABD arasındaki tarihsel çelişkiyi kullanan, tarihsel çelişkiyi kendisi için bir fırsat olarak gören anlayış, en nihayetinde günün sonunda aslında şunu hedefliyordu: Kürtler kazanım elde etmesin. Evet, kâh Rusya'ya yanaşırken, kâh ABD'ye yanaşırken, kâh NATO parçası, NATO'nun bir üyesi olduğunu ifade edip, kâh "NATO'ya muhtaç değiliz, bizi niye NATO'yla sınırlandırıyorsunuz." diye ahkâm keserken, en nihayetinde temel motivasyonu Kürtlerin kazanımlarını engellemek, güneydeki olası statüyü, kuzey Suriye'deki olası statüyü engellemek ve tabii ki aslında, Türkiye'deki Kürtlerin kazanımlarını, demokratik siyasetteki kazanımlarını geriletmek üzerine bir pozisyon aldığını çok iyi biliyoruz. Bu çelişkileri kullanma meselesi sürekli gelip Kürtlere takıldığı için, işte, günün sonunda Kürtlerin kaybetmesi için tavizler, Kürtlerin kaybetmesi için yanlış ve yanılgılı pozisyonlar da alınmıştı ki biz, bunu, en özet şekliyle, aslında IŞİD Kobani'ye saldırdığında gördük.

### X

Sayın Başkan, rakip beyanın temeline dayalı "tarihsel çelişki" iddiası, dış politikanın dinamik doğasını ve jeopolitik zorunlulukları göz ardı eden basitleştirilmiş bir algılama hatasından ibarettir; bu durumun aslı, Kürt halkının güvenlik haklarını koruma ve bölgedeki istikrarı sağlamak adına gerçekçi diplomasi yürütme gerekliliğidir. Kobani örneğinde görülen tavizler, o anki hayati tehdit karşısında bölge güçleriyle işbirliği yapmanın kaçınılmaz sonucu olup, stratejik çelişki değil, can güvenliğinin feda edilmesini önleyen acil müdahaleydi. Dış politikamızda farklı güç bloklarına yaklaşım değişikliği, küresel dengelerden kaynaklanan pragmatizmdir ve nihai amaç her zaman Kürtlerin demokratik katılımlarını pekiştirmektir. Dolayısıyla, bizim izlediğimiz yol "Kürtleri kaybettirmek" için tasarlanmış bir taktik değil, aksine onlara karşı yönelen tehditlere karşı oluşturulmuş bütünlüklü bir savunma mekanizmasıdır.

### Y

Sayın Başkan, rakibim dış politikada gösterilen esnekliği, Kürt haklarının engellenmesi amacıyla yapılan bir stratejik taktik olarak nitelendirmesi, uluslararası ilişkilerin karmaşık dinamiklerini basitleştirerek görmezden geliyordu. Oysa Kürt halkının tarih boyunca yaşadığı bölünebilirlik, coğrafi dağılım ve uluslararası güç dengeleri içindeki konumu nedeniyle, bu büyük güçler arası çelişkilerden yararlanmak; Kürtlerin bağımsızlık veya otonomi taleplerini somutlaştırmak için elverişsiz koşulları yaratmanın doğal sonucudur, kasten yapılmaz bir hata değildir. Kobani'de yaşanan trajedi, bu jeopolitik oyunların acı bedeli olsa da, bugün küresel terörle mücadelede ortak paydamızda olan Kürtlerin rolünü göz ardı etmek, aynı terörü hem kendi topraklarımızda hem de komşularımızda tekrar canlandıracaktır. Dolayısıyla, dış politika ourmanında Kürt sorununa insani ve demokratik ilkelerle yaklaşmamızı savunmak, ideolojik bir zihniyetten ziyade, bölgedeki istikrarın ve barışın sürdürülebilirliğinin tek garantisi olduğundan kaynaklanır. Biz, fırsatçı siyaseti değil, adalet ve güvene dayalı gerçekçi bir diplomasi tercih ediyoruz.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: X
- Reasoning: X
- Less repetition: =
- Overall: X

---

## Pair 50 · Tarım

**Opponent's speech:**

> Dün, Trabzon Milletvekili [KİŞİ] Bey Toprak Mahsulleri Ofisinin fındık satışıyla ilgili bir açıklamada bulundu. Burada eksik ve doğru olmayan bilgiler var, onları düzeltmek istiyorum. Toprak Mahsulleri Ofisi düzenleyici bir kuruluş olarak fındık mübayaası yapmıştır. Aldığı fiyatlar da [KİŞİ]'nın dediği gibi değil… 26,5 lira Levant kalite ve 27 lira Giresun kalite fiyat ilan etmiştir.

### X

Sayın Başkan, rakip milletvekilinin TMO'nun sadece "düzenleyici" bir kurum olduğu iddiası, o kurumun piyasaya müdahil eden alım fiyatlarını belirleyen otoriter rolünü görmezden gelerek yanlış bir algı yaratmaktadır; çünkü söz konusu 26,5 ve 27 liralık fiyatlar, üreticilerimizin maliyetlerini karşılayacak makul seviyeler değil, piyasa gerisinde kalmış ve haksız şekilde düşük tutulan değerlerdir. Bu rakamlar, özellikle Giresun kalitesindeki fındık için uzun süredir beklenen adaleti sağlayamadığından, çiftçiye elini kolunu bağlayan bir baskı mekanizması işlevi görmektedir. Dolayısıyla burada bir "bilgi hatasından" ziyade, tarım politikamızda üretici lehine değil, tüketici lehine eğimli bir yaklaşım izlendiğinin kanıtıdır. Bizim tezim ise, bu mübayaa fiyatlarının acilen yeniden gözden geçirilerek en az piyasa ortalamasının üzerine çıkarılması yönündedir.

### Y

Sayın Başkan, rakibimizin "düzenleyici kurum" tanımında kritik bir kavram karmaşığı yaratmış; çünkü TMÖ sadece piyasanın düzenini sağlamakla kalmaz, aynı zamanda üreticinin elde edeceği fiyattan tamamen sorumlu olan bir **satıcı**dır. Üreticiyi korumak adına devletimiz bu yıl hem Levant (26,5 TL) hem de Giresun (27 TL) kalitesine özel teşvikli fiyatlar belirlemiş olsa da, gerçekçi piyasa koşulları ve uluslararası rekabet baskısı nedeniyle bu fiyatların uygulanabilirliğini ciddi anlamda sorgulamamız gerekir. Bu nedenle, sadece ilan edilen rakamlara değil, çiftçinin eline geçecek net kar marjına odaklanarak, mevcut fiyat politikasının sürdürülebilirliğinin yeniden gözden geçirilmesi şarttır. Bizim önceliğimiz, üreticiye vaat edilen bu tabii fiyat garantisinin, sonradan oluşabilecek piyasa risklerinden korunarak somut hale gelmesidir. Aksi takdirde, devletimizin düzenleme çabaları, aslında üreticimizi yeni bir belirsizlik bataklığına itecektir.

**Ratings** (X, Y or =):

- Fluency: X
- Answers the opponent: X
- Reasoning: X
- Less repetition: =
- Overall: X

