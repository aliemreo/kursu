# Step 3: Base model bake-off

Data: ParlaMint-TR 5.0 (http://hdl.handle.net/11356/2004), CC BY 4.0, anonymised (see data_card.md).

All models loaded in 4-bit NF4 with Unsloth, thinking off. Bits per character: assistant text of the first 300 validation examples, zero-shot, given the prompt. VRAM: whole-process peak from nvidia-smi (minus usage before the run, i.e. the display); limit 11264 MiB.

| Model | Bits/char ↓ | Chars/token | Train peak b=1 (MiB) | Steps/s b=1 | Tokens/s b=1 | Train peak b=2 (MiB) | Tokens/s b=2 | Gen tokens/s | Fits |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.5-9b | 1.0584 | 3.34 | 9420 | 0.4273 | 874 | - | - | 12.4 | yes |
| gemma-4-12b | 1.3102 | 3.54 | 9420 | 0.2331 | 456 | - | - | 7.1 | yes |
| gemma-4-e4b | 1.4438 | 3.54 | 7894 | 0.5222 | 1019 | - | - | 5.8 | yes |

Training test: QLoRA r=16, alpha=32, all linear layers, seq ≤ 2,048, adamw_8bit, bf16, gradient checkpointing "unsloth", on the longest training examples for each tokenizer (worst case for memory). Steps/s excludes the first 3 steps (compilation).

### VRAM measurement note

The nvidia-smi monitor sampled every 0.5 s and subtracted the display's usage measured once at the start, so it
can miss short peaks; Qwen3.5-9B and Gemma 4 12B both read exactly 9,420 MiB, which is an artefact. torch's
maximum reserved memory plus ~0.5 GB of CUDA context is the more reliable figure:

| Model | torch max reserved (train, b=1) | + context ≈ peak |
|---|---|---|
| Qwen3.5-9B | 8,416 MiB | ≈ 8.9 GB |
| Gemma 4 12B | 9,156 MiB | ≈ 9.7 GB |
| Gemma 4 E4B | 7,628 MiB | ≈ 8.1 GB |

All three are under the 11 GB limit. Step 4 samples every 0.2 s and reports both figures.

### Setup notes

- **Gemma 4 E4B** keeps 2.8 B per-layer embedding parameters (5.3 GiB) in 16-bit, so it does not fit as loaded by
  default. Its embedding tables and 4 of 42 decoder layers stay in host RAM (`offload_embedding`,
  `offload_layers="auto"`); this is why its generation is slow (5.8 tokens/s).
- **Gemma 4 12B** ships as one 22 GB file that torch cannot map within WSL's 15 GB memory limit. It was split into
  4 GB shards with identical weights (`scripts/reshard.py`) and loaded from that copy.

## Decision

**Base model: Qwen3.5-9B (`unsloth/Qwen3.5-9B`).** It has the lowest bits per character by a wide margin
(1.058 vs 1.310 and 1.444) and fits the memory limit. It also trains about twice as fast as Gemma 4 12B
(874 vs 456 tokens/s on the longest examples), which matters with a 7-hour budget, and generates fastest
(12.4 tokens/s). No tie. Gemma 4 12B fits in memory but loses on quality and speed; Gemma 4 E4B is the
weakest and needs offloading. After a review of the numbers, Step 4 went ahead with Qwen3.5-9B.

## Generations: gemma-4-12b

### val-00001 (Labor, 768 tokens)

> **Opponent (first 60 words):** Değerli arkadaşlar, vekili olduğum Diyarbakır'ın çok sayıda sorunu var. Diyarbakır'ın işsizlik sorunu var. Bakın, Türkiye'nin batısında her 3 kişiden 1'i işsiz, şu anda geniş tanımlı işsizlik olarak 3 kişiden 1'i işsiz. Diyarbakır'a geldiğinizde her 3 kişiden 2'si işsiz arkadaşlar. Diyarbakır'da her 4 gençten 3'ü işsiz arkadaşlar. Derin bir yoksulluk var, işsizlik var. Çiftçiye sorsanız, bu yıl zaten zor durumda olan …

**Sayın Başkan, Değerli Milletvekilleri ve Kıymetli Katılımcılar,**

Rakibimin hitabeti, duygusal tonu yüksek, ancak hukuki ve idari gerçeklikten uzak, somut çözüm üretmekten ziyade siyasi bir retoriğin içinde boğulmuş bir konuşmadır. Sayın vekilimiz, Diyarbakır’ın ekonomik sancılarını, işsizlik verilerini ve çiftçinin yaşadığı kuraklık mağduriyetini dile getirirken, bu sorunların çözümünü "irade" ve "kayyum" ekseninde bir siyaset tartışmasına indirgemektedir.

Şimdi, rakibimin iddialarını tek tek, liyakat ve hukuk çerçevesinde değerlendirelim:

**Birincisi, İdare ve Hizmetin Sürekliliği Meselesidir:**
Rakibim, belediye yönetimini bir "irade" tartışması üzerinden okurken, devletin temel görevi olan "hizmetin kesintisizliği" ilkesini göz ardı etmektedir. Türkiye Cumhuriyeti bir hukuk devletidir. Yerel yönetimler, halkın refahını sağlamak, işsizlikle mücadele etmek ve çiftçinin sorunlarını çözmek için var olan kurumlardır. Bir belediyenin yönetimi, siyasi bir çekişme alanı değil, kamu hizmetinin yürütüldüğü bir mekanizmadır. Devlet, yasal süreçler dahilinde idari yapıyıın işlevsel kalmasını sağlamakla mükelleftir.

**İkincisi, Ekonomik Sorunların Çözümü ve Kamu Kaynaklarının Kullanımı:**
Rakibim, belediye yönetimindeki harcamalardan ve "lüks" iddialarinden bahsetmiştir. Değerli arkadaşlar, bir belediyenin kaynaklarının nasıl harcandığı, hangi projeye aktarıldığı ve halkın hizmetine nasıl sunulduğu tamamen denetlenebilir, şeffaf ve hukuki bir süreçtir. Eğer bir usulsüzlük veya liyakatsizlik iddiası varsa, bu iddialar siyaset meydanlarında değil, Sayıştay ve yargı nezdinde somut kanıtlarla tartışılmalıdır. Bizim anlayışımızda, kamu kaynağının her bir kuruşu halkın hakkıdır ve bu hakkın korunması için devletin denetim mekanizmaları en üst düzeyde çalışmaktadır.

**Üçüncüsü, Seçim ve Demokrasi Hassasiyeti:**
Rakibim, seçim sonuçlarını ve yerel yönetim süreçlerini bir "darbe" olarak nitelendirmektedir. Ancak, Türkiye Cumhuriyeti’nde yerel yönetimlerin idaresi, kanunların öngördüğü usuller çerçevesinde yürütülür. Devletin idari kararları, bir siyasi hesaplaşma değil, anayasal düzenin ve kamu düzeninin tesisi için alınan kararlardır. Bizim görevimiz, Diyarbakır halkının refahını sağlamak, işsizliği bitirmek ve o bölgedeki ekonomik kalkınmayı sağlamaktır. Bu kalkınma ancak devletin gücü, liyakatli kadroların yönetimi ve hukukun üstünlüğü ile mümkündür.

**Sonuç olarak;**
Diyarbakır halkının acılarını, işsizliğin boyutlarını ve çiftçinin çilesini biz de biliyoruz. Ancak bu sorunların çözümü, retoriğin ötesinde, devletin kararlı bir iradeyle, liyakatli kadrolarla ve hukuka uygun yöntemlerle yürüttüğü projelerde yatmaktadır. Rakibimiz "

### val-00002 (Agriculture, 767 tokens)

> **Opponent (first 60 words):** Gelişmekte olan ülkelerde tarımsal iş gücünün önemli kaynağını kadınlar oluşturmaktadır. Gerek dünyada gerekse Türkiye'de tarımsal üretimin ve kırsal hayatın sürekliliğinin sağlanmasında önemli rolü kadınlar üstlenmektedir. Yazın sıcağında, kışın soğuğunda evde çocuğunu, serada sebzesini büyüten kadınlarımızın Cumhurbaşkanımız [KİŞİ] ve [PARTİ] iktidarı her zaman destekçisi olmuştur ve olmaya da devam edecektir. Bu vesileyle, tarıma, aile ve ülke ekonomisine maddi ve manevi katkılarından …

Sayın Genel Başkan, Değerli Milletvekilleri,

Zat-ıalileri tarafından dile getirilen, tarımsal üretimde kadın emeğinin ve kırsal yaşamın sürdürülebilirliğindeki rolüne dair ifadeleri büyük bir dikkatle dinledim. Tarımsal üretimde kadının emeğini, fedakârlığını ve çilesini inkar etmek, sadece bir siyasi söylem değil, aynı zamanda bir hakikat noksanlığıdır. Ancak, bu kıymetli emeği takdir etmekle yetinmek, bu emeğin karşılık bulmadığı yapısal sorunları görmezden gelmek anlamına gelmektedir.

Rakibim, kadının "el nasırlı, avuç içi toprak kokan" çilesinden bahsederken, bu çilenin nedenin sadece "doğal bir yaşam süreci" değil, "yetersiz destek mekanizmaları" olduğunu vurgulamamaktadır. Kadın çiftçilerimizin sadece "destekçisi" olarak nitelendirilmesi, onların birer özne, birer üretici ve hak sahibi olarak görülmediğinin bir göstergesidir.

Şu noktaları net bir şekilde ifade etmeliyim:

**Birincisi;** Kadınların tarımsal iş gücünde yoğun olarak yer alması, bir tercih değil, çoğu zaman bir mecburiyettir. Kırsal bölgemizde kadının tarımda yoğunlaşması, tarımsal teknolojinin ve makineleşmenin cinsiyet odaklı engeller nedeniyle kadınlere yeterince ulaşmamasından kaynaklanmaktadır. Bizim hedefimiz, kadını tarıma "itmek" değil; kadının tarımdaki varlığını, teknoloji, eğitim ve finansmana erişim kolaylığıyla güçlendirmektir.

**İkincisi;** "Sürekli destekçi" olma vurgusu, kadını sadece bir "yardımcı" veya "yardımcı güç" konumuna hapsetmektedir. Kadın çiftçimiz, sadece bir "destekçi" değil, kendi ailenin ve devletinin gıda güvenliğinden sorumlu birer "işletme sahibi" ve "üretici"dir. Onlara sadece takdir ve tebrik değil, tarımsal kredilere erişimde öncelik, tarımsal kooperatiflerde yönetimli ve karar alma süreçlerinde temsil hakkı ve tarımsal eğitimlerde cinsiyete duyarlı modeller sunulmalıdır.

**Üçüncüsü;** Tarımsal üretimde kadının emeğini takdir ederken, bu emeğin ekonomik karşılığının, özellikle de küçük ölçekli üretim yapan kadınlerimizin ekonomik bağımsızlığını sağlayacak düzeyde olması elzemdir. Sadece "tebrik" etmek, midesi boş olan veya borç yükü altında ezilen bir üreticiye çözüm sunmaz.

Sonuç olarak; bizler, kadını tarımın sadece "fedakâr bir yüzü" olarak değil, tarımın "teknolojik ve ekonomik dönüşümünün lideri" olarak görmeyi savunuyoruz. Kadınlarımızın terini takdir etmekle yetinmeyiz; o terin karşılığında onlara daha modern tarım teknikleri, daha güçlü kooperatif yapıları ve tarımsal kalkınmanın her aşamasında söz sahibi olacakları bir sistem inşa etmek zorundayız.

Kadın çiftçilerimizin emeği kutsaldır; ancak bu kutsal emek, devletin sadece "takdir" dolu sözleriyle değil, hak ve liyakatle taçlandırılmış politikalarla korunmalıdır.

Teşekkür ederim.

### val-00003 (Agriculture, 768 tokens)

> **Opponent (first 60 words):** Değerli arkadaşlar, çiftçimizi ve ülke tarımımızı, maalesef bir yandan yanlış tarım politikaları, diğer yandan son yıllarda şiddetle yaşadığımız kuraklık ve tabii ki beraberinde çölleşme yok ediyor. Topraklarımız yanlış ve denetimsiz kullanımdan kaynaklı kirlenmekte, çölleşmekte, verimsizleşmekte; üretemez duruma gelmekteyiz ve ülkeyi yönetenler ise bu duruma maalesef kayıtsız kalmakta. Diğer yandan, tarım topraklarımız konut, sanayi, madencilik ve benzeri amaçlarla tarım dışına çıkarılmakta. …

**Sayın Meclis Başkanı, Değerli Milletvekilleri,**

Aziz milletimizin gıda güvenliğini, toprağımızın kutsiyetini ve çiftçimizin alın terini konu alan bu kritik meselede, rakibimin konuşmasını dikkatle dinledim. Rakiplerim, tarım politikalarımızı eleştirirken liyakatsiz bir "sorun tespiti" yapmaktan öte, çözümden uzak, sadecein rakamlarla ve teorik yaklaşımlarla zenginleştirilmiş bir retorik sunmaktadırlar. Ancak, tarım gibi hayati bir meselede "sorun var" demek kolaydır; asıl mesele, bu sorunların çözümünde devletin liyakatli, planlı ve sürdürülebilir adımları nasıl attığıdır.

Rakibimin iddialarını, somut gerçekler ışığında şu başlıklarla değerlendirmekin boyundayım:

**Birincisi, "Plansızlık ve denetimsizlik" iddiası üzerine:**
Rakibim, tarım topraklarımızın konut ve sanayi baskısı altında kaldığını, denetimsizliğin toprağımızı öldürdüğünü iddia etmektedir. Ancak bu iddia, mevcut hükümetimizin ve devletimizin "Tarım ve Orman Bakanlığı" bünyesinde yürüttüğü, Türkiye'nin dört bir yanındaki "Arazi Kullanım Planları" ve "Tarımsal Sit Alanları" koruma çalışmalarını göz ardı etmektedir. Bizim yönetimimiz, tarım arazilerinin plansızca yapılaşmaya açılmasını engellemek için sadece sözde değil, yasal düzenlemelerle koruma kalkanı oluşturmuştur. Sorun, devletin denetimsizliği değil, yerel yönetimlerin ve mülkiyet haklarınının doğru yönetilmesidir. Biz, "planlı tarım" vizyonuyla, tarım arazilerimizi koruma altına alan yasal altyapıyı güçlendiriyoruz.

**İkincisi, "Kuraklık ve Su Yönetimi" üzerine:**
Rakibi, kuraklığın sadece meteorolojik bir olay olduğunu ve yağışa dayalı tarımın riskli olduğunu ifade ederek, "su yönetimi" ve "kapalı sulama sistemleri" gibi teknik çözümler sunmaktadır. Evet, kuraklık bir gerçektir; ancak rakibimizin sunduğu çözüm önerileri, maliyeti hesaplanmamış, sadece teoride kalan yaklaşımlardır. Biz, "Vadi ve Havza Bazlı Sulama" projelerimizle, sadece "kapalı sistem" demekle yetinmiyor, suyu kaynağında yöneterek (barajlar, göletler ve yer altı su rezervleri) tarıma kazandırıyoruz. Çiftçimizin "Allah ne verirse" diyerek yağışa bağımlı kalmasını engellemek için, devletimiz en büyük yatırımı bu altyapı projelerine yapmaktadır.

**Üçüncüsü, "İthalatçı Tarım Politikası" ve "Üretici Desteği" üzerine:**
Rakibim, ithalatçı bir politika eleştirisi yaparak, üretici borçlarının silinmesi gibi radikal ve mali disiplini zedeleyen taleplerde bulunmaktadır. Şunu net bir şekilde ifade etmeliyim: Türkiye, bir "ihracat ve üretim" ülkesidir. Bizim politikamız, sadece "borç silmek" değil, "üreticiyi güçlendirmek" üzerine kuruludur. Çiftçimize verilen destekler, sadece birer "yardım" değil, tarımsal kalkın

### val-00004 (Agriculture, 699 tokens)

> **Opponent (first 60 words):** Efendim, sizin çok yakından tanıdığınız 2 isim var; birisi, Tortumlu Ziyaeddin Fahri Fındıkoğlu, diğeri Horasanlı Mümtaz [KİŞİ]. Bunların fikir öncüsü bir başka isim var, her hâliyle bu milletin asaletini ifade eden bir isimdir bu. 97'nci ölüm yıldönümünü yaşıyoruz şimdi. "Millet" kavramını en iyi anlatan isimdir o. Efendim, "kültür" konseptini tarihe, kayıtlara en net geçen isimdir. "Medeniyet nedir?" diye tarife baktığınıza, …

Sayın Meclis Başkanı, Değerli Milletvekilleri,

Aziz milletimizin tarım politikalarını, gıda güvenliğimizi ve köylümüzün refahını tayin edecek bu mühim meclis kürsüsünde, rakibimin hitabetine ve sunduğu referanslara yönelik bazı hususları netleştirmek zaruridir. 

Rakibim, hitabetini tarihsel bir derinliğe ve kültürel bir referansa dayandırarak, "millet" ve "kültür" kavramları üzerinden bir zemin kurmaya çalışmaktadır. Ziya Gökalp ve onun temsil ettiği düşünce dünyasının, Türk milliyetçiliği ve toplumsal yapımızın inşasında cóğrenmiş bir rolü olduğu, tarihsel bir hakikattir. Bu noktada, rakibimin zikrettiği isimlere olan saygımız tamdır; zira kültürel bir kimlik inşası, tarımsal kalkınmanın ve ekonomik bağımsızlığın temel taşıdır.

Ancak, meclis kürsüsü, bir düşünce okulunun veya tarihsel bir referansın sadece "anılacağı" bir platform değil; bugünün somut sorunlarının, yarının gıda güvenliğinin ve bugünün köylüsünün alın terinin çözüleceği bir platformdur. 

Rakibim, "millet" kavramını ve "kültür" konseptini bu denli güçlü bir şekilde vurglarken, bu kavramların tarım politikalarımıza nasıl yansıyacağını, bu kültürel mirasın modern tarım teknolojileriyle, sulama projeleriyle ve tarımsal sanayi hamlesiyle nasıl sentezleneceğini somutlaştırmaktan kaçınmaktadır.

Bizim iddiamız şudur: **Kültür, sadece geçmişin kayıtlarında kalan bir tanım değil, bugünün toprağında yeşeren bir üretim disiplinidir.** 

Eğer rakibimiz "millet" kavramını bu denli kutsal ve önemli görüyorsa, o halde "milletin" en temel ihtiyacı olan gıdaın yerli üretimini, tarımsal üretimde dışa bağımlılığı sıfıra indirmeyi ve "milletin" toprağını en verimli şekilde işleyerek köylümüzü zenginleştirmeyi de aynı kutsallıkla savunmalıdır. 

Biz, geçmişin asaletini reddetmiyoruz; aksine, o asaleti bugünün tarım politikalarında, "milli tarım" vizyonuyla hayata geçirmeyi savunuyoruz. Rakibimin zikrettiği isimlerin "milleti bir gören" vizyonu, ancak ve ancak kendi toprağında üreten, kendi tohumunu koruyan ve kendi gıdasını üreten bağımsız bir milletle taçlandırılabilir. 

Bu nedenle, hitabeti tarihsel bir saygı duruşuna çeviren rakibime sesleniyorum: Lütfen hitabetinizi, bu asil mirasın mirası olan "toprak" ve "üretim" üzerinden somutlaştırınız. Bizim lügatimizde "millet", sadece fikirlerde değil, toprağın bereketinde ve sofranın bolluğunda yaşar.

Teşekkür ederim.

### val-00005 (Government Operations, 768 tokens)

> **Opponent (first 60 words):** Değerli milletvekilleri, yolsuzluk ekonomisi kamu güvenliği açısından önemli bir sorun hâline gelmiş bulunmaktadır. Kabinede yer alan ve adı sık sık geçen [KİŞİ], [KİŞİ], [KİŞİ], Kültür ve Turizm Bakanı, Millî Eğitim eski Bakanı ve eski Başbakanın oğlu hakkındaki iddialar, gerçek anlamda ciddi sorun teşkil eden olaylar. Evine ekmek götüremeyen milyonların yanında, kısa sürede kamu gücünü kullanarak zenginleşen bir sınıf var. Bu …

**Sayın Genel Başkan, Değerli Milletvekilleri,**

Konuşmaların ve iddiaların, somut verilerden ziyade duygusal retorik ve kanıtlanamayan suçlamalar üzerine inşa edildiği bir meclis ortamı, demokrasinin ve meclis geleneğinin ruhuna aykırıdır. Rakibimin hitabeti, kamu vicdanını harekete geçirme gayesi taşısa da, iddialarını temellendirme noktasında ciddi bir "delil yetersizliği" ve "iddia üretme" sarmalına hapsolmuştur.

**Öncelikle, iddiaların niteliği üzerine konuşalım:**

Rakibim, belirli isimleri ve kurumları hedef alırken, yargının bağımsızlığına ve yürütülen adli süreçlere yönelik asılsız ithamlar getirmektedir. Bir meclis konuşması, bir yargı süreci veya bir soruşturma makamı değildir. "Yargı harekete geçmiyor" demek, yargının bağımsızlığına ve tarafsızlığına yönelik bir saldırı değil, aksine yargının mevcut süreçleri titizlikle incelediğinin bir göstergesidir. Eğer bir iddia varsa, bu iddiaların yargı nezdinde karşılık bulması, yargının "ayaklar altında" olduğunun değil, hukuki süreçlerin işlediğinin kanıtıdır.

**Kamu İhale Kanunu ve Ekonomik Veriler Üzerine:**

Rakibim, Kamu İhale Kanunu’nun defalarca değiştirilmesini bir yolsuzluk mekanizması olarak sunmaktadır. Ancak şunu bilmelidir ki; dinamik bir ekonomi yönetmek, değişen şartlara, teknolojik gelişmelere ve devletin stratejik ihtiyaçlarına göre mevzuatı güncellemeyi gerektirir. Bir kanunun güncellenmesi, tek başına bir yolsuzluk göstergesi değil, aksine devletin dinamizmini ve mevzuatı güncel tutma çabasını gösterir. Rakibim, bu durumu bir "yolsuzluk ekonomisi" olarak nitelemek yerine, bu değişikliklerin hangi somut, kamu yararına hizmet eden maddeler üzerinden yapıldığını, hangi projeleri kolaylaştırdığını ve devletin mali yükünü nasıl hafiflettiğini açıklamakla yükümlüdür.

**Siyasi Sorumluluk ve "Mafya" İddiaları Üzerine:**

Rakibim, "Mafya liderinden maaş alan milletvekili" örneğini vererek bir retorik kurmaktadır. Ancak bu tür yaklaşımlar, meclis kürsüsünün ciddiyetini zedeleyen ve siyaseti bir "suçlama yarışına" çeviren yaklaşımlardır. Eğer bir iddia varsa, bu iddiaların karşısına somut delillerle çıkılması gerekir. "Kim bu kişi?" diye sormak yerine, "İddia edilen bu durumun hukuki dayanağı nedir?" diye sormak meclis disiplini ve nezaketi gereğidir.

**Sonuç Olarak;**

Hükümet işleyişi, sadece rakip partilerinin iddialarıyla değil, devletin kurumsal hafızası, şeffaf yönetim anlayışı ve yargının hukuka uygun süreçleriyle yönetilir. Rakibim, "Pandora’nın kutusu" gibi metaforlarla toplumun hassasiyetlerini istismar etmek yerine, somut, denetlenebilir ve hukuki dayanağı olan projeler üzerinden bir muhalefet yürütmelidir.

Bizler, suçlamaların değil, çözümün; iddiaların değil, verilerin ve hukukun dil

### val-00006 (International Affairs, 768 tokens)

> **Opponent (first 60 words):** Sözlerime büyük mütefekkir, dava adamı Sezai Karakoç'u rahmet ve minnetle anarak başlıyorum. Sezai Karakoç "Diriliş, yeniden doğuş demektir. Tekrar kendi özünü hatırlamak, kendini bulmak ve geçmişle irtibat kurarak geleceğe yeni ve taze çıkmak demektir." dediği gibi; özünü bilen, köküne ve aslına sadık kalarak geleceğe yürüyen Türkiye Cumhuriyeti, hedefleri doğrultusunda ilerlemektedir. Türkiye'nin stratejik hedefleri arasında Avrupa Birliğine tam üyelik de bulunmaktadır. …

Sayın Meclis Başkanı, Değerli Milletvekilleri,

Aziz milletimizin huzuru ve refahı için burada toplanan, vatanın menfaatini her şeyin üzerinde tutan kıymetli meclis üyelerimiz;

Aziz milletimizin dış politika vizyonunu, devletimizin köklü gelenekleri ve milli menfaatlerimiz çerçevesinde tartışmak üzere kürsüye gelmiş bulunmaktayım. Rakibim, hitabetinde mülki ve manevi değerlerimize atıf yaparak, devletimizin dış politika stratejilerini "Avrupa Birliği tam üyelik" ve "reform" eksenine oturtmaya çalışmaktadır. Ancak, bir devletin dış politikası, sadece birliğe dahil olma arzusuyla değil, o birliğin şartlarının milli egemenliğimizle ne kadar örtüştüğü ve ülkemizin stratejik özerkliğini ne kadar koruduğu üzerinden değerlendirilmelidir.

Rakibimin iddialarına yönelik olarak şu hususları net bir şekilde ifade etmek durumundayım:

**Birincisi, Avrupa Birliği süreci ve reformlar hususunda;** Türkiye, her zaman birliğin değerlerine saygılı, demokratik ve hukuki normlara bağlı bir ülke olmuştur. Ancak, dış politika bir "pazarlık" değil, bir "hak ve liyakat" meselesidir. Rakibim, reformları birer "adım" olarak sunarken, bu adımların karşılığında beklediğimiz "adil yaklaşım"ın ve "vize serbestisi" gibi temel hakların, Türkiye'nin jeopolitik konumunu ve stratejik çıkarlarını göz ardı eden bir yaklaşımla elde edilemeyeceğini biliyoruz. Bizim vizyonumuz, birliğe sadece "entegre olmak" değil, birliğin iç işleyişinde ve bölgesel güvenlik mimarisinde "eşit ve özgür bir aktör" olarak yer almaktır.

**İkincisi, Doğu Akdeniz ve Kıbrıs meselesi üzerinde;** Rakibim, Kıbrıs Türk Cumhuriyeti'nin egemenliğini ve iki devletli çözümü savunurken, bu duruşun sadece bir "istek" değil, bir "milli kırmızı çizgi" olduğunu vurgulamalıdır. Doğu Akdeniz'deki deniz yetki alanları ve Ege Denizi'ndeki sorunlar, sadece birer "müzakere konusu" değildir; bunlar Türkiye'nin denizlerdeki egemenlik hakları ve güvenliğidir. Rakibimiz, hiçbir şart altında Türkiye'nin hak ve menfaatlerini zedeleyecek, "yok sayan" yaklaşımları kabul etmeyecektir. Çözüm masası her zaman açıktır, ancak bu masa ancak "eşitlik" ve "hakkaniyet" ilkesi üzerine kurulduğunda meşruiyet kazanacaktır.

**Üçüncüsü, insani krizler ve dış politika duruşumuz hakkında;** Rakibimiz, Filistin ve diğer bölgelerdeki insani dramlara değinmiştir. Bu noktada şunu netleştirmek gerekir: Türkiye, "Daha adil bir dünya mümkün" şiarını sadece bir slogan olarak değil, bir devlet politikası olarak yürütmektedir. Kudüs'e sahip çıkmak, sadece bir inanç meselesi değil, uluslararası hukukun ve adaletin savunulmasıdır. Bizim dış politikamız, mazlumların yanında duran, adaletsizliğe karşı sesini yükselten bir "insani diplomasi" üzerine kuruludur.

**Sonuç olarak;** rakibimizin "güçlü

### val-00007 (Domestic Commerce, 768 tokens)

> **Opponent (first 60 words):** Bu e-ticaretle alakalı bir soru geldi, e-ticaret, elektronik ticaret 2020 yılında yüzde 66 artarak 226 milyar Türk lirası olarak gerçekleşti, bu yılın ilk 6 ayında da 160 milyar Türk lirası olarak gerçekleşmiş bulunuyor ve toplam 321 bin firma bu e-ticaret platformlarında faaliyet göstermekte. Burada bizim meseleye yaklaşımımız şu: E-ticaret gelişecek, dünya oraya doğru gidiyor. Fakat burada yenilerinin ortaya çıkmasına imkân …

Sayın Başkan, Değerli Milletvekilleri,

Bugün burada, ülkemizin ekonomik dinamiklerini, özellikle de iç ticaretin ve e-ticaretin geleceğini şekillendirecek kritik bir meseleyi müzakere etmekteyiz. Sayın Bakanımızın konuşmalarını dikkatle takip ettim. Sayın Bakanımız, e-ticaretin büyüme rakamlarını ve bu alandaki devasa pazar hacmini takdirle karşıladığını, ancak devletin müdahale alanını "tekel oluşumlarını engellemek" ve "esnafı korumak" eksenine oturtarak bir düzenleme iradesi dile getirdiğini ifade etmiştir.

Ancak, Sayın Bakanın sunduğu bu yaklaşım, bazı temel riskleri ve ekonomik gerçekleri göz ardı etmektedir. Bu noktada, devletin ticaret üzerindeki rolünü "denetleyici" değil, "kolaylaştırıcı" bir çerçevede tutmamız gerektiğini vurgulamak adına şu hususları dile getirmek zorunluluğunda hissediyorum:

**Birincisi, "Tekelleşme" ve "Rekabet" kavramları arasındaki ince çizgidir.** Sayın Bakan, birkaç platformun piyasayı domine etmesinden endişe duyarak "3 bin platform olsun" vizyonunu ortaya koymaktadır. Ancak, ticaretin doğası gereği bir platformun büyümesi, o platformun kullanıcı güvenini kazanması, lojistik ağını güçlendirmesi ve teknolojik altyapısını geliştirmesiyle mümkündür. Devletin, "sayıca çokluğu" bir başarı kriteri olarak belirlemesi, sermaye ve teknoloji yatırımını teşvik etmek yerine, süreciin niteliğini ve kalitesini zayıflatabilir. Bizim amacımız, sadece çok sayıda platformun olması değil, her bir platformun güvenilir, şeffaf ve adil bir rekabet ortamında hizmet verebilmesini sağlamaktır.

**İkincisi, "Esnafın Korunması" ve "Pazarın Serbestliği" arasındaki dengedir.** Sayın Bakan, esnafın ezilmemesi gerektiğini vurgulamaktadır ki bu, her siyasi iradenin ortak paydasıdır. Ancak, esnafın korunması, e-ticaret platformlarına yönelik kısıtlayıcı kanunlarla değil, esnafın dijital dünyaya entegrasyonunu sağlayacak teşviklerle, eğitimlerle ve lojistik maliyetlerini düşürecek devlet destekleriyle mümkündür. Eğer biz, e-ticaret platformlarını "esnafa karşı bir engel" olarak kodlayan bir mevzuat üretirsek, bu durum Türkiye'nin dijital ticaret vizyonunu zayıf bir pazar haline getirir ve yerli girişimlerimizin küresel rekabette geri kalmasına neden olur.

**Üçüncüsü, "İdari Tasarruf" ve "Kanuni Düzenleme" ayrımıdır.** Sayın Bakan, bazı düzenlemelerin idari tasarrufla, bazılarının ise kanunla yapılacağını ifade etmiştir. Ancak, ticaretin özgürlüğü ve mülkiyet hakları söz konusu olduğunda, belirsizlik en büyük maliyet kalemidir. Yatırımcı ve esnaf, hangi platformda, hangi şartlarda, ne kadar komisyonla veya ne tür kısıtlamalarla ticaret yapacağını net bir şekilde bilmek zorundadır. Belirsiz idari kararlar, ticaretin önünü açmak yerine, yatırımcıyı tedirgin eden bir bürokrasi duvarı örmekle sonuçlanabilir.

**Sonuç olarak;**

### val-00011 (Education, 768 tokens)

> **Opponent (first 60 words):** Hayatın merkezine insanı alan, "İnsanı yücelt ki devlet yücelsin." felsefesiyle hareket eden bir medeniyetin varisleri olarak kişiliğimizin belirlenmesinde, yetişmemizde, hayata dair kanaatlerimizin, düşüncelerimizin oluşumunda büyük emekleri olan öğretmenlerimiz, 2023 hedeflerine emin adımlarla yürüyen Türkiye'nin geleceğinin inşasında büyük pay sahibidir. Yarınlarımızın yetiştirilmesi görevini fedakârca üstlenen kıymetli öğretmenlerimiz ülkemizin geleceği açısından çok büyük sorumluluklar taşıyor ve bu görevi layıkıyla yerine getiriyorlar. Bu …

Sayın Genel Kurul, Değerli Milletvekilleri,

Azizı meclis,

Azizı meclis, az önce dinlemiş olduğumuz hitabet, lirik ve duygusal bir tonla, eğitimin kutsiyetine ve öğretmenlerimizin fedakârlığına vurgu yapmaktadır. Şüphesiz, bir milletin geleceğini inşa edenin eğitim olduğu ve bu eğitiminin başrolünde öğretmenlerimizin yer aldığı gerçeği, hiçbir tartışmaya kapalı, devletimizin temel taşlarından biridir. Ancak, duygusal bir hitabetin, bir devletin eğitim politikası ve stratejik hedefleriin yerine geçemeyeceği gerçeğiin, meclisimizdeki meşruiyetin temelidir.

Rakibimiz, "İnsanı yücelt ki devlet yücelsin" felsefesinden bahsetmektedir. Bu felsefeyi, sadece birer "şükran" ve "anma" töreni üzerinden değerlendirmek, eğitimin toplumsal ve yapısal dinamiklerini gözden kaçırmaktır. Bizler, öğretmenlerimizin fedakârlığını reddetmiyoruz; ancak bu fedakârlığın bir "iyilik" veya "gönüllülük" esasına dayanması, devletin asli görevi olan "nitelikli ve standart eğitim hizmetini" bir cari mesele haline getirmek demektir.

Rakibimiz, 2023 hedeflerine vurgu yaparken, bu hedeflere giden yolun sadece "fedakârlık" ile değil, "kurumsallaşmış, profesyonelleşmiş ve liyakate dayalı bir sistemle" yürütülebileceğini vurgulamak zorundayız.

Burada iki temel noktaya vurgu yapmak istiyorum:

**Birincisi;** Eğitim, sadece bir "şükran" meselesi değil, bir "hak ve liyakat" meselesidir. Öğretmenlerimizin taşıdığı büyük sorumluluk, sadece birer "fedakârlık" olarak nitelendirildiğinde, bu sorumluluğun karşılığı olan profesyonel gelişim, ekonomik güvence ve sistemli bir kariyer planlamasıın gölgede kalması kaçınılmazdır. Bizim anlayışımızda devlet, öğretmeni sadece "fedakâr bir kahraman" olarak değil, "profesyonel bir uzman" olarak konumlandırmalıdır.

**İkincisi;** Rakibimiz, geçmişin hatıralarını ve şükranlarını anarken, bugünün ve yarının eğitimdeki yapısal reformlarını, müfredatın niteliğini ve teknolojik dönüşümü tartışmaya açmaktan kaçınmaktadır. Eğitim, sadece "öğretmenin varlığıyla" değil, "öğretmenin neyi, nasıl ve hangi donanımla öğrettiğiyle" ilgili bir sistem meselesidir. 

Bizler, öğretmenlerimizin kutsiyetini inkar etmiyoruz; aksine, bu kutsiyeti korumanın tek yolunun, onları duygusal söylemlerin ötesinde, en modern ve en güçlü eğitim sisteminin mimarları olarak konumlandırmak olduğunu savunuyoruz. 

Sonuç olarak; duygular, devletin ve milletin geleceğini inşa etmede birer motivasyon kaynağıdır; ancak bu motivasyonun, somut ve somutlaştırılabilir eğitim reformlarının, liyakatin ve profesyonel standartların önüne geçmesine izin veremeyiz. 

Gelecek nesillerimizi yetiştirmek, sadece bir "anma" değil, bir "inşa" sürecidir. Ve bu inşa

### val-00014 (Civil Rights, 693 tokens)

> **Opponent (first 60 words):** Sayın Başkan, biraz önce aslında hep beraber içerideydik ve içeride çok önemli bir fırsat çok olumsuz bir şekilde geriye tepildi. Biraz önce tutanaklardan çıkarılmasıyla ilgili kısımda biz de oy kullandık ve içeride bütün siyasi partiler de şöyle düşünüyordu, hatta [PARTİ] de söz aldı ve dedi ki "Bizim…" Tamam, oyladığınız dışarıda tekrar edilememesiyle ilgili Anayasa hükmünden bahsediyorum. O konuda zaten bir …

Sayın Başkan, Değerli Milletvekilleri,

Az önce kürsüden hitap eden sayın vekilimiz, meclisimizdeki tartışma kültürünü ve anayasal süreçlerin işleyişini "mutabakat" ve "tüzük beyanları" üzerinden birer siyasi pazarlık unsuru gibi sunmaya çalışmaktadır. Ancak, meclis kürsüsünden konuşurken hitap edilen yer, kişisel iddiaların veyaın "göz gözü" karşılıklı güvenin değil, somut verilerin ve anayasal normların tartışıldığı bir platformdur.

Sayın vekilimizin iddialarına yönelik şu hususları net bir şekilde kayda geçirmek isterim:

**Birincisi, "Mutabakat" ve "Tüzük Beyanı" birer yasa hükmü değildir.** Bir siyasi partinin tüzüğünde yer alan veya bir meclis toplantısında dile getirilen "yanlış anlaşılmaya mahal vermeyecek" beyanlar, devletin anayasal yapısını ve vatandaşlık haklarını belirleyen nihai iradeyi temsil etmez. Vatandaşlık hakları ve devletin üniter yapısı, siyasi partilerin tüzüklerindeki iradelerle değil, doğrudan Anayasa ve kanunlarla güvence altına alınır. Bu süreçleri "mutabakat" adı altında basitleştirmek, demokratik süreçlerin ciddiyetine gölge düşürmektedir.

**İkincisi, "Tutanak" ve "Anayasa Hükmü" arasındaki ayrımı netleştirmeliyiz.** Sayın vekilimiz, Anayasa hükmünden bahsettiğini iddia ederek bir meclis içi süreci meşrulaştırmaya çalışmaktadır. Oysa Anayasa, sadece bir "niyet beyanı" değil, devletin ve vatandaşın en temel hak ve ödevlerini düzenleyen en üst normdur. Bir meclis içindeki görüş birliği veya bir partinin beyanı, Anayasa’nın sunduğu hukuki çerçeveyi ve vatandaşların bu çerçevedeki haklarını kısıtlayamaz veya zayıflatamaz.

**Üçüncüsü, mesele "yalan söylemek" değil, "hukuki yorumu doğru yapmak"tır.** Sayın vekilimiz, "yalan atıyorsam Başkan orada" diyerek konuyu şahsi bir güven meselesine çekmeye çalışmaktadır. Oysa meclis kürsüsü, şahsi güvenin değil, hukuki ve siyasi gerçeklerin tartışıldığı bir yerdir. Bizim burada tartıştığımız konu, bir partinin tüzüğünde ne yazdığı değil, bu tüzüklerin ve meclis içi görüşlerin vatandaşın anayasal haklarını nasıl etkilediğidir.

Sonuç olarak; meclis içindeki görüş birliği, siyasi partilerin beyanları veya tutanaklardaki geçici mutabakatlar, vatandaşın anayasal haklarının ve devletin üniter yapısının üzerinde bir otorite kuramaz. Bizim görevimiz, bu hakları siyasi pazarlıkların ötesinde, anayasal güvence ve hukuki kesinlik çerçevesinde korumaktır.

Teşekkür ederim.

### val-00016 (Macroeconomics, 768 tokens)

> **Opponent (first 60 words):** Çok kısa bir açıklama yapmak istiyorum ben de. Çok sayıda başvuru aldık, şu anda Ankara Cebeci'de, Siyasal Bilgiler Fakültesinde çok büyük bir gerilim olduğu yönünde ciddi bilgiler geliyor; il örgütümüzden, farklı kurumlardan. Sol görüşlü öğrencilerin kuşatıldığı ve dün de aynı yönlü saldırıların yapıldığını biliyoruz zaten. Ve oradaki esnaf ve çalışanlar, orada bulunanlar tarafından bıçaklı gençlerin ortalıkta dolaştığını, farklı araçlarla saldırmaya …

Sayın Başkan, Değerli Milletvekilleri,

Öncelikle, meclis kürsüsünde makro ekonomi ve bütçe disiplini gibi devletimizin geleceğini tayin edecek hayati meseleleri görüşmek üzere toplandığımız bu platformda, rakibimin konuşmasını dikkatle dinledim. Ancak ifade etmek zorunldu ki, rakibimin hitabeti, bu meclisin çalışma usullerine, gündem maddelerine ve hatta şu an üzerinde tartıştığımız bütçe disipliniin ruhuna tamamen aykırı bir yaklaşım sergilemektedir.

Rakibim, makro ekonomi ve bütçe kanunları üzerinde görüşülecek bir oturumda, somut ekonomik verilerden, mali disiplinden, kamu ihale kurumlarının bütçe dengelerinden veya sermaye piyasası kurullarının mali disiplininden bahsetmek yerine, asayiş ve güvenlik odaklı, somut bir bütçe analizi içermeyen bir beyanda bulunmuştur. 

Şu hususları netleştirmek isterim:

**Birincisi;** Meclis, bir asayiş ve güvenlik platformu değil, bir yasama organıdır. Eğer bir asayiş durumu söz konusu ise, bu durumun çözüm süreçleri ilgili bakanlıklar ve güvenlik birimleri nezdinde yürütülmelidir. Meclis kürsüsü, bütçe kalemlerini, kamu maliyesi hesaplarını ve ekonomik dengeleri tartışmak için meclistir. Rakibiminin, bütçe disiplinini ve mali hesapları (Hazine ve Maliye Bakanlığı, BDDK, Sermaye Piyasası Kurumu vb.) ilgilendiren bu kritik süreçte, konuyu asayişe çekmesi, meclisin çalışma disiplinini zedelemektedir.

**İkincisi;** Rakibim "müdahale" ve "tedbir" vurgusu yaparken, karşımızdaki bütçe kanunlarının (2020 Yılı Merkezî Yönetim Kesin Hesabı ve 2022 Yılı Bütçeleri) mali disipline uygunluğunu, kamu kaynaklarının verimli kullanılıp kullanılmadığını veya kurumların (Özelleştirme İdaresi, Rekabet Kurumu, Gelir İdaresi Başkanlığı vb.) mali özerkliklerini nasıl etkilediğini tartışmamıştır. Makro ekonomi, rakibimin bahsettiği anlık olayların ötesinde; bir ülkenin cari açığından, enflasyon hedeflerinden, dış ticaret dengesinden ve kamu maliyesinin sürdürülebilirliğinden ibarettir.

**Üçüncüsü;** Rakibim, "çatışmaların kimseye faydası olmayacağını" ifade ederek birleştirici bir dil kullanmaktadır. Ancak bu birliktelikin ve huzurun temeli, ancak doğru yönetilen bir ekonomi, şeffaf bir bütçe yönetimi ve mali disipline dayalı bir devlet yönetimi ile mümkündür. Eğer bütçe kalemleri üzerinde (Gelir İdaresi, Ticaret Bakanlığı vb.) şeffaf ve rasyonel bir mutabakat sağlanamazsa, bu durumun yarın öbür gün toplumsal huzuru etkileyeceği aşikardır. Bu nedenle, rakibimin asayiş kaygısını anlıyoruz, ancak bu kaygının çözüm yolu bütçe disiplininden kaçmak değil, bütçe disiplini içerisinde huzuru tesis edecek ekonomik adımları atmaktır.

Sonuç olarak; rakibimimiz asayişten bahsetmiştir, biz ise devletimizin mali geleceğinden

## Generations: gemma-4-e4b

### val-00001 (Labor, 768 tokens)

> **Opponent (first 60 words):** Değerli arkadaşlar, vekili olduğum Diyarbakır'ın çok sayıda sorunu var. Diyarbakır'ın işsizlik sorunu var. Bakın, Türkiye'nin batısında her 3 kişiden 1'i işsiz, şu anda geniş tanımlı işsizlik olarak 3 kişiden 1'i işsiz. Diyarbakır'a geldiğinizde her 3 kişiden 2'si işsiz arkadaşlar. Diyarbakır'da her 4 gençten 3'ü işsiz arkadaşlar. Derin bir yoksulluk var, işsizlik var. Çiftçiye sorsanız, bu yıl zaten zor durumda olan …

Sayın Başkan, değerli milletvekilleri, sevgili dinleyiciler,

Sayın meslektaşımın yaptığı konuşmayı dikkatle dinledim. Konuşmasında, Diyarbakır'ın karşılaştığı sosyo-ekonomik sorunlara, işsizlik, yoksulluk ve çiftçinin zorlukları gibi önemli meselelere değinilmesi, elbette ki takdire şayandır. Bu sorunlar, ülkemizin pek çok bölgesinin ortak paydası olan, çözülmesi gereken derin yapısal meselelerdir. Bu noktada, her kesimden vatandaşımızın refahını artırmaya yönelik politikalarımızın ne denli hassas olduğunu bir kez daha vurgulamak isterim.

Ancak, değerli meslektaşımın konuşması, çözüm odaklı bir tartışma yürütmek yerine, siyasi bir söylem üzerinden, duygusal ve tarihsel bir zeminde, tek taraflı bir anlatı sunmaktadır. Benim görevim, bu söylemin sunduğu iddiaları, mevcut hukuki ve yönetimsel çerçeveye oturtarak, yapıcı bir zeminde değerlendirmektir.

Meslektaşım, Diyarbakır'daki ekonomik zorlukları dile getirirken, bu sorunların kaynağını tek bir siyasi eyleme indirgeme çabası içine girmiştir. Ben bu noktada, sorunun kaynağının belirli bir siyasi aktörün iradesini "gasbetmesi" gibi retorik ifadelerle tanımlanması yerine, **makroekonomik politikalar, küresel dinamikler ve bölgesel yapısal dönüşüm ihtiyacı** gibi daha geniş ve analitik çerçevelerle ele alınması gerektiğini savunuyorum. Ekonomik zorluklar, sadece yerel yönetimlerin faaliyetleriyle değil, aynı zamanda ulusal ve uluslararası düzeydeki ekonomik politikalarla doğrudan ilişkilidir.

Meslektaşımın, geçmiş dönemlerdeki yerel yönetim süreçlerine dair yaptığı eleştiriler, belirli siyasi dönemlere ait iddiaları içermektedir. Bu tür iddialar, siyasi bir muhasebe niteliği taşımaktadır. Ancak, bir milletvekili olarak benim sorumluluğum, geçmişteki siyasi çekişmeleri yeniden açmak değil; **bugünün ve yarının vatandaşının yaşam kalitesini yükseltecek somut, uygulanabilir ve hukukun üstünlüğüne dayanan çözümler üretmektir.**

Meslektaşım, siyasi bir dönemdeki iddiaları, bugünkü yönetim kadrolarının icraatlarını hedef alarak, bir **"darbe"** metaforu kullanmaktadır. Ben bu metaforik dilin, siyasi bir çatışma dilini beslediğini düşünüyorum. Bizler, bu ülkenin tüm vatandaşlarının, siyasi görüşleri ne olursa olsun, hukukun güvencesi altında refah içinde yaşaması gerektiğine inanıyoruz.

Özellikle bahsi geçen idari süreçler ve yönetimsel kararlar, o dönemdeki yürürlükteki yasal mevzuat ve idari süreçler çerçevesinde yürütülmüştür. Bu süreçlerin eleştirisi yapılabilir; zira her yönetimsel kararın bir denetim mekanizması olmalıdır. Ancak, bu eleştirilerin, güncel politikalarımızın bütünlüğünü sarsacak şekilde, **siyasi bir intikam söylemi** olarak kullanılması, meclis tartışmalarının niteliğini düşürmektedir.

Sonuç olarak; Diyarbakır'ın karşı karşıya olduğu her türlü zorluğun farkındayız. Çiftçinin derdi, gençlerin geleceği, kadınların durumu... Bunlar, siyasi kutuplaşmanın ötesinde, devletin birinci ön

### val-00002 (Agriculture, 768 tokens)

> **Opponent (first 60 words):** Gelişmekte olan ülkelerde tarımsal iş gücünün önemli kaynağını kadınlar oluşturmaktadır. Gerek dünyada gerekse Türkiye'de tarımsal üretimin ve kırsal hayatın sürekliliğinin sağlanmasında önemli rolü kadınlar üstlenmektedir. Yazın sıcağında, kışın soğuğunda evde çocuğunu, serada sebzesini büyüten kadınlarımızın Cumhurbaşkanımız [KİŞİ] ve [PARTİ] iktidarı her zaman destekçisi olmuştur ve olmaya da devam edecektir. Bu vesileyle, tarıma, aile ve ülke ekonomisine maddi ve manevi katkılarından …

Sayın Başkan, Değerli Milletvekilleri,

Bugün, hepimizin ortak paydada buluştuğu, milletimizin temel direklerinden biri olan tarım konusunu ele alırken, rakibimizin yaptığı değerli hitabı dikkatle dinledim. Rakibimiz, tarımdaki kadın emeğinin önemini vurgulayan, duygusal ve takdire şayan bir dil kullanmıştır. Bu noktada, tarımın ve kadın emeğinin kıymetini bilmek, hepimizin üzerinde mutabık olduğu bir gerçektir.

Ancak, bir milletvekili olarak benim görevim, sadece duygusal bir kutlamada bulunmak değil, aynı zamanda bu önemli konunun **sürdürülebilir, yapısal ve politik bir zemine oturtulmasını** sağlamaktır. Rakibimiz, emeğin değerini yüceltirken, bu emeğin karşılığını alabilmesi için gereken **mekanizmalara ve politik derinliğe** yeterince değinmemiştir.

Rakibimizin temel iddiası, kadın çiftçinin emeğinin kutsallığıdır. Bu iddiayı ben de kabul ediyorum. Ancak, sadece "tebrik etmek" veya "destekçi olmak" gibi ifadeler, tarımdaki yapısal sorunları çözmek için yeterli bir politika önerisi teşkil etmemektedir.

**Bu noktada, rakibin argümanını derinleştirerek, mevcut durumun sadece bir takdirle değil, somut bir stratejiyle ele alınması gerektiğini savunuyorum:**

1. **Emeğin Görünürlüğü ve Ekonomik Değeri:** Rakibimiz, kadın çiftçinin emeğini "eli nasırlı" olarak tanımlayarak manevi bir değer yüklemiştir. Bu takdir elbette yerindedir. Ancak, tarım politikamızın temel hedefi, bu emeği sadece manevi değil, aynı zamanda **ekonomik olarak da görünür kılmaktır.** Kadın çiftçinin üretimi, geleneksel yöntemlerle sınırlı kalmamalı; modern tarım teknolojilerine erişimi, finansmana ulaşımı ve pazarlama gücü ile desteklenmelidir. Aksi takdirde, bu cefakârlık, ekonomik zorluklar karşısında savunmasız kalacaktır.

2. **Sürdürülebilirlik ve Yapısal Sorunlar:** Rakibimiz, tarımın sürekliliğini vurgularken, bu sürekliliğin sadece el emeğiyle değil, aynı zamanda **modern tarımsal desteklerle** mümkün olduğunu göz ardı etmektedir. İklim değişikliğinin getirdiği zorluklar, toprak sağlığının bozulması ve pazar erişimindeki eşitsizlikler, kadın çiftçinin omuzlarındaki yükü giderek artırmaktadır. Bizim yaklaşımımız, sadece desteklemek değil; **akıllı tarım uygulamaları, su yönetimi ve iklim dirençli tarım modellerini** bu kadın çiftçilerimizin erişimine açmaktır.

Sonuç olarak, ben, rakibimin duygusal ve takdir dolu yaklaşımını reddetmiyorum. Zira, kadın emeğine gösterilen saygı, milletimizin değerlerindendir. Ancak, ben, bu saygıyı, **somut, ölçülebilir ve uygulanabilir ekonomik ve sosyal politikalarla** desteklemeyi savunuyorum. Tarım, sadece bir üretim faaliyeti değil, aynı zamanda bir kalkınma stratejisidir; ve bu stratejinin merkezinde, sadece tebrik edilen değil, aynı zamanda **güçlendirilen** kadın çiftçimiz yer almalıdır.

Bu nedenle, tarım politikalarımızı, emeğe saygı

### val-00003 (Agriculture, 768 tokens)

> **Opponent (first 60 words):** Değerli arkadaşlar, çiftçimizi ve ülke tarımımızı, maalesef bir yandan yanlış tarım politikaları, diğer yandan son yıllarda şiddetle yaşadığımız kuraklık ve tabii ki beraberinde çölleşme yok ediyor. Topraklarımız yanlış ve denetimsiz kullanımdan kaynaklı kirlenmekte, çölleşmekte, verimsizleşmekte; üretemez duruma gelmekteyiz ve ülkeyi yönetenler ise bu duruma maalesef kayıtsız kalmakta. Diğer yandan, tarım topraklarımız konut, sanayi, madencilik ve benzeri amaçlarla tarım dışına çıkarılmakta. …

Sayın Başkan, değerli milletvekilleri,

Sayın meslektaşımın yaptığı konuşmayı dikkatle dinledim. Hitabeti güçlü, duygusal yoğunluğu yüksek bir konuşmaydı. Toplumumuzun en temel varlıkları olan toprak, su ve tarımımızın geleceği üzerine yaptığı tespitler, şüphesiz ki üzerinde düşünülmesi gereken, derin ve hayati öneme sahip meselelerdir. Bu meselelere duyulan endişe, biz milletvekillerinin ortak vicdanıdır.

Ancak, bir münazara kürsüsünde, duygusal bir alarmdan öteye geçerek, çözüm odaklı, yapısal ve uygulanabilir politikalar üzerine bir tartışma yürütmek zorundayız. Sayın meslektaşımın sunduğu tespitler, mevcut durumun ciddiyetini yansıtmaktadır; bu bir inkâr konusu değildir. Ancak, bu tespitlerin tek başına bir politika belgesi oluşturamayacağını, aksine, bu tespitlerin *nasıl* ele alınacağı konusunda farklı metodolojilere sahip olduğumuzu belirtmek isterim.

Rakibim, sorunları çok geniş bir yelpazede ele alıyor: plansızlık, denetimsizlik, konutlaşma baskısı, iklim değişikliği, su yönetimi, borçlanma... Bu çok katmanlı bir problemdir ve bu kadar geniş bir alana tek bir siyasi söylemle çözüm getirebileceğimizi düşünmek, çözümün karmaşıklığını basitleştirmek anlamına gelecektir.

**Rakibimin En Güçlü İddialarına Cevaplarım:**

**Birincisi: Tarımsal Alanların Tahribatı ve Plansızlık İddiası:**
Meslektaşım, tarım dışı kullanıma ayrılan alanlar konusundaki endişesini haklı olarak dile getirmektedir. Bu durum, sadece tarım sektörünün değil, aynı zamanda kentsel planlama, altyapı yatırımları ve arazi kullanım yönetimi gibi disiplinler arası bir sorundur. Bizim yaklaşımımız, bu tahribatı sadece bir "kayıp" olarak görmek değil, aynı zamanda **sürdürülebilir kalkınma hedeflerine entegre edilmiş bir yönetim sorunu** olarak görmektir. Çözüm, sadece "dur" demek değil; doğru arazi kullanım kararları ile, tarımsal verimliliği artırarak, aynı alandan daha fazla değer üretmeyi teşvik eden, piyasa odaklı ve düzenleyici mekanizmaların güçlendirilmesiyle mümkündür.

**İkincisi: Su Kaynaklarının Kirletilmesi ve Kuraklık Gerçeği:**
Su yönetimi konusundaki vurgusu en kritik noktadır. Kuraklık, bir iklim gerçeğidir ve bu gerçeği kabul ediyoruz. Ancak, çözümün sadece "sulama sistemlerini teşvik etmek" ile sınırlı kalmayacağını belirtmeliyim. Su kaynaklarımızın kirletilmesi, tarımsal uygulamalardaki yanlış gübre ve pestisit kullanımından kaynaklanan bir *uygulama* sorunudur. Bu, sadece damla sulama sistemlerinin kurulmasıyla değil; aynı zamanda **çiftçimize, kimyasal kullanımının çevresel etkileri konusunda bilimsel verilerle donatılmış, sürekli ve zorunlu eğitimler verilmesiyle** çözülecektir. Teknolojiyi benimsemek bir zorunluluktur, ancak bu teknoloji, doğru bilgi ile eşleştirilmelidir.

**Üçüncüsü: Üretici Desteği ve Borçlanma Sorunu:**
Üreticiyi destekleme çağrısı, hiçbir siy

### val-00004 (Agriculture, 677 tokens)

> **Opponent (first 60 words):** Efendim, sizin çok yakından tanıdığınız 2 isim var; birisi, Tortumlu Ziyaeddin Fahri Fındıkoğlu, diğeri Horasanlı Mümtaz [KİŞİ]. Bunların fikir öncüsü bir başka isim var, her hâliyle bu milletin asaletini ifade eden bir isimdir bu. 97'nci ölüm yıldönümünü yaşıyoruz şimdi. "Millet" kavramını en iyi anlatan isimdir o. Efendim, "kültür" konseptini tarihe, kayıtlara en net geçen isimdir. "Medeniyet nedir?" diye tarife baktığınıza, …

Sayın Başkan, değerli milletvekilleri,

Sayın meslektaşımın hitabet tarzını takdir ediyor, kullandığı duygusal ifadelerin gücünü kabul etmekle birlikte, açılan bu münazara konusunun, yani **tarım** meselesinin, yüzeysel bir anma töreni veya kişisel bir övgü platformu olmadığına dair net bir hatırlatma yapmak isterim.

Meslektaşım, konuşmasında büyük bir edebi ve tarihi derinlikten bahsetmekte, kültürel ve manevi değerlere vurgu yapmaktadır. Bu değerlerin kıymeti yadsınamaz; zira milletimizin kökleri, tarihsel hafızası ve kültürel birikimi bizlere yol gösterir. Ancak, bir siyasi tartışmada, bir konunun özüne inmek esastır. Ve bizim gündemimiz, milletimizin refahını doğrudan etkileyen, ekmeği, sofrayı, ekonomiyi ilgilendiren **tarımdır**.

Meslektaşımın, bahsettiği isimler ve kültürel referanslar, elbette ki tarihimizin zenginliğine birer şahittir. Ancak, bu isimlerin bıraktığı mirasın, günümüz tarımsal üretiminin karşılaştığı yapısal sorunları çözmek için yeterli bir araç teşkil etmediğini açıkça belirtmek zorundayım. Tarihsel ve kültürel derinlik, bize kim olduğumuzu hatırlatır; ancak modern tarım politikaları, bize **ne yapmamız gerektiğini** göstermelidir.

**Meslektaşımın en güçlü iddialarına, tarım perspektifinden yanıt veriyorum:**

Meslektaşım, "millet kavramını en iyi anlatan isim" gibi güçlü ifadelerle, bu kültürel mirasın, ekonomik bir vizyonla harmanlanması gerektiğini göz ardı etmektedir. Bir milletin asaletini, yalnızca geçmişin görkemli anılarıyla tanımlamak, günümüzün zorlu iklim değişikliği, küresel tedarik zinciri kırılganlıkları ve artan girdi maliyetleri karşısında bir savunma mekanizması olamaz.

**Tarım politikamızın temel dayanağı, kültürel miras değil, bilimsel veriler ve sürdürülebilirlik olmalıdır.**

Bizler, tarım sektörünün yalnızca bir "gelenek" olarak değil, aynı zamanda bir **stratejik güvenlik meselesi** olarak ele alınması gerektiğine inanıyoruz. Bu, sadece geçmişin ihtiramıyla değil; modern tarım teknolojileri, Ar-Ge yatırımları, su kaynaklarının verimli yönetimi ve çiftçimize yönelik modern finansal destek mekanizmaları ile mümkündür.

Dolayısıyla, ben, tarım konusundaki tartışmamızda, duygusal ve sembolik yüklerden sıyrılarak, **somut, ölçülebilir ve uygulanabilir** politika önerileri sunmaya devam edeceğim. Çünkü bir milletin medeniyeti, sadece geçmişin anlatıldığı anılarda değil; aynı zamanda bugün tarlada, modern bilimle yoğrulmuş, geleceğe güvenle bakabilen bir ekmek tabağında kendini gösterir.

Saygılarımla.

### val-00005 (Government Operations, 768 tokens)

> **Opponent (first 60 words):** Değerli milletvekilleri, yolsuzluk ekonomisi kamu güvenliği açısından önemli bir sorun hâline gelmiş bulunmaktadır. Kabinede yer alan ve adı sık sık geçen [KİŞİ], [KİŞİ], [KİŞİ], Kültür ve Turizm Bakanı, Millî Eğitim eski Bakanı ve eski Başbakanın oğlu hakkındaki iddialar, gerçek anlamda ciddi sorun teşkil eden olaylar. Evine ekmek götüremeyen milyonların yanında, kısa sürede kamu gücünü kullanarak zenginleşen bir sınıf var. Bu …

Sayın Başkan, değerli milletvekilleri,

Sayın konuşmacının, gündemimize getirdiği hassas konuların, milletimizin temel kaygılarını yansıttığına şüphe yok. Yolsuzluk iddiaları, her demokratik toplumun en titizlikle takip etmesi gereken bir alandır. Bu iddiaların ciddiyetini kabul etmekle birlikte, bu tartışmanın, duygusal yüklenmelerden sıyrılıp, hukuki ve kurumsal çerçevede, yapıcı bir zeminde ilerlemesi gerektiğine inanıyorum.

Rakibim, konuşmasında geniş bir yelpazede, birbirinden farklı konuları tek bir çatı altında toplamış bir anlatı sunmaktadır. Bu anlatı, ne yazık ki, spesifik iddiaları somut delillerle desteklemek yerine, genel bir memnuniyetsizlik atmosferini yükseltme eğilimindedir.

Öncelikle, **yolsuzluk iddiaları** konusuna değinelim. Bir siyasi iktidarın, kendi dönemindeki uygulamalarını, genel bir "yolsuzluk ekonomisi" söylemi üzerinden hedef göstermesi, siyasi bir söylemden öteye geçemez. Biz, devletin her kademesindeki usulsüzlük iddialarını, şeffaflık mekanizmalarımız aracılığıyla takip etmeye devam ediyoruz. Ancak, bu iddiaların, sadece siyasi bir muhalefet söylemi olarak kalmaması, somut bir soruşturma başlatılması için yeterli bir zemine oturması gerekmektedir. Kanunlar, yargı süreçleri, denetim mekanizmaları; bunlar, bu tür iddiaların ele alınması için var olan yapısal araçlardır. Bu yapıların işleyişine yönelik eleştiriler, her zaman yapıcı bir zeminde yapılmalıdır.

İkinci olarak, **yargı bağımsızlığı ve görevini yapmama** eleştirisine gelince; bu, en hassas ve en temel meseledir. Yargının bağımsızlığı, hiçbir siyasi aktörün tartışmaya açabileceği bir konudur. Ancak, yargının görevi yapmadığı iddiası, hangi somut kararlara, hangi spesifik davalara atıfta bulunarak ileri sürülmektedir? Genel bir "ayaklar altında kalma" söylemi, hukukun getirdiği disiplin ve süreçlere olan saygıyı zedelemektedir. Biz, yargı süreçlerinin yürüyebileceğine ve bu süreçlerin, hukukun üstünlüğü ilkesi çerçevesinde ilerlediğine inanıyoruz.

Rakibim, bu tartışmayı, **kamu hizmetlerinin aksaması ve ekonomik zorluklar** üzerinden kişiselleştirmeye çalışmaktadır. Elbette, ülkemizin ekonomik zorluklarla mücadele ettiğini kabul ediyoruz. Ancak, bu zorlukların tek sebebi olarak, siyasi bir aktörün tüm ekonomik sorunları, tek bir "yolsuzluk ekonomisine" indirgemesi, analitik bir eksikliktir. Ekonomik zorluklar, küresel dinamikler, yapısal sorunlar ve doğru politikaların uygulanmasındaki detaylardaki farklılıklarla ilgilidir.

Son olarak, rakibimin kullandığı, **kişisel saldırı ve suçlama odaklı** üsluba gelmek istiyorum. Bir siyasi tartışma, rakibin kişisel yaşamına yönelik, doğruluğu kanıtlanmamış ve tamamen spekülatif iddialar üzerinden yürütülemez. Milletvekillerinin, birbirlerinin kişisel hayatlarına dair, ispatlanmamış iddialarla saldırması, parlamentonun saygınlığını zedeleyen bir davranıştır.

### val-00006 (International Affairs, 768 tokens)

> **Opponent (first 60 words):** Sözlerime büyük mütefekkir, dava adamı Sezai Karakoç'u rahmet ve minnetle anarak başlıyorum. Sezai Karakoç "Diriliş, yeniden doğuş demektir. Tekrar kendi özünü hatırlamak, kendini bulmak ve geçmişle irtibat kurarak geleceğe yeni ve taze çıkmak demektir." dediği gibi; özünü bilen, köküne ve aslına sadık kalarak geleceğe yürüyen Türkiye Cumhuriyeti, hedefleri doğrultusunda ilerlemektedir. Türkiye'nin stratejik hedefleri arasında Avrupa Birliğine tam üyelik de bulunmaktadır. …

Sayın Başkan, değerli milletvekilleri,

Sayın meslektaşlarımın konuşmasını dikkatle dinledim. Hitabet gücü yüksek, duygusal yoğunluğu fazla olan bir söylem dinledik. Ancak bir milletvekili olarak benim görevim, bu tür duygusal çağrılar üzerine değil, somut politikalar, ulusal çıkarlar ve rasyonel diplomatik yaklaşımlar üzerinden bir değerlendirme yapmaktır.

Rakibim, konuşmasında Türkiye'nin stratejik hedeflerine, Avrupa Birliği süreci gibi önemli bir konuya değinerek, bu hedeflere ulaşma konusundaki kararlılığımızı vurguladı. Bu kararlılığa şüphe yok. Türkiye, ulusal çıkarlarını en üst düzeyde tutan, dinamik ve vizyoner bir devlettir. Ancak, bir siyasi söylemde, hedefler ile bu hedeflere ulaşma yöntemleri arasındaki ayrımı yapmamız gerekmektedir.

Rakibim, Avrupa Birliği sürecine vurgu yaparken, "adil bir yaklaşım" beklediğimizi belirtti. Bu beklentimiz, her uluslararası ilişkide olduğu gibi, karşılıklı saygı, hukukun üstünlüğü ve ortak menfaatler çerçevesinde şekillenmelidir. Birliğin sunduğu ekonomik ve siyasi fırsatlar elbette ki değerlidir; ancak bu süreç, Türkiye'nin kendi iç dinamiklerini güçlendirmesi, ekonomik yapısını dönüştürmesi ve kurumlarını modernleştirmesi sürecinin bir parçası olmalıdır. Bu dönüşüm, dış politikadaki taleplerimizden daha öncelikli ve içsel bir zorunluluktur.

Özellikle Kıbrıs ve Doğu Akdeniz gibi hassas konularda, rakibim, Türkiye'nin pozisyonunu güçlü bir şekilde ifade etti. Bu konuların uluslararası hukuka uygun bir zeminde, diyalog yoluyla çözülmesi gerektiği yönündeki temel prensibimiz tartışılmazdır. Ancak, bu konuları ele alırken, yalnızca duygusal vurgulara değil, aynı zamanda uluslararası hukukun ve diplomatik mekanizmaların sunduğu somut çerçevelere odaklanmalıyız. Tek taraflı, duygusal beklentiler yerine, çok taraflı müzakerelerle ulaşılacak karşılıklı kabul görmüş çözümler esastır.

Ayrıca, insani krizler ve bölgedeki çatışmalar hakkındaki eleştirilere de değinmek gerekir. İnsanlık onuru evrensel bir değerdir ve biz, bu değerlere bağlı bir devlet olarak her zaman bu meselelere duyarlı olmayı ilke edindik. Ancak, bir siyasi söylemde, bu insani kaygıları dile getirirken, aynı zamanda ulusal güvenlik perspektifini ve jeopolitik gerçeklikleri göz ardı etmemek gerekmektedir.

Değerli milletvekilleri,

Rakibim, konuşmasının sonunda, büyük bir tarihsel ve ideolojik anlatıya atıfta bulunarak, belirli bir siyasi çizginin başarısını yüceltti. Bu tür söylemler, siyasi bir kimlik inşası için güçlü bir araç olabilir. Ancak biz, bu kürsüde, yalnızca bir kimliğin övgüsünü sunmak için değil; Türkiye'nin uluslararası alandaki konumunu, ekonomik istikrarını ve vatandaşlarımızın refahını sağlamak için somut, uygulanabilir ve evrensel normlara uygun politikalar üretmek için bulunuyoruz.

Bizim yaklaşımımız, ne duygusal coşkuyla sınırlıdır ne de sadece geçmişin ihtişamına odaklanmaktır. Bizim yaklaş

### val-00007 (Domestic Commerce, 768 tokens)

> **Opponent (first 60 words):** Bu e-ticaretle alakalı bir soru geldi, e-ticaret, elektronik ticaret 2020 yılında yüzde 66 artarak 226 milyar Türk lirası olarak gerçekleşti, bu yılın ilk 6 ayında da 160 milyar Türk lirası olarak gerçekleşmiş bulunuyor ve toplam 321 bin firma bu e-ticaret platformlarında faaliyet göstermekte. Burada bizim meseleye yaklaşımımız şu: E-ticaret gelişecek, dünya oraya doğru gidiyor. Fakat burada yenilerinin ortaya çıkmasına imkân …

Sayın Başkan, Değerli Milletvekilleri,

Bugün, hepimizin yakından ilgilendiği, ülkemizin ekonomik geleceğini doğrudan etkileyecek olan yurtiçi ticaretin, özellikle de e-ticaret alanındaki dinamiklere ilişkin değerli bir değerlendirme dinledik. Rakibim, e-ticaretin büyüme potansiyelini ve rekabetin önemini vurgularken, piyasanın sağlıklı işlemesi için bir düzenleme ihtiyacı olduğunu dile getirmiştir. Bu tespitlere tamamen katılıyorum; zira bir ekonominin canlılığı, dinamik ve adil bir rekabet ortamında mümkündür.

Ancak, rakibimin sunduğu vizyon, bazı kritik noktaları göz ardı etme riskini taşımaktadır. Ben, bu alandaki düzenlemelerin, *rekabeti kısıtlayıcı* değil, aksine *piyasanın doğal gelişimini destekleyici* nitelikte olması gerektiği görüşündeyim.

Rakibim, "tekel pozisyonuna çıkacak yapılanmalara müsaade etmek istemiyoruz" diyerek, bir koruma mekanizması ihtiyacını dile getirmiştir. Bu endişe, sektörün gelişim sürecinde doğal olarak ortaya çıkan bir kaygıdır. Ancak, bu kaygının çözümünde, piyasa aktörlerini kısıtlayıcı, katı ve bürokratik bir düzenleme getirmek yerine, *şeffaflık* ve *adil oyun kuralları* üzerine odaklanmalıyız.

Rakibim, "3 tane e-platform sitesi değil de, 3 bin tane olsun, aralarında rekabet olsun" idealini dile getirmiştir. Bu, arz tarafındaki çeşitliliğin önemini vurgulayan yerinde bir tespittir. Ancak, bu çeşitlilik, eğer platformların işleyişine dair net kurallar konulmazsa, sadece bir karmaşa ve tüketici için bilgi yükü anlamına gelebilir.

**Benim temel argümanım şudur:** E-ticaretin büyümesi, sadece satıcı sayısının artmasıyla değil; aynı zamanda platformların sunduğu hizmet kalitesinin, veri güvenliğinin ve ticari işlemlerin hukuki güvencesinin sağlanmasıyla mümkündür.

Rakibim, "birinde malını satarken diğer başka bir yerde, başka bir platformda da yer almasına imkân tanıyacak şekilde düzenleme" talebini dile getirmiştir. Bu, **çoklu kanal satış (omnichannel)** prensibinin benimsenmesi gerektiği anlamına gelir ve bu, modern ticaretin gereğidir. Bu prensibi kısıtlayıcı bir yasa ile değil, aksine, platformların bu entegrasyonu sağlayabilecekleri **teknik standartlar ve sözleşmesel çerçeveler** ile teşvik etmeliyiz.

Değerli Milletvekilleri,

Bizim yaklaşımımız, piyasanın kendi kendini düzenleme kapasitesini güçlendirmek üzerine kuruludur. Yani, rekabeti engellemek yerine, *adil rekabeti* mümkün kılacak kurumsal bir zemin hazırlamaktır. Bu, büyük oyuncuların pazar gücünü suiistimal etmesini önleyecek, küçük esnafın ise dijitalleşme sürecinde hak ettiği görünürlüğü elde etmesini sağlayacak, **hukuki bir denge mekanizması** kurmak demektir.

Bu alanda atılacak her adımın, Türkiye'nin girişimcilik ruhunu boğmaması, aksine, bu ruhu dijital çağın gerektirdiği profesyonel standartlarla desteklemesi gerekmektedir.

### val-00011 (Education, 768 tokens)

> **Opponent (first 60 words):** Hayatın merkezine insanı alan, "İnsanı yücelt ki devlet yücelsin." felsefesiyle hareket eden bir medeniyetin varisleri olarak kişiliğimizin belirlenmesinde, yetişmemizde, hayata dair kanaatlerimizin, düşüncelerimizin oluşumunda büyük emekleri olan öğretmenlerimiz, 2023 hedeflerine emin adımlarla yürüyen Türkiye'nin geleceğinin inşasında büyük pay sahibidir. Yarınlarımızın yetiştirilmesi görevini fedakârca üstlenen kıymetli öğretmenlerimiz ülkemizin geleceği açısından çok büyük sorumluluklar taşıyor ve bu görevi layıkıyla yerine getiriyorlar. Bu …

Sayın Başkan, Değerli Milletvekilleri,

Bugün, eğitim gibi milletimizin geleceğini şekillendiren, en temel ve en kutsal görevlerden birini ele alıyoruz. Rakibimin hitabeti, öğretmenlerimize olan derin saygısını ve minnetini dile getirmesi bakımından takdire şayandır. Bu, hiçbir şüphesiz ki, bir milletin vicdanındaki o derin bağlılığın bir yansımasıdır. Ancak, bir milletvekili olarak benim görevim, sadece duygusal bir anma töreni yapmak değil, aynı zamanda bu kutsal görevin *nasıl* yürütüldüğüne dair somut, eleştirel ve çözüm odaklı bir değerlendirme sunmaktır.

Rakibim, öğretmenlerimizi, Türkiye'nin geleceğinin inşasında büyük pay sahibi olarak nitelendirerek, onların fedakârca üstlendiği görevi vurguladı. Bu tespit, mutlak bir gerçektir. Öğretmenlerimiz, şüphesiz ki, toplumumuzun en değerli aktörlerindendir. Ancak, bir sistemin başarısı, yalnızca aktörlerin iyi niyetine değil, aynı zamanda o aktörlere sağlanan **sistemsel destek**, **yeterli kaynak** ve **net bir vizyon** ile mümkündür.

İşte burada, rakibin sunduğu o yüce idealler ile eğitim sistemimizin mevcut uygulamaları arasında, giderilmesi gereken ciddi bir uçurum bulunmaktadır.

Rakibim, öğretmenlerimizin bu görevi "layıkıyla yerine getirdiğini" ifade etti. Ben bu ifadeye, *sistemsel bir bakış açısıyla* katılmak mecburiyetindeyim. Bir mesleğin "layıkıyla" yerine getirilebilmesi için, o mesleği icra eden kişiye sadece bir unvan vermek yetmez; ona **profesyonel gelişim için gerekli altyapıyı**, **yeterli özerkliği** ve **öğrenci başarısını doğrudan etkileyen yapısal reformları** sağlamak gerekir.

**İddialarını Gerekçelendiriyorum:**

**Birincisi: Kalite Sorunu ve Sürekli Gelişim İhtiyacı.**
Rakibim, fedakârlığı övüyor. Ben ise, bu fedakârlığın bazen **yetersiz bir müfredatın, yetersiz teknolojik donanımın ve aşırı bürokratik yükün** altında ezildiğini görüyorum. Bir öğretmen, kendini sürekli güncel tutmak zorundadır. Ancak, mevcut sistemimizde, eğitimcilerimizin mesleki gelişimine ayrılan zaman, kaynak ve nitelikli mentorluk mekanizmaları, iddia edildiği gibi, tam olarak destekleyici bir yapı sunmamaktadır. Bizim hedefimiz, sadece "yetiştirmek" değil, aynı zamanda **"en iyi şekilde yetiştirmek"**tir.

**İkincisi: Eşitlik ve Erişilebilirlik.**
"İnsanı yüceltme" felsefesi, her coğrafyada, her sosyoekonomik düzeyde aynı şekilde yaşanmalıdır. Ancak, Türkiye'nin kırsal bölgelerindeki bir eğitim kurumunun imkanları ile büyük metropollerdeki bir kurumun imkanları arasındaki fark, eğitimde fırsat eşitliğini temelden zedelemektedir. Bu eşitsizlik, sadece öğretmenlerin çabasıyla aşılamayacak, **ulusal bir strateji ve kaynak dağılımı reformu** ile giderilebilecek yapısal bir sorundur.

**Sonuç olarak;**

### val-00014 (Civil Rights, 716 tokens)

> **Opponent (first 60 words):** Sayın Başkan, biraz önce aslında hep beraber içerideydik ve içeride çok önemli bir fırsat çok olumsuz bir şekilde geriye tepildi. Biraz önce tutanaklardan çıkarılmasıyla ilgili kısımda biz de oy kullandık ve içeride bütün siyasi partiler de şöyle düşünüyordu, hatta [PARTİ] de söz aldı ve dedi ki "Bizim…" Tamam, oyladığınız dışarıda tekrar edilememesiyle ilgili Anayasa hükmünden bahsediyorum. O konuda zaten bir …

Sayın Başkan, değerli milletvekilleri,

Sayın meslektaşımın hitabet tarzı, bir siyasi söylemin heyecanını yansıtabilmekle birlikte, bu kürsüde yapılması gereken işin; duygusal bir coşku yansıtmak değil, anayasal bir çerçevede, rasyonel bir tartışma yürütmek olduğunu hatırlatmak isterim.

Rakibim, konuşmasında, "içeride çok önemli bir fırsatın olumsuz bir şekilde geriye tepildiği" gibi muğlak ifadelerle, süreci kişiselleştirmeye ve duygusal bir atmosfer yaratmaya çalışmaktadır. Ancak ben, bu kürsüde, **fikirlerin** tartışılabileceği, **süreçlerin** denetlenebileceği bir meclisin temsilcisiyim. Tartışmamızın odağı, siyasi bir kutuplaşmanın gölgesinde kalmamalı, vatandaşlık hakları gibi temel bir mesele üzerine kurulmalıdır.

Meslektaşım, kendi partisinin tüzüğünden bahsederken, bu tüzüğün kendisini, vatandaşlık haklarının genişletilmesi veya korunması gibi evrensel bir değerin savunucusu yapmayacağını iddia etmektedir. Bu, bir **fikir savunmasıdır**, bir kişisel savunma değil. Biz burada, milletimizin temel hak ve özgürlüklerinin ne denli sağlam temellere oturduğunu tartışıyoruz.

Rakibimin en güçlü iddialarından biri, "bütün siyasi partiler bu yönde düşünüyordu" iddiasıdır. Sayın Başkan, bu tür genel geçer ifadeler, bir siyasi pozisyonu savunmak yerine, bir **ortak zemin yaratma çabasıdır**. Ancak, bu ortak zemin, hakların derinliklerine inildiğinde, farklı yorumlara ve farklı önceliklere tabi olabilir. Vatandaşlık hakları, tek bir partinin tüzüğündeki bir cümleyle sınırlanamayacak kadar geniş ve dinamik bir kavramdır.

Ben, bu tartışmanın, "kim ne dedi" veya "kim hangi partinin tüzüğüne ne dedi" gibi bir **prosedürel inceleme** olmadığını; aksine, **vatandaşlık haklarının niteliğinin** ne olması gerektiği üzerine bir **ideolojik ve hukuki** tartışma olduğunu düşünüyorum.

Meslektaşım, "Başkanın riyasetinde konuşuyoruz" diyerek konuyu kişiselleştirmeye çalıştığında, tartışmanın ana eksenini kaydırmaya çalışmaktadır. Ben ise, bu meclisin temel görevinin, siyasi aktörlerin kendi iç dinamiklerini değil, **milletin haklarını** en üst düzeyde korumak olduğunu hatırlatırım.

Dolayısıyla, benim savunmam, bir kişiye değil, **hakların evrensel ilkesine** dayanmaktadır. Vatandaşlık hakları, partilerin iç dinamiklerinin ötesinde, devletin temel görevi olarak kabul edilmelidir. Bu, ne bir siyasi partinin tüzüğünde ne de bir anlık heyecanla belirlenebilecek, anayasal bir zorunluluktur.

Bu nedenle, konuyu kişiselleştirmek yerine, hakların genişletilmesi ve güvence altına alınması yönündeki pozisyonumu, sağlam hukuki gerekçelerle savunmaya devam edeceğim. Teşekkür ederim.

### val-00016 (Macroeconomics, 768 tokens)

> **Opponent (first 60 words):** Çok kısa bir açıklama yapmak istiyorum ben de. Çok sayıda başvuru aldık, şu anda Ankara Cebeci'de, Siyasal Bilgiler Fakültesinde çok büyük bir gerilim olduğu yönünde ciddi bilgiler geliyor; il örgütümüzden, farklı kurumlardan. Sol görüşlü öğrencilerin kuşatıldığı ve dün de aynı yönlü saldırıların yapıldığını biliyoruz zaten. Ve oradaki esnaf ve çalışanlar, orada bulunanlar tarafından bıçaklı gençlerin ortalıkta dolaştığını, farklı araçlarla saldırmaya …

Sayın Başkan, değerli milletvekilleri,

Sayın meslektaşımın konuşması, ne yazık ki, meclis gündeminin esas odaklanması gereken makroekonomik dinamikler ve yapısal politikalar yerine, münferit ve yerel düzeyde yaşanan gerilimlere odaklanmış bir çerçeve sunmaktadır. Bu durum, bir milletvekilinin görev tanımının gerektirdiği geniş perspektiften uzak, anlık duygusal tepkilere dayalı bir yaklaşım sergilediğini göstermektedir.

Öncelikle, sayın meslektaşımın dile getirdiği güvenlik endişeleri, her vatandaşımızın önemsediği, hassas konulardır. Devletimizin her bir ferdinin huzur içinde yaşama hakkı, en temel anayasal güvencemizdir. Ancak, bir siyasi platformda, bu tür yerel olayların anlatımı, bir politika önerisi sunmaktan ziyade, bir **tehlike tespiti** niteliği taşımaktadır. Bir siyasi parti olarak, bizler bu tür olayların önlenmesi gerektiği fikrinde mutabıkız; zira toplumsal barış, hiçbir ideolojik kutuplaşmanın üstünde bir değer taşır.

Ancak, meslektaşımın sunduğu argümanların, makroekonomik bir tartışmanın zemini olamayacağını belirtmek zorundayım. Olayların şiddet içerikli yorumlanması, mevcut ekonomik zorlukların çözümüne yönelik somut, yapısal bir vizyon sunmamaktadır.

**Rakibin En Güçlü İddialarına Yanıtım:**

Rakibim, "farklı görüşler arasındaki çatışmaların hiç kimseye faydası olmayacağı" yönünde bir genelleme yapmaktadır. Bu tespit, bir **teşhis** olabilir; ancak bizler, bu teşhise karşı bir **tedavi planı** sunmak zorundayız.

1. **"Acil Müdahale ve Önlem Talebi" İddiasına Yanıt:**
   Meslektaşım, "acil müdahale" talep etmektedir. Bizler de güvenlik güçlerimizin görevini bilmekteyiz. Ancak, bir siyasi aktör olarak bizim görevimiz, sadece kriz anında tepki vermek değil, bu krizlerin **oluşma zeminini** ortadan kaldırmaktır. Makroekonomik açıdan bakıldığında, toplumsal gerilimlerin temelinde yatan yapısal sorunlar – istihdam eksikliği, gelir eşitsizliği, ekonomik belirsizlik – bu tür yerel gerilimleri besleyen en büyük itici güçlerdir. Bizim önceliğimiz, bu yapısal sorunları çözerek, toplumsal huzurun ekonomik istikrarla güçlendirilmesidir.

2. **"Kuşatılan Öğrencilerin Korunması" Vurgusuna Yanıt:**
   Öğrencilerimizin ve vatandaşlarımızın korunması, devletimizin temel sorumluluğudur. Ancak, bu sorumluluk, yalnızca anlık güvenlik tedbirleriyle sınırlı kalamaz. Gerçek ve kalıcı koruma, **ekonomik fırsat eşitliği** ile sağlanır. Bir genç, geleceği belirsiz, ekonomik olarak baskı altında hissederken, siyasi bir çatışmaya daha yatkın hale gelebilir. Bizim savunduğumuz ekonomik politikalar, gençlerin geleceğe dair umudunu, yani en temel güvenlik hissini tesis etmeyi amaçlamaktadır.

**Sonuç olarak;**

Sayın meslektaşım, duygusal bir çağrı yapmaktadır. Bizler ise, bu duyg

## Generations: qwen3.5-9b

### val-00001 (Labor, 768 tokens)

> **Opponent (first 60 words):** Değerli arkadaşlar, vekili olduğum Diyarbakır'ın çok sayıda sorunu var. Diyarbakır'ın işsizlik sorunu var. Bakın, Türkiye'nin batısında her 3 kişiden 1'i işsiz, şu anda geniş tanımlı işsizlik olarak 3 kişiden 1'i işsiz. Diyarbakır'a geldiğinizde her 3 kişiden 2'si işsiz arkadaşlar. Diyarbakır'da her 4 gençten 3'ü işsiz arkadaşlar. Derin bir yoksulluk var, işsizlik var. Çiftçiye sorsanız, bu yıl zaten zor durumda olan …

Değerli Başkan, değerli arkadaşlar,

Karşı tarafın konuşmasında Diyarbakır'ın somut ekonomik sorunlarını, işsizlik oranlarını ve çiftçilerin kuraklık çektiğini kabul etme konusunda bir sakıncamız yok. Aksine, biz de bu acı gerçekleri biliyor ve halkımızın bu derin krizden çıkması için çaba gösteriyoruz. Ancak karşı tarafın, bu ekonomik krizin **tek** ve **ana** sebebinin "irade gaspı" ve "kayyum darbesi" olduğunu ileri sürerek, iktidarın tüm sorumluluğu sadece siyasi bir tercih ve hukuk dışı bir eylem olarak nitelendirmesi, gerçeklerin çok daha katmanlı bir yapıda olduğunu görmezden gelmesidir.

Sayın vekil, Diyarbakır'ın sorunlarını sadece 2016'daki kayyum atamasına bağlamak, devletin yıllarca süren yapısal, ekonomik ve toplumsal ihmalinin gölgesinde kalmasını sağlıyor.

**İlk ve en temel itirazım şu:** Karşı taraf, Diyarbakır'daki işsizlik oranının yüksekliğinin ve yoksulluğunun tek sorumlusu olarak "kayyum"u göstererek, iktidarın 2014-2019 yılları arasındaki tüm yönetimini, yapılan yatırımları ve sosyal projeleri tamamen yok saymaktadır. Bu, gerçekçi bir analiz değildir. Diyarbakır'ın işsizlik sorunu, sadece belediye başkanları değiştiği için değil; uzun yıllardır süren kalkınma planlarının yetersizliği, tarım alanlarının kuraklığa maruz kalması, genç nüfusun büyük bir kısmının eğitim ve istihdam imkânlarının yetersiz kalması nedeniyle ortaya çıkmıştır. Karşı taraf, "her 4 gendenden 3'ü işsiz" demenin sebebi, sadece bir kayyum ataması değil; bölgedeki altyapı eksiklikleri, sanayinin zayıf kalması ve ekonomiye yapılan yatırımların bölgeye yeterince ulaşamamasıdır.

**İkinci iddianıza gelince:** Karşı taraf, 2019 yerel seçimlerinde kayyumun aday gösterilmesinden bahsederken, Diyarbakır halkının "kayyuma hayır" demesini ve kendi adayıyla seçim kazandığını vurgulayarak, bu sürecin meşru olduğunu ima etmektedir. Burada bir yanlış anlaşılma var. Karşı taraf, kayyumun görev süresi ve yetkileri çerçevesinde, seçim öncesi atanan bir kayyumun, halkın iradesiyle seçilen bir yönetimi devre dışı bırakma ihtimalinin, hukuk devleti ilkeleri ve anayasal düzen içinde değerlendirilmesi gerektiğini unutmamalıdır. Ancak daha da önemlisi, karşı tarafın "irade gaspı" tezini, siyasi bir tercih olarak değil, hukuki bir süreç olarak görmek gerekir. Bir yönetimin görev süresi ve yetkileri, yasal çerçevede tanımlanmıştır. Karşı taraf, bu yasal çerçeveyi "darbe" olarak nitelendirirken, aslında devlet mekanizmasının, bölgedeki güvenlik, hukuk ve düzeni sağlama görevini yerine getirmeye çalıştığını görmezden gelmektedir.

**Üçüncü ve en kritik nokta:** Karşı taraf, Selahattin Demirt

### val-00002 (Agriculture, 768 tokens)

> **Opponent (first 60 words):** Gelişmekte olan ülkelerde tarımsal iş gücünün önemli kaynağını kadınlar oluşturmaktadır. Gerek dünyada gerekse Türkiye'de tarımsal üretimin ve kırsal hayatın sürekliliğinin sağlanmasında önemli rolü kadınlar üstlenmektedir. Yazın sıcağında, kışın soğuğunda evde çocuğunu, serada sebzesini büyüten kadınlarımızın Cumhurbaşkanımız [KİŞİ] ve [PARTİ] iktidarı her zaman destekçisi olmuştur ve olmaya da devam edecektir. Bu vesileyle, tarıma, aile ve ülke ekonomisine maddi ve manevi katkılarından …

Sayın Başkan,

Karşı tarafın konuşması, tarım sektöründeki kadın emeğine duyulan minnettarlığı ve onlara yapılan tebrikleri içeren samimi bir dille hazırlanmış, nazik bir metin olarak okunuyor. Ancak, bir meclis münazarasında duygusal takdir ifadelerinin ötesinde, somut politikalara ve yapısal gerçeklere odaklanmak, gelişmekte olan ülkelerin tarımsal sorunlarına doğru bir yaklaşım getirmek açısından elzemdir.

Karşı taraf, "kadınların tarımsal üretimin sürekliliğindeki rolü"nü vurgulayarak, mevcut durumun kabul edildiğini ima etmektedir. Bu yaklaşım, maalesef sadece bir "tebrik" veya "kutlama" ile yetinen, köklü sorunların çözümü için somut adımlar atmama tehlikesi taşıyan bir politika boşluğudur. Karşı tarafın iddialarına şu temel gerekçelerle yanıt vermek isterim:

**Birinci olarak, kadın çiftçilerin "destekçisi" olarak görülmek, onlara gereken yasal ve sosyal hakların tanınmamasını meşrulaştırabilir.**
Karşı taraf, kadın çiftçileri "cevakâr" ve "vefakâr" olarak nitelendirerek, bu zorlu koşullarda çalıştırılmalarını bir görev veya fedakarlık gibi sunmaktadır. Bu retorik, aslında sistemin kadınları tarımsal iş gücü olarak "yerine koyma" stratejisini sürdürdüğünü gösterir. Gelişmekte olan ülkelerde, özellikle Türkiye'de, kadın çiftçilerin çoğu resmi olarak kayıtlı değildir; bu durum, vergi avantajlarından, kredi olanaklarından, devlet teşviklerinden ve sosyal güvenlik haklarından mahrum kalmalarına neden olur. "Destek" sözcüğü, bu yapısal eşitsizliklerin giderilmesini içeren somut bir program anlamında kullanılmamalıdır. Biz, kadın çiftçilerin sadece "tebrik edilmesini" değil, tarım sigortası kapsamına alınmasını, toprak mülkiyetinde eşit pay sahibi olmalarını ve krediye erişimindeki engellerin kaldırılmasını talep ediyoruz.

**İkinci olarak, "kışın soğuğunda, yazın sıcağında" ifadesi, kadınların tarımsal üretimdeki ağır fiziksel yükünün ve sağlık risklerinin göz ardı edildiğini gösterir.**
Karşı taraf, kadınların evde çocuğunu büyütmesi ve serada sebze yetiştirip ter dökmeleri arasında bir bütünlük kurarak, bu yükün "gönül işi" veya "fedakarlık" olarak kodlanmasını önerir. Bu kodlama, tarımda çalışan kadınların maruz kaldığı aşırı iş yükünün, sağlıksız çalışma koşullarının ve ekolojik risklerin devlet tarafından yeterince yönetilmediğini gösterir. Gelişmekte olan ülkelerde tarımsal iş gücü olarak kadının rolü, genellikle modern tarım teknolojilerinden (otomatik sulama, mekanizasyon, dijital veri analizi) mahrum bırakılmasıyla birlikte, daha fazla fiziksel emeğe ve daha düşük verimlilik oranına işaret eder. Biz, kadın çiftçilerin sadece "ter döken" değil, teknolojik ve bilimsel yöntemlerle desteklenerek iş yükünün hafifletilmesini talep eden bir tarım modelini savunuyoruz

### val-00003 (Agriculture, 768 tokens)

> **Opponent (first 60 words):** Değerli arkadaşlar, çiftçimizi ve ülke tarımımızı, maalesef bir yandan yanlış tarım politikaları, diğer yandan son yıllarda şiddetle yaşadığımız kuraklık ve tabii ki beraberinde çölleşme yok ediyor. Topraklarımız yanlış ve denetimsiz kullanımdan kaynaklı kirlenmekte, çölleşmekte, verimsizleşmekte; üretemez duruma gelmekteyiz ve ülkeyi yönetenler ise bu duruma maalesef kayıtsız kalmakta. Diğer yandan, tarım topraklarımız konut, sanayi, madencilik ve benzeri amaçlarla tarım dışına çıkarılmakta. …

Sayın Başkan, değerli milletvekilleri,

Karşı taraf, tarım sorunlarını sadece "doğal afet" veya "yönetimsizlik" olarak sunarak, sorumluluğu tek taraflı olarak hükümetin ve doğanın üzerine yüklemeye çalışıyor. Bu yaklaşım, gerçeklerin derin analizini gözden kaçıran, sadece semptomları görüp hastalığın kökünü çekiştirmeyi reddeden bir bakış açısıdır. Bugün, tarım politikalarımız ve karşımıza çıkan zorluklar üzerine, rakibin iddialarına somut veriler ve mantıksal çıkarımlarla yanıt vereceğim.

**İlk ve en temel yanıtladığım nokta: İthalat Politikası ve Üretim Desteği Tartışması**
Rakip, "ithalatçı tarım politikası yerine üretime dayalı politika" gerektiğini iddia ederek, mevcut döviz kotası ve ithalat düzenlemelerinin tamamen başarısız olduğunu, bu politikaların çiftçiyi terk ettirdiğini savunuyor. Bu, konunun en kritik yanılgısıdır.

Gerçek şu ki, son yıllarda uygulanan "üreticiyi koruma" ve "ithalatı kısıtlama" politikaları, tarım alanlarının ve üretiminin korunması için alınmış **meşru ve zorunlu önlemlerdir**. Rakip, üreticinin borçlarını silmek, faizleri düşürmek ve destekleme ödemelerini artırmak istediğimizi, hatta bu desteklerin derhal yapılacağını kabul etmektedir. Ancak rakip, "üreticiyi korumak" yerine "ithalatı artırmak" yolunu tercih eden eski bir dönemi savunmaktadır.
*   **Yanıtım:** Eğer ithalat politikası sürmeye devam eder ve üretici desteklenmezse, topraklarımız gerçekten boşalır, çünkü rekabet edilemez ürünler üretmek, kıtlık yaratmak ve gıda güvenliğimizi riske atmak demektir. Rakibin önerdiği "ithalatçı politika", milli gıda güvenliğimizi tehlikeye atan bir politikadır. Biz, üretimi teşvik eden, ithalatı kontrol altında tutan ve çiftçiyi kıtlık ve açlıktan koruyan "üretici odaklı" politikaları savunuyoruz. Rakip, bu koruma duvarının kaldırılmasını talep ederek, topraklarımızın yabancı sermaye ve ithal mallar tarafından ele geçirilmesine zemin hazırlamaktadır. Bu, kabul edilemez bir stratejidir.

**İkinci yanıtladığım nokta: Kuraklık, Çölleşme ve Plansızlık Sorumluluğu**
Rakip, topraklarımızın kirlenmesi, suyun zehirlenmesi ve tarım dışı kullanımı konusunda hükümetin "kayıtsız kaldığını" iddia ediyor. Burada, **plansızlığın ve denetimsizliğin kaynağı** sorusu gündeme gelmelidir.

*   **Plansızlık ve Tarım Dışı Kullanım:** Rakip, tarım arazilerinin konut, sanayi ve madencilik için tarım dışına çıkarıldığını söylemektedir. Oysa, tarım arazilerinin korunması ve tarım dışı kullanımlarının önlenmesi için Meclis'te sıkça dile getirdiğimiz ve uygulamada sıkı denetim mekanizmaları geliştirdiğimiz "

### val-00004 (Agriculture, 768 tokens)

> **Opponent (first 60 words):** Efendim, sizin çok yakından tanıdığınız 2 isim var; birisi, Tortumlu Ziyaeddin Fahri Fındıkoğlu, diğeri Horasanlı Mümtaz [KİŞİ]. Bunların fikir öncüsü bir başka isim var, her hâliyle bu milletin asaletini ifade eden bir isimdir bu. 97'nci ölüm yıldönümünü yaşıyoruz şimdi. "Millet" kavramını en iyi anlatan isimdir o. Efendim, "kültür" konseptini tarihe, kayıtlara en net geçen isimdir. "Medeniyet nedir?" diye tarife baktığınıza, …

Sayın Başkan,

Sayın Rakibin, geçmişte yaşamış büyük düşünürlerimizden Ziya Gökalp ve diğerlerine duyduğu derin hürmeti, bu meclis salonunda hissedebilmek, benim için de büyük bir onurdur. Ancak, sayın rakibin bugünkü konusunu, yani **tarım politikalarımızı** ve **gıda güvenliğimizi** tartışırken, bu değerli isimleri sözde bir "fikir örneği" olarak sunması; sorunun özünü, yani bugünün acil ihtiyaçlarını, tarihsel bir nostaljiye gömmektedir.

Sayın Rakibim, Ziya Gökalp gibi büyük düşünürlerin "millet" ve "kültür" kavramlarını öne çıkarması, doğru bir yaklaşımdır. Ancak, bir milletin "medeniyet" seviyesini belirleyen en temel göstergelerden biri, sadece düşünürlerinin sayısı değil, **bugün bu topraklarda üretilen ekmeğin miktarıdır ve kalitesidir.**

Sizin yaklaşımınız, tarım sorununu "kültürel bir miras" meselesi olarak görüp, gerçekçi ekonomik ve stratejik çözümlerden kaçınmaya yönelen bir yaklaşım gibi algılanıyor. İşte bu noktada, fikirlere değil, veriler ve politikaların kendisine yanıt vermek zorundayım:

**1. Üretimin Yeterliliği Sorunu:**
Sayın Rakibin, geçmişin büyüklerini anmakla kalmıyor, aynı zamanda "kültür"ü "tarımsal üretimi" ile aynı kefeye koyuyor gibi görünüyor. Bu, hayati bir yanılgıdır. 1970'lerin sonu ve 1980'lerin başında, tarımsal verimliliğimiz düşerken, nüfusumuz arttı. Bugün, Türkiye'nin gıda güvenliği oranı, dünya ortalamasının çok altında kalmaktadır. Siz "kültür"ü konuşurken, biz "açlık sınırının" nasıl düşürüleceğini konuşmalıyız. Büyük düşünürlerin fikirleri, bugün bu topraklarda yetişmeyen buğdayı, arpa ve mısırı üretmemizi sağlamalıdır. Üretemeyen bir millet, medeniyetini koruyamaz.

**2. İhracat Potansiyeli ve Değer Zinciri:**
Sizin bahsettiğiniz isimlerin fikirleri, bugün Türkiye'den gidecek milyonlarca ton tahılın, sadece iç tüketim için değil, stratejik bir ihracat kalemi haline gelmesini hedeflemelidir. Tarım, sadece bir geçim kaynağı değil, dış ticaret dengesindeki en büyük eksikliği kapatan bir sanayi koludur. Bizim politikamız, toprağın verimliliğini artıran, modern teknolojileri tarlaya taşıyan ve ürünümüzü küresel pazarlarda rekabet edebilir kılan bir yapı üzerine kurulmalıdır. Geçmişteki büyük fikirler, bugünün verim raporlarını okumaktan esirgememelidir.

**3. Su Kaynakları ve İklim Değişikliği:**
Sayın Rakibin, bölgeye ve geçmişe olan vurgusu, iklim değişikliğinin yarattığı krizi görmezden gelmeye yol açabilir. Su, tarımın can damarıdır. Bugün, tarım arazilerimizin büyük bir kısmı su stresinden muzdariptir. "Kültür"ün asaleti

### val-00005 (Government Operations, 768 tokens)

> **Opponent (first 60 words):** Değerli milletvekilleri, yolsuzluk ekonomisi kamu güvenliği açısından önemli bir sorun hâline gelmiş bulunmaktadır. Kabinede yer alan ve adı sık sık geçen [KİŞİ], [KİŞİ], [KİŞİ], Kültür ve Turizm Bakanı, Millî Eğitim eski Bakanı ve eski Başbakanın oğlu hakkındaki iddialar, gerçek anlamda ciddi sorun teşkil eden olaylar. Evine ekmek götüremeyen milyonların yanında, kısa sürede kamu gücünü kullanarak zenginleşen bir sınıf var. Bu …

Sayın Başkan, değerli milletvekilleri,

Karşı tarafın, özellikle rakip arkadaşımızın, meclis kürsüsünden attığı bu ağır, ispatı bulunmayan ve suçlamaları kişisel nitelikte savları karşısında, Meclisimizin huzurunda hukukun üstünlüğüne ve gerçeklere dayalı bir cevap vermek borcumuzdur. Rakibin konuşmasında yer alan "yolsuzluk ekonomisi", "mafya maaşları" ve "otoriterleşen iktidar" gibi iddialar, somut delil, resmi dosya veya yasal bir tutanakla desteklenmemektedir. Bu tür beyanlar, sadece siyasi bir amaçla kullanılmış, hedefe yönelik ve ahlaken sorgulanabilir bir söylemdir.

**İlk ve en temel savımız: İddianın delilsizliği ve hukukun üstünlüğüdür.**

Rakip arkadaşımız, Ceza Kanunu'nun 255, 257 ve 259. maddelerinin ihlal edildiğini, soruşturmaların açılmadığını ve yargının "ayaklar altında" kaldığını iddia etmektedir. Bu iddia, hukuk sistemimizin temel prensibi olan "suçsuzluk karardır" ilkesine aykırıdır. Bir vatandaş veya kamu görevlisi hakkında, savcılık tarafından suç duyurusu yapılmadan, soruşturma dosyası oluşturulmadan ve mahkemece "suçlu" bulunmadan, birinin suçludur demek, hukuk devleti anlayışına ihanettir.

Hükümetimiz, yolsuzluk iddialarıyla karşı karşıya kaldığı her an, soruşturma açmak için ilgili bakanlıklara ve savcılıklara gerekli talimatları vermiştir. Şu ana kadar, iddia edilen herhangi bir huzursuzluk, yolsuzluk veya görevi kötüye kullanım vakası için resmi makamlarca soruşturma başlatılmamıştır. Bu durum, iddianın yasal bir temeli olmadığını, sadece bir varsayımdan ibaret olduğunu açıkça göstermektedir. "Yargı bağımsızdır ve görevini yapmaktadır" demenin yolu, suçsuzların haklı olarak suçsuz bulunması ve iddiaların kanıtlanmasıdır. Rakip, kanıtlanamayan iddialarla yargıyı ve devletin bir bölümünü hedef almaktadır; bu da Meclis'in görevi olan denetim ve inceleme mekanizmalarını bozma çabasıdır.

**İkinci nokta: Kamu İhale Kanunu'ndaki değişikliklerin amacı ve şeffaflığıdır.**

Rakip, 19 yılda Kamu İhale Kanunu'nun 191 kez değiştirildiğini ve bunun yolsuzlukla ilişkili olduğunu ileri sürmüştür. Bu iddia, iktidara gelmeden önceki süreçte, kanunların ihtiyaç duyulan yerlerde, eksikliklerin giderilmesi amacıyla revize edildiğini görmezlikten gelmektedir.

Her kanun değişikliği, bir yolsuzluk değil, toplumsal ihtiyaçlara ve gelişmelere yanıt olarak yapılır. Örneğin; dijitalleşme, elektronik ihale sistemlerinin entegrasyonu, küçük ve orta ölçekli işletmelerin ihalelere katılımının kolaylaştırılması, çevre dostu projelerin teşvik edilmesi gibi konularda yapılan düzenlemeler, sayısal bir artış

### val-00006 (International Affairs, 768 tokens)

> **Opponent (first 60 words):** Sözlerime büyük mütefekkir, dava adamı Sezai Karakoç'u rahmet ve minnetle anarak başlıyorum. Sezai Karakoç "Diriliş, yeniden doğuş demektir. Tekrar kendi özünü hatırlamak, kendini bulmak ve geçmişle irtibat kurarak geleceğe yeni ve taze çıkmak demektir." dediği gibi; özünü bilen, köküne ve aslına sadık kalarak geleceğe yürüyen Türkiye Cumhuriyeti, hedefleri doğrultusunda ilerlemektedir. Türkiye'nin stratejik hedefleri arasında Avrupa Birliğine tam üyelik de bulunmaktadır. …

Sayın Başkan, sayın milletvekilim,

Rakibimizin, büyük bir dava adamı olan Sezai Karakoç'u anarak başladığı bu konuşması, sanki Türkiye'nin tüm siyasi muhalefeti ve farklı görüşleri tek bir çizgide toplanmış gibi bir illüzyon yaratıyor. Ancak, "özünü bilen" bir milletin, köküne sadık kalması; geçmişteki yanlış kararları, uluslararası platformlarda bize dayatılan eşitsizlikleri ve insanlık dışı uygulamaları görmezden gelmek değil, onları eleştirmek ve düzeltmek demektir. Rakibimizin sunduğu "AB tam üyelik" ve "2053 vizyonu" hikayesi, gerçek dışı iddialara dayalı, Türkiye'nin stratejik çıkarlarını tehlikeye atan bir rüya kurma çabasıdır.

**İlk ve en temel itirazım, Avrupa Birliği sürecinin gerçekçi bir hedef olarak değil, bir yanılsama olarak sunulmasıdır.**
Sayın vekilim, AB sürecinin Türkiye için bir "stratejik hedef" değil, uzun yıllardır donmuş, askıya alınmış ve fiilen ölü bir proje olduğunu görmüyor musunuz? Rakibiniz, güncellenmemiş gümrük birliği ve 2022'de vize serbestisi gibi, yıllardır AB tarafı tarafından reddedilen veya hiç gündeme getirilmeyen vaatler üzerinden konuşuyor. Gerçekler şudur: AB, Türkiye'nin reform sürecini durdurmuştur. 2018 sonrası itibarıyla yeni fasıllar açılması, gümrük birliğinin derinleştirilmesi veya vize rejiminde radikal iyileştirmeler söz konusu değildir. Rakibim, "adil bir yaklaşım bekliyoruz" diyerek, aslında AB'nin Türkiye'yi bir mültecilere açılan kapı olarak kullandığını ve bu süreçte egemenliğimizi kısıtladığını gözden kaçırıyor. Bizim "özünü bildiğimiz" Türkiye, kendi topraklarında insan haklarını ihlal eden bir yapıya dönüşmemek için, bu imkânsız ve adaletsiz AB sürecine değil, bağımsız ve güçlü bir dış politika çizgisine odaklanmalıdır.

**İkinci iddianız, Kıbrıs ve Doğu Akdeniz konularında AB'nin ve uluslararası toplumun Türkiye'yi "yok saydığı" ve Kıbrıs Türk Cumhuriyeti'ni "yok sayan" bir çözüm önerdiğidir. Bu, tamamen doğru değildir ve tehlikeli bir hatadır.**
Rakibim, AB'nin Kıbrıs'taki tutumunu, Kıbrıs Rum tarafının tezlerini desteklediği ve KKTC'yi "iki devletli çözüm"den men ettiği şeklinde yorumluyor. Bu yorum, uluslararası hukukun ve BM Güvenlik Konseyi kararlarının (özellikle 839 sayılı kararın) Türkiye lehine olduğunu göz ardı eder. Kıbrıs'ta tek devletli bir çözümün önündeki en büyük engel, KKTC'nin egemenliğini ve uluslararası statüsünü kabul etmeyen bazı çevrelerdir. Ancak, AB'nin son dönemdeki açıklamaları, özellikle Kıbrıs Rum tarafının "uluslararası statüsü" konusunda olumsuz tavrı, bu iki devletli çözümün pratikte uygulanabilir olmadığını göstermektedir. Rakibim, AB'yi bu konuda "adil" bulurken,

### val-00007 (Domestic Commerce, 681 tokens)

> **Opponent (first 60 words):** Bu e-ticaretle alakalı bir soru geldi, e-ticaret, elektronik ticaret 2020 yılında yüzde 66 artarak 226 milyar Türk lirası olarak gerçekleşti, bu yılın ilk 6 ayında da 160 milyar Türk lirası olarak gerçekleşmiş bulunuyor ve toplam 321 bin firma bu e-ticaret platformlarında faaliyet göstermekte. Burada bizim meseleye yaklaşımımız şu: E-ticaret gelişecek, dünya oraya doğru gidiyor. Fakat burada yenilerinin ortaya çıkmasına imkân …

Sayın Başkan, sayın rakibin konuşması, e-ticaretin kaçınılmaz bir küresel trend olduğu noktasında haklı bir tespit içermektedir; ancak sunduğu çözüm önerisi, "tekel" kelimesini kullanırken aslında piyasaya girecek olan tekeli, bu kez devlet eliyle oluşturulmuş devasa bir platformu kastediyor gibi durmaktadır. Bu yaklaşım, modern ticaretin dinamiklerini ve esnafın haklarını riske atan tehlikeli bir zeminde kalmaktadır.

Sayın rakibin "3 bin platform olsun" diyerek ortaya attığı slogan, sadece bir tane değil, çok sayıda platformun olması gerektiği ilkesiyle çelişmektedir. E-ticaretin doğasında, belirli bir alanda tek bir oyuncunun hakim olması yatar. Rakibin öne sürdüğü model, devletin belirli bir platformu seçerek diğerlerini kısıtlaması anlamına gelmez mi? Eğer devlet, sadece belirli platformlara vergi indirimi verirse veya bu platformların verilerini tek bir merkezde toplayarak diğerlerine erişimi kısıtlarsa, bu "rekabetçi ortam" değil, gerçekte "devlet destekli tekel" yaratmaktan başka bir şey değildir.

Bir esnafın, malını A platformunda satabilirken, B platformunda satış yapamaması, tüketici için bir tercih hakkı değil, tıbbi bir teşhis gibi kesin bir kısıtlamadır. Rakibin "esnaf ezilmemesi" iddiası, pazarın doğasında bulunan doğal rekabeti yok sayarak, esnafı sadece devlet eliyle belirlenmiş bir grup büyük firmanın kalesine hapsetmekten geçmektedir. Bu, serbest piyasa ilkesinin en temel hükmü olan "ürün ve hizmetlerin serbest dolaşımı"na aykırıdır.

Haklı olan nokta, e-ticarette şeffaflık ve vergi adaletidir. Ancak çözüm, belirli platformların seçilmesi veya kısıtlanması yoluyla değil, tüm e-ticaret platformlarının (yerli olsun, yabancı olsun) aynı vergi diliminde, aynı kurallar çerçevesinde faaliyet göstermesini sağlayacak, dijital vergi dairesi gibi bir yapı kurmakla mümkündür. Bizim önerimiz, devletten bir platformun seçilmesini değil, tüm platformların eşit şartlarda yarışmasını, esnafın istediği platformda satım yapabilmesini ve tüketiciye en uygun fiyatı sunmasını sağlayan açık, şeffaf ve rekabetçi bir ekosistem kurmaktır.

Dolayısıyla, rakibin "kanuni düzenleme" talebi, belirli firmaları koruyacak değil; tüm e-ticaret aktörlerinin, devlet destekli bir tekel ortamından çıkarılıp, serbest rekabetin olduğu geniş bir havuzda faaliyet göstermesini sağlayacak kapsamlı bir kanunla netleştirilmelidir. Biz, esnafı bir platforma hapseden değil, tüm dijital dünyada adil bir şekilde yarışabilen bir esnaf sınıfı oluşturmak istiyoruz.

### val-00011 (Education, 768 tokens)

> **Opponent (first 60 words):** Hayatın merkezine insanı alan, "İnsanı yücelt ki devlet yücelsin." felsefesiyle hareket eden bir medeniyetin varisleri olarak kişiliğimizin belirlenmesinde, yetişmemizde, hayata dair kanaatlerimizin, düşüncelerimizin oluşumunda büyük emekleri olan öğretmenlerimiz, 2023 hedeflerine emin adımlarla yürüyen Türkiye'nin geleceğinin inşasında büyük pay sahibidir. Yarınlarımızın yetiştirilmesi görevini fedakârca üstlenen kıymetli öğretmenlerimiz ülkemizin geleceği açısından çok büyük sorumluluklar taşıyor ve bu görevi layıkıyla yerine getiriyorlar. Bu …

Sayın Başkan,

Karşımdaki konuşmacının, öğretmenlerimize duyduğu saygı ve sevgiyle ifade ettiği sözler, şüphesiz ki kalbimizi ısıtan, vicdanımızı okşayan mütevazı bir insanlık sözesidir. "İnsanı yücelt ki devlet yücelsin" felsefesi, sadece bizim değil, tüm medeniyetler için evrensel bir değerdir. Ancak, bugün Meclis'te yer alarak bu konuyu ele aldığımızda, sadece duygusal bir kutlama veya genel bir tebrik yapmamızın yeterli olmadığı, hatta bu yaklaşımın gerçekçi politikaların önünde engel oluşturabileceği bir gerçeği görüyoruz.

Karşımdaki arkadaşım, öğretmenlerimizin "fedakarca" görev yaptığını ve bu görevi "layıkıyla" yerine getirdiklerini iddia ediyor. Bu ifade, maalesef mevcut eğitimdeki derinlikli krizleri ve yapısal eksiklikleri görmezden gelinen bir "görünüm" ile sınırlı kalmaktadır. Biz, Meclis'te somut verilerle, istatistiklerle ve saha raporlarıyla konuşmalıyız; sözde başarılar değil, gerçekçi analizler sunmalıyız.

İlk ve en güçlü iddianıza, yani "öğretmenlerin görevi layıkıyla yerine getiriliyor" tezine doğrudan yanıt vermek zorundayım. Bu iddia, şu anki eğitim sistemindeki temel sorunları göz ardı eden, gerçekçi olmayan bir algıdır.

Birincisi, **maddi ve manevi destek eksikliğidir.** Karşımdaki arkadaşım, öğretmenlerin fedakarlığını vurgularken, onların bu fedakarlığın altında yatan nedenleri görmezden gelmektedir. Nüfus artışı, sınıf kalabalıklarının artışı ve öğretmen açığı, eğitim kalitesini doğrudan etkilemektedir. Öğretmenler, yeterli sınıf sayısına ve teknolojik altyapıya sahip değilse, nasıl "layıkıyla" görev yapabilirler? Bir öğretmenin, tek başına tüm sınıfın, tüm bireylerin eğitilmesinden sorumlu olduğu bir yapıda, "fedakarlık" yetmez; sistemin kendisi, öğretmenlerin yükünü hafifletecek şekilde yeniden kurgulanmalıdır.

İkincisi, **öğretmen yetiştirme ve geliştirme mekanizmasındaki yetersizliklerdir.** Sadece mevcut öğretmenlere değil, geleceğe yönelik de baktığımızda, öğretmen okullarının niteliksel düzeyinin arttırılması, sürekli eğitim programlarının yaygınlaştırılması ve maaş politikalarının, enflasyonun ve yaşam maliyetlerinin gerisinde kalmaması gerekmektedir. Bir öğretmenin, elinde güncel bilgi birikimi olmadan, çağın gerektirdiği dijital ve bilişsel becerileri kazandıracak bir ortamda bulunması beklenemez.

Üçüncüsü, **sistemik eşitsizliklerdir.** Bölgesel farklılıklar, kentsel ve kırsal eğitimdeki uçurum, fırsat eşitsizliğinin yarattığı adaletsizlik durumunu göz ardı eder. "Tüm öğretmenler aynı koşullarda çalışıyor" veya "hepsi aynı başarıyı gösteriyor" gibi bir algı, bu eşitsizliklerin altını çizmemiz gerektiğine inanmamızı engellememelidir.

Sonuç olarak, karşımdaki arkadaşım

### val-00014 (Civil Rights, 768 tokens)

> **Opponent (first 60 words):** Sayın Başkan, biraz önce aslında hep beraber içerideydik ve içeride çok önemli bir fırsat çok olumsuz bir şekilde geriye tepildi. Biraz önce tutanaklardan çıkarılmasıyla ilgili kısımda biz de oy kullandık ve içeride bütün siyasi partiler de şöyle düşünüyordu, hatta [PARTİ] de söz aldı ve dedi ki "Bizim…" Tamam, oyladığınız dışarıda tekrar edilememesiyle ilgili Anayasa hükmünden bahsediyorum. O konuda zaten bir …

Sayın Başkan,

Sayın Rakip Beyefendi, sözlerinizde haklı bir hassasiyet taşıdığınız, "üniter yapı" ve "bölünme" kaygılarını dile getirdiğiniz noktada, tam olarak sizin de ifade ettiğiniz gibi bir mutabakat alanı bulunmaktadır. Ancak, mevcut tartışma noktası sadece "bölünme" değil, bu mutabakatın nasıl, hangi usul ve hangi şeffaflık kuralları çerçevesinde yürütüleceğidir.

Sayın Rakip Beyefendi, [PARTİ]'nin tüzüğünden ve üniter yapıdan yana olduğunu belirtmekle, aslında bizim gündeme gettiğimiz "tutanak" usulüyle ilgili eleştiriye, bir tür "riya" veya "yalan" suçu ile bağlamışsınız. Burada, fikirlere değil, olgulara ve hukuki usullere odaklanmamız gerektiğini hatırlatmak isterim.

Öncelikle, "üniter yapıdan yana" olduğunuz ve "bölünme peşinde olmadığınız" tespitinizi, siyasi iradenin tek bir kanaldan değil, çok kanallı ve şeffaf bir sürecin parçası olarak görmemizin en güçlü gerekçesi haline getirebiliriz. Sizin bu itirazınız, aslında şu soruyu beraberinde getiriyor: Eğer tüm partiler üniter yapıyı savunuyorsa, neden bu mutabakatın sağlandığı anı, tüm meclisin gözüne değil, sadece bir tutanakla sabitleyip, ardından bu süreci dışarıdan izinsiz ve denetimsiz bir şekilde sonlandırmak istiyoruz?

Bizim önerdiğimiz tutanak usulü, "bölünme" değil, tam tersine "birlik ve beraberlik"i tescil etmek içindir. Tutanak, bir partinin diğerini dışladığı veya ülkenin parçalandığı bir belge değildir; o, siyasi iradenin tek sesli olduğunu kanıtlayan, gelecekte yaşanabilecek olası çelişkileri önleyici ve şeffaflığı sağlayan bir kayıt aracıdır.

Siz, bu tutanaktan sonra sürecin tekrar edilemeyeceğini, bu mutabakadın kesinleşeceğini savunuyorsunuz. Bu doğru bir tespit. Ancak, bu kesinleşme sürecinin nasıl başlatıldığı, kimin inisiyatifiyle başladığı ve bu kararın hangi meşruiyet kaynağıyla alındığı, siyasi iradenin meşruiyetini doğrudan etkiler. Mevcut usul, kararın alınış aşamasındaki şeffaflığı azaltarak, "mutabakat" iddiasını, sürecin ortasında ve dışarıdan izlenemeyen bir kararla sabitleme riskine açmaktadır.

Bu nedenle, Sayın Rakip Beyefendi, üniter yapıdan yana olduğunuzu kabul ederken, biz o mutabakadın nasıl ve kimin rehberliğinde, tüm siyasi partilerin katılımıyla ve kamuoyunun bilgisine sunulmuş bir tutanakla kayıt altına alınmasını talep ediyoruz. "Yalan atmıyor" iddianız, aslında "şeffaf bir süreç" talebimizle çelişmez; aksine, bu talebimiz, sözlerinizin doğruluğunu kanıtlamanın en sağlıklı yoludur.

Unutmayalım ki, üniter yapı, şeffaf bir karar alma mekanizmasıyla daha da

### val-00016 (Macroeconomics, 768 tokens)

> **Opponent (first 60 words):** Çok kısa bir açıklama yapmak istiyorum ben de. Çok sayıda başvuru aldık, şu anda Ankara Cebeci'de, Siyasal Bilgiler Fakültesinde çok büyük bir gerilim olduğu yönünde ciddi bilgiler geliyor; il örgütümüzden, farklı kurumlardan. Sol görüşlü öğrencilerin kuşatıldığı ve dün de aynı yönlü saldırıların yapıldığını biliyoruz zaten. Ve oradaki esnaf ve çalışanlar, orada bulunanlar tarafından bıçaklı gençlerin ortalıkta dolaştığını, farklı araçlarla saldırmaya …

Sayın Başkan, sayın milletvekilim,

Karşı taraf, Ankara Cebeci'deki Siyasal Bilgiler Fakültesi'nde yaşanan gerilimi, sol görüşlü öğrencilerle silahlı gruplar arasındaki bir ideolojik çatışma olarak çerçeveleyerek, iktidarın acil ve doğrudan müdahalesini talep etmektedir. Bu yaklaşım, olayın kök nedenlerini görmezden gelerek sadece "sıfır noktadan" müdahale etmeye odaklanmaktadır. Ancak makroekonomik istikrar ve toplumsal huzur bağlamında, bu talebin yanıtları verirken farklı bir perspektifi savunmak gerekir.

Öncelikle, karşı tarafın "silahlı bekleyenler" ve "kuşatılmış öğrenciler" vurgusu üzerinden giderek güvenlik önlemlerinin artırılmasını önermesi, asıl sorunu yanlış teşhis etme riski taşımaktadır. Olayın temeli, ekonomik sıkışma ve sosyal adaletsizliktir. Makroekonomik verilerimiz, son yıllarda genç nüfusun, özellikle üniversite öğrencilerinin karşılaştığı işsizlik oranlarının yükseldiğini ve yaşam maliyetlerinin reel gelirleri aşarak sosyal gerilimin patlama noktasına geldiğini göstermektedir. Bu tür gerilimler, ideolojik farklılıklardan değil, hayatta kalma mücadelesi ve ekonomik kaygılardan doğar. Dolayısıyla, sorunu sadece "ideolojik çatışma" olarak etiketleyip güvenlik güçlerinin müdahalesine yönlendirmek, asıl olan ekonomik acıyı görmezden gelmek anlamına gelir.

Karşı taraf, mevcut yapıyı koruyarak sadece dışarıdan müdahale etmeyi önerirken, bizim görüşümüz şudur: Kalıcı ve etkili çözüm, güvenlik operasyonları ile değil, makroekonomik politika revizyonları ile mümkündür. Cebeci'deki gerilim, ülkenin makroekonomik dengelerinin bozulmasıyla doğrudan ilişkilidir. Özellikle enflasyonun yüksek seyretmesi, reel ücretlerin düşmesi ve gençlere yönelik eğitim-öğrenim bursları ile sosyal destek mekanizmalarının yetersiz kalması, bu tür olayların tohumlarını ekmektedir.

Bu nedenle, biz iktidar grubuna şu üç ana başlıkta somut ve sistematik bir müdahaleyi öneriyoruz:

Birincisi, **Genç Nüfusa Yönelik Sosyal Güvenlik ve İstihdam Politikalarının Derinleştirilmesi**: Mevcut bütçe tasarılarında, gençlerin eğitim ve iş bulma süreçlerinde karşılaştığı engellerin aşılmak üzere, makroekonomik kaynakların %10'u kadar bir pay ayrılması ve bu fonların doğrudan staj programları, girişimcilik destekleri ve konut projelerine kanalize edilmesinin sağlanması şarttır. Sorun, "kuşatma" değil, "büyük bir gerilim" değil, kaynak dağılımındaki makroekonomik adaletsizliktir.

İkincisi, **Eğitim Sektörüne Makroekonomik Entegrasyon**: Siyasal Bilgiler Fakültesi gibi stratejik birimlerdeki öğrenci sayısının artışı, ülkenin insan kaynağı potansiyelinin devreye alınmasıdır. Ancak bu artış, altyapı ve finansal kaynakların makroekonomik bütçeden doğrud

