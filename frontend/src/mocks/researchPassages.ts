import type { ResearchHit } from '../types/api';

/*
 * Mock modun tutanak bölümleri: ParlaMint-TR 5.0 (http://hdl.handle.net/11356/2004, CC BY 4.0).
 * Metinler, konuşmacılar ve partiler kayıttaki gibidir; hiçbiri uydurulmamıştır. 2026-12-13'te
 * gerçek arşivden (rag/app/api.py, bm25 modu, düzeltilmiş parti etiketleriyle) şu aramaların
 * sonuçları alındı: kapaktaki örnek sorular (taraf başına üç) ve oyun konularının ilk hazır araması
 * (taraf başına iki)
 * (backend/app/research/topics.py). Yalnızca ilk mock aramada yüklenir (mockApi.ts).
 */
export const RESEARCH_PASSAGES: ResearchHit[] = [
 {
  "speech_id": "tbmm-2021-12-17sit01spe0002",
  "speaker": "Milletvekili",
  "date": "2021-12-17",
  "excerpt": "Sayın Cumhurbaşkanımızın verdiği müjdeyle net asgari ücretin yüzde 50,4 artırılarak 4.253 liraya yükseltilmesinden, asgari ücretten gelir ve damga vergisinin kaldırılmasından ve işveren yükünün 450 lira azaltılmasından Milliyetçi Hareket Partisi ziyadesiyle memnun olmuştur.",
  "passage_id": "tbmm-2021-12-17sit01spe0002-c10",
  "speaker_name": "Mustafa Kalaycı",
  "party": "MHP",
  "side": "government",
  "topic": "macroeconomics",
  "passage": "Fiyat artışları nedeniyle sıkıntı çeken özellikle dar ve sabit gelirli vatandaşlarımızın gelirlerini artıracak, yüklerini azaltacak tedbirler alınmaktadır. Sayın Cumhurbaşkanımızın verdiği müjdeyle net asgari ücretin yüzde 50,4 artırılarak 4.253 liraya yükseltilmesinden, asgari ücretten gelir ve damga vergisinin kaldırılmasından ve işveren yükünün 450 lira azaltılmasından Milliyetçi Hareket Partisi ziyadesiyle memnun olmuştur. Partimizin yıllardır dile getirdiği asgari ücretle ilgili taahhüdü de yerine gelmiş olmaktadır. Asgari ücretin vergi dışı bırakılmasıyla tarihi bir reforma imza atılmış ve asgari ücrette yapılan tarihi artışla da hayat pahalılığından dolayı zor günler geçiren 10 milyonların duası alınmıştır. Asgari ücret artışı başta muhtar ödeneği, işsizlik maaşı olmak üzere, birçok kesimin gelirine de aynı oranda yansıyacaktır. Asgari ücretin vergi dışı bırakılması da tüm çalışanlara maaş artışı olarak yansıyacaktır. Söylenecek tek bir söz vardır: Allah razı olsun, devletimize zeval vermesin. Sayın Cumhurbaşkanımız, çiftçimize kuraklık desteği ödemesinin bu ay yapılacağı müjdesini vermiştir. Desteklerden kesilen 4 milyar liralık vergilerin iadesi ve tohum desteği ödemeleri de çiftçimizin hesaplarına hızla yatırılmalıdır. Çiftçimize mutlaka gübre temin edilmeli, gübre ve yem destekleri daha da artırılmalıdır. Çiftçimize doğrudan TİGEM'den tohum alabilme imkânı verilmelidir. Tarımsal kredi borçları uzun vadeli ve uygun şartlarda yapılandırılmalıdır. Kadın çiftçilerimiz, prim kolaylığı getirilmek suretiyle teşvik edilmelidir. Kırsal kalkınma desteklerinden tüm çiftçilerimizin yararlanabilmesi sağlanmalıdır. Çiftçimizin borsaya ürün tesliminde yapılan hamal kesintisi kaldırılmalıdır. Tarımsal sulamada kullanılan elektrik için mesken tarifesi uygulanmalıdır. Enflasyonla mücadeleye yönelik tedbirlerin alınmaya devam edileceğine; vatandaşlarımızın gelirlerinde artış sağlayacak, mali yüklerini azaltacak yeni kararlar alınacağına inanıyoruz. Sayın Cumhurbaşkanımızın ve bakanlarımızın da açıklamaları bu yöndedir. Türkiye büyüyen ve güçlenen bir ülkedir. Dönemsel sorunlar geçicidir.",
  "para_ids": [
   "tbmm-2021-12-17sit01spe0002par0034"
  ]
 },
 {
  "speech_id": "tbmm-2017-01-04sit03spe0157",
  "speaker": "Bakan",
  "date": "2017-01-04",
  "excerpt": "Bu kapsamda, asgari ücretle çalışanların yoğunlukta olduğu KOBİ'ler başta olmak üzere işletme sermayelerinin desteklenmesi için 2016 yılında uygulamasını başlattığımız ve kayıtlı istihdamın artırılmasına da önemli katkılar sağlamış olan asgari ücret desteğini 2017 yılında da devam ettirmek amacıyla bu tasarıda bir",
  "passage_id": "tbmm-2017-01-04sit03spe0157-c01",
  "speaker_name": "Naci Ağbal",
  "party": "AKP",
  "side": "government",
  "topic": "macroeconomics",
  "passage": "Sayın Başkanım, değerli milletvekilleri; girişimcilik, ekonomik büyüme ve kalkınmanın itici gücü yenilik ve özellikle inovasyonun çok önemli olduğunu da söylemem gerekir. Bu tasarıyla girişimciliğin desteklenmesi için çok önemli teşvikleri hayata geçiriyoruz. Bu kapsamda, asgari ücretle çalışanların yoğunlukta olduğu KOBİ'ler başta olmak üzere işletme sermayelerinin desteklenmesi için 2016 yılında uygulamasını başlattığımız ve kayıtlı istihdamın artırılmasına da önemli katkılar sağlamış olan asgari ücret desteğini 2017 yılında da devam ettirmek amacıyla bu tasarıda bir madde düzenlemesi huzurlarınıza getirmiş durumdayız. Ayrıca, özel sektör işverenlerimizi finansman yükü açısından daha da rahatlatmak amacıyla da asgari ücret desteğinden yararlanan işletmelerimize, işverenlerimize dönük olmak üzere sigorta primlerini de öteleyen bir düzenlemeyi hayata geçiriyoruz. Bu konuda biraz önce söz alan hatipler birtakım değerlendirmelerde bulundular. Bunu Komisyonda da yaptığımız açıklamalarda açıkça ifade ettik, bu konuyla ilgili gerekli bilgilendirmelerde de bulunduk. 2016 yılında asgari ücret desteği uygulamasını başlattığımız sistemde belirli bir gelir, belirli bir ücret düzeyinin altında ücret alan tüm çalışanlarımıza bu imkânı sağladık ve böylelikle ücret geliri 2.550 liranın altında olan yaklaşık 10 milyon çalışan asgari ücret desteğinden yararlandı. Şimdi, ilk defa, bu defa 2017 yılı Ocak, Şubat ve Mart aylarında ödenmesi gereken sigorta primine ilişkin de bir erteleme düzenlemesi getiriyoruz. Bu erteleme düzenlemesini yaparken de bir skala oluşturuyoruz. Bu skalayı da asgari ücret desteğinden yararlanan işletmelerimizde veya asgari ücret desteğinden yararlanan çalışanlarla sınırlı olarak yapıyoruz. Bunu, yani, Komisyonda da ifade ettik, bu düzenlemenin bütçe maliyetini de ifade ettik...\n\n…ve bunu da ben Maliye Bakanı olarak farklı ortamlarda, sistem olarak bu şekilde izah ediyorum.",
  "para_ids": [
   "tbmm-2017-01-04sit03spe0157par0288",
   "tbmm-2017-01-04sit03spe0157par0295"
  ]
 },
 {
  "speech_id": "tbmm-2019-01-17sit02spe0157",
  "speaker": "Milletvekili",
  "date": "2019-01-17",
  "excerpt": "Bu çerçevede, asgari ücret artışı dolayısıyla işverenlere gelen yükün hafifletilmesine yönelik asgari ücret desteği uygulamasının 2019 yılında da devam ettirilmesi düzenlenmektedir.",
  "passage_id": "tbmm-2019-01-17sit02spe0157-c00",
  "speaker_name": "Mustafa Kalaycı",
  "party": "MHP",
  "side": "government",
  "topic": "labor",
  "passage": "Sayın Başkan, değerli milletvekilleri; görüşülmekte olan 39 sıra sayılı Kanun Teklifi'nin tümü üzerine görüşlerimizi açıklamak üzere Milliyetçi Hareket Partisi Grubu adına söz aldım. Bu vesileyle hepinizi hürmetle selamlıyorum. Kanun teklifinde bazı vergi muafiyet ve istisnaları ile destekler konusunda milyonlarca vatandaşımızı ilgilendiren düzenlemeler yapılmaktadır. Bu çerçevede, asgari ücret artışı dolayısıyla işverenlere gelen yükün hafifletilmesine yönelik asgari ücret desteği uygulamasının 2019 yılında da devam ettirilmesi düzenlenmektedir. Buna göre, SGK'ye bildirilen sigortalılarla ilgili olarak ortalama sigortalı sayısı 500'ün altında olan iş yerleri için aylık 150 liralık, 500 ve üzerinde olan iş yerleri için aylık 101 liralık asgari ücret desteği tutarı hazinece karşılanacaktır. Ekonomimizin rekabet gücünün olumsuz etkilenmemesi, kayıt dışı istihdama ve işçi çıkarmalarına neden olunmaması bakımından asgari ücret artışından gelen maliyetin hafifletilmesi yaklaşımını Milliyetçi Hareket Partisi olarak önemsiyor ve destekliyoruz. Asgari ücretin işverene toplam maliyetinde yüzde 26,1 oranında, 621 lira 50 kuruş artış söz konusudur. Asgari ücretin net tutarı 2.020 lira olmasına karşın işverene maliyeti 3.006 liradır. Asgari ücret üzerinden yapılan vergi ve prim kesintileri çalışanların net ücretini azaltırken işverenlerin de maliyetini artırmakta ve kayıt dışı istihdama zemin hazırlamaktadır. Asgari ücret ile kayıt dışı istihdam ilişkisinin niteliği, asgari ücretin yüksek olmasından değil kesintilerin fazlalığı nedeniyledir. Yalnızca çalışanların ihtiyaçları dikkate alınarak belirlenmiş asgari ücretin vergilendirilmesi, sosyal devlet anlayışıyla bağdaşmamaktadır. Bu nedenle, asgari ücretin vergi yükünün kaldırılması, ekonomik ve sosyal bir mecburiyettir. İşverenlere gelen yükün yanı sıra, BAĞ-KUR primleri ve genel sağlık sigortası primleri ile idari para cezaları başta olmak üzere asgari ücrete endeksli birçok konuda da önemli artışlar olmuştur.",
  "para_ids": [
   "tbmm-2019-01-17sit02spe0157par0220"
  ]
 },
 {
  "speech_id": "tbmm-2016-08-02sit04spe0095",
  "speaker": "Milletvekili",
  "date": "2016-08-02",
  "excerpt": "Sayın Maliye Bakanı, rantçılar hamuduyla götürürken bir şey yapmayıp da asgari ücretliden 70 lira asgari ücretten 70 lira daha vergi kesmekten dolayı hiç mi vicdanınız sızlamayacak?\n\nBu haksızlık hemen düzeltilmeli, asgari ücret tümüyle vergi dışı bırakılmalı, çalışanların vergi yükü mutlaka hafifletilmelidir.",
  "passage_id": "tbmm-2016-08-02sit04spe0095-c05",
  "speaker_name": "Mustafa Kalaycı",
  "party": "MHP",
  "side": "opposition",
  "topic": "macroeconomics",
  "passage": "Hani AKP'nin vaadi vardı, rant gelirlerine vergi koyacaktı. 64'üncü Hükûmet Eylem Planı'nda \"İmar planı değişiklikleri sonucunda ortaya çıkan değer artışından kamunun pay alması sağlanacak.\" denilerek 21 Mart tarihi verilmişti. Ne oldu? Tabii, yapılmadı, yapmazlar da. Zira o alan, AKP'nin koruma alanıdır, kendi mahallesidir. Rant işlerinin göbeğinde kimlerin olduğunu, imar düzenlemeleriyle kimlerin vurgun vurduğunu herkes biliyor, tabii, Hükûmet de biliyor. Sayın Maliye Bakanı, rantçılar hamuduyla götürürken bir şey yapmayıp da asgari ücretliden 70 lira asgari ücretten 70 lira daha vergi kesmekten dolayı hiç mi vicdanınız sızlamayacak?\n\nBu haksızlık hemen düzeltilmeli, asgari ücret tümüyle vergi dışı bırakılmalı, çalışanların vergi yükü mutlaka hafifletilmelidir. Değerli milletvekilleri, esnafımız ve çiftçimiz de ağır vergi ve prim yükü altında ezilmektedir. Bu yıl esnafın ödeyeceği aylık sigorta primi yüzde 29, çiftçinin aylık sigorta primi ise yüzde 35 oranında artırılmıştır. AKP, prim yükünün hafifletilmesi için işverenlere sağladığı 100 liralık prim desteğini esnafımıza ve çiftçimize vermemiştir. Mevcut primlerini ödeyemeyen esnaf ve çiftçiler, sağlık hizmeti alamaz hâle düştüğü için 29 Eylül 2015 tarihli Bakanlar Kurulu kararıyla 2015 yılı sonuna kadar kamu sağlık hizmetlerinden ücretsiz yararlanmaları sağlanmış, 14 Aralık 2015 ve 21 Haziran 2016 tarihli Bakanlar Kurulu kararlarıyla da bu süreler altışar ay uzatılmıştır. Bu Bakanlar Kurulu kararları esnafımızın ve çiftçimizin ne hâllere düşürüldüğünü açık bir şekilde göstermektedir. Esnaf ve çiftçilerin vergi ve prim yükü hafifletilmeli, 100 liralık prim desteği, esnaf ve çiftçilere de verilmelidir. Ayrıca primlerini düzenli olarak ödeyen çiftçi ve esnaf da işverenlere sağlanan 5 puanlık prim indiriminden yararlandırılmalıdır.",
  "para_ids": [
   "tbmm-2016-08-02sit04spe0095par0082",
   "tbmm-2016-08-02sit04spe0095par0085"
  ]
 },
 {
  "speech_id": "tbmm-2019-01-17sit03spe0265",
  "speaker": "Milletvekili",
  "date": "2019-01-17",
  "excerpt": "Bir tanesi bunu gösteriyor. İkincisi de asgari ücretle sınırlandırılmış bu yasada satışlar. Asgari ücretten de vergi alınmasının ne kadar saçma olduğunu gösteriyor aynı zamanda çünkü burada asgari ücretle, yılda kazanılan brüt asgari ücretle bir sınırlandırılma getirilmiş.",
  "passage_id": "tbmm-2019-01-17sit03spe0265-c01",
  "speaker_name": "Serpil Kemalbay Pekgözegü",
  "party": "HDP",
  "side": "opposition",
  "topic": "civil_rights",
  "passage": "Kadınları eve hapseden bir zihniyetin, kadınlara, cinsiyet ayrımcı bakış açısıyla, sadece aileyi, ev işlerini uygun gören bir bakış açısıyla yapılmış bir gerekçe, \"hanımefendi\" zihniyetiyle yapılmış, kadınlara \"kadın\" diyemeyenlerin zihniyetiyle yapılmış. O nedenle, öncelikle buradaki cinsiyetçi dile ben de itiraz etmek istiyorum. Kadınlar ev içindeki emekleriyle hep tarif ediliyorlar, biz buna itiraz ediyoruz. Bakın, partinizin Ulusal İstihdam Stratejisi'nde sürekli olarak kadın istihdamını artırmayı hedeflediniz ama sınıfta kaldınız. On altı yıldır kadın istihdamını artıramıyorsunuz. Evdeki mantı, börek, erişte, tarhana, örgü, çarşaf vesaire gibi işleri tekrar getirdiniz, kadınların önüne koydunuz. Bu, kadınların istihdamına yönelik ve kadınların güçlendirilmesine yönelik bir politika değildir. Evet, evde yapılan bu küçük üretim desteklenmelidir. O nedenle, internetten yapılan satışlara konulan sınır zaten çok düşüktür, bu daha yüksek tanımlanmalıdır ve kadınların ya da evde üretim yapan herkesin bu üretimini dışarıda satmasının yolu açılmalıdır, desteklenmelidir, daha çok desteklenmelidir. Fakat kadınların istihdama katılımını artırdık veya kadınlara bir katkı yaptık diye düşünmeyin. Zaten bu yasanın iki şeyi itiraf ettiğini söyleyebilirim. Bir tanesi, ev içi emeğin değer ürettiğini gösteriyor yani evde görünmeyen emek, demek ki dışarıda satıldığı zaman bir karşılığı varmış yani ev içi görülmeliymiş. Bir tanesi bunu gösteriyor. İkincisi de asgari ücretle sınırlandırılmış bu yasada satışlar. Asgari ücretten de vergi alınmasının ne kadar saçma olduğunu gösteriyor aynı zamanda çünkü burada asgari ücretle, yılda kazanılan brüt asgari ücretle bir sınırlandırılma getirilmiş.\n\nAsgarin ücretin de düşük olduğunun ve geçinmek için açlık sınırının da altında olan bu rakamın yeterli olmadığının bir başka göstergesi olmuş durumda. Dolayısıyla ev içi emek değerlidir. Ev içi emeğin değeri tanınmalıdır. Ev kadınlarına sigorta ve sosyal güvence getirilmelidir ve evde yapılan üretimler desteklenirken asıl olarak kadınların istihdamı desteklenmelidir, kadınlar iyi işlere kazandırılmalıdır. Bunun için yatırımlar yapılmalıdır, bunun için destekler yapılmalıdır. Eşit işe eşit ücret, eş değer işe eşit ücret sağlanarak kadınların ücretlerinin ayrımcılığa uğraması engellenmelidir. Yine, Flormar direnişindeki kadınlarda olduğu gibi kadınların çalışma hayatında sendikalı ve güvenceli bir şekilde çalışmasının önü açılmalıdır. Bütün bunları yaptığımız zaman ancak kadınları desteklemiş oluruz diyorum. Teşekkür ediyorum.",
  "para_ids": [
   "tbmm-2019-01-17sit03spe0265par0465",
   "tbmm-2019-01-17sit03spe0265par0473"
  ]
 },
 {
  "speech_id": "tbmm-2013-01-08sit01spe0045",
  "speaker": "Milletvekili",
  "date": "2013-01-08",
  "excerpt": "Anayasa Uzlaşma Komisyonunda asgari ücretten vergi alınmamasının kabul edildiği açıklanmıştır. Gerekli kanun teklifini Milliyetçi Hareket Partisi olarak buraya taşıdık. Eğer tüm partiler samimilerse, asgari ücretlileri sevindirecek bu teklife destek verirler. \"Hodri meydan\" diyorum.",
  "passage_id": "tbmm-2013-01-08sit01spe0045-c01",
  "speaker_name": "Mustafa Kalaycı",
  "party": "MHP",
  "side": "opposition",
  "topic": "labor",
  "passage": "Mevcut asgari ücret, gıda harcamasını bile karşılamamaktadır. Bugünkü asgari ücret sefalet ücretidir. Karın tokluğuna çalışan bir kişinin maliyeti bile bu asgari ücretten fazla olur. Zaten AKP zihniyeti her alanda taşeronlaşmayı yaygınlaştırarak bir sömürü düzeni kurmuş ve asgari ücretlileri çağdaş köleler olarak görmektedir. Değerli milletvekilleri, asgari ücretli geçinemiyor, taşeron işçileri geçinemiyor. Bu parayla nasıl geçinsinler ki! Yine \"Enflasyona ezdirmedik.\" masalını okumayın. Hani, Türkiye zenginleşmişti? Nerede kişi başına 10 bin dolar millî gelir? Millî gelirden payını alamayan işçiler size haklarını helal etmiyor. Asgari ücretliler, taşeron işçileri, şiddetli geçim sıkıntısı nedeniyle borç batağına girmiştir. Merkez Bankası raporlarına göre tüketici kredisi borcu bulunanların yüzde 53'ü ücretli çalışanlardır. Yine tüketici kredisi borcu bulunanların yüzde 39'unu 1.000 lira ve altında geliri bulunanlar oluşturmaktadır. AKP Hükûmetinin asgari ücretlileri, işçileri nasıl borçlu hâle getirdiğini, nasıl süründürdüğünü bu resmî rakamlar ortaya koymaktadır. Asgari ücret, çalışanlara ailesiyle birlikte insanlık onuruna uygun bir yaşayış sağlayabilecek düzeyde olmalıdır. Asgari ücret, işçinin emeğinin karşılığı olmalıdır. Asgari ücretten vergi alınmamalıdır. Asgari ücret mutlaka açlık sınırının üzerinde olmalıdır. Anayasa Uzlaşma Komisyonunda asgari ücretten vergi alınmamasının kabul edildiği açıklanmıştır. Gerekli kanun teklifini Milliyetçi Hareket Partisi olarak buraya taşıdık. Eğer tüm partiler samimilerse, asgari ücretlileri sevindirecek bu teklife destek verirler. \"Hodri meydan\" diyorum. Bu kanun teklifiyle, asgari ücretliden vergi alınmaması ve bütün çalışanların ücret gelirlerinin asgari ücret kadar kısmının vergi dışı bırakılması sağlanmaktadır. Böylelikle, net asgari ücret yaklaşık yüzde 7 düzeyinde artırılmaktadır, işverene maliyetinde de bir değişiklik olmamaktadır. Desteklerinizi bekliyor, teşekkür ediyorum.",
  "para_ids": [
   "tbmm-2013-01-08sit01spe0045par0401"
  ]
 },
 {
  "speech_id": "tbmm-2021-03-23sit01spe0068",
  "speaker": "Milletvekili",
  "date": "2021-03-23",
  "excerpt": "…İstanbul Sözleşmesi'nin 80'inci maddesindeki fesih hükmüne de istinaden milletimizin talepleri doğrultusunda bu sözleşmeden çekilme iradesini göstermiştir.\n\nMilletimiz medyunuşükran olduğunu Cumhurbaşkanımıza ifade etmektedir.\n\nBundan da herkesin emin olması lazım.",
  "passage_id": "tbmm-2021-03-23sit01spe0068-c01",
  "speaker_name": "Muhammet Emin Akbaşoğlu",
  "party": "AKP",
  "side": "government",
  "topic": "civil_rights",
  "passage": "İstanbul Sözleşmesi'yle ilgili şunu ifade etmek isterim ki: Evet, 2011 yılında bu sözleşme imzalanmış ancak on yıla yakın uygulamalar neticesinde görülmüştür ki birtakım marjinal grupların kendilerini meşrulaştırmaya ilişkin, bu sözleşmenin arkasına gizlenildiği bir zemin oluşmuştur.\n\nİstanbul Sözleşmesi dünyadaki uygulamalarıyla birlikte ele alındığında aileyi dağıtmaya ve ortadan kaldırmaya dönük sonuçları görülmüştür.\n\nSözleşmenin arkasına gizlenerek her türlü sapkınlığı meşrulaştırmaya, ahlaksızlığı meşrulaştırmaya…\n\n…kadını, erkeği, çocuğu, genciyle birlikte toplumların inanç, örf âdet ve geleneklerini, toplumsal değerlerini tamamen yozlaştırmaya ve ortadan kaldırmaya dönük; ayrıca, gelecek nesillerimiz…\n\n…dâhil olmak üzere zarar verici sonuçlarının net bir şekilde ortaya çıkması nedeniyle toplumsal talep ve değerlendirmeler neticesinde İstanbul Sözleşmesi'nin 80'inci maddesinde yer alan \"Taraflardan herhangi biri, Avrupa Konseyi Genel Sekreterine yapacağı bir bildirimle, herhangi bir zaman bu Sözleşmeyi feshedebilir.\" hükmüne istinaden Sayın Cumhurbaşkanımız iç hukuk ve uluslararası hukuk kuralları çerçevesinde…\n\n…İstanbul Sözleşmesi'nin 80'inci maddesindeki fesih hükmüne de istinaden milletimizin talepleri doğrultusunda bu sözleşmeden çekilme iradesini göstermiştir.\n\nMilletimiz medyunuşükran olduğunu Cumhurbaşkanımıza ifade etmektedir.\n\nBundan da herkesin emin olması lazım.\n\nSon olarak, bizim toplumumuz aileerkil bir toplumdur. Başta kadınlarımız olmak üzere kadını, erkeği, çocuğu, genci, yaşlısıyla bütün ailelerimizin, bütün milletimizin hak ve hukukunu titizlikle gözetecek; mutlu, huzurlu, özgür, güvenli ve müreffeh bir birey, aile ve toplum için samimiyetle çalışmaya devam edeceğiz.",
  "para_ids": [
   "tbmm-2021-03-23sit01spe0068par0298",
   "tbmm-2021-03-23sit01spe0068par0301",
   "tbmm-2021-03-23sit01spe0068par0304",
   "tbmm-2021-03-23sit01spe0068par0307",
   "tbmm-2021-03-23sit01spe0068par0310",
   "tbmm-2021-03-23sit01spe0068par0314",
   "tbmm-2021-03-23sit01spe0068par0317",
   "tbmm-2021-03-23sit01spe0068par0320",
   "tbmm-2021-03-23sit01spe0068par0324"
  ]
 },
 {
  "speech_id": "tbmm-2019-12-03sit02spe0226",
  "speaker": "Milletvekili",
  "date": "2019-12-03",
  "excerpt": "Özellikle, belediyelerde çalışan sözleşmeli personele belediye başkanı veya siyasi parti değiştiği için şu anda tebligatlar çekilmektedir ve 31 Aralık 2019 tarihine kadar yasal bir düzenleme yapılmazsa binlerce insan işsiz kalacaktır. Bu konuda ben herkesten duyarlılık bekliyorum.",
  "passage_id": "tbmm-2019-12-03sit02spe0226-c00",
  "speaker_name": "Baki Şimşek",
  "party": "MHP",
  "side": "government",
  "topic": "labor",
  "passage": "Teşekkür ediyorum Sayın Başkan. Sayın Başkan, kamuda çalışan sözleşmeli personel kadro beklemektedir. Özellikle, belediyelerde çalışan sözleşmeli personele belediye başkanı veya siyasi parti değiştiği için şu anda tebligatlar çekilmektedir ve 31 Aralık 2019 tarihine kadar yasal bir düzenleme yapılmazsa binlerce insan işsiz kalacaktır. Bu konuda ben herkesten duyarlılık bekliyorum. Tabii, su zammıyla ilgili her yerde her şey konuşuluyor. Dört ay önce suya indirim yapılan Mersin Büyükşehir Belediyesinde de bu defa suya yeniden zam yapıldı. Yani su zammı aynı İstanbul gibi Mersin'de de gerçekleşti; önce indirim, sonra bindirim. İndirilen su fiyatları billboardlara asıldı, biz şu anda yapılan yeni zamların da billboardlara asılmasını bekliyoruz. Teşekkür ediyor, saygılar sunuyorum.",
  "para_ids": [
   "tbmm-2019-12-03sit02spe0226par0354"
  ]
 },
 {
  "speech_id": "tbmm-2014-05-05sit04spe0199",
  "speaker": "Milletvekili",
  "date": "2014-05-05",
  "excerpt": "Bu da İstanbul Cumhuriyet Başsavcılığı tarafından Meclis Başkanlığına gönderilen fezlekelerdir, daha doğrusu fezlekelerin kamuoyuna yansıyan bölümleridir ki tamamı yansımıştır.\n\nDolayısıyla, orada irtibat bellidir, her şey bellidir, olay çok açık bir şekilde ortadadır.",
  "passage_id": "tbmm-2014-05-05sit04spe0199-c00",
  "speaker_name": "Nurettin Canikli",
  "party": "AKP",
  "side": "government",
  "topic": null,
  "passage": "Sayın Başkanım, olay çok nettir.\n\nSoruşturma komisyonlarının kurulmasına ilişkin olarak AK PARTİ'li milletvekili arkadaşlarımız tarafından verilen önergenin dayanağı o önergede açık olarak belirtilmiştir. Bu da İstanbul Cumhuriyet Başsavcılığı tarafından Meclis Başkanlığına gönderilen fezlekelerdir, daha doğrusu fezlekelerin kamuoyuna yansıyan bölümleridir ki tamamı yansımıştır.\n\nDolayısıyla, orada irtibat bellidir, her şey bellidir, olay çok açık bir şekilde ortadadır. Sayın Vural'ın söylediği gibi bir durum kesinlikle söz konusu değildir, olması da mümkün değildir. Siyaseten söylenmiş bir ifadedir ve geriye alınmasını talep ediyorum Sayın Başkanım. Böyle bir şey olamaz, böyle bir durum söz konusu değildir. Bakın, gerekçeleri, biraz önce bu tartışmayla ilgili gerekçeleri açık olarak orada ifade ettik.\n\nNeden verildiğini, neden geriye çekilmeyeceğini, çekilmemesi gerektiğini, hepsini ifade ettik.\n\nDolayısıyla, bütün bunlar ortadayken böyle birtakım iddialarda bulunmak, hiçbir yerde açıkça yokken, yer almamışken -ne fezlekelerde ne kamuoyuna yansıyan iddialarda- bunu böyle söylemek, sadece bir haksızlık, yanlışlıktır Sayın Başkanım.",
  "para_ids": [
   "tbmm-2014-05-05sit04spe0199par0161",
   "tbmm-2014-05-05sit04spe0199par0163",
   "tbmm-2014-05-05sit04spe0199par0165",
   "tbmm-2014-05-05sit04spe0199par0167",
   "tbmm-2014-05-05sit04spe0199par0169"
  ]
 },
 {
  "speech_id": "tbmm-2021-03-23sit01spe0028",
  "speaker": "Milletvekili",
  "date": "2021-03-23",
  "excerpt": "İstanbul Sözleşmesi'nden çekilmek demek, millî egemenliğin temsil edildiği Meclisi yok saymak demektir; İstanbul Sözleşmesi'nden çekilmek demek, 42 milyon kadını şiddete karşı savunmasız bırakmak demektir; İstanbul Sözleşmesi'nden çekilmek demek, kız çocuklarının yaşam hakkının yok sayıldığı cahiliye dönemi anlayışına",
  "passage_id": "tbmm-2021-03-23sit01spe0028-c00",
  "speaker_name": "Nurhayat Altaca Kayışoğlu",
  "party": "CHP",
  "side": "opposition",
  "topic": "civil_rights",
  "passage": "İstanbul Sözleşmesi'nden çekilmek demek, millî egemenliğin temsil edildiği Meclisi yok saymak demektir; İstanbul Sözleşmesi'nden çekilmek demek, 42 milyon kadını şiddete karşı savunmasız bırakmak demektir; İstanbul Sözleşmesi'nden çekilmek demek, kız çocuklarının yaşam hakkının yok sayıldığı cahiliye dönemi anlayışına dönmek demektir; İstanbul Sözleşmesi'nden çekilmek demek, kadın katillerini cesaretlendirmek demektir; İstanbul Sözleşmesinden çekilmek demek, aileyi korumak değil, tam tersine, aileyi yok etmek demektir; İstanbul Sözleşmesi'nden çekilmek demek, kadınların yaşam hakkını yok saymak demektir ve kadınlar bu haklarından asla vazgeçmeyecektir.",
  "para_ids": [
   "tbmm-2021-03-23sit01spe0028par0128"
  ]
 },
 {
  "speech_id": "tbmm-2020-07-16sit05spe0354",
  "speaker": "Milletvekili",
  "date": "2020-07-16",
  "excerpt": "Ebru ve Aytaç arkadaşımız yaşasın, bir ölümü daha kaldıracak durumda değiliz zira. Diğer bir meselemiz İstanbul Sözleşmesi, yine çok gündem olmaya başladı sürekli tartışılıyor, kaldırılması, imzanın çekilmesi vesaire gibi tartışmalar yapılıyor. Ya, buradan gerçekten sormak istiyorum.",
  "passage_id": "tbmm-2020-07-16sit05spe0354-c04",
  "speaker_name": "Züleyha Gülüm",
  "party": "HDP",
  "side": "opposition",
  "topic": "government_operations",
  "passage": "Ebru ve Aytaç arkadaşımız yaşasın, bir ölümü daha kaldıracak durumda değiliz zira. Diğer bir meselemiz İstanbul Sözleşmesi, yine çok gündem olmaya başladı sürekli tartışılıyor, kaldırılması, imzanın çekilmesi vesaire gibi tartışmalar yapılıyor. Ya, buradan gerçekten sormak istiyorum. İstanbul Sözleşmesi'nin koruduğu haklardan neden vazgeçilmek isteniyor? Kadına yönelik aile içi şiddet, cinsel istismar, tecavüz, zorla erken evlendirme, namus cinayetleri, kadına yönelik her türlü şiddetin önlenmesi, çocukların korunması meselesini düzenleyen bir İstanbul Sözleşmesi'nden imzayı neden geri çekmek istersiniz? Kadınların korunmasından yana değil misiniz? Kadınların şiddete uğramasından yana mısınız? Kutsal aile dediğiniz mekânlarda kadınlar öldürülüyorsa, kadınlar şiddete maruz kalıyorsa, kadınlar ve çocuklar tecavüze maruz kalıyorsa, aman ailemiz korunsun ama kadınların başına, çocukların başına ne gelirse gelsin mi diyorsunuz? Herhâlde bunları diyorsunuz ki İstanbul Sözleşmesi'ndeki imzayı geri çekmeye, kaldırmaya çalışıyorsunuz. Gerçekten anlaşılabilir bir şey değil. Yarattığınız algı da gerçeklere dayanmıyor. Kesinlikle bu Sözleşme'den kadınlar vazgeçilmesinden yana değiller. Zaten kadınları korumadığınız bir sistem var, zaten erkek yargı var ve İstanbul Sözleşmesi kadınlar açısından gerçekten büyük dayanak. Bu dayanağı kaldırdığınızda kadınlar daha fazla şiddetle baş başa kalacaklar, tecavüze, tacize uğramaya devam edecekler, erken evlendirmeye, namus cinayetlerine kurban gidecekler. Siz bunları mı istiyorsunuz gerçekten? Lafı geldiğinde en büyük kadın hakları savunucusu siz olurken, nasıl oluyor da kadınların kazanımları olan, kadınların yıllarca mücadele ederek kazandığı böyle bir sözleşmeden geri çekilmeyi düşünebiliyorsunuz, bunu tartışabiliyorsunuz? Kusura bakmayın, makbul kadınlarınız da, şiddete boyun eğen kadınlar da olmayacağız, aile içerisinde cinayete kurban gitmeye de sessiz kalmayacağız. Kadınlar bunun için sokaklardalar, İstanbul Sözleşmesi'ni savunmak için sokaklarda, meydanlardalar. Kadın intiharları çok ciddi oranda artmış durumda.",
  "para_ids": [
   "tbmm-2020-07-16sit05spe0354par0123"
  ]
 },
 {
  "speech_id": "tbmm-2022-03-08sit03spe0153",
  "speaker": "Milletvekili",
  "date": "2022-03-08",
  "excerpt": "Bu Komisyon aynı zamanda bu utancın örtülmesi, İstanbul Sözleşmesi'nden hukuksuz çekilme kararının tartışılmasının önünü kesmek ve şiddetle mücadelede toplumu yatıştırmak için perde işlevi görmüştür.",
  "passage_id": "tbmm-2022-03-08sit03spe0153-c00",
  "speaker_name": "Suzan Şahin",
  "party": "CHP",
  "side": "opposition",
  "topic": "civil_rights",
  "passage": "Nisan 2021 tarihinde çalışmalarına başlayan Kadına Yönelik Şiddetin Sebeplerinin Araştırılması Komisyonu kadına yönelik şiddetin ve kadın cinayetlerinin her geçen gün daha da arttığı bir ortamda kuruldu. Tüm partilerin ortak iradesi olarak kurulan bu Araştırma Komisyonunda, ilk başta uygulamada var olan eksikliklerin giderilmesi konusunda ortak bir akıl oluşturulabileceği inancıyla, bizler de yer aldık. Ancak süreç bir kez daha bizlere gösterdi ki tavsiye kararlar üretilmesinden daha derin ve acil olan kadına yönelik şiddetle mücadele konusunda bir ortak akıl arayışı yok. 23 Haziran 2021 tarihinde Cumhuriyet Halk Partisi olarak ortak akıl arayışının ve sorunun çözümüne yönelik kararlı bir iradenin olmadığını ve Komisyonun bu çalışma şekliyle çözüme uzak olduğunu ifade ederek çekilme kararı aldık. Çekilme kararımızın ardından, diğer muhalefet partileri de benzer gerekçelerle Komisyondan çekildi. Komisyon çalışmaları sadece AKP ve MHP üyelerinin kaldığı bir ortamda sürdürüldü. Elinizde tuttuğunuz bu rapor da muhalefetin önerilerinin ve görüşlerinin yer almadığı bir şekilde oluşturuldu ve dün bizlere gönderildi, bu dahi samimiyetsizliktir. Kaldı ki bu Komisyon, İstanbul Sözleşmesi'nden hukuksuz bir şekilde çekilme kararının alındığı bir süreçte çalışmalarına başladı. Bu Komisyon aynı zamanda bu utancın örtülmesi, İstanbul Sözleşmesi'nden hukuksuz çekilme kararının tartışılmasının önünü kesmek ve şiddetle mücadelede toplumu yatıştırmak için perde işlevi görmüştür. İstanbul Sözleşmesi'nden çekilme kararının geri alınması yönünde bir irade koyması gereken bu Komisyon, kadınların sorunlarını da geçiştirerek, Komisyon üyelerini konuşturmayarak, davet edilen STK'leri görmezden gelerek daha en baştan kendi amacını sakatlamıştır. Raporda İstanbul Sözleşmesi'nden çekilme kararını meşrulaştırmak isteyen ifadelerin kullanılması, kadına yönelik şiddetin çözümünden ne kadar uzak olunduğunun en net göstergesidir.",
  "para_ids": [
   "tbmm-2022-03-08sit03spe0153par0180"
  ]
 },
 {
  "speech_id": "tbmm-2019-12-17sit02spe0359",
  "speaker": "Milletvekili",
  "date": "2019-12-17",
  "excerpt": "Şimdi, Kanal İstanbul Projesi üzerine uzun bir konuşma yapıldı sayın hatip tarafından. Bu projeye dair itirazlarınız –bu, çok daha uzunca konuşacağımız bir mevzu- bu konuya dair bütün itirazlar muhakkak ki ciddiye alınacaktır.",
  "passage_id": "tbmm-2019-12-17sit02spe0359-c00",
  "speaker_name": "Özlem Zengin",
  "party": "AKP",
  "side": "government",
  "topic": "international_affairs",
  "passage": "Sayın Başkan, çok değerli milletvekilleri; İYİ PARTİ milletvekillerine sunumları için, konuşmaları için önce teşekkür ediyorum. Tabii, pek çok eleştiri var bizlere, onları çok öne çıkan birkaç başlık üzerinden kısaca değerlendirmek istiyorum. Şimdi, Kanal İstanbul Projesi üzerine uzun bir konuşma yapıldı sayın hatip tarafından. Bu projeye dair itirazlarınız –bu, çok daha uzunca konuşacağımız bir mevzu- bu konuya dair bütün itirazlar muhakkak ki ciddiye alınacaktır. Bu itiraz etme meselesini önemsiyorum fakat bu itiraz meselesine yaklaşımda şöyle bir sorun var: Şimdi \"İsmine Kanal İstanbul değil de soygun İstanbul denilmeli.\" diyorsunuz. Yani bu kadar yıldır bu ülkeyi yöneten insanlara, hiç iyi bir şey yapmamış gibi bir muamele yapmayı çok haksızca buluyorum. Yani \"Yapılan her iş soygun, yapılan her işte muhakkak bir üçkâğıt var…\" Böyle bir yaklaşım içerisinde olamayız yani. Bu kadar itimatsızlık içerisindeysek bize niçin konuşuyorsunuz? Yani kelimelerin, muhataplarında bir anlamı olması için hiç olmazsa bir zerre -son hatibe teşekkür ediyorum en azından en son, İSAM'la alakalı iki güzel cümle duyma imkânımız oldu- yapılan işlerle ilgili olarak en ufak bir iyilik varsa biraz ondan da bahsetmek lazım. Yani \"Bizler mükemmeliz, en temiz biziz; sizler hırsızsınız, soyguncusunuz.\" diyorsanız, kusura bakmayın yani bu sözcükleri bizim kabul etmemiz mümkün değil. Bizim Türkiye'yle alakalı düşündüğümüz bütün projeler memleketin faydasınadır. Buna sizin itirazınız varsa o da başımızın üstündedir. Daha iyisini anlatıyorsunuzdur, daha faydalısını söylüyorsunuzdur ama bununla alakalı söylediğiniz şeylerde bence bu üslupla yapmamak lazım.",
  "para_ids": [
   "tbmm-2019-12-17sit02spe0359par0609"
  ]
 },
 {
  "speech_id": "tbmm-2021-12-12sit06spe0370",
  "speaker": "Bakan",
  "date": "2021-12-12",
  "excerpt": "Kanal İstanbul kapsamındaki ilk ulaşım köprüsü olan Sazlıdere Köprüsü'nün temelini atarak projemize başladık. Halkalı-Kapıkule hızlı tren hattı inşaatı kapsamında Halkalı-Ispartakule demir yolu hattımızı da Kanal İstanbul'un altından geçecek şekilde tünel olarak projelendirdik ve çalışmalara başladık.",
  "passage_id": "tbmm-2021-12-12sit06spe0370-c03",
  "speaker_name": "Adil Karaismailoğlu",
  "party": "AKP",
  "side": "government",
  "topic": "transportation",
  "passage": "Dünya deniz taşımacılığına yeni soluk getirecek, Türkiye'nin denizlerdeki lojistik hakimiyetini artıracak Kanal İstanbul'la ulaşım sektörü ve denizcilik alanında yeni bir çağın kapısını aralıyoruz.\n\nDünyadaki ticaret hacmi ve bölge ülkelerdeki gelişmeler dikkate alındığında, Boğaz'dan geçen gemi sayısının 2035 yılında 52 bine, 2050'li yıllarda ise 78 bine ulaşacağı öngörülmektedir.\n\nBekleme süresi gemi trafiğine, hava şartlarına, yaşanacak bir kazaya, arızaya bağlı olarak üç-dört günü veya haftayı bulmaktadır.\n\nBu nedenle, İstanbul Boğazı'na alternatif bir su yolunun planlaması zorunlu hâle gelmiştir. Kanal İstanbul kapsamındaki ilk ulaşım köprüsü olan Sazlıdere Köprüsü'nün temelini atarak projemize başladık. Halkalı-Kapıkule hızlı tren hattı inşaatı kapsamında Halkalı-Ispartakule demir yolu hattımızı da Kanal İstanbul'un altından geçecek şekilde tünel olarak projelendirdik ve çalışmalara başladık.\n\nHava ulaşım politikaları ve faaliyetleriyle dünyada en hızlı gelişim gösteren ülkelerden biri hâline geldik; havalimanımızı 56'ya çıkardık, yakında 61'e çıkarıyoruz.\n\nTamamlanan tüm projelerimizin yüzde 20'sini kamu-özel iş birliği modeli çerçevesinde hayata geçirdik. Özel sektörün dinamizmini de işin içine katarak toplam 280 milyar TL'lik kamu-özel iş birliği projesini başlattık, söz konusu yatırımların yüzde 87'sini tamamladık. Projelerimizi, fizibilite raporları dışında, harcama getirisi analizi yöntemi çerçevesinde değerlendirerek hangi yöntemle yapılması gerektiğine karar veriyoruz. Şimdi sizlerle başarıyla yaptığımız bazı köy projelerini paylaşacağım.\n\nAvrasya Tüneli, İstanbul'un iki yakasını denizin altından bir birine bağlayan, Kazlıçeşme ile Göztepe arasındaki 15 kilometrelik, güneyden alternatif bir hat. Avrasya Tüneli'ni açılışından bu yana 73,5 milyon araç kullandı, 120 milyon saat zaman tasarrufu, 160 bin ton yakıt tasarrufu, 69 bin ton emisyon azalımı, 1,3 milyar araç kilometre azalımı sağlandı.",
  "para_ids": [
   "tbmm-2021-12-12sit06spe0370par0127",
   "tbmm-2021-12-12sit06spe0370par0131",
   "tbmm-2021-12-12sit06spe0370par0133",
   "tbmm-2021-12-12sit06spe0370par0135",
   "tbmm-2021-12-12sit06spe0370par0137",
   "tbmm-2021-12-12sit06spe0370par0142",
   "tbmm-2021-12-12sit06spe0370par0146"
  ]
 },
 {
  "speech_id": "tbmm-2020-02-18sit02spe0223",
  "speaker": "Milletvekili",
  "date": "2020-02-18",
  "excerpt": "Bu konuyla alakalı Sayın Albayrak, bir açıklama da yaptı. Yani yıllar önce babasının oradan aldığı bir yer vardı, 2012'de bu yerin yanında bir yer alındığı ve bu Kanal İstanbul Projesi 2011'de açıklandığı için bir spekülasyon yapıldı. Bununla alakalı kamuoyuna da açıklama yapıldı.",
  "passage_id": "tbmm-2020-02-18sit02spe0223-c00",
  "speaker_name": "Mehmet Muş",
  "party": "AKP",
  "side": "government",
  "topic": null,
  "passage": "Sayın Başkan, değerli milletvekilleri; bu konuşmaları dikkatle takip ediyoruz. Az önce İYİ PARTİ Milletvekili Sayın İsmail Tatlıoğlu, kanun teklifiyle alakalı çeşitli eleştiriler ortaya koydu, koyabilir; yaklaşımına, finansal meseleye bakışına, buna bir itirazımız yok yani kendi görüşleridir fakat konuşmasının bir kısmında, Hazine ve Maliye Bakanımızla ilgili olarak bu Kanal İstanbul güzergâhından arazi aldığını, bunun bir ahlaksızlık olduğunu ifade ediyor. Tabii, İsmail Tatlıoğlu profesör, kendisi üniversitede yıllarca ders vermiş. Bu konuyla alakalı Sayın Albayrak, bir açıklama da yaptı. Yani yıllar önce babasının oradan aldığı bir yer vardı, 2012'de bu yerin yanında bir yer alındığı ve bu Kanal İstanbul Projesi 2011'de açıklandığı için bir spekülasyon yapıldı. Bununla alakalı kamuoyuna da açıklama yapıldı.\n\nYıllar önce babasının aldığı bir yerin yanında satılan bir yer var, burayı alıyor. Burada ne o dönem kanalın güzergâhı belli ne bu niyetle hareket edilmiş ne bu düşünülerek ortaya konulmuş, sadece ve sadece -ki buradaki pek çok milletvekili de bilir, kültürümüzde de vardır- bu niyetle alınmış. Şimdi, Tatlıoğlu'na gerçekten bunu yakıştıramadığımızı ifade etmek isterim. Şık olmamıştır, doğru olmamıştır; Bakanın beyanına, ifadesine rağmen ısrarla, hâlen bu niyetle alınmış olduğunu iddia etmek yakışıksız kaçmıştır, doğru olmamıştır. Bunu kabul etmemiz mümkün değildir. Sayın Tatlıoğlu'nu, bu anlamda bu ifadesini düzeltmeye davet ediyorum. Şık olmamıştır. Teşekkür ederim.",
  "para_ids": [
   "tbmm-2020-02-18sit02spe0223par0318",
   "tbmm-2020-02-18sit02spe0223par0322"
  ]
 },
 {
  "speech_id": "tbmm-2020-01-14sit01spe0090",
  "speaker": "Milletvekili",
  "date": "2020-01-14",
  "excerpt": "Biz, Kanal İstanbul Projesi'ne ilk ortaya çıktığından beri \"rant projesi\" demiştik ama AK PARTİ sıralarından her defasında çok yoğun itirazlar geldi ve geçtiğimiz gün -sanıyorum dündü- Ulaştırma Bakanı çıktı, televizyon ekranlarında dedi ki: \"Kanal İstanbul bir rant projesidir.\" Yani Cumhuriyet Halk Partisinin bütün",
  "passage_id": "tbmm-2020-01-14sit01spe0090-c00",
  "speaker_name": "Gülizar Biçer Karaca",
  "party": "CHP",
  "side": "opposition",
  "topic": "transportation",
  "passage": "İYİ PARTİ tarafından verilen, Kanal İstanbul konusunun araştırılmasına ilişkin önerge üzerinde partim adına söz almış bulunuyorum. Değerli milletvekilleri, Türkiye'de aklın ve bilimin yol göstericiliğine, sağduyuya ve gelecek için düşünerek adım atmaya en çok ihtiyaç duyduğumuz günlerden geçiyoruz. Bugünlerde Türkiye gündemine getirilen, \"Kanal İstanbul\" adında, \"rant projesi\" diye ifade ettiğimiz bir projeyle günlerdir uğraşıyoruz, bunu tartışıyoruz. Biz, Kanal İstanbul Projesi'ne ilk ortaya çıktığından beri \"rant projesi\" demiştik ama AK PARTİ sıralarından her defasında çok yoğun itirazlar geldi ve geçtiğimiz gün -sanıyorum dündü- Ulaştırma Bakanı çıktı, televizyon ekranlarında dedi ki: \"Kanal İstanbul bir rant projesidir.\" Yani Cumhuriyet Halk Partisinin bütün söylemlerini aslında, bozuk saat günde 2 kez doğruyu gösterirmiş hesabıyla Ulaştırma Bakanı da doğruladı. Kanal İstanbul'a AK PARTİ'nin Genel Başkanı ne diyor: \"Kanal İstanbul sükse projesidir.\" Değerli milletvekilleri, ülkemizde açlıktan intihar eden, çocuğuna mama alamadığı için intihar eden, işsizliğin pençesinde inim inim inleyen yurttaşlarımız var iken Türkiye'de sükse projelerine değil, sosyal adaleti sağlayacak, vatandaşlarımızın huzurunu ve refahını artıracak projelere ihtiyaç duyuyoruz. Şimdi \"Aklın ve bilimin yol göstericiliğine çok ihtiyacımız var.\" demiştik. Bu bağlamda Kanal İstanbul Projesi'nin ÇED dosyası hazırlanırken TÜBİTAK da -yani göz bebeğimiz, ülkemizde bilimi, teknolojiyi bize öğretecek ve çocuklarımıza bilimin ve aklın yol göstericiliğini hayata geçirmekte katkı verecek olan kurum- bir rapor ve görüş verdi ve bu görüşte, 14 madde hâlinde, Kanal İstanbul Projesi'nin risklerini ve neden yapılmaması gerektiğine ilişkin sorunları tek tek, bilimsel anlamda -6 bilim insanının imzasıyla- sundu. Sayın Genel Başkanımız tarafından bu projeye ilişkin TÜBİTAK görüşü ifade edildiğinde -üzülerek ifade etmek isteriz ki- Türkiye'mizin gözbebeği dediğimiz…",
  "para_ids": [
   "tbmm-2020-01-14sit01spe0090par0420"
  ]
 },
 {
  "speech_id": "tbmm-2020-02-18sit02spe0211",
  "speaker": "Milletvekili",
  "date": "2020-02-18",
  "excerpt": "Özellikle Kanal İstanbul finansmanı için düzenlendiği söylenen bu sistem üzerinden, Kanal İstanbul'un finansmanı konusunda bir uyarıcı aktarım yapmak istiyorum. Kanal İstanbul bir kamu projesi değildir. Kanal İstanbul'un ciddi bir ekonomik dışsallığı söz konusu değildir.\n\nÇevresel faktörlerle itirazımız çok yüksektir.",
  "passage_id": "tbmm-2020-02-18sit02spe0211-c03",
  "speaker_name": "İsmail Tatlıoğlu",
  "party": "IYI",
  "side": "opposition",
  "topic": "macroeconomics",
  "passage": "Bu, bir bankanın sınırsız olarak bir gruba kredi açması demektir ve bu süreç başka bir sıkıntıyı gündeme getirecektir. Daha önce \"crowding out\" dediğimiz… Bu gidişle, kamu finansmanındaki bu ciddi açıkla artık, bütün bankalar hazineyi finanse eden kurumlar hâline dönüşmektedirler. Bu, faizleri yukarıda tutacağı gibi, özel sektörün de bu finans yapısından kredi almasını engelleyecektir ve engellemeye başlamıştır. Bakın, 2001 krizinin temel nedenlerinden biri buydu ve 2001'de yapılan reformlar bunu çözümlemişti. Çok ciddi bir kriz maliyeti ödeyerek buradan çıktık, tekrar buraya doğru gelmekteyiz. Bunun gibi itiraz ettiğimiz bazı konular var, önemli bir düzenleme var. Aslında, metin masum bir metin. Sermaye piyasasıyla, Sermaye Piyasası Kanunu'ndaki değişikliklerle proje finansmanı sistemi getirilmektedir. Bu, doğru bir düzenlemedir ve uygun bir düzenlemedir. Aslında, bütün metinler masumdur, kanun metinleri masumdur. Derler ki: \"Dünyanın en demokratik ve en özgürlükçü kanun metinleri Sovyet dönemi anayasasındadır.\" Ama bu metinler Stalin'i çok demokrat ve özgürlükçü bir lider yapmamıştır. Dolayısıyla uygulamalar önemlidir. Özellikle Kanal İstanbul finansmanı için düzenlendiği söylenen bu sistem üzerinden, Kanal İstanbul'un finansmanı konusunda bir uyarıcı aktarım yapmak istiyorum. Kanal İstanbul bir kamu projesi değildir. Kanal İstanbul'un ciddi bir ekonomik dışsallığı söz konusu değildir.\n\nÇevresel faktörlerle itirazımız çok yüksektir. Bunları bir kenara koysak dahi, Kanal İstanbul'un hazineden, vergilerle nihai olarak finanse edilmesi son derece yanlıştır; bu, mega bir şehir projesidir. Bu nedenle, Kanal İstanbul'a bu türlü bir projeyle finansman toplanarak geçiş garantili bir sistemle nihai ödemeyi hazineden vergilerle yaptığımız takdirde olacak olan şudur: Vergilerle, buradan gayrimenkul alıp rant sahibi olanların ceplerine ciddi bir kaynak aktarmış oluruz.",
  "para_ids": [
   "tbmm-2020-02-18sit02spe0211par0212",
   "tbmm-2020-02-18sit02spe0211par0222"
  ]
 },
 {
  "speech_id": "tbmm-2020-02-18sit02spe0201",
  "speaker": "Milletvekili",
  "date": "2020-02-18",
  "excerpt": "Nerede görüyoruz? İki noktada görüyoruz Kanal İstanbul'u; bir, proje finansmanı düzenlemesinde, bir de kitle finansmanı seçeneğine başvurma meselesinde görüyoruz. Yani büyük projelere, iktidarın deyimiyle \"çılgın projelere\" yurttaşların ortak olması sağlanmak isteniyor.",
  "passage_id": "tbmm-2020-02-18sit02spe0201-c08",
  "speaker_name": "Hakkı Saruhan Oluç",
  "party": "HDP",
  "side": "opposition",
  "topic": "domestic_commerce",
  "passage": "Şimdi, işte, bu kanun teklifinde Kanal İstanbul'u görüyoruz. Nerede görüyoruz? İki noktada görüyoruz Kanal İstanbul'u; bir, proje finansmanı düzenlemesinde, bir de kitle finansmanı seçeneğine başvurma meselesinde görüyoruz. Yani büyük projelere, iktidarın deyimiyle \"çılgın projelere\" yurttaşların ortak olması sağlanmak isteniyor. Böylece hem finansal kaynak yaratılacak hem de yurttaşların rıza sorunu giderilmiş olacak; aslında yurttaşlar günaha ortak edilecek. Kanal İstanbul'u bu maddelerde görüyoruz ama yetmiyor Kanal İstanbul'un bu maddelerde çıkması, bir yerde daha karşımıza çıkıyor. O da nerede? Varlık Fonunda yani paralel hazine imkânlarında çıkıyor karşımıza. Varlık Fonuna sınırsız borçlanma yetkisinin verilmesinin önemli bir nedeni Kanal İstanbul'dur. Plan ve Bütçe Komisyonunda 31'inci ve 34'üncü maddelerde yapılan tartışmalara baktığımızda da zaten bunu görüyoruz, orada itiraf edildiğini de görüyoruz. Varlık Fonunun işsiz ve işlevsiz kalması böylelikle engellenecek ve Varlık Fonu yani aslında, Türkiye'deki bütün yurttaşların yıllarca büyük emekleriyle, alın terleriyle, katkılarıyla oluşmuş, vergileriyle oluşmuş zenginlikler, işte Ziraat Bankasından BOTAŞ'a kadar, Borsa İstanbuldan Türk Hava Yollarına ve Halkbanka kadar birçok kurum; hakikaten halkın vergileriyle ve emekleriyle oluşmuş olan bu zenginlikler, bu kurumlar aslında ne olacak? Varlık Fonu üzerinden Kanal İstanbul'un finansmanı için değerlendirilecek. Bu, böyle bir zihniyet. Yani gerçekten vahim bir durumla karşı karşıyayız. Yani kanun teklifinde dönüp dolaşıp Kanal İstanbul'u bir şekilde düşünmek ve buna uygun düzenlemeleri yapmak, gerçekten iktidarın bu konuya çok ciddi ölçüde takılmış olduğunu gösteriyor. Son olarak bir konuya daha değinmek istiyorum ki bu maddeler de esas itibarıyla ifade özgürlüğünün ciddi ölçülerde sıkıntıya girdiği görünen maddeler.",
  "para_ids": [
   "tbmm-2020-02-18sit02spe0201par0087"
  ]
 },
 {
  "speech_id": "tbmm-2016-02-17sit03spe0218",
  "speaker": "Milletvekili",
  "date": "2016-02-17",
  "excerpt": "Bu vesileyle yüce Meclisi saygıyla selamlıyorum. Sayın milletvekilleri, konunun önemini anlayabilmek için öncelikle \"Ülkemize Suriye'den gelen ne kadar misafirimiz vardır, ülkemiz misafirlerimiz için neler yapmıştır, ne kadar kaynak kullanmıştır?\" gibi sorulara kısaca belki değinmemiz gerekiyor.",
  "passage_id": "tbmm-2016-02-17sit03spe0218-c00",
  "speaker_name": "Halis Dalkılıç",
  "party": "AKP",
  "side": "government",
  "topic": "immigration",
  "passage": "Sayın Başkan, değerli milletvekilleri; Cumhuriyet Halk Partisi grup önerisi aleyhinde AK PARTİ Grubumuz adına söz almış bulunuyorum. Bu vesileyle yüce Meclisi saygıyla selamlıyorum. Sayın milletvekilleri, konunun önemini anlayabilmek için öncelikle \"Ülkemize Suriye'den gelen ne kadar misafirimiz vardır, ülkemiz misafirlerimiz için neler yapmıştır, ne kadar kaynak kullanmıştır?\" gibi sorulara kısaca belki değinmemiz gerekiyor. İç karışıklıklar başlamadan önce 20 milyon civarında bir nüfusa sahip olan Suriye'de, bugün yaklaşık 12,2 milyon kişi acil insani yardıma ihtiyaç duymaktadır. Bu süreçte yaklaşık 7 milyon Suriyeli evini terk etmek zorunda kalmış, 3 milyonu aşkın Suriyeli de kurtuluşu komşu ülkelere sığınmakta bulmuştur. Türkiye, uyguladığı açık kapı politikası çerçevesinde giriş yapan hiçbir Suriyeliyi geri çevirmemiş, onları geçici koruma statüsüne almıştır. Saygıdeğer milletvekilleri, Türkiye, 2,5 milyondan fazla Suriyeli sığınmacıyı misafir etmekte olup AFAD'ın 10 ilde kurduğu ve yönettiği 25 barınma merkezini bulundurmaktadır. Bugüne kadar, Türkiye, ülkesindeki savaştan kaçarak ülkemize sığınan Suriye vatandaşları için uluslararası standartlara göre 9 milyar Amerikan dolarını aşkın tutarda bir kaynak kullanmıştır. Türkiye'nin bu olağanüstü çabalarına karşın, uluslararası camia, ülkemizde bulunan Suriyeliler için yalnızca 500 milyon dolar katkıda bulunmuştur. Saygıdeğer milletvekilleri, acil sağlık hizmetlerine tüm kentlerdeki mülteciler ulaşabilmektedir. Acil olmayan sağlık hizmetlerine erişim için ise mültecilerin yetkili mercilere kayıt yaptırması gerekmektedir. Yani kentli mülteciler \"geçici koruma\" statüsü altında kendilerini yetkili mercilere kaydettirdiklerinde ve \"yabancı tanıtım kartı\" çıkartmaları durumunda sağlık hizmetlerinden ücretsiz yararlanma hakkına sahiptirler. Geçici Koruma Yönetmeliği'ne göre, acil sağlık hizmetlerinde mülteci hastalardan gerek tedavi gerekse ilaçlar için herhangi bir ücret talep edilmemektedir.",
  "para_ids": [
   "tbmm-2016-02-17sit03spe0218par0105"
  ]
 },
 {
  "speech_id": "tbmm-2019-12-09sit03spe0019",
  "speaker": "Milletvekili",
  "date": "2019-12-09",
  "excerpt": "Bu kapsamda, devletimizin ortaya koyduğu politika son derece önemlidir. Ülkemizde bulunan Suriyeli sığınmacıların geri dönüşünü temin etmek maksadıyla sınırlarımızda terörden arındırılmış güvenli bölgede meskûn mahaller oluşturulması ve bu sığınmacıların buralara yerleştirilmesi son derece insani bir çözüm şeklidir.",
  "passage_id": "tbmm-2019-12-09sit03spe0019-c13",
  "speaker_name": "Muhammed Levent Bülbül",
  "party": "MHP",
  "side": "government",
  "topic": "macroeconomics",
  "passage": "Dünyada en önemli gündem maddelerinden biri olan ve insanlığın en büyük krizlerinden biri olarak gösterilen düzensiz göç, mültecilik ve sığınmacılık Türkiye için de önemli bir meseledir. Türkiye 4 milyona yakın mülteciye ve sığınmacıya ev sahipliği yapmaktadır. Dünyada sığınmacılara ve mültecilere Türkiye gibi değer veren ve insanca yaşamak için gereken asgari koşulları temin eden başka bir ülke bulunmamaktadır. Dünya, ne yazık ki aynı hassasiyet içerisinde değildir. Ancak Türkiye'nin bundan sonra herhangi bir toplu göçü veya mülteci akınını kabul edebilmesi de mümkün değildir. Ülkemizde misafir ettiğimiz sığınmacıların güvenli ve gönüllü bir şekilde ülkelerine dönmeleri için azami gayret sarf edilmelidir. Bu kapsamda, devletimizin ortaya koyduğu politika son derece önemlidir. Ülkemizde bulunan Suriyeli sığınmacıların geri dönüşünü temin etmek maksadıyla sınırlarımızda terörden arındırılmış güvenli bölgede meskûn mahaller oluşturulması ve bu sığınmacıların buralara yerleştirilmesi son derece insani bir çözüm şeklidir. Suriye'nin kuzeyinde Fırat Kalkanı Harekâtı, Zeytin Dalı Harekâtı ve Barış Pınarı Harekâtı'yla oluşturulan güvenli bölgelere bugüne kadar 400 bin Suriyelinin geri döndüğü ifade edilmektedir. Türkiye'nin uluslararası camiada deklare ettiği güvenli bölgenin belirtilen şekilde oluşması hâlinde ilk aşamada 1 milyon, sonrasında ikinci aşamayla birlikte toplam 2 milyon Suriyeli sığınmacının bu topraklara yerleşmesi temin edilecektir. Milliyetçi Hareket Partisi olarak Türkiye'nin açıklamış olduğu bu projeyi değerli buluyor ve destekliyoruz. Sayın Başkan, değerli milletvekilleri; Türkiye, dünyada tarih boyunca en çatışmalı ve kargaşalı 3 bölge olan Balkanlar, Kafkaslar ve Orta Doğu'nun tam ortasında yer almaktadır. Böyle önemli bir coğrafyada yaşamanın büyük fedakârlıklar gerektirdiği tartışmasızdır.",
  "para_ids": [
   "tbmm-2019-12-09sit03spe0019par0106"
  ]
 },
 {
  "speech_id": "tbmm-2019-10-15sit01spe0105",
  "speaker": "Milletvekili",
  "date": "2019-10-15",
  "excerpt": "Suriye rejimi ve terör örgütlerinin baskısından yani ölümden kaçarak ülkemize sığınan geçici koruma altındaki 3,6 milyon Suriyeli göçmene ülkemiz ensar olmuştur. Ülkemizde bulunan Suriyeliler için en çok kullanılan terimler \"Suriyeli mülteciler\" ve \"Suriyeli sığınmacılar\" şeklindedir.",
  "passage_id": "tbmm-2019-10-15sit01spe0105-c00",
  "speaker_name": "Pakize Mutlu Aydemir",
  "party": "AKP",
  "side": "government",
  "topic": "immigration",
  "passage": "Sayın Başkan, değerli milletvekilleri; İYİ PARTİ grup önerisi üzerinde AK PARTİ Grubu adına söz almış bulunuyorum. Genel Kurulu saygıyla selamlıyorum. Sözlerime, Türk Silahlı Kuvvetlerimizin Suriye Millî Ordusuyla birlikte Suriye'nin kuzeyinde PKK/YPG ve DEAŞ terör örgütlerine karşı başlatmış olduğu Barış Pınarı Harekâtı'nda şehit olan askerlerimize ve vatandaşlarımıza Allah'tan rahmet, ailelerine ve aziz Türk milletine başsağlığı, yaralılarımıza acil şifalar dileklerimi sunarak başlıyorum. Suriye rejimi ve terör örgütlerinin baskısından yani ölümden kaçarak ülkemize sığınan geçici koruma altındaki 3,6 milyon Suriyeli göçmene ülkemiz ensar olmuştur. Ülkemizde bulunan Suriyeliler için en çok kullanılan terimler \"Suriyeli mülteciler\" ve \"Suriyeli sığınmacılar\" şeklindedir. 22 Ekim 2014 tarihinde yürürlüğe giren Geçici Koruma Yönetmeliği uyarınca, ülkemizde bulunan Suriye vatandaşlarının hukuki statüsü \"geçici korunan\"dır. Sayın milletvekilleri, Göç İdaresi Genel Müdürlüğümüz, göç alanına ilişkin politika ve stratejileri uygulamak, bu konularla ilgili kurum ve kuruluşlar arasındaki koordinasyonu sağlamak, yabancıların Türkiye'ye giriş ve Türkiye'de kalışları, Türkiye'den çıkışları ve sınır dışı edilmeleri, uluslararası koruma, geçici koruma ve insan ticareti mağdurlarının korunmasıyla ilgili iş ve eylemleri yürütmek üzere İçişleri Bakanlığına bağlı olarak kurulmuştur. Genel Müdürlüğümüz kurulduktan sonra, 2015'te 1.740 olan geri gönderme merkezi kapasitesi 20 bine çıkarılmış, Düzensiz Göç Strateji Belgesi ve Ulusal Eylem Planı hazırlanarak, kaynak ülkelerle iş birliği geliştirilerek Düzensiz Göç Ortak Veri Tabanı kurulmuş, Ulusal Destekli Gönüllü Geri Dönüş Mekanizması oluşturulmuştur. 22 kamu kurumuyla entegre çalışan Göç-Net sistemi kurularak veri paylaşımı sağlanmaktadır. Düzensiz göçü kaynağında önlemeye yönelik ulusal ve uluslararası mekanizmalar ve iş birliklerinin güçlendirilmesi, düzensiz iş gücü göçünün etkin ve kapsamlı politikalarla yönetilmesini sağlamıştır.",
  "para_ids": [
   "tbmm-2019-10-15sit01spe0105par0477"
  ]
 },
 {
  "speech_id": "tbmm-2021-10-05sit02spe0080",
  "speaker": "Milletvekili",
  "date": "2021-10-05",
  "excerpt": "Bu tablo bize göstermektedir ki şayet Suriyeli sığınmacılar vatanlarına geri dönmezlerse sayıları yirmi yıl içinde 15 milyonu aşacaktır. Böyle bir durumda Türkiye'de millî devleti ayakta tutmak kolay değildir.",
  "passage_id": "tbmm-2021-10-05sit02spe0080-c00",
  "speaker_name": "Dursun Müsavat Dervişoğlu",
  "party": "IYI",
  "side": "opposition",
  "topic": "immigration",
  "passage": "Sayın Başkan, değerli milletvekilleri; yüce Meclisimizi saygıyla selamlıyorum. Bugün millî kimliğimizin ve toplumsal güvenliğimizin önündeki en sorunlu alanlardan biri Suriyeli sığınmacılar meselesidir. AK PARTİ iktidarının yanlış Suriye politikasının memleketimizi getirdiği noktada Türkiye dünyada en fazla sığınmacı barındıran ülke konumuna gelmiş, ülkemiz âdeta silahsız bir istilayla karşı karşıya kalmıştır. Suriyeli sığınmacı sayısı Türkiye'nin kültürel ve sosyal dokusunu değiştirecek bir hızla artmaktadır. Hacettepe Üniversitesinin yapmış olduğu çalışmaya göre Türk vatandaşlarının doğum oranı 1,8 iken, Türkiye'de bulanan Suriyeli sığınmacıların doğum oranı 5,3 olarak tespit edilmiştir. Bu tablo bize göstermektedir ki şayet Suriyeli sığınmacılar vatanlarına geri dönmezlerse sayıları yirmi yıl içinde 15 milyonu aşacaktır. Böyle bir durumda Türkiye'de millî devleti ayakta tutmak kolay değildir. Sayın milletvekilleri, daha bugünden Kilis vilayetinde Türk vatandaşları nüfus üstünlüğünü kaybetmiş durumdadırlar. Böyle giderse 2040 yılına gelindiğinde Şanlıurfa, Gaziantep, Hatay ve hatta Adana ve Mersin gibi illerimizde ciddi bir demografik tehlikeyle karşı karşıya kalacağımız aşikârdır. Bunları önleyebilmek için öngörmek, öngörebilmek için de bilmek gerekir. İktidar partisinin aksine devlet yönetmeye namzet bir siyasi parti olarak Türkiye'nin başına gelebilecek gailelerin neler olduğunun farkındayız. İYİ Parti iktidarında Türkiye dünyanın göç merkezi olmaktan kurtulacaktır, sınır politikalarımız milletin beklentilerine göre yeniden inşa edilecektir. Bunun sözünü aziz milletimize veriyoruz. Türkiye'de misafirliği artık sona eren Suriyeliler ve diğer sığınmacı gruplar vatanlarına geri döneceklerdir. Saygıdeğer milletvekilleri, bayramda ülkenize gidip orada günlerce, haftalarca kalıyorsanız o ülkede iç savaştan kaynaklı etkiler azalmış demektir ve geri dönüşün önünde uluslararası hukuk açısından hiçbir engel kalmamıştır.",
  "para_ids": [
   "tbmm-2021-10-05sit02spe0080par0030"
  ]
 },
 {
  "speech_id": "tbmm-2022-10-05sit01spe0066",
  "speaker": "Milletvekili",
  "date": "2022-10-05",
  "excerpt": "Bu koşullar çerçevesinde uluslararası hukuka uygun olarak Suriyeli sığınmacıların geri dönüşü sağlanabilir. Yerelde aslında Esenyurt Belediyemiz bu süreci başarılı bir şekilde yürütüyor. Lübnan'da da benzer bir sürecin yaşandığını görüyoruz ve orayı da yakından takip ediyoruz.",
  "passage_id": "tbmm-2022-10-05sit01spe0066-c06",
  "speaker_name": "Ahmet Ünal Çeviköz",
  "party": "CHP",
  "side": "opposition",
  "topic": "defense",
  "passage": "İktidarın bu politikaları nedeniyle, Türkiye, bugün, Birleşmiş Milletlerin tanıdığı birçok ülkenin nüfusundan daha fazla sayıda Suriyeli sığınmacıya ev sahipliği yapmakta. Suriye, sadece Doğu Akdeniz konusunda kilit ülke değil, daha birçok konuda Türkiye'ye dış politika alanında manevra kabiliyeti sağlayacak bir ülke. İşte, bu nedenle, Suriye'yle diyaloğu önemsiyoruz. Cumhuriyet Halk Partisi olarak sığınmacı sorununun gönüllülük esasına göre çözüme kavuşturulması için de Suriye'yle derhâl diyaloğun sağlanmasının gerektiğini söylüyoruz. Değerli milletvekilleri, Cumhuriyet Halk Partisi olarak sığınmacıların geri dönüşü konusunda bizim politikamız belli: Gönüllülük esasına göre geri dönüşlerin teşviki; dönüşün planlı, programlı ve zamana yayılarak yapılması; geri dönenlerin yaşamlarının sürdürülebilirliği için eğitim, sağlık gibi gerekli altyapı yatırımlarının yapılması; yatırımlar bağlamında uluslararası külfet paylaşımı; barışın sağlanması için gereken kolaylaştırıcılığın sağlanması -ki bu da elbette Cenevre görüşmelerinin devamının önemsenmesi ve desteklenmesi anlamına geliyor- Şam yönetiminin geri dönmeyi tercih edenlerin güvenliği konusunda güvence vermesinin sağlanması. Bu koşullar çerçevesinde uluslararası hukuka uygun olarak Suriyeli sığınmacıların geri dönüşü sağlanabilir. Yerelde aslında Esenyurt Belediyemiz bu süreci başarılı bir şekilde yürütüyor. Lübnan'da da benzer bir sürecin yaşandığını görüyoruz ve orayı da yakından takip ediyoruz. Değerli milletvekilleri, bir diğer önemli gündem maddemiz Libya. Libya'da Aralık 2021'de yapılması gereken seçimler gerçekleştirilemedi, bu süreçte siyasi istikrarsızlıklar da devam etti. Bizim Libya konusunda Cumhuriyet Halk Partisi olarak isteğimiz, Libya'nın bir an önce huzur ve istikrara kavuşmasıdır. Bu, hem Afrika Kıtası hem Doğu Akdeniz'in güvenliği için elzemdir. Ayrıca küresel ölçekte terörizmle mücadele konusunda da Libya'daki gelişmeler belirleyicidir. Bu nedenle Libya'da bir an evvel barışın tesis edilmesini arzu ediyoruz.",
  "para_ids": [
   "tbmm-2022-10-05sit01spe0066par0361"
  ]
 },
 {
  "speech_id": "tbmm-2021-11-02sit03spe0165",
  "speaker": "Milletvekili",
  "date": "2021-11-02",
  "excerpt": "Dersler Türk öğrencilere göre işlenince Suriyeliler, Suriyelilere göre işlenince de bizim çocuklarımız geri kalıyor. Yani eğitim başta olmak üzere çok boyutlu, demografik bir risk var. Bir an önce dış politika gözden geçirilerek bu sığınmacıların geri dönüşü sağlanmalıdır. Teşekkür ederim.",
  "passage_id": "tbmm-2021-11-02sit03spe0165-c00",
  "speaker_name": "İsmet Tokdemir",
  "party": "CHP",
  "side": "opposition",
  "topic": "immigration",
  "passage": "Teşekkür ederim Sayın Başkan. Hatay, 2011 yılından beri yüz binlerce Suriyeliyi hoşgörüyle misafir ediyor. Reyhanlı'da, Antakya'da yüksek Suriyeli nüfusu en çok eğitimi etkiliyor. Suriyelilerin ilköğretim okullarındaki çocuklarının sayısı Türk öğrencilerin sayısını geçmeye başladı. Sadece Reyhanlı'da 45 bin öğrenci var, bu öğrencilerin 18 bini Suriyeli. Sınıflarda Türkler ile Suriyelilerin karışık olma zorunluluğu var. Suriyeli öğrenciler Türkçe bilmiyorlar ve hâliyle dersleri anlayamıyorlar. Öğretmenler de dersleri nasıl işleyeceklerini bilemiyorlar. Dersler Türk öğrencilere göre işlenince Suriyeliler, Suriyelilere göre işlenince de bizim çocuklarımız geri kalıyor. Yani eğitim başta olmak üzere çok boyutlu, demografik bir risk var. Bir an önce dış politika gözden geçirilerek bu sığınmacıların geri dönüşü sağlanmalıdır. Teşekkür ederim.",
  "para_ids": [
   "tbmm-2021-11-02sit03spe0165par0087"
  ]
 },
 {
  "speech_id": "tbmm-2014-12-18sit07spe0399",
  "speaker": "Bakan",
  "date": "2014-12-18",
  "excerpt": "2003-2014 yılları arasında 757'si hastane ve ek binası, 1.737'si birinci basamak sağlık kuruluşu olmak üzere toplam 2.494 sağlık tesisini tamamladık ve milletimizin hizmetine sunduk. Geleceğin şehir hastanelerini inşa etmeye başladık. Bu anlamda, sizlere burada, Plan Bütçede sözünü verdiğim şehir hastaneleriyle…",
  "passage_id": "tbmm-2014-12-18sit07spe0399-c06",
  "speaker_name": "Mehmet Müezzinoğlu",
  "party": "AKP",
  "side": "government",
  "topic": "health",
  "passage": "Değerli arkadaşlarım, insan kaynağımızda da çok ciddi artışları sağladık. Sadece artış sağlamadık, dağılımda da adaleti temin ettik. Bakınız, 2002 yılında hizmet alımı da dâhil 256 bin çalışanımız varken, bugün, 2014 yılında bu rakam 530 bine ulaştı. Uzman hekim, pratisyen hekim, diş hekimi, hemşire, ebe başına düşen nüfusun en fazla olduğu il ile en az olduğu il arasındaki farkı azalttık; 2002'de bu fark 13 katken, bugün bu fark 3'lere kadar indi. Sağlık yatırımlarında da çok büyük ilerlemeler katettik. 2003-2014 yılları arasında 757'si hastane ve ek binası, 1.737'si birinci basamak sağlık kuruluşu olmak üzere toplam 2.494 sağlık tesisini tamamladık ve milletimizin hizmetine sunduk. Geleceğin şehir hastanelerini inşa etmeye başladık. Bu anlamda, sizlere burada, Plan Bütçede sözünü verdiğim şehir hastaneleriyle… Yani, kamu-özel iş birliği ile kamu olarak yapsak kıyaslaması nedir? Bu anlamda, dünya örnekleri ile Türkiye'nin yaptıklarını ve bunun için gerek finansman gerekse yönetim anlamında Plan Bütçeye verdiğimiz sözü tutarken siz değerli milletvekillerimize de bu kitapçığı gönderdik. İnceleyip sonra öz eleştiri veya birlikte eleştiri yapmamız gerekirse bunları da birlikte yapmaya hazırım. Bu şehir hastanelerinin Türkiye'nin gelecekteki sağlık vizyonuna, hem 77 milyon ülke insanına sağlık hizmeti sunumunda hem de yakın coğrafyasındaki 1 milyar nüfusa sağlık turizminde hizmet sunabilmede Türkiye'yi bölgenin sağlık merkezi yapacağına inanıyorum. Bu anlamda, özel sektörümüz ve üniversitemizin dinamiklerini de çok daha iyi noktada koordine ederek, inanıyorum ki hep birlikte yeni başarılara imza atmış olacağız. Bu çerçevede, 17 projenin sözleşmesi imzalandı ve önümüzdeki süreçte de yeni projelerin ihale süreçlerini başlatacağız. Şehir hastaneleri dünyada bu ölçekte ilk ve tek proje.",
  "para_ids": [
   "tbmm-2014-12-18sit07spe0399par0054"
  ]
 },
 {
  "speech_id": "tbmm-2019-12-14sit04spe0366",
  "speaker": "Milletvekili",
  "date": "2019-12-14",
  "excerpt": "Muhalefet, fırsat buldukça şehir hastanelerini eleştiriyor ama şunu bilmeniz gerekir ki elbette sağlık altyapımızı güçlendirmemiz gerekiyordu ve hastanelerimizin 49 olan yaş ortalamasını bu vesileyle yaptığımız yatırımlarla 13'e indirdik.",
  "passage_id": "tbmm-2019-12-14sit04spe0366-c01",
  "speaker_name": "Mustafa Esgin",
  "party": "AKP",
  "side": "government",
  "topic": "health",
  "passage": "Evet, sağlıkta birinci basamakta dünyanın gittiği yere gittik ve aile hekimliği sistemini hayata geçirdik. Yine, sosyal güvenlik reformunu yaparak toplumun tüm kesimlerini sosyal güvenlik şemsiyesi altında topladık. Yapılan devrim niteliğindeki uygulamalarla, TÜİK istatistiklerine göre, önemli gelişmeler elde ettik. Evet, bu gelişmeleri şöylece özetlemek gerekirse: Sağlık ve tedavi kurumlarımızın sayısı 2.825'ten 5.488'e çıktı. Sağlıkta kapalı hizmet alanını 5,5 milyon metrekareden 22,5 milyon metrekareye çıkardık. Bebek ölüm hızı çok önemli, bin canlı doğumda 2002'de 31,5 olan bebek ölüm hızını 5 kat düşürdük ve 6,8'e indirdik. Doğumda anne ölüm oranı yüz binde hesaplanır ve 2002'de 64'tü, bunu da 13,6'ya yani 5 kat düşürmek suretiyle çok önemli bir başarı elde ettik. Değerli arkadaşlar, velhasıl, sağlıkta memnuniyet oranlarını 2002'de yüzde 39'lardan 2019'da yüzde 70'lerin üzerine çıkardık. Değerli arkadaşlar, bu kadar önemli gelişmeleri elbette bir stratejiyle ortaya koyduk. Muhalefet, fırsat buldukça şehir hastanelerini eleştiriyor ama şunu bilmeniz gerekir ki elbette sağlık altyapımızı güçlendirmemiz gerekiyordu ve hastanelerimizin 49 olan yaş ortalamasını bu vesileyle yaptığımız yatırımlarla 13'e indirdik. Şehir hastaneleri konseptiyle Türkiye'de şu ana kadar 10 tane hastane yapılmıştır. Bunlardan biri de benim seçim bölgem Bursa'dadır. Evet, muhalefetten bir arkadaşımız Bursa'daki şehir hastanesiyle ilgili bir değerlendirme yaptı. Ben, kendisini Bursa'ya davet etmek istiyorum. Acaba bu şehir hastanesinden Bursalılar memnun mu değil mi, birlikte görürüz ve birlikte değerlendiririz.",
  "para_ids": [
   "tbmm-2019-12-14sit04spe0366par0237"
  ]
 },
 {
  "speech_id": "tbmm-2019-12-14sit04spe0357",
  "speaker": "Milletvekili",
  "date": "2019-12-14",
  "excerpt": "O zaman, ülke genelinde olduğu gibi, Değerli Bakanımız da geldi, \"Berlin'in duvarlarını yıktık mı, yıktık.\" dediğimizin en önemli göstergesi oraydı. Şehir hastaneleriyle ilgili pek çok eleştirileriniz var. Bakın, arkadaşlar, Ankara Şehir Hastanesinde, 5 tane transplantasyon aynı anda yapılabiliyor.",
  "passage_id": "tbmm-2019-12-14sit04spe0357-c00",
  "speaker_name": "İsmail Tamer",
  "party": "AKP",
  "side": "government",
  "topic": "health",
  "passage": "Sayın Başkan, değerli milletvekilleri, ekranları başında bizi seyreden büyük aziz Türk milleti; hepinizi saygıyla selamlayarak sözlerime başlamak istiyorum. Bugün Sağlık Bakanlığı ve Türkiye Hudut ve Sahiller Sağlık Genel Müdürlüğünün 2020 yılı bütçesi üzerine grubum adına söz almış bulunuyorum. Hepinizi tekrar saygıyla selamlıyorum. Evet, sağlıkta devrim yaptık diyoruz. Devrim yaptığımızı her platformda ifade ettik. Eskiden bıçak paraları, rehin almalar, geceden polikliniklerde kuyruklar, eczane kuyrukları vesaire, vesaire vardı. bunlarla birlikte sağlıkta dönüşümle bir devrim yaptık. Aslında asıl devrimi nerede yaptık biliyor musunuz? Zihinlerde yaptık, ülkemizin sağlık alanında zihinlerin değişmesiyle yaptık. Başhekimliğim sırasında Kayseri Devlet Hastanesiyle beraber SSK Hastanesi arasında 1,5 metre duvar, üzerinde de 1,5 metre tel örgü vardı. Bunları yıkmış bir kişi olarak söylüyorum: İşte devrimi burada yaptık. O zaman, ülke genelinde olduğu gibi, Değerli Bakanımız da geldi, \"Berlin'in duvarlarını yıktık mı, yıktık.\" dediğimizin en önemli göstergesi oraydı. Şehir hastaneleriyle ilgili pek çok eleştirileriniz var. Bakın, arkadaşlar, Ankara Şehir Hastanesinde, 5 tane transplantasyon aynı anda yapılabiliyor. Bu ne demek biliyor musunuz? Dünyada bu kadar kısa bir zaman içerisinde 5 tane kalp ameliyatının, akciğer transplantasyonunun, böbrek transplantasyonunun, karaciğer transplantasyonun ve aynı zamanda kornea transplantasyonlarının yapıldığı tek ülke Türkiye, yine, şehir hastaneleri gerçekleştirdi.",
  "para_ids": [
   "tbmm-2019-12-14sit04spe0357par0194"
  ]
 },
 {
  "speech_id": "tbmm-2022-06-16sit03spe0278",
  "speaker": "Milletvekili",
  "date": "2022-06-16",
  "excerpt": "Şehir hastaneleri uygulamaya girdiği günden bu yana sürekli eleştirilerin odağındadır ama en çok eleştirilen Gaziantep Şehir Hastanesinin yapım hikâyesini size anlatacağım değerli arkadaşlar.",
  "passage_id": "tbmm-2022-06-16sit03spe0278-c00",
  "speaker_name": "Mahmut Toğrul",
  "party": "HDP",
  "side": "opposition",
  "topic": "health",
  "passage": "Genel Kurulu, Genel Kurulun sevgili emekçilerini ve bizleri ekranları başında izleyen sevgili halkımızı öncelikle saygıyla selamlıyorum. Sayın Başkan, kanun teklifiyle ilgili sözcülerimiz söylenmesi gereken hemen hemen her şeyi söylediler, şunu söyleyebilirim ki: Bu gelen teklifle gerçekten Türkiye'deki beyin göçü durdurulamaz. Tıp eğitimi gittikçe batıyor, artık doktor yetiştiremez durumdayız ve sağlık maalesef özel sektöre devredilmiş gibi. Ama ben, bugün söylenmesi gerekenler söylendiği için başka bir konuyla ilgili bazı şeyleri ifade etmek istiyorum. Türkiye'nin şehir hastaneleri serencamı ve yılan hikâyesine dönen Gaziantep Şehir Hastanesinin yapımını anlatacağım değerli arkadaşlar. AKP iktidarının sağlığa ilişkin geçmişine kısaca bakacak olursak ilk, birinci basamak sağlık hizmetleri kadük duruma düşürüldü; sağlık ocakları işlevsiz hâle getirildi, daha sonra şehir merkezlerinde yer alan dispanserler, devlet hastaneleri ve dal hastaneleri birer birer kapatıldı. Bu hamlelerle sağlık hizmetlerinin ilk basamağı tasfiye edildi. Daha sonra sıra eğitim ve araştırma hastanelerine geldi, özellikle büyük şehirlerde bulunan eğitim ve araştırma hastaneleri siyasi iradenin direkt ve bilinçli müdahaleleriyle niteliksiz ve işlevsiz hâle getirildi. Bu durum, şehir hastanelerinin açılabilmesinin de gerekçesi olarak ortaya konuldu. Sağlıkta Dönüşüm Programı'nın 3'üncü fazı olarak nitelendirilen şehir hastaneleri süreci Temmuz 2006'da sağlık hizmetlerinde \"yap-kirala-devret\" olarak adlandırılabilecek kamu-özel ortaklığı modeliyle ilgili uygulama yönetmeliğinin devreye girmesiyle başladı. Şehir hastaneleri uygulamaya girdiği günden bu yana sürekli eleştirilerin odağındadır ama en çok eleştirilen Gaziantep Şehir Hastanesinin yapım hikâyesini size anlatacağım değerli arkadaşlar. AKP Genel Başkanı Recep Tayyip Erdoğan'ın \"On dört yıllık hayalim.\" dediği kamu-özel ortaklığıyla yapılan şehir hastanelerinden biri olan Gaziantep Şehir Hastanesi 1.875 yataklı.",
  "para_ids": [
   "tbmm-2022-06-16sit03spe0278par0059"
  ]
 },
 {
  "speech_id": "tbmm-2018-04-12sit01spe0067",
  "speaker": "Milletvekili",
  "date": "2018-04-12",
  "excerpt": "Bir kere makine alımıyla…\n\nBir açıklama yapacağım.\n\nSayın Başkan, şehir hastaneleri hazine garantisinde ama maalesef, şehir hastaneleriyle toplumun tüm geleceği ipotek altına alınıyor. Makine alımıyla övündü sayın hatip.",
  "passage_id": "tbmm-2018-04-12sit01spe0067-c00",
  "speaker_name": "Meral Danış Beştaş",
  "party": "HDP",
  "side": "opposition",
  "topic": "health",
  "passage": "Bir kere makine alımıyla…\n\nBir açıklama yapacağım.\n\nSayın Başkan, şehir hastaneleri hazine garantisinde ama maalesef, şehir hastaneleriyle toplumun tüm geleceği ipotek altına alınıyor. Makine alımıyla övündü sayın hatip. Makine alımıyla ilgilenmek, demin söylediğim kanser hastalarının ilaç yokluğundan ölmesini engellemiyor ve nitelik olarak sağlık hizmetlerinde somut olarak geriye gitmiş durumdayız. Ben Adana Şehir Hastanesini ziyarete gittiğimde, şehir hastanesinde bu kadar danışmana ve yol gösterene rağmen kayboldum. Koca koca binalar… Sağlığa hizmet dışında -sayın hatip çok iyi tarif etti- makineyle, binayla övünmek anlamına geliyor. Bunun haricinde, bizim bu eleştirilerimizi haklı kılıyor aslında konuşması, bunun kayıtlara geçmesini istedim.\n\nAyrıca, hatibimize Adıyaman'a ilişkin doğrudan sataşmada bulunmuştur.",
  "para_ids": [
   "tbmm-2018-04-12sit01spe0067par0352",
   "tbmm-2018-04-12sit01spe0067par0354",
   "tbmm-2018-04-12sit01spe0067par0359",
   "tbmm-2018-04-12sit01spe0067par0362"
  ]
 },
 {
  "speech_id": "tbmm-2018-04-11sit01spe0004",
  "speaker": "Milletvekili",
  "date": "2018-04-11",
  "excerpt": "Artık görüyoruz ki Sağlık Bakanlığı, bırakın hastaneleri, kendine ait hizmet binasını bile yapamayacak bir noktaya geldi. Şehir hastanelerine ilişkin eleştirilerini, düşüncelerini, endişelerini, kaygılarını söyleyen herkesi kıskançlıkla suçladılar; yerli ve millî olmamakla suçladı iktidar.",
  "passage_id": "tbmm-2018-04-11sit01spe0004-c00",
  "speaker_name": "Tur Yıldız Biçer",
  "party": "CHP",
  "side": "opposition",
  "topic": "health",
  "passage": "Sağlık Bakanlığı, 2017'nin Ağustos ayında Bilkent Şehir Hastanesinin hemen yanındaki yeni hizmet binasına taşındı. Sağlık Bakanlığının bu yeni hizmet binasının yaklaşık sekiz aylık kirası tam 18 milyon 55 bin 498 lira 61 kuruş sevgili arkadaşlar, bakın kuruşları da özellikle söylüyorum. Bu binanın, 2017'nin yalnızca beş aylık kirası tam 10 milyon 373 bin 267 lira 89 kuruş, 2018'in şu geçtiğimiz yalnızca birkaç aylık kirası tam 7 milyon 682 bin 230 lira 72 kuruş. Yani bu hizmet binasına aylık verdiğimiz kira, bakın tam 2,5 milyon lira yani eski parayla 2,5 trilyon lira kira veriyoruz tek bir hizmet binasına. Üstelik bu hizmet binasının Sağlık Bakanlığı Bilkent Şehir Hastanesi ihalesine nasıl dâhil edildiğini de bilmiyoruz. Bilkent Şehir Hastanesinin ihale ilanında da ihale şartnamesinde de bu bina görünmüyor. İhale süreci içinde hangi aşamada, nasıl, kimler tarafından bu sözleşmeye eklendi bilmiyoruz çünkü Sağlık Bakanlığı açıklamıyor, \"Devletin sırrıdır bu.\" diyor sevgili arkadaşlar. Bugün artık Sağlık Bakanlığının kendisi bile, aynı şehir hastanelerinde olduğu gibi, şehir hastanelerini yapan bu yandaş şirketlerin kiracısı oldu; üstelik ihaleleri yapan Sağlık Yatırımları Genel Müdürlüğü de bu binada kiracı durumunda yani bu müdürlük kendi ödeyeceği kiranın ihalesini yapar duruma geldi. Sağlık Bakanı Sayın Demircan 2018 bütçe görüşmelerinde \"E, bizim kaynağımız yok ki bu hastaneleri yapalım.\" demişti. Artık görüyoruz ki Sağlık Bakanlığı, bırakın hastaneleri, kendine ait hizmet binasını bile yapamayacak bir noktaya geldi. Şehir hastanelerine ilişkin eleştirilerini, düşüncelerini, endişelerini, kaygılarını söyleyen herkesi kıskançlıkla suçladılar; yerli ve millî olmamakla suçladı iktidar.",
  "para_ids": [
   "tbmm-2018-04-11sit01spe0004par0024"
  ]
 },
 {
  "speech_id": "tbmm-2022-10-05sit01spe0171",
  "speaker": "Milletvekili",
  "date": "2022-10-05",
  "excerpt": "Değerli milletvekillerimiz, 2014 yılı Nisan ayında o zaman Başbakan olan Cumhurbaşkanımızın talimatlarıyla zaten şehit yakını, gazi ve engellileri ücretsiz taşıyan bu toplu taşıma araçlarının 65 yaşın üstündeki vatandaşlarımızı da ücretsiz taşımasıyla ilgili bir karar alınmıştır.",
  "passage_id": "tbmm-2022-10-05sit01spe0171-c00",
  "speaker_name": "Yusuf Ziya Yılmaz",
  "party": "AKP",
  "side": "government",
  "topic": "transportation",
  "passage": "Saygıdeğer milletvekillerimiz, ülkemiz nüfusunun yüzde 75'i kentlerde yaşamaktadır. Kent yaşamının en zorluk taşıyan tarafı ise kent içi ulaşımın yansıttığı sorunlardır. 25 milyonu aşmış olan plakalı araç sayımız da kent içi ulaşımı her gün biraz daha zorlaştırmaktadır. Kent içinde ulaşımın rahatlatılması ancak ulaşımın toplu taşıma araçlarıyla yapılabilmesi sayesinde mümkündür. Bu gerçeği bilen, bu gerçeği önceden fark eden ve bunun gereğini yapmak üzere büyük çaba gösteren ülkemizin büyükşehir belediyeleri ve il belediyeleri, ülkemizde 30 büyükşehir belediyesi ve 51 il belediyesi ulaşım altyapısının toplulaştırılması için çaba göstermektedir ve 10 büyükşehir belediyemiz şehirlerinde raylı sistem kurmuş ve diğer belediyelerimiz de otobüs ve halk otobüsleriyle sorunun çözümüne çaba göstermektedirler. Uşak, Aydın, Muğla ve Manisa gibi bazı birkaç ilimizde de ayakta yolcu taşıyabilen halk minibüsü uygulaması vardır. Büyükşehir belediyelerimizden raylı sistem kurmuş ve bunun için büyük kaynaklar kullanmış belediyelerimiz şunlardır: İstanbul, Bursa, Kocaeli, İzmir, Ankara, Konya, Kayseri, Eskişehir, Samsun ve Antalya Belediyelerimiz bu konuda raylı sistem kurarak toplu taşıma sistemini çok daha kalıcı hâle getirmişlerdir. Değerli milletvekillerimiz, 2014 yılı Nisan ayında o zaman Başbakan olan Cumhurbaşkanımızın talimatlarıyla zaten şehit yakını, gazi ve engellileri ücretsiz taşıyan bu toplu taşıma araçlarının 65 yaşın üstündeki vatandaşlarımızı da ücretsiz taşımasıyla ilgili bir karar alınmıştır. Belediyelere ait olan toplu taşıma araçları ve halk otobüslerinin taşıdığı bu insanlarımızın ulaşım bedeli yükü ise belediyelerimiz ve Aile ve Sosyal Hizmetler Bakanlığımızın katkılarıyla karşılanmaktadır. Saygıdeğer milletvekilleri, Aile ve Sosyal Hizmetler Bakanlığımızın verdiği katkı, nüfus ve günlük taşınan yolcu sayısına göredir. Bakanlığımızın bu desteği yıllık düzenlemelerle güncellenmektedir.",
  "para_ids": [
   "tbmm-2022-10-05sit01spe0171par0874"
  ]
 },
 {
  "speech_id": "tbmm-2014-01-22sit02spe0165",
  "speaker": "Milletvekili",
  "date": "2014-01-22",
  "excerpt": "Buradaki amaç nedir? Yurt dışına taşımacılık yapan taşımacılarımızın haklarının korunması ve sektörün daha da gelişmesinin sağlanması. Ve yine, bu sektör 2003 yılında ihracat amaçlı 472 bin taşıma yapmışken, bugün 1 milyon 284 bin adet taşıma yapmış; bu da 3 misli artış demek.",
  "passage_id": "tbmm-2014-01-22sit02spe0165-c03",
  "speaker_name": "Ahmet Arslan",
  "party": "AKP",
  "side": "government",
  "topic": "transportation",
  "passage": "Buradaki amaç nedir? Yurt dışına taşımacılık yapan taşımacılarımızın haklarının korunması ve sektörün daha da gelişmesinin sağlanması. Ve yine, bu sektör 2003 yılında ihracat amaçlı 472 bin taşıma yapmışken, bugün 1 milyon 284 bin adet taşıma yapmış; bu da 3 misli artış demek. Ve yine, gerekçede K1, C2, SRC gibi belgelerin maliyetlerinden bahsediliyor. Arkadaşlar, K1 yurt içi eşya taşıma belgesi, C2 uluslararası veya yurt içi eşya taşıma belgesi, SRC ise ticari araç kullanmak isteyenler için gerekli olan bir mesleki yeterlilik belgesi. Bunların ücretlerinin yüksekliğinden bahsediliyor. Az önce gerekçelerini söyledim. Özellikle Karayolu Taşıma Kanunu'ndan sonra sektörde mali yeterlilik, mesleki yeterlilik ve mesleki saygınlık diye 3 tane önemli kavram geliştirildi. Bu kavramlar düşünülerek sektör giriş ücretleri buna göre belirleniyor ve yine, beş yılda bir belgeler yenilendiğinde de bu ücretin yüzde 5'i oranında bir ücret alınıyor ama saygıdeğer milletvekilleri, çok daha önemlisi şu: Bütün bunlardan toplanan ücret yine bu sektörün kalkınması için, bu sektörün gelişmesi için kullanılıyor ki bir örnek vereyim. 2013 sonu itibarıyla 110.165 adet araç piyasadan çekilmiş; kamyon, otobüs, tanker, çekici, minibüs, kamyonet. Hangi araçlar? Hurdaya çıkmak üzere olan, çevre duyarlılığı olmayan, sektöre zarar veren, yola zarar veren, etrafındaki araçlara zarar veren 110 bin araç 550 milyon TL -eski parayla 550 trilyon- para ödenerek sektörden çekilmiş. Yine, deniliyor ki: \"Denetim eksikliği var.\"",
  "para_ids": [
   "tbmm-2014-01-22sit02spe0165par0413"
  ]
 },
 {
  "speech_id": "tbmm-2017-11-16sit01spe0040",
  "speaker": "Milletvekili",
  "date": "2017-11-16",
  "excerpt": "Sayın Başkan, 4 Mart 2014 tarihli Resmî Gazete'de yayınlanan yönetmelikle, 65 yaş üstü vatandaşlarımıza şehir içi toplu taşımalarda ücretsiz seyahat imkânı sağlanmaktadır.",
  "passage_id": "tbmm-2017-11-16sit01spe0040-c00",
  "speaker_name": "Zülfikar İnönü Tümer",
  "party": "CHP",
  "side": "opposition",
  "topic": "transportation",
  "passage": "Sayın Başkan, 4 Mart 2014 tarihli Resmî Gazete'de yayınlanan yönetmelikle, 65 yaş üstü vatandaşlarımıza şehir içi toplu taşımalarda ücretsiz seyahat imkânı sağlanmaktadır. Belediyelere ait taşıma araçlarından ve özel halk otobüslerinden ücretsiz olarak yararlanan yaşlılarımız çeşitli sorunlarla karşı karşıya kalmaktadır. Şehir içi taşımadan ücretsiz yararlanan 65 yaş üstü vatandaşlarımız başta olmak üzere, engellilerimiz, şehit yakınları, gaziler ve kimi zaman gazeteciler ile çeşitli meslek gruplarındaki insanlarımız, kendilerini görünce duraklarda durmayan bazı otobüs şoförlerine tanık olmakta, otobüse bindiklerinde ise kimi şoför veya muavin tarafından paralarını alamadıkları gerekçesiyle kötü davranışa maruz kalmaktadır. Örf ve geleneklerimizde yaşlılarımıza, gazilerimize, şehit yakınlarına ve engellilere saygılı olmak büyük önem taşımaktadır. Bu nedenle, Hükûmet yeni bir yönetmelikle, söz konusu vatandaşlarımıza karşı hassas davranılmasını sağlamalı, özel halk otobüsü işletmelerine ücretsiz taşımadan kaynaklı ücretlerini zamanında ve sağlıklı bir şekilde…",
  "para_ids": [
   "tbmm-2017-11-16sit01spe0040par0192"
  ]
 },
 {
  "speech_id": "tbmm-2022-10-05sit01spe0166",
  "speaker": "Milletvekili",
  "date": "2022-10-05",
  "excerpt": "ve üzeri engelli olduğunu belgeleyenlerin kendileri, ağır engellilerin yanındaki refakatçileri şehir içi toplu taşıma hizmetlerinden ücretsiz olarak yararlanmaktadırlar.",
  "passage_id": "tbmm-2022-10-05sit01spe0166-c00",
  "speaker_name": "Mehmet Metanet Çulhaoğlu",
  "party": "IYI",
  "side": "opposition",
  "topic": "transportation",
  "passage": "Evet, engelli vatandaşlarımız ve 65 yaş üstü vatandaşlarımızın her türlü imkândan faydalanma hakkını biz de destekliyoruz. Ama diğer tarafta da özel halk otobüsü esnafı kamu hizmeti yapar ve bu sektör ücretsiz hizmet yapabilen tek sektör olup mutlaka sahip çıkılması gereklidir. Dolayısıyla, İYİ Parti olarak biz her seferinde iktidara bu sektöre sahip çıkılması gerektiğini ısrarla söylüyoruz yoksa bu esnaf kardeşlerimizi hızla iflasa doğru göndeririz. Özel halk otobüsü sektörünün giderleri AK PARTİ iktidarının ülkemize yaşattığı ekonomik krizlerle gittikçe artmış fakat gelirlerinde bir artış olmamıştır. Bunu özellikle altını çizerek söylemek istiyorum: Günümüzde özel halk otobüsleri, belediye otobüsleri ve özel halk minibüslerinde 65 yaş ve üzeri vatandaşlarımız ile yüzde 40 ve üzeri engelli olduğunu belgeleyenlerin kendileri, ağır engellilerin yanındaki refakatçileri şehir içi toplu taşıma hizmetlerinden ücretsiz olarak yararlanmaktadırlar. Toplu taşıma araç sahipleri, 65 yaş üzeri olanların ve engellilerin otobüslerinde taşınan tüm yolcuların neredeyse yüzde 50'sini bulduğunu, maliyetlerin çok fazla artmasından dolayı zarar ettiklerini belirtmektedirler. Bunun nedenleri olarak da bu vatandaşlar için araç başına kendilerine yapılan ödemelerin düzenli olarak yapılmamasını ve destek miktarının aylık bedelsiz taşınan yolcuların maliyetini karşılayamadığını belirtmektedirler. Engelli vatandaşlarımıza engelsiz bir yaşam sunma iktidarıyla muhalefetiyle bizim vazifemizdir; iktidarın bu konuda dikkatini çekerim. Evet, toplu taşıma araç sahipleri, 65 yaş üzeri olanların ve engellilerin otobüslerinde taşınan tüm yolcuların neredeyse yüzde 50'sini bulduğunu ifade etmişlerdi. Toplu taşıma sektöründe maliyetler arttığı için ilgili belediyelerce toplu taşıma bilet ve biniş ücretlerine zamlar yapılsa da Bakanlık tarafından belediye ve halk otobüslerine araç başına ödenen destek miktarı çok yetersiz kalmıştır.",
  "para_ids": [
   "tbmm-2022-10-05sit01spe0166par0852"
  ]
 },
 {
  "speech_id": "tbmm-2021-12-15sit01spe0004",
  "speaker": "Milletvekili",
  "date": "2021-12-15",
  "excerpt": "Gerek çevresel sebeplerle gerekse de bağımlılık sebebiyle oluşan kaygılar nedeniyle yaygın kullanım alanı bulunan fosil yakıtlara alternatif olarak temiz ve yenilenebilir enerji üretim yöntemleri giderek önem kazanmaktadır.",
  "passage_id": "tbmm-2021-12-15sit01spe0004-c02",
  "speaker_name": "Lütfi Kaşıkçı",
  "party": "MHP",
  "side": "government",
  "topic": "energy",
  "passage": "Gerek çevresel sebeplerle gerekse de bağımlılık sebebiyle oluşan kaygılar nedeniyle yaygın kullanım alanı bulunan fosil yakıtlara alternatif olarak temiz ve yenilenebilir enerji üretim yöntemleri giderek önem kazanmaktadır. Dünyada da yenilenebilir enerji yatırımları gittikçe artmaktadır, Türkiye de bu alanda ciddi bir potansiyele sahiptir. Bu sebeple Türkiye'nin yenilenebilir enerjinin kullanımını artırması ve özel sektörün yenilenebilir enerjiye yönelmesi için son yıllarda ciddi teşvikler uygulanmaktadır. Bu şekilde Türkiye gibi ülkelerin hem enerjide dışa bağımlılığı hem de çevre üzerindeki olumsuz etkilerinin azaltılması planlanmaktadır. Enerjiye olan talep ülkelere göre değişiklik göstermektedir. Örneğin, gelişmekte olan ülkeler sanayileştikçe gelişmiş ülkelere oranla daha fazla enerji talebinde bulunmaktadır. Ayrıca, gelişmekte olan ülkelerde enerjinin gelişmiş ülkelere göre etkin kullanılmaması ve enerji arzının kısıtlı kalması sebebiyle enerji fiyatları da artmaktadır. Bu da yükselen enerji maliyeti sebebiyle nihai anlamda küresel rekabette bir dezavantaj oluşturmaktadır. Gelişmekte olan ülkeler açısından enerji politikalarındaki bir diğer önemli sorun da dışa bağımlılıktır. Enerjide ithalata bağımlı olan gelişmekte olan ülkeler açısından bu bağımlılığı azaltma birinci derecede önem taşıyan konu olmaktadır. Artan bu enerji talebi beraberinde bazı sorunlar da getirmektedir. Enerji üretiminden kaynaklanan en önemli sorun, küresel ısınmadır. Küresel ısınmanın başlıca sorumlusu olan gelişmiş ülkeler, bu soruna çözüm bulabilmek için yaşam tarzlarını, ekonomik, sosyal yapılarını ve fosil yakıtlara olan bağımlılıklarını değiştirmek durumunda olduklarını ifade etmektedir. Ancak, hâlen dünya üzerindeki çoğunlukla fosil yakıtlarla geleneksel enerji üretme yöntemleri tercih edilmektedir. Bu da küresel anlamda sera gazı emisyonlarını azaltamamaktadır. Sera gazlarının çevre ve insan sağlığı üzerinde olumsuz etkileri bulunmaktadır ve atmosferdeki sera gazlarının yüzde 99'dan fazlası fosil yakıt kaynaklıdır.",
  "para_ids": [
   "tbmm-2021-12-15sit01spe0004par0047"
  ]
 },
 {
  "speech_id": "tbmm-2022-03-05sit04spe0136",
  "speaker": "Milletvekili",
  "date": "2022-03-05",
  "excerpt": "Değerli milletvekilleri, enerjide dışa bağımlı olduğumuzu hepimiz çok iyi bilmekteyiz. Bu manada her türlü bağımlılık ise Sayın Genel Başkanımızın deyimiyle bağımsızlığın zehridir.",
  "passage_id": "tbmm-2022-03-05sit04spe0136-c00",
  "speaker_name": "Lütfi Kaşıkçı",
  "party": "MHP",
  "side": "government",
  "topic": "energy",
  "passage": "Sözlerime Hatay'ın kurtuluş meşalesini şerefle taşıyan ve bu ateşi Hataylıların da katılımıyla önce bağımsızlığa daha sonra da ana vatana katılımıyla neticelendiren Millî Mücadele kahramanı, Hatay'ın ilk ve son Cumhurbaşkanı Tayfur Sökmen'i vefatının 42'nci yılında rahmet, minnet ve şükranla andığımı belirterek başlamak istiyorum. Değerli milletvekilleri, enerjide dışa bağımlı olduğumuzu hepimiz çok iyi bilmekteyiz. Bu manada her türlü bağımlılık ise Sayın Genel Başkanımızın deyimiyle bağımsızlığın zehridir. Özellikle, elektrik enerjisi üretiminde bu bağımlılığı kaynak çeşitliliğiyle azaltmaya çalışan devletimiz, süreç içerisinde ülkemizi çok değerli bir noktaya taşımayı başarmıştır. Elektrik üretiminde neredeyse tamamen dışa bağımlı olduğumuz doğal gaz ve kömürün payı zaman içerisinde azaltılarak yenilenebilir kaynakların oranı ise yukarıya taşınmıştır. Yenilenebilir enerji kaynaklarında ülkemizin bugünkü geldiği aşamanın daha da üstüne çıkacağına inanmaktayız. Tüm bu kaynak çeşitliliği çalışmaları sürerken asıl heyecanla beklediğimiz ise nükleer enerji alanında ülkemizin atacağı adımlardı. Değerli milletvekilleri, ülkemizde yaklaşık yetmiş yıllık bir geçmişi olan nükleer enerji, bir devlet projesi olarak geçmiş bütün hükûmetlerce desteklenmiştir. İlk defa Atom Enerjisi Komisyonuna Başkanlık eden merhum Başbuğ'umuz Alparslan Türkeş tarafından dile getirilen nükleer güce sahip olma hedefi, bugün de nükleer enerjiyi barışçıl amaçlarla enerji kazanımlarımıza dâhil etme çalışmalarıyla devam etmektedir. Milliyetçi Hareket Partisi, Başbuğ'umuz Alparslan Türkeş döneminde, bilim insanlarıyla birlikte nükleer enerji konulu toplantılar ve seminerler düzenlemiş; 1996 yılında, Ülkü Ocakları dergisi, nükleer enerjiyi özel dosya konusu yaparak ele almıştır.",
  "para_ids": [
   "tbmm-2022-03-05sit04spe0136par0038"
  ]
 },
 {
  "speech_id": "tbmm-2019-12-12sit04spe0353",
  "speaker": "Milletvekili",
  "date": "2019-12-12",
  "excerpt": "Ülkemiz, enerjide dışa bağımlı ve bu sektöre her yıl milyarlarca dolar para harcamaktadır. Enerji sektörü siyasi ve iktisadi açıdan stratejik bir alan olduğu için, yüksek düzeyde dışa bağımlılık Türkiye ekonomisi ve dış politikası açısından büyük riskler teşkil etmektedir, ettiğini hepimiz bilmekteyiz.",
  "passage_id": "tbmm-2019-12-12sit04spe0353-c00",
  "speaker_name": "Enez Kaplan",
  "party": "IYI",
  "side": "opposition",
  "topic": "energy",
  "passage": "Sayın Başkan, değerli milletvekilleri; 2020 Yılı Merkezi Yönetim Bütçe Kanun Teklifi'nin Türkiye Atom Enerjisi Kurumu ve Enerji Piyasası Düzenleme Kurumunun bütçeleri üzerinde İYİ PARTİ grubumuz adına söz almış bulunuyorum. Genel Kurulu saygıyla selamlıyorum. Değerli milletvekilleri, enerjiyle ilgili tartışmalar her zaman devam etmekte olup barışın ve refah düzeyinin kaynağı olması gerekirken maalesef günümüzde bir savaş sebebi olma durumunu devam ettirmektedir. Ülkemiz, enerjide dışa bağımlı ve bu sektöre her yıl milyarlarca dolar para harcamaktadır. Enerji sektörü siyasi ve iktisadi açıdan stratejik bir alan olduğu için, yüksek düzeyde dışa bağımlılık Türkiye ekonomisi ve dış politikası açısından büyük riskler teşkil etmektedir, ettiğini hepimiz bilmekteyiz. Dışa bağımlılığın azalmasıyla ilgili olarak yerli ve millî çalışmalar yapmalıyız. Enerji, günümüz dünyasında ülkelerin gelişmişlik düzeyini belirleyen en önemli faktörlerden biridir. Ürettikleri ve tükettikleri enerji göz önünde bulundurularak ne kadar gelişmiş ülke oldukları anlaşılmaktadır. Hayatımızın neredeyse her aşamasında; ulaşımda, ısınmada, aydınlatmada, sanayi alanında enerji ihtiyacı vardır. Enerji kaynaklarını, yenilenebilen ve yenilenemeyen kaynaklar olarak gruplandırabiliriz. Bildiğimiz gibi, yenilenemeyen enerji kaynakları; taş kömürü, linyit, petrol, doğal gaz gibi fosil yakıtlardır. Güneş, rüzgâr, su ve jeotermal kaynaklar da yenilenebilir enerji kaynaklarıdır. Yenilenebilir enerji kaynaklarının fosil yakıtlara alternatif olacağı düşünülmektedir. Yenilenebilir enerji alanlarının araştırılması ve geliştirilmesiyle ilgili çalışmalar hızla ve yoğun bir şekilde yapılmalıdır. Türkiye, yenilenebilir enerji kaynakları potansiyeli ve çeşitliliği bakımından zengin bir ülkedir; özellikle hidroelektrik, jeotermal, rüzgâr ve güneş enerjisi.",
  "para_ids": [
   "tbmm-2019-12-12sit04spe0353par0436"
  ]
 },
 {
  "speech_id": "tbmm-2022-03-02sit08spe0139",
  "speaker": "Milletvekili",
  "date": "2022-03-02",
  "excerpt": "2000'li yıllarda enerji arzında yüzde 67,2 oranında dışa bağımlı olan ülkemiz, bugün, yüzde 74 oranında dışa bağımlı hâle gelmiştir ve özellikle Rusya'ya bağımlı hâle gelmiştir ve bu bağımlılığın bedeli 10 milyarlarca dolar; 2019 yılında ödediğimiz tutar 40 milyar dolardı, 2022 yılına gelindiğinde yükleneceğimiz bedeli",
  "passage_id": "tbmm-2022-03-02sit08spe0139-c04",
  "speaker_name": "Yasin Öztürk",
  "party": "IYI",
  "side": "opposition",
  "topic": "energy",
  "passage": "Dünya bu felaketleri yaşayarak gördü. Bildiğimiz gibi, Çernobil felaketi yanı başımızda yaşandı ve hâlâ, özellikle Karadeniz Bölgemizde yaşayan vatandaşlarımız bu felaketin sonuçlarını acı kayıplarla yüreğinde hissediyor. Buna rağmen, neden nükleer enerji? Çünkü ülkemiz, enerji kaynaklarının çeşitliliğine rağmen enerji ithalatçısı bir ülkedir. 2000'li yıllarda enerji arzında yüzde 67,2 oranında dışa bağımlı olan ülkemiz, bugün, yüzde 74 oranında dışa bağımlı hâle gelmiştir ve özellikle Rusya'ya bağımlı hâle gelmiştir ve bu bağımlılığın bedeli 10 milyarlarca dolar; 2019 yılında ödediğimiz tutar 40 milyar dolardı, 2022 yılına gelindiğinde yükleneceğimiz bedeli siz hesaplayın. Bununla birlikte, enerjide bu denli dışa bağımlı olmak zorunda mıyız? Türkiye, enerji kaynaklarına ulaşma imkânı bulunan ama iktidarın yanlış enerji politikaları nedeniyle bu kaynaklardan yeterince yararlanamayan bir ülke durumuna itilmiştir. Birçok ülkede enerji modeli üretim, tüketim ve yenilenebilir enerji üzerine kurulmaya başlanmıştır. Bakın, bu konuda bağımlılık zincirinden elindeki kaynaklarla kurtulmaya çalışan ve başarılı olan bir örnek vermek istiyorum: Almanya örneği. Bakınız, enerji üretimi için geçmişte nükleer enerji santrallerinden yararlanan Almanya, bu tercihini değiştirmiş, 2030 yılında yüzde 100 oranında yenilenebilir enerji kullanmayı hedeflemiştir, bunun için öncelik verdiği enerji kaynağı da güneş enerjisi. Almanya'dan 1,5 kat daha fazla güneşlenme süresine sahip olan ülkemizin neden böyle bir hedefi yok? Enerji için yüklendiğimiz milyarlarca doların bir kısmını sadece konutların çatı ve cephelerindeki elektrik üretimini yaygınlaştırmak için kullanamaz mıyız? Bu konuda bu uygulamayı teşvik edip finansman için destek olamaz mıyız? Geçtiğimiz haftalarda ülkemiz, enerjide dışa bağımlı olmamızdan kaynaklı bir enerji yokluğu felaketini yaşadı.",
  "para_ids": [
   "tbmm-2022-03-02sit08spe0139par0149"
  ]
 },
 {
  "speech_id": "tbmm-2016-02-18sit01spe0084",
  "speaker": "Milletvekili",
  "date": "2016-02-18",
  "excerpt": "Peki, Avrupa Birliği gibi bir sürecin içerisindeyken \"Avrupa Birliğindeki durum nedir?\" diye baktığımızda, Avrupa Birliğinde çalışan kadınların yaklaşık yüzde 56'sı ve özellikle hizmet sektöründe çalışan kadınların yüzde 82'si esnek çalışma sistemiyle karşı karşıyadır.",
  "passage_id": "tbmm-2016-02-18sit01spe0084-c01",
  "speaker_name": "Zehra Taşkesenlioğlu",
  "party": "AKP",
  "side": "government",
  "topic": "labor",
  "passage": "Peki, Avrupa Birliği gibi bir sürecin içerisindeyken \"Avrupa Birliğindeki durum nedir?\" diye baktığımızda, Avrupa Birliğinde çalışan kadınların yaklaşık yüzde 56'sı ve özellikle hizmet sektöründe çalışan kadınların yüzde 82'si esnek çalışma sistemiyle karşı karşıyadır. Yine, Avrupa Birliği çalışma sistemi içerisinde 2002 yılında yüzde 16,1 olan esnek çalışma sistemi içindeki birey sayısı 2015 yılında yüzde 19,1'e çıkmıştır. Bu da gösteriyor ki gelişen ve büyüyen ekonomilerde esnek çalışma sistemi özellikle önemli bir istihdam modeli olarak kabul edilmektedir. 1970'li yıllardan itibaren esnek çalışma modelini kabul eden Avrupa Birliği, bu anlamda farklı 5 tane direktif çıkarmış ve bu direktifler bugün Avrupa Birliğinin çalışma hayatını düzenleyen önemli direktifler hâline gelmiştir. Ayrıca, Avrupa Birliğinin temel dokümanları olan Beyaz Kitap, Amsterdam Antlaşması, Lüksemburg Sözleşmesi gibi sözleşmelerle esnek çalışma sistemleri ve özel istihdam büroları birer model olarak ülkelere tavsiye edilmektedir. Dünya Bankasının 2013 yılında ülkemiz için hazırlamış olduğu Türkiye İşbirliği Ülke Profili Görünümü Raporu'nda da belirttiği gibi, iş gücü piyasasındaki esnek çalışma sistemine geçilmesiyle ülkemizde katı olarak kabul edilen iş gücü piyasasına bu katılımın azaltılması sağlanacak, aynı zamanda iş gücü maliyetlerinde dengelemeler meydana getirilerek istihdam ortamının gelişmesine ve büyümesine katkı yapacaktır. Şunu da unutmamak lazım: AK PARTİ iktidarı, iktidara geldiği günden bugüne kadar kadınların özellikle istihdam alanında varlığını ve gelişimini sağlamak amacıyla gerek ulusal gerekse uluslararası alanda birtakım çalışmalar ve çabalar yürütmüştür.",
  "para_ids": [
   "tbmm-2016-02-18sit01spe0084par0607"
  ]
 },
 {
  "speech_id": "tbmm-2016-02-27sit04spe0476",
  "speaker": "Milletvekili",
  "date": "2016-02-27",
  "excerpt": "Gelelim değerli arkadaşlar, yine Türkiye Büyük Millet Meclisine sunmuş olduğumuz esneklikle ilgili, çalışma hayatıyla ilgili yasa tasarısına.",
  "passage_id": "tbmm-2016-02-27sit04spe0476-c00",
  "speaker_name": "Lütfi Elvan",
  "party": "AKP",
  "side": "government",
  "topic": "labor",
  "passage": "Gelelim değerli arkadaşlar, yine Türkiye Büyük Millet Meclisine sunmuş olduğumuz esneklikle ilgili, çalışma hayatıyla ilgili yasa tasarısına. Bununla ilgili olarak şunu arz etmek istiyorum: Süreklilik arz etmeyen işlerde genellikle kayıt dışı çalışan vatandaşların kayıt altına alınarak sosyal güvenceli bir şekilde istihdam edilmeleri sağlanacaktır. Dönemsellik arz eden iş artışları hâlinde, en fazla dört ay süreyle, özel istihdam bürosu aracılığıyla geçici iş ilişkisi kurulabilecektir. Nedir bu?\n\n\"Bu nedir?\" diye soracaksınız, onu söyleyeceğim.\n\nMüsaade edin açıklayayım.\n\nŞimdi düşünün değerli arkadaşlar, şekerleme imalathaneniz var ve bir bayram öncesi çok yoğun bir talep var. 50 işçi çalıştırıyorsunuz veya 20 işçi çalıştırıyorsunuz, hiç fark etmez. Bayram öncesi kısa süreli eleman çalıştırma zorunluluğumuz var. Şu anki çalışma sistemi nasıl? Şu anki çalışma sistemi şu: Bu işletmeler bu elemanları çalıştırıyorlar ama nasıl çalıştırıyorlar? Kayıt dışı çalıştırıyorlar. İşte bu özel istihdam büroları vasıtasıyla şu olacaktır: İki ay bile çalışsa özel istihdam büroları vasıtasıyla sigortalı olacaktır bu kişi, kayıt altına alınacaktır ve kayıt dışılığı azaltıcı, önemli bir unsur olarak ortaya çıkacaktır. Diğer yandan, evde çalışma imkanı, tele çalışma imkânı, uzaktan çalışma imkânını da getiren bir düzenlemeyi sizlere sunduk. Özellikle kadınlarımızın ve engellilerimizin kayıt altına alınması, bu tasarıyla gerçekleşecek olan hususların başında geliyor. Yine, değerli arkadaşlar, kadınlarımızın iş gücüne katılımında önemli artışlar söz konusu olmuştur. Kadınlarımızın istihdamının teşvikine yönelik, biliyorsunuz, geçtiğimiz dönemlerde sigorta pirimi işveren paylarının ödenmesi gibi çok önemli düzenlemeler yaptık ve bunun sayesinde kadınlarımızın iş gücüne katılım oranında çok önemli bir artış gerçekleştirilmiştir.",
  "para_ids": [
   "tbmm-2016-02-27sit04spe0476par0070",
   "tbmm-2016-02-27sit04spe0476par0073",
   "tbmm-2016-02-27sit04spe0476par0075",
   "tbmm-2016-02-27sit04spe0476par0077"
  ]
 },
 {
  "speech_id": "tbmm-2016-05-04sit04spe0222",
  "speaker": "Milletvekili",
  "date": "2016-05-04",
  "excerpt": "Bunun sonucunda da tasarı önümüze gelmiştir. Değerli milletvekilleri, tasarının özü, esnek çalışma ve uzaktan çalışmadır.",
  "passage_id": "tbmm-2016-05-04sit04spe0222-c01",
  "speaker_name": "Fahrettin Oğuz Tor",
  "party": "MHP",
  "side": "opposition",
  "topic": "labor",
  "passage": "Günümüzde, kitlesel üretimin iş bölümü ve tam günlü istihdam şeklini benimseyen üretim yapısının konjonktürel dalgalanmalara, ürün çeşitlemesine ve talep değişikliğine cevap vermedikleri sıkıntılar, farklı üretim arayışlarına yol açmıştır. Bu anlamda, esnek üretim anlayışı da bunlardan biri olarak karşımıza çıkmıştır. Avrupa'da sınırlı alanlarda ve sendikaların muvafakatiyle uygulanmaktadır. Esnek çalışma uygulamasıyla, tehlikeli, beğenilmeyen işlerde sadece göçmenlerin çalıştığını, genel olarak yerli nüfusun çalıştırılamadığını da belirtmek istiyorum. Değerli milletvekilleri, 64'üncü Hükûmet Eylem Planı'nda 10 ve 11 numaralı eylemler esnek çalışma ve özel istihdam bürolarıyla ilgilidir. Esnek çalışma ve özel istihdam bürolarına ilişkin 10 no. lu eylemde çalışma hayatına güvenli esneklik sağlayacak düzenlemeler yapılacağı, eylemin 21 Aralık 2015 tarihinde başlayacağı, 21 Mart 2016 tarihinde bitirileceği, iş gücü piyasalarına esneklik sağlayan çalışma biçimlerinin iş ve sosyal güvenlik mevzuatına ekleneceği, söz konusu mevzuat düzenlemelerinde Avrupa Birliği müktesebatı ve uygulamaların dikkate alınacağı, öncelikle mevcut esnek çalışma sistemindeki sorunların giderileceği, sonrasında yine esnek çalışma sistemlerinin geliştirileceği, bu kapsamda, kamu sektörü başta olmak üzere, söz konusu çalışma biçimlerine yönelik, çeşitli kurumlarda pilot uygulamalar gerçekleştirileceği belirtilmiştir. 11 no. lu eylem planında ise Avrupa Birliği norm ve standartlarında özel istihdam bürolarının faaliyetlerinin, geçici iş ilişkisini de içerecek şekilde genişletilmesi amacıyla mevzuat düzenlemelerinin tamamlanacağı, bu kapsamda, gerek Üçlü Danışma Kurulunda gerekse diğer sosyal diyalog mekanizmalarında konunun değerlendirilerek sonuçlandırılacağı açıklanmıştır. Bunun sonucunda da tasarı önümüze gelmiştir. Değerli milletvekilleri, tasarının özü, esnek çalışma ve uzaktan çalışmadır.",
  "para_ids": [
   "tbmm-2016-05-04sit04spe0222par0055"
  ]
 },
 {
  "speech_id": "tbmm-2016-05-04sit04spe0224",
  "speaker": "Milletvekili",
  "date": "2016-05-04",
  "excerpt": "Değerli milletvekilleri, öncelikle, bu yasa tasarısı özünde özel istihdam bürolarına işçi kiralama hakkıyla \"uzaktan çalışma\" adı altında evde çalışmaya ve turizm sektöründe denkleştirme süresinin uzatılmasına dair düzenlemeleri de içermektedir.",
  "passage_id": "tbmm-2016-05-04sit04spe0224-c03",
  "speaker_name": "Yakup Akkaya",
  "party": "CHP",
  "side": "opposition",
  "topic": "labor",
  "passage": "Ülkemizdeki sendikalaşmanın önündeki engeller ve yüksek kayıt dışılığın varlığını koruyan çalışma koşulları ortadayken, üstüne hiçbir somut gerekçe göstermeden, özel istihdam bürolarının getirilmesi çalışma yaşamına ciddi bir darbe olacaktır. Değerli milletvekilleri, öncelikle, bu yasa tasarısı özünde özel istihdam bürolarına işçi kiralama hakkıyla \"uzaktan çalışma\" adı altında evde çalışmaya ve turizm sektöründe denkleştirme süresinin uzatılmasına dair düzenlemeleri de içermektedir. Yasa tasarısının gerekçesine baktığımız zaman, her üç düzenleme de özünde iş gücü piyasasına esneklik getirmektedir. Bunların güvenceli esneklik olduğu söylenmektedir. Böylelikle işsizliğin azaltılacağı, kayıt dışı çalışanların kayıt içine alınacağı, bu yolla istihdamın artacağı, firmaların büyüyeceği, üretimin artacağı, uluslararası rekabetin artacağı, Avrupa ülkeleriyle rekabet edilebileceği vurgulanmaktadır. Ama, tasarı incelendiğinde bu gerekçelerin hiçbirinin gerçekçi olmadığı da görülecektir. Bu yasa tasarısı güvencesiz salt bir esneklik getirmektedir. Tasarıya baktığımız zaman, bu işçilerin iş güvencesi yoktur, işçinin istihdamının devam edeceğine ilişkin hiçbir düzenleme yoktur, istihdam güvencesi yoktur; işçilerin ücret, sosyal güvenlik hakları, genel sağlık sigortasına ilişkin düzenlemeler yoktur yani gelir güvencesi yoktur, sosyal güvencesi yoktur. Değerli milletvekilleri, yılda geçici olarak dört ay çalışan bir işçinin normal emekli olabilmesi için çalışması gereken yıl altmış yıl yani 65 yaşını doldursa dahi bu kişi emekli olamayacak, kısmi aylıklı olabilmek için ise 5.400 gün şartını ancak kırk beş yıl sonra yerine getirebilecektir. Bu yasa tasarısı emekliliği bu işçiler için hayal hâline getirmektedir. Yasa tasarısı emekçileri ticari bir sözleşmenin konusu hâline getiriyor, bunların sendikalaşma hakkı, toplu sözleşme hakkı ne yazık ki yok. Bu yasa tasarısı işverenler için de tam bir esneklik sağlarken emekçiler için sıfır güvence üstüne kurulmuştur.",
  "para_ids": [
   "tbmm-2016-05-04sit04spe0224par0089"
  ]
 },
 {
  "speech_id": "tbmm-2014-11-05sit03spe0094",
  "speaker": "Bakan",
  "date": "2014-11-05",
  "excerpt": "Sayın Öğüt'ün imam-hatip okullarında ücretsiz yemek verildiği, başka okullarda da bunun… Bu, imam-hatip okullarında verilen yemekler imam-hatip mezunlarının kurduğu Ensar Vakfı tarafından veriliyor, Millî Eğitim Bakanlığı tarafından verilmiyor, Ensar Vakfı tarafından veriliyor.\n\nÖyle anlaşılmıyor, doğru.",
  "passage_id": "tbmm-2014-11-05sit03spe0094-c01",
  "speaker_name": "Nabi Avcı",
  "party": "AKP",
  "side": "government",
  "topic": "education",
  "passage": "Bu bilginin yanlış olduğunu düşünüyorsanız doğrusunu söyleyin. Ben size Millî Eğitim Bakanı olarak aldığım bilgiyi veriyorum.\n\nDolayısıyla, dün burada verilen \"Kontenjan dolduğu hâlde, kayıt dönemi bittiği hâlde öğrenci kaydedildi.\" bilgisi, ikisi de yanlış. Üniversite genel sekreter meselesini söyledik. Sayın Öğüt'ün imam-hatip okullarında ücretsiz yemek verildiği, başka okullarda da bunun… Bu, imam-hatip okullarında verilen yemekler imam-hatip mezunlarının kurduğu Ensar Vakfı tarafından veriliyor, Millî Eğitim Bakanlığı tarafından verilmiyor, Ensar Vakfı tarafından veriliyor.\n\nÖyle anlaşılmıyor, doğru.\n\nYani, birçok yanlış anlaşılmaya neden oluyor. Sanki Millî Eğitim Bakanlığı belli okullara yemek verirken belli okullara vermiyormuş gibi algılanıyor, bu soru o bakımdan iyi oldu, teşekkür ederim. Yani, bu genel yanlış anlaşılmayı da düzeltmeye vesile olur diye ümit ediyorum. Ensar Vakfı imam-hatip mezunlarının kurduğu bir vakıf ve o vakıf mezun oldukları okullara yemek veriyor. Bu inşallah diğer okullarımızın mezunları için de iyi bir örnek teşkil eder, onlar da kendi okullarında benzer bir çalışmayı başlatırlar. Ama şu var: Taşımalı eğitimle gelen öğrencilere biz ayrıca Millî Eğitim Bakanlığı olarak veriyoruz. Geçen yıllarda orada bir adaletsizlik veya bir yakışıksız uygulama vardı. Taşımayla gelen öğrencilere veriliyordu, taşımayla gelmemiş olan öğrencilere yemek verilmiyordu. Şimdi, bu yıldan itibaren bir okulda taşımalı gelen öğrencilere yemek veriliyorsa, ihtiyacı olan, talep eden, taşımayla gelmeyen öğrencilere de o yemek imkânı veriliyor. Ataşehir'deki okulun durumunu araştıracağım. Manisa Fen Lisesiyle ilgili de bana bir…\n\nTamam, aldık notumuzu, onu araştıracağım.\n\nManisa Sosyal Bilimler Lisesiyle ilgili, orada yeni bir okul inşaatı var. Okul inşaatı bittiği zaman oraya taşınmak üzere geçici bir çözüm olarak yapıldığı söylenmişti.",
  "para_ids": [
   "tbmm-2014-11-05sit03spe0094par0195",
   "tbmm-2014-11-05sit03spe0094par0197",
   "tbmm-2014-11-05sit03spe0094par0201",
   "tbmm-2014-11-05sit03spe0094par0203",
   "tbmm-2014-11-05sit03spe0094par0208",
   "tbmm-2014-11-05sit03spe0094par0210"
  ]
 },
 {
  "speech_id": "tbmm-2022-06-09sit01spe0060",
  "speaker": "Milletvekili",
  "date": "2022-06-09",
  "excerpt": "Şartlı eğitim yardımıyla burs miktarlarını artırarak, burs alan öğrenci sayısını artırarak ve aynı zamanda bir pilot uygulama olarak Antep, Urfa ve Hatay'da başlattığımız ücretsiz yemek desteğiyle birlikte aynı zamanda öğrencilerimizin üzerindeki eğitim maliyetini de aşağı çekmeye çalıştık.",
  "passage_id": "tbmm-2022-06-09sit01spe0060-c02",
  "speaker_name": "Nazım Maviş",
  "party": "AKP",
  "side": "government",
  "topic": "education",
  "passage": "Değerli arkadaşlar, şu ana kadar sadece bu yıl destekleme yetiştirme kurslarımızdan 3 milyon öğrenci ücretsiz olarak yararlandı. EBA yani Eğitim Bilişim Ağı aracılığıyla bütün öğrencilerimiz istedikleri videolara, istedikleri dijital içeriklere en kolay şekilde ulaşabiliyorlar. Şartlı eğitim yardımıyla burs miktarlarını artırarak, burs alan öğrenci sayısını artırarak ve aynı zamanda bir pilot uygulama olarak Antep, Urfa ve Hatay'da başlattığımız ücretsiz yemek desteğiyle birlikte aynı zamanda öğrencilerimizin üzerindeki eğitim maliyetini de aşağı çekmeye çalıştık. FATİH Projesi'yle bütün okullarımızda akıllı tahtalar kurduk. Bütün okullarımızı internetle donattık, ders kitaplarını ücretsiz verdik. Millî Eğitimin kültür yayınlarına öğrencilerimizin dijital ortamda ulaşabileceği portalları öğrencilerimize açtık. Şimdi de yardımcı kaynakları öğrencilerimize ücretsiz vermek suretiyle eğitimde fırsat adaletini sağlayacak her adımı attık.\n\nBizi izlemeye devam edin. Eğitimde inşallah bugüne kadar attığımız bu olumlu adımlara yenilerini eklemek suretiyle Türkiye'yi yarınlara hep birlikte taşıyacağız. Hepinizi saygıyla selamlıyorum.",
  "para_ids": [
   "tbmm-2022-06-09sit01spe0060par0337",
   "tbmm-2022-06-09sit01spe0060par0341"
  ]
 },
 {
  "speech_id": "tbmm-2022-04-07sit04spe0270",
  "speaker": "Milletvekili",
  "date": "2022-04-07",
  "excerpt": "\"Eğitim\" dediniz, \"Kitaplar ücretsiz olacak.\" dediniz; hay hay, ücretsiz oldu ama okullar ücretli oldu, her okul ücretli oldu. \"Kayıtlar ücretsiz.\" diyorsunuz; veliler okulla gittiği gibi kayıt parası, aidat, bağış… \"İhbar edin.\" diyorsunuz. \"Ya, temizlik malzemesi alamıyoruz.\" diyorlar.",
  "passage_id": "tbmm-2022-04-07sit04spe0270-c01",
  "speaker_name": "Necdet İpekyüz",
  "party": "HDP",
  "side": "opposition",
  "topic": "education",
  "passage": "Yemek… Her gün gazeteleri açın veya haberleri açın \"Şu üniversitede, şu okulda öğrenciler zehirlendi, hastaneye taşındı.\" Peki, denetliyor muyuz? Biz biliyoruz ki bir öğrenci 13 liraya, 16 liraya 3 öğün beslenemez. \"Fiyatlar artsın.\" Peki, bu fiyatları denetliyor muyuz? Hayır, denetlemiyoruz. Geçenlerde de söyledim; 16 liraya Gercüş'te sabah kahvaltı yapacaksın, öğlen yemek yiyeceksin, ara öğün yiyeceksin, akşam yemek yiyeceksin ve sağlıklı bir genç, sağlıklı bir çocuk olacaksın ve bu eşit olacak. \"Eğitim\" dediniz, \"Kitaplar ücretsiz olacak.\" dediniz; hay hay, ücretsiz oldu ama okullar ücretli oldu, her okul ücretli oldu. \"Kayıtlar ücretsiz.\" diyorsunuz; veliler okulla gittiği gibi kayıt parası, aidat, bağış… \"İhbar edin.\" diyorsunuz. \"Ya, temizlik malzemesi alamıyoruz.\" diyorlar. Diyorlar ki: \"Bir poşete tuvalet kâğıdı, deterjan, temizlik malzemeleri koyun, getirin.\" veya \"Biz, okulda temizlik yapanın parasını veremiyoruz.\" Okul idaresi diyor ki: \"Para verin.\" Şimdi, bunları görmeyeceğiz, yemek ücretlerini artıracağız. Bizim, eğitimde kitapları ücretsiz vereceğimize en çok yoksulların, açlığın olduğu yerde, dezavantajlı yerlerde eğitimi özendirmemiz lazım, daha iyi beslememiz lazım. Bu \"taşımalı\" dediğimiz şey… 36 bin okul kapalı şu anda, Türkiye'de 36 bin tane okul kapalı. Bir düşünelim ya; 36 bin okul kapalı, bu köylerle ilgili ne yapabiliriz? Bu köyler en dezavantajlı, en çok ihtiyacı olan yerler ve biz diyoruz ki: Taşımalı da taşıyanın nasıl taşıdığı belli değil. Ama kent merkezinde siz kalkıp bakıyorsunuz bir yangın söndürücüsü var mı yok mu diye. Ya, biz HDP olarak -çalışmalarımızda- bir yere gittiğimizde…",
  "para_ids": [
   "tbmm-2022-04-07sit04spe0270par0357"
  ]
 },
 {
  "speech_id": "tbmm-2014-11-05sit03spe0088",
  "speaker": "Milletvekili",
  "date": "2014-11-05",
  "excerpt": "Teşekkür ediyorum Sayın Başkanım. Sayın Bakanım, dün de sormaya çalıştım ama biraz yarım kaldı. Bazı imam-hatip okullarının kapılarında \"ücretsiz servis\" ve \"ücretsiz yemek\" adı altında duyurular yer almaktadır. Bunu kimin verdiği de belli olmadığı için Millî Eğitim Bakanlığı tarafından verildiği düşünülmektedir.",
  "passage_id": "tbmm-2014-11-05sit03spe0088-c00",
  "speaker_name": "Kadir Gökmen Öğüt",
  "party": "CHP",
  "side": "opposition",
  "topic": "education",
  "passage": "Teşekkür ediyorum Sayın Başkanım. Sayın Bakanım, dün de sormaya çalıştım ama biraz yarım kaldı. Bazı imam-hatip okullarının kapılarında \"ücretsiz servis\" ve \"ücretsiz yemek\" adı altında duyurular yer almaktadır. Bunu kimin verdiği de belli olmadığı için Millî Eğitim Bakanlığı tarafından verildiği düşünülmektedir. Birçok okulun imam-hatibe çevrilmesi dolayısıyla yerlerinden yurtlarından olan, çocuklarını servislerle uzak yerlere yollamak zorunda kalan ailelerin birçoğu zorunluluktan dolayı bu imam-hatipleri tercih etmektedir. Bu konuda diğer okullara da servis ve yemek düşünülmekte midir? Onu sormak istiyorum. İkincisi: Ataşehir'de bir sokakta –soru önergesi olarak da verdim- Bakanlığınıza bağlı olduğu belli olmayan bir ana sınıfı, yuva var. Bu yuva kontrolünüz altında mıdır, değil midir? Bunu bir daha burada öğrenmek istiyorum çünkü dışarıda hiçbir belirti yoktur. Ataşehir'de bu çocuklarımız…",
  "para_ids": [
   "tbmm-2014-11-05sit03spe0088par0168"
  ]
 },
 {
  "speech_id": "tbmm-2011-11-17sit02spe0194",
  "speaker": "Milletvekili",
  "date": "2011-11-17",
  "excerpt": "Yine Kocaeli'den geçenler bilir, 1 metrekare yeşil alan yoktu. Kentlerimizde planlama yapılırken, normal standartlara göre kişi başına 10 metrekare yeşil alan olması gerekiyordu, maalesef 2002 yılında bu kişi başına 1 metrekareydi yeşil alan. Şu anda ne kadar oldu yeşil alan? Kişi başına 10 metrekareye çıktı.",
  "passage_id": "tbmm-2011-11-17sit02spe0194-c04",
  "speaker_name": "İlyas Şeker",
  "party": "AKP",
  "side": "government",
  "topic": "environment",
  "passage": "Kocaeli'de artık köylerde bile arıtma tesisi yapılmaya başlandı arkadaşlar. Şu anda 4 tane köyümüzde arıtma tesisi var ve diğer köylere de yapılıyor. Hedef 2012 yılı sonuna kadar bütün köylerde bunu bitirmek, amaç o. Bu arıtma tesislerinden günde 137 bin ton çamur çıkıyor arkadaşlar. Bu arıtma tesisleri olmasaydı, günde 137 bin ton çamur Körfez'e gidecekti. Düşünün Körfez'in gelecekteki hâlini. Ama bu AK PARTİ İktidarıyla birlikte, AK PARTİ yerel yönetimleriyle birlikte bunların hepsi ortadan kaldırıldı ve şu anda Kocaeli'deki nüfusun yüzde 93'ünün atık suları arıtıldıktan sonra artık deşarj edilmeye başladı. Bunlar gerçekten AK PARTİ İktidarının özellikle Kocaeli bölgesinde yapmış olduğu önemli çalışmalardan bir tanesidir. Yine, bu bölgede eskiden yeşillik yoktu. Yine Kocaeli'den geçenler bilir, 1 metrekare yeşil alan yoktu. Kentlerimizde planlama yapılırken, normal standartlara göre kişi başına 10 metrekare yeşil alan olması gerekiyordu, maalesef 2002 yılında bu kişi başına 1 metrekareydi yeşil alan. Şu anda ne kadar oldu yeşil alan? Kişi başına 10 metrekareye çıktı. Yani AK PARTİ İktidarıyla birlikte kişi başına 9 metrekare yeşil alan artırıldı arkadaşlar. Bununla birlikte, yine bu dönem içerisinde Kocaeli'de 5 milyon ağaç dikildi. Bu ne demektir biliyor musunuz? Kocaeli'de yaşayan herkesin artık en az 3,5 tane ağacı var yani Kocaeli'de yaşayan insanlar artık rahat. \"Benim bir tane dikili ağacım yok\" hiç kimse demiyor, bir tane değil, herkesin en az belediye tarafından ve Hükûmet tarafından yapılan çalışmalarla 3,5 tane dikili ağacı var.",
  "para_ids": [
   "tbmm-2011-11-17sit02spe0194par0548"
  ]
 },
 {
  "speech_id": "tbmm-2020-12-12sit01spe0027",
  "speaker": "Milletvekili",
  "date": "2020-12-12",
  "excerpt": "Gelişmiş ülkelerde kişi başına düşen yeşil alan ortalama 20 metrekare civarındadır. Yerel yönetimlerimiz, planlama çalışmalarında kişi başına düşen yeşil alan hedeflerini en az 15 metrekare olacak şekilde yapmalıdır. Kıymetli milletvekilleri, mutlaka gıda israfının önüne geçmeliyiz.",
  "passage_id": "tbmm-2020-12-12sit01spe0027-c03",
  "speaker_name": "Sadir Durmaz",
  "party": "MHP",
  "side": "government",
  "topic": "environment",
  "passage": "Bu sebeple dünya, sağlıklı beslenme ve spor yapma konularında ciddi devlet politikaları üretmektedir. Örneğin, bisiklet kullanımı ve yeni bisiklet yolları birçok ülkede yeni yatırımları tetiklemiştir. Biz de vatandaşlarımızı bisiklet kullanmaya ve spor yapmaya mutlaka teşvik etmeliyiz. Böylece, otomobil gerekmeden geniş kitlelere hareket serbestliği ve sosyalleşme imkânı sağlanmış olacaktır; ayrıca ve de en önemlisi karbon salınım oranımızda azalma sağlanarak hava kirliliğine karşı da mücadele etmiş olacağız. Bu nedenle, şehirlerimizde tespit edilen yer ve bölgelerde bisiklet yolları ve yayalaştırma projelerinin sayıları mutlaka artırılmalıdır. Değerli milletvekilleri, şehirlerimiz mutlaka yeterli düzeyde yeşil alana sahip olmalıdır. Dünya Sağlık Örgütü şehirlerde kişi başına düşen yeşil alanın en az 9 metrekare olması gerektiğini, 10 ila 15 metrekarenin ise ideal olduğunu belirtmektedir. Gelişmiş ülkelerde kişi başına düşen yeşil alan ortalama 20 metrekare civarındadır. Yerel yönetimlerimiz, planlama çalışmalarında kişi başına düşen yeşil alan hedeflerini en az 15 metrekare olacak şekilde yapmalıdır. Kıymetli milletvekilleri, mutlaka gıda israfının önüne geçmeliyiz. Gıda israfıyla mücadeleyi iklim değişikliğine karşı en optimal çözüm olarak ele almalı ve değerlendirmeliyiz. Şöyle ki gıda israfı yaklaşık 3,5 milyar ton karbondioksitin daha fazla yayılmasına sebebiyet vermektedir. Araştırmalara göre, ülkemizin millî gelirinin yaklaşık yüzde 15'i maalesef israf edilmektedir, bu da yaklaşık yıllık 500 milyar lira demektir. Yaşadığımız olağanüstü süreç, bize kaynaklarımızı korumanın ne denli önemli olduğunu somut olarak göstermiştir. Gıda atığı oluşmasını önlemek için \"Sadece ihtiyacın olanı al.\" gibi kampanyalar düzenleyerek toplumda farkındalık çalışmaları yapılmalı, vatandaşlarımızın konuya dikkati mutlaka çekilmelidir. İsrafın haram olduğunu unutmadan, ihtiyacımız kadarını almalı ve tüketmeliyiz.",
  "para_ids": [
   "tbmm-2020-12-12sit01spe0027par0248"
  ]
 },
 {
  "speech_id": "tbmm-2018-11-27sit02spe0233",
  "speaker": "Milletvekili",
  "date": "2018-11-27",
  "excerpt": "Değerli Başkanım, değerli milletvekilleri; İstanbul Büyükşehir Belediyesi tarafından her ilçe için ayrı ayrı hazırlanan planlarda kişi başına kaç metrekare yeşil alan hesaplanmıştır, şu andaki fiilî durum nedir? Soru iki: İstanbul ili Sultanbeyli ilçesinin ortasından TEM Otoyolu geçmektedir.",
  "passage_id": "tbmm-2018-11-27sit02spe0233-c00",
  "speaker_name": "Mahmut Tanal",
  "party": "CHP",
  "side": "opposition",
  "topic": "environment",
  "passage": "Değerli Başkanım, değerli milletvekilleri; İstanbul Büyükşehir Belediyesi tarafından her ilçe için ayrı ayrı hazırlanan planlarda kişi başına kaç metrekare yeşil alan hesaplanmıştır, şu andaki fiilî durum nedir? Soru iki: İstanbul ili Sultanbeyli ilçesinin ortasından TEM Otoyolu geçmektedir. Bu durum Sultanbeyli ilçesinin çevresini kirletmiyor mu? Sultanbeyli'nin bu çevre kirliliğinin önlenmesi için herhangi bir çalışmanız var mı? Teşekkür ediyorum. Saygılarımı sunarım.",
  "para_ids": [
   "tbmm-2018-11-27sit02spe0233par0261"
  ]
 },
 {
  "speech_id": "tbmm-2016-12-13sit08spe0488",
  "speaker": "Milletvekili",
  "date": "2016-12-13",
  "excerpt": "Halka açık yeşil alan açısından dünyadaki metropolleri kıyaslayan uluslararası bir araştırmaya göre İstanbul'da yeşil alan oranı sadece yüzde 2,2. Bu oran Londra'da yüzde 33, Madrid'de yüzde 35, Singapur'da yüzde 47, Moskova'da yüzde 54. İncelenen 33 metropol içinde İstanbul sondan 2'nci sırada yer alıyor.",
  "passage_id": "tbmm-2016-12-13sit08spe0488-c00",
  "speaker_name": "Didem Engin",
  "party": "CHP",
  "side": "opposition",
  "topic": "environment",
  "passage": "Sorum Orman ve Su İşleri Bakanına. Plansız büyüme, çarpık kentleşme ve partinizin yıllardır bitmek bilmeyen rant ve beton sevdası yüzünden dünyanın en güzel şehri İstanbul kuraklık tehlikesine adım adım yaklaşıyor. Halka açık yeşil alan açısından dünyadaki metropolleri kıyaslayan uluslararası bir araştırmaya göre İstanbul'da yeşil alan oranı sadece yüzde 2,2. Bu oran Londra'da yüzde 33, Madrid'de yüzde 35, Singapur'da yüzde 47, Moskova'da yüzde 54. İncelenen 33 metropol içinde İstanbul sondan 2'nci sırada yer alıyor. Yirmi iki yıldır yönettiğiniz İstanbul'un o eşsiz tarihî silüetini ranta kurban verdiniz, dilinizden eksik etmediğiniz padişahlarımızın ve evliyalarımızın kemiklerini sızlattınız. Bugün bir beton kente çevirdiğiniz İstanbul için vicdani ve manevi olarak suçluluk duygusu hissediyor musunuz?",
  "para_ids": [
   "tbmm-2016-12-13sit08spe0488par0326"
  ]
 },
 {
  "speech_id": "tbmm-2018-11-21sit06spe0397",
  "speaker": "Milletvekili",
  "date": "2018-11-21",
  "excerpt": "Çevrenin ömrünü kısaltan davranışlar arasında da plastik poşetlerin kullanımı çok büyük yer tutar. Çok yaygın olarak kullandığımız bu poşetlerin kontrollü olarak kullanımının azaltılması, geri dönüştürülmesi ve alternatif ürünlerin kullanımının teşviki gerekmektedir.",
  "passage_id": "tbmm-2018-11-21sit06spe0397-c03",
  "speaker_name": "Ayşe Sibel Ersoy",
  "party": "MHP",
  "side": "government",
  "topic": "environment",
  "passage": "Dünyada sanayileşmenin artmasıyla doğada çok büyük hasarlar meydana gelmiştir. Çevrenin ömrünü kısaltan davranışlar arasında da plastik poşetlerin kullanımı çok büyük yer tutar. Çok yaygın olarak kullandığımız bu poşetlerin kontrollü olarak kullanımının azaltılması, geri dönüştürülmesi ve alternatif ürünlerin kullanımının teşviki gerekmektedir. 1970'li yıllarla birlikte insan hayatına giren plastik poşet kullanımı, günümüzde ülkemiz başta olmak üzere, tüm dünyada -kullanım maliyeti çok ucuz olduğu için- düşüncesizce artmıştır. Geldiğimiz noktada, dünyada her yılda 5 trilyon civarında plastik poşet üretilirken her saniye 160 milyon poşetin kullanıldığı düşünülmekte, kullanılan poşetlerin ise yalnızca yüzde 1'inin geri toplandığı bilinmektedir. Bu rakamlara bakıldığında, insan sağlığı ve dünyayı paylaştığımız diğer canlıların daha sağlıklı bir ortam içinde yaşamaları gibi konular bizleri beklemektedir. Dünyada özellikle plastik sektöründe çok büyük önlemlerin alındığını görmekteyiz. Sadece Türkiye'de her sene 45 milyar poşet kullanılmaktadır, bu da kişi başına 450 tane poşet kullanılıyor demektir. Günümüzde okyanusta bulunan plastik poşetlerin miktarı Avrupa Kıtası'nın yüzey alanını geçmiş durumda. Poşetler çok ince oldukları için dalgaların etkisiyle çok küçük parçacıklara ayrılmakta ve bir süre sonra da mikro plastikler hâline dönüşmektedir. Neticede de bu balıklar bu plastikleri yiyorlar, biz de bu balıkları yiyoruz. Sonuçta, bu mikro parçalar besin zinciriyle insan vücuduna da geçmekte. Bu mikro parçalar sağlığımız için çok zararlıdır, başta kanser olmak üzere birçok hastalığa da neden olmaktadır; bu nedenle ivedilikle önlem alınması gerekmektedir. Plastik poşet kullanımı ne yazık ki yasaklanamıyor çünkü bunu üretenler var ve bu sektör önemli bir geçim kaynağı. Bu durumda da yapabileceğimiz tek şey belki de sadece caydırıcı nitelikte önlemler olacaktır.",
  "para_ids": [
   "tbmm-2018-11-21sit06spe0397par0041"
  ]
 },
 {
  "speech_id": "tbmm-2019-06-19sit01spe0002",
  "speaker": "Milletvekili",
  "date": "2019-06-19",
  "excerpt": "Problem olarak tartıştığımız hiçbir yaşamsal değeri olmayan, tek kullanımlık, milyonlarca tonda sürekli üretilip doğaya atılan plastiktir. Mesela, ortalama kullanım süresi on iki dakika olan ama doğada hiçbir zaman yok olmayacak olan milyonlarca plastik poşet gibi.",
  "passage_id": "tbmm-2019-06-19sit01spe0002-c01",
  "speaker_name": "Müşerref Pervin Tuba Durgut",
  "party": "AKP",
  "side": "government",
  "topic": "environment",
  "passage": "Denizlerdeki plastik kirliliği her yıl 100 bini aşan balina, yunus ve deniz kaplumbağasını ve 1 milyon deniz kuşunu öldürüyor. Buna rağmen yeryüzünün yaşam kaynağı okyanuslara her gün 8 milyona yakın plastik çöp eklemeye devam ediyoruz. Bilim insanları 2050 yılında denizlerde balıktan çok plastik atığın olacağını söylüyor. Peki, gelecek nesiller, çocuklarımız böyle bir dünyada yaşamayı hak ediyor mu? Sayın milletvekilleri, elbette ki plastikten tamamen arınmış bir dünya mümkün değildir, aksine plastiğin faydalı kullanım alanları, modern hayatta yaşamsal öneme sahiptir. Problem olarak tartıştığımız hiçbir yaşamsal değeri olmayan, tek kullanımlık, milyonlarca tonda sürekli üretilip doğaya atılan plastiktir. Mesela, ortalama kullanım süresi on iki dakika olan ama doğada hiçbir zaman yok olmayacak olan milyonlarca plastik poşet gibi. Sadece Türkiye'de her yıl 30-35 milyar plastik poşet üretiliyor ve Türkiye'de bir kişi yılda ortalama 440 adet plastik poşet kullanıyor. Hiç düşünmeden yaptığımız ve normalleştirdiğimiz bu alışkanlıklardan artık dönmek, gelecek nesillere borcumuzdur. Bunun için kişisel sorumluluk ve davranış değişimi çok önemli olsa da sadece birey temelli yaklaşımlarla her gün büyüyen bu çevre felaketiyle mücadele edemeyiz. Mücadelenin başarısı için organizasyonel, yasal ve politik düzlemde inisiyatiflere de ihtiyacımız var. İşte, bu yüzden plastik poşetlerin ücretlendirilmesine yönelik yapılan kanuni düzenleme çocuklarımızın yarınları için çok büyük bir kazanım olmuştur. Bu düzenlemeyle poşet kullanımında şimdiden yüzde 60'ları aşan bir düşüş yaşanmış olması doğru yolda olduğumuzu gösteriyor. Bu davranışların norm olarak yerleşebilmesi için biz politika yapıcıların çevre sağlığını siyasetüstü bir konu olarak değerlendirip güç birliği içinde çalışmamız gerektiğine inanıyorum. Sözlerime son verirken yüce Meclisi saygıyla selamlıyorum.",
  "para_ids": [
   "tbmm-2019-06-19sit01spe0002par0010"
  ]
 },
 {
  "speech_id": "tbmm-2018-11-21sit06spe0402",
  "speaker": "Milletvekili",
  "date": "2018-11-21",
  "excerpt": "Hadi paralı poşet uygulamasıyla plastik poşet kullanımını yüzde 90 azalttınız diyelim, yine 675 milyon lira para halkın cebinden gidecek. Çevreyi korumak için mi yoksa sarayda efuli ya da ejder suyu içilmek için mi hazineye gelir kaydedilecek? Değerli milletvekilleri, unutmayalım, plastik doğada yok olmamaktadır.",
  "passage_id": "tbmm-2018-11-21sit06spe0402-c02",
  "speaker_name": "Gülizar Biçer Karaca",
  "party": "CHP",
  "side": "opposition",
  "topic": "environment",
  "passage": "Öncelikle \"Poşetleri paralı yapacağız. Bisiklet yolları yapıyoruz.\" şeklinde pazarlanmaya çalışılan bu kanun değişikliği teklifinin içeriğine baktığımızda, maalesef alışageldiğimiz şekilde doğa değil, rant politikalarının kokularını ve izlerini görmekteyiz. Bir kere şunu net olarak ifade edelim: Torba kanunu bu kez plastik poşete koydunuz ve çevreyi koruma kandırmacasıyla topluma pazarlamaya çalışıyorsunuz. Belki bilmiyorsunuzdur, size hatırlatmak isterim. Aslında, poşetlerin parayla satılmasına ilişkin düzenleme yine AKP, Adalet ve Kalkınma Partisi tarafından 2017 yılında yürürlüğe giren Ambalaj Atıklarının Kontrolü Yönetmeliği'nde düzenlenmekteydi. Bu yönetmelikte \"Plastik torbalar, 1/1/2019 tarihinden itibaren mesafeli sözleşmeler ile yapılan satışlar da dâhil olmak üzere satış noktalarında kullanıcıya veya tüketiciye ücretsiz temin edilemez…\" düzenlemesi yer almaktadır. Peki, poşetlerin parayla satılmasına ilişkin düzenleme 1/1/2019'da yürürlüğe girecek ise bugün bu kanunun teklifinde \"Poşetleri parayla satıyoruz, çevreye atık salımını azaltıyoruz.\" diyerek neden bu düzenlemeye çevreseverlik, doğa dostu bir görünüm kazandırmaya çalışıyorsunuz? Bu tekliften anlaşılıyor ki aslında derdiniz atık falan değil. Bakanlığın açıklamalarına göre ülkemizde yılda 45 milyar poşet kullanılmaktadır. Bu hesaba göre, bu teklif uyarınca, 15 kuruştan 6 milyar 75 milyon lira para halktan toplanacak. Aslında aklımıza şu gelmiyor değil: Hazinenin boşalmış olan kasası ve ekonomik kriz acaba buradan toplanacak -poşetlerden toplanacak- parayla aşılmak mı isteniyor? Hadi paralı poşet uygulamasıyla plastik poşet kullanımını yüzde 90 azalttınız diyelim, yine 675 milyon lira para halkın cebinden gidecek. Çevreyi korumak için mi yoksa sarayda efuli ya da ejder suyu içilmek için mi hazineye gelir kaydedilecek? Değerli milletvekilleri, unutmayalım, plastik doğada yok olmamaktadır.",
  "para_ids": [
   "tbmm-2018-11-21sit06spe0402par0102"
  ]
 },
 {
  "speech_id": "tbmm-2022-06-09sit03spe0119",
  "speaker": "Milletvekili",
  "date": "2022-06-09",
  "excerpt": "En yoğun görülen plastik türleri ise ambalaj ve borularda kullanılan polipropilen, şişelerde kullanılan PET ve kıyafetlerde kullanılan naylon olduğu ortaya çıktı. Bu plastikler solunumla vücudumuza girmekte ve vücutta hava yollarından geçerek akciğerin en derin bölgesine yerleşmektedir.",
  "passage_id": "tbmm-2022-06-09sit03spe0119-c02",
  "speaker_name": "Orhan Çakırlar",
  "party": "IYI",
  "side": "opposition",
  "topic": "environment",
  "passage": "Araştırmayla insanların günlük yaşamları çerçevesinde mikroplastikleri emdikleri ve bu miktarların kanda ölçülebilir olduğu kesin olarak kanıtlandı. Aynı araştırmaya göre bebek dışkısında bulunan mikroplastik oranı yetişkinlerin 10 katıdır. Nisan 2022'de İngiltere'deki Hull Üniversitesinin yürüttüğü bir diğer araştırmaya göreyse deney yapılan 13 akciğer dokusu örneğinden 11'inde plastik parçacıkların bulunduğu belirlendi. En yoğun görülen plastik türleri ise ambalaj ve borularda kullanılan polipropilen, şişelerde kullanılan PET ve kıyafetlerde kullanılan naylon olduğu ortaya çıktı. Bu plastikler solunumla vücudumuza girmekte ve vücutta hava yollarından geçerek akciğerin en derin bölgesine yerleşmektedir. Peki, bizim ülkemizde durum nedir? Maalesef, kısa bir süre önce İngiltere'den geri dönüşüm için gönderilen plastik atıkların Adana'da yakılmak suretiyle yok edilmeye çalışıldığına şahit olduk.\n\nİngiltere'nin kendi vatandaşlarının solumasına engel olmak adına gönderdiği plastik ambalaj ve poşetlerin ülkemizde yakılıp karbon salımına katkıda bulunmasını halkımıza reva mı görüyorsunuz? Artık idareimaslahat yerine köklü çözümlere yönelmemiz gerekmektedir. Plastik poşetleri paralı yapmak yerine onları tamamen hayatımızdan çıkarmalıyız. Bunların yerine içinde hiçbir türlü plastik madde bulunmayan bez çantalara ve cam şişelere yönelmenin iyi bir başlangıç olacağı kanaatini taşıyor, Genel Kurulu saygıyla selamlıyorum.",
  "para_ids": [
   "tbmm-2022-06-09sit03spe0119par0099",
   "tbmm-2022-06-09sit03spe0119par0107"
  ]
 },
 {
  "speech_id": "tbmm-2012-06-19sit04spe0208",
  "speaker": "Bakan",
  "date": "2012-06-19",
  "excerpt": "Oysa 28'inci maddede \"İşyerine, sarhoş veya uyuşturucu madde almış olarak gelmek ve işyerinde alkollü içki veya uyuşturucu madde kullanmak yasaktır.\" diyor. Önerge veriliyor \"İşyerine sarhoş gelinmez.\" deniyor. Zaten var düzenleme. E, burada şimdi 84'üncü madde kaldırılıyor İş Kanunu'nda.",
  "passage_id": "tbmm-2012-06-19sit04spe0208-c00",
  "speaker_name": "Faruk Çelik",
  "party": "AKP",
  "side": "government",
  "topic": "labor",
  "passage": "Sayın Başkanım, az önce Hatibin yaptığı değerlendirme, gerçekten maddeyi tam anlayamamasından kaynaklanan çok farklı bir değerlendirme yaptı. Yine biraz önce verilen önergede, 28'inci maddede iş yerine nasıl geleceği düzenlemesi var iken, o düzenleme olmasına rağmen yeni bir madde getirildi. Oysa 28'inci maddede \"İşyerine, sarhoş veya uyuşturucu madde almış olarak gelmek ve işyerinde alkollü içki veya uyuşturucu madde kullanmak yasaktır.\" diyor. Önerge veriliyor \"İşyerine sarhoş gelinmez.\" deniyor. Zaten var düzenleme. E, burada şimdi 84'üncü madde kaldırılıyor İş Kanunu'nda. Onun yerine, atıfta bulunan 25'inci madde var İş Kanunu'nda. Oradaki kaldırılan hükümler 25'inci maddeye dercediliyor yani işverenin haklı fesih ile ilgili meydana gelen boşluk 25'inci maddeye taşınıyor. Konu anlaşılmayınca sanki çok farklı bir şey yapılıyormuş gibi takdim ediliyor. Onun için, bu önergelere katılamıyoruz. Çok da sağlıklı bir çalışmanın ürünü önergeler olmadığını maalesef söylemek durumundayım. Burada değerlendirmek, konuşmak hepimizin, hepinizin hakkıdır, saygı duyuyorum ama öyle bir takdim oluyor ki sanki ciddi, büyük bir yanlışlık varmış gibi takdim edildiği için bu düzeltmeyi yapmak durumunda kaldım. Önergeye katılamıyoruz.",
  "para_ids": [
   "tbmm-2012-06-19sit04spe0208par0507"
  ]
 },
 {
  "speech_id": "tbmm-2012-06-19sit05spe0254",
  "speaker": "Bakan",
  "date": "2012-06-19",
  "excerpt": "Aynı böyle söyledi.\n\nŞimdi, böyle dediniz…\n\nŞimdi, madde 2: \"Bu Kanun; kamu ve özel sektöre ait bütün işlere ve işyerlerine, bu işyerlerinin işverenleri ile işveren vekillerine, çırak ve stajyerler de dâhil olmak üzere tüm çalışanlarına faaliyet konularına bakılmaksızın uygulanır.\"",
  "passage_id": "tbmm-2012-06-19sit05spe0254-c00",
  "speaker_name": "Faruk Çelik",
  "party": "AKP",
  "side": "government",
  "topic": "labor",
  "passage": "Sayın Başkanım, yine burada, kürsüde az önce Hatip önemli bazı hitaplarda bulundu, ithamlarda bulundu. Mesela \"işçi düşmanı\" gibi filan bir ifade, bir kavram kullanıldı. Bu düzenlemelerin tümü çalışma hayatının önündeki engelleri kaldırmaya dönüktür, bir. Ve özellikle şunu üzerine basa basa ifade ettiler: \"Bu yasanın kapsamında stajyer ve çıraklar yoktur.\" dediler. Aynı böyle söyledi.\n\nŞimdi, böyle dediniz…\n\nŞimdi, madde 2: \"Bu Kanun; kamu ve özel sektöre ait bütün işlere ve işyerlerine, bu işyerlerinin işverenleri ile işveren vekillerine, çırak ve stajyerler de dâhil olmak üzere tüm çalışanlarına faaliyet konularına bakılmaksızın uygulanır.\"",
  "para_ids": [
   "tbmm-2012-06-19sit05spe0254par0149",
   "tbmm-2012-06-19sit05spe0254par0151",
   "tbmm-2012-06-19sit05spe0254par0154"
  ]
 },
 {
  "speech_id": "tbmm-2020-11-11sit08spe0210",
  "speaker": "Milletvekili",
  "date": "2020-11-11",
  "excerpt": "Oysa yönetmeliğe göre 100 ila 150 çalışanı olan iş yerlerinde emzirme odası, 150'den çok kadın çalışanı olan iş yerlerinde de 0-6 yaş çocuklar için kreş zorunluluğu var. Zorunlu ama çoğu işyerinde de denetlenmediği için bu kurala uyulmuyor. Peki, çocuk bakımı konusunda bu hizmet yeterli mi? Değil.",
  "passage_id": "tbmm-2020-11-11sit08spe0210-c01",
  "speaker_name": "Gamze Taşcıer",
  "party": "CHP",
  "side": "opposition",
  "topic": "labor",
  "passage": "Yine TÜİK verilerine göre, 3 yaşın altında çocuğu olan her 4 kadından yalnızca 1'i istihdama katılabiliyor ki bu, geçen senenin oranı. Peki, Sayın Bakanın bahsettiği çocuk bakım hizmetlerini nasıl artıracaksınız? Örneğin ben iki yıldır kamudaki kreş sayılarını soruyorum, iki seferdir önergeme cevap verilmedi. Bilgi Edinme'den bilgiyi edinemedik. Sayın Bakana komisyonlarda iki kez sormama rağmen hâlâ cevap alamadık. Dolayısıyla, sayısını bilmediğiniz bir kurumla ilgili nasıl bir çalışma yapacaksınız tabii bu da merak konusu. Bakanlık, kamudaki kreş sayısını bilmediği gibi özel kreş sayısında da bize verdiği sayıyla bugünkü sayıda maalesef bir geriye gidiş söz konusu. Oysa yönetmeliğe göre 100 ila 150 çalışanı olan iş yerlerinde emzirme odası, 150'den çok kadın çalışanı olan iş yerlerinde de 0-6 yaş çocuklar için kreş zorunluluğu var. Zorunlu ama çoğu işyerinde de denetlenmediği için bu kurala uyulmuyor. Peki, çocuk bakımı konusunda bu hizmet yeterli mi? Değil. Çünkü bu konuyla ilgili biz Cumhuriyet Halk Partisi olarak da bir kanun teklifi verdik. Kadın sayısına endekslenmiş olması hem kreşlerin artmamasına neden oluyor hem de bakım hizmetlerini yalnızca kadının yükü olarak gören bir anlayışı yansıtıyor. Zorunluluk kesinlikle toplam çalışan sayı üzerinden olmalı çünkü bakım hizmeti ebeveynlerin ortak sorumluluğu. Bu sorumluluğu sadece kadınlara yüklediğinizde kadın, çocuk bakımı nedeniyle hem çalışma hayatına dâhil olamıyor hem de sosyal hayatı kısıtlanıyor.",
  "para_ids": [
   "tbmm-2020-11-11sit08spe0210par0297"
  ]
 },
 {
  "speech_id": "tbmm-2016-01-20sit05spe0357",
  "speaker": "Milletvekili",
  "date": "2016-01-20",
  "excerpt": "Yani yarı zamanlı çalışmada, burada da o var ama bunu çok daha fazla geliştirerek bu işlerin hepsinde… Mesela, işte, şu kadar sayıda eleman çalıştıranlara kreş açma zorunluluğu getiriliyor. Hayır, bence bizim hiçbir firmaya kreş açma zorunluluğu getirmememiz lazım.",
  "passage_id": "tbmm-2016-01-20sit05spe0357-c03",
  "speaker_name": "Erhan Usta",
  "party": "MHP",
  "side": "opposition",
  "topic": "labor",
  "passage": "Yani onların iş kurmasına yönelik olarak… Mesela, işte, yüzde 50'si hibe girişimci desteği vermeyi biz taahhüt ediyorduk. İstihdam edilebilirliklerini geliştirmemiz lazım kadınlarımızın. Ev hanımlarına yönelik mesleki becerilerinin kazandırılması lazım. Bunlar da önümüzdeki dönemde bizim de beklediğimiz, bizim de bu konuda üzerinde çalışacağımız hususlar, kanun teklifleriyle veya önergelerle. Şimdi, bir yandan kadın istihdamını artırmamız lazım, diğer taraftan da tabii, nüfus artışımızı da belli seviyede tutmamız gerekiyor. Aslında bu ikisi arasında bir optimizasyon, bir denge yapılması lazım çünkü dengeli bir şekilde yapmadığımız zaman alacağımız tedbirler kadınlarımızı istihdam piyasasının dışına itebilir, bundan da kaçınmamız lazım. Dolayısıyla, burada ilke olarak yapmamız gereken şey, bir defa, devlet tarafında problem olmaz yani her türlü esnekliği sağlayabiliriz, imkânları verebiliriz, iş güvenceleri var ancak esnekliği çok artırdığımız zaman özel sektör, kadını çalıştırmaktan kaçınabilir. Bu sefer, tabii, burada denetimleri etkin yapmamız lazım. Yani kadınlarımıza verilen bu hakların özel sektör, firmalar tarafından istismar edilmesinin önlenmesi lazım. Diğer taraftan da bu bir devlet politikası madem, devlet olarak yükü de özel sektörün üzerine bırakmamak lazım, devletin bu yükü üstlenmesi lazım. Yani yarı zamanlı çalışmada, burada da o var ama bunu çok daha fazla geliştirerek bu işlerin hepsinde… Mesela, işte, şu kadar sayıda eleman çalıştıranlara kreş açma zorunluluğu getiriliyor. Hayır, bence bizim hiçbir firmaya kreş açma zorunluluğu getirmememiz lazım. Bu, devletin bir görevidir, devletin politikaları gereği yapılan bir şeydir. Zaten rekabetin zorlaştığı, firmalarımızın zor durumda olduğu bir ortamda ve kayıt dışılığın çok yüksek olduğu bir ortamda bu tür eşik değerler koyduğumuzda firmalar ya istihdamını artırmıyor ya da kayıt dışı çalıştırıyor.",
  "para_ids": [
   "tbmm-2016-01-20sit05spe0357par0076"
  ]
 },
 {
  "speech_id": "tbmm-2022-02-02sit01spe0197",
  "speaker": "Milletvekili",
  "date": "2022-02-02",
  "excerpt": "Cumhuriyet Halk Partisi grup önerisi üzerine grubumuz adına söz aldım. Bütün konuşmacılar hukuktan bahsetti ama bir yargısız infazla hem İçişleri Bakanlığımızı hem de MOBESE kameralarını yerden yere vurdular. Bir kere MOBESE kameralarından görüntünün çıktığıyla ilgili sabit bir bilgi kimsenin elinde şu anda yok.",
  "passage_id": "tbmm-2022-02-02sit01spe0197-c00",
  "speaker_name": "Ahmet Özdemir",
  "party": "AKP",
  "side": "government",
  "topic": "law_and_crime",
  "passage": "Cumhuriyet Halk Partisi grup önerisi üzerine grubumuz adına söz aldım. Bütün konuşmacılar hukuktan bahsetti ama bir yargısız infazla hem İçişleri Bakanlığımızı hem de MOBESE kameralarını yerden yere vurdular. Bir kere MOBESE kameralarından görüntünün çıktığıyla ilgili sabit bir bilgi kimsenin elinde şu anda yok. İstanbul'da, İstanbul Büyükşehir Belediyesinin elinde 90 bin MOBESE kamerası var arkadaşlar, bu bir ama ben size bir şeyden bahsedeceğim.\n\nÜç dakika sabredin arkadaşlar, üç dakika. Bakın, yargısız infaz yaptınız ama Ekrem İmamoğlu dedi ki: \"Ben cumhuriyet savcılığına suç duyurusunda bulundum.\" Anayasa'nın 138'inci maddesi açık, yargıya intikal etmiş bir konuda burada araştırma önergesi verilmez aslında ama siz hem suç duyurusunda bulundunuz hem de bugün burada geldiniz, İçişleri Bakanımızı ve İçişleri Bakanlığı personelini yargıladınız, infaz ettiniz gitti. Ben size başka bir şey söyleyeyim arkadaşlar, burada gözünüzden kaçan çok önemli bir şey var: Kimse Ekrem İmamoğlu'nun nerede yemek yediğine bakmadı. Bir gazeteci \"tweet\" attı, arkasından bütün CHP'liler \"Yalan söylüyorsunuz.\" dedi ona ve arkasından da işin gerçeği ortaya çıktı.\n\nBaşka bir şey var, başka bir şey.\n\n2008 yılında Amerika Birleşik Devletleri Başkan Yardımcısı Dick Cheney AK PARTİ karşısında Deniz Baykal'ın tutunamadığından bahsediyordu, \"Birini bulmak lazım.\" diyordu, on ay sonra Kemal Kılıçdaroğlu geldi. 2018 yılında Joe Biden dedi ki: \"Muhalefeti desteklemeliyiz, AK PARTİ'yi devirmek için yeni varyasyonlar yapmalıyız.\" Şimdi de İngiltere Büyükelçisi gelmiş, İmamoğlu'yla çok stratejik görüşmeler yapmış. Bakın, İmamoğlu ne diyor biliyor musunuz? \"En az karla mücadele kadar önemliydi. Türkiye-İngiltere ilişkilerini konuştuk.\" Galiba artık o, Türkiye üzerinde hesap yapanlar yeni aktör olarak kendilerine yeni birini bulmuşlar; bunun ilerleyen aşaması olabilir.",
  "para_ids": [
   "tbmm-2022-02-02sit01spe0197par0934",
   "tbmm-2022-02-02sit01spe0197par0937",
   "tbmm-2022-02-02sit01spe0197par0941",
   "tbmm-2022-02-02sit01spe0197par0946"
  ]
 },
 {
  "speech_id": "tbmm-2013-10-02sit02spe0042",
  "speaker": "Milletvekili",
  "date": "2013-10-02",
  "excerpt": "Şeylere gelince, doğrudur, ona da katılıyoruz, aldığım bilgiler o çerçevede. Oradaki bazı gruplar MOBESE kameralarını çalışmaz hâle getirmişler. Bilahare İstanbul Valiliği hemen bu kameraları tamir ettirmiş. O aradaki bir kameranın kırılmasından dolayı bir boşluk da var. Şu anda nedir, o yörede yapılanı da söyleyeyim.",
  "passage_id": "tbmm-2013-10-02sit02spe0042-c03",
  "speaker_name": "Oğuz Kağan Köksal",
  "party": "AKP",
  "side": "government",
  "topic": "law_and_crime",
  "passage": "Gözaltına alınan kişilerin sorgulanmasında, bunlardan Hasan Ferit Gedik'in öldürülmesi ve 3 şahsın da yaralanmasıyla ilişkili olduğu tespit ediliyor ve biraz daha sorgulama devam ediyor, 02/10/2013 yani bugün sabah, sorgulama neticesinde alınan bilgiler doğrultusunda -ki silahları denize attığını söylüyorlar- Tuzla sahilinde dalgıçlarımız tarafından yapılan arama sonucunda silahlar da ele geçiriliyor. Yani, bir noktada önce başlayan tutuklamalar daha sonra yakalama ve silahların da bulunmasıyla delillendirilerek bir noktaya getirildi. Bunu da burada ifade etmek istiyorum, dün sabah olduğu için belki bilgi yoktur.\n\nSonra, şunu anlatacağım, tabii, \"önlem\" dediniz, hemen söyleyeyim: Gene, yapılan operasyonlar neticesinde, baktığımızda, zaman içerisinde, aynı yerde 15 ruhsatsız tabanca,1 tüfek, çok sayıda fişek ve 1 kilogram uyuşturucu madde ele geçirilmiş durumda. Yani operasyonlar devamlı yapılıyor ama başta da söylediğim gibi, uyuşturucu önemli bir rant kaynağıdır. Kolay kolay insanlar bu ranttan vazgeçmek istemezler. Her operasyon ertesi gün uyuşturucuyu bıçakla keser gibi kesmiyor tabii. Ayrıca, oradaki birkaç grubun da kendi aralarındaki mücadelesi de bu işin içerisinde. Şu anda polis teşkilatı özellikle konunun üzerine yoğun bir şekilde gitmiş vaziyette. Şeylere gelince, doğrudur, ona da katılıyoruz, aldığım bilgiler o çerçevede. Oradaki bazı gruplar MOBESE kameralarını çalışmaz hâle getirmişler. Bilahare İstanbul Valiliği hemen bu kameraları tamir ettirmiş. O aradaki bir kameranın kırılmasından dolayı bir boşluk da var. Şu anda nedir, o yörede yapılanı da söyleyeyim. Özellikle bu mahallede, çevik kuvvet, özel harekât ve ilçe emniyet görevlileri tarafından, yeni bir program dâhilinde güvenlik tedbirleri artırılmış durumdadır.",
  "para_ids": [
   "tbmm-2013-10-02sit02spe0042par0179",
   "tbmm-2013-10-02sit02spe0042par0182"
  ]
 },
 {
  "speech_id": "tbmm-2013-10-02sit02spe0040",
  "speaker": "Milletvekili",
  "date": "2013-10-02",
  "excerpt": "Polis devriye çizelgesi var. Gülsuyu Gülensu'yla ilgili geceleyin devriye gezme çizelgesi tutulmamıştır. Gülsuyu Gülensu'da mevcut olan 3 tane MOBESE kamerası vardır. MOBESE kameralarını uyuşturucu çeteleri kırmaktadır, kırılmıştır, devre dışıdır. Geceleyin ve gündüz bu MOBESE kameraları…",
  "passage_id": "tbmm-2013-10-02sit02spe0040-c03",
  "speaker_name": "Mahmut Tanal",
  "party": "CHP",
  "side": "opposition",
  "topic": "law_and_crime",
  "passage": "Peki, çıkıp içinizden \"Efendim, gidiyor, gerçekleri söylemiyorsunuz.\" diyebilirsiniz. İçimizde emniyette görev yapmış olan milletvekilleri var. Polis devriye çizelgesi var. Gülsuyu Gülensu'yla ilgili geceleyin devriye gezme çizelgesi tutulmamıştır. Gülsuyu Gülensu'da mevcut olan 3 tane MOBESE kamerası vardır. MOBESE kameralarını uyuşturucu çeteleri kırmaktadır, kırılmıştır, devre dışıdır. Geceleyin ve gündüz bu MOBESE kameraları… Gayet rahat, halkı gündüzün ortasında silahla tehdit eden uyuşturucu çeteleri âdeta orada halka sürekli gözdağı veriyorlar ve halk da bundan korkuyor, sanki burada bunların arkasında emniyet güçleri var diyor. Gücünü emniyetten almazsa bunlar nasıl olur, gündüzün ortasında kameranın altında silahını gösterebilir? Kameralar… Nurettin Sözen Parkı var değerli arkadaşlar. Bir de, Gülsuyu son durakta bu kamera kayıtları çalışmıyor. Ve bu kamera kayıtları çalışıyorsa, emniyet mensupları burada geziyorlarsa bu kamera kayıtlarından bunların görülmesi lazım. Bu kamera kayıtları da çalışmadığı için uyuşturucu çeteleri burada cirit atıyor. Peki, burada kusur kimde? Kusur Emniyet Müdürlüğünde, kusur İçişleri Bakanlığında. Vatandaşımız… Arkadaşımız diyor, kaymakamlık orada bulunan mahalle muhtarlarıyla normal koşullarda güvenlik toplantısı yapması gerekirken güvenlik toplantılarını yapmıyor ve o kaymakamın da tayini çıktı ancak daha önceki Emniyet Müdürlüğü, mahallelerle ilgili güvenlik konusunu görüşmek isteyen mahalle muhtarlarına ilçe emniyet müdürlüğü randevu da vermemiş, randevu da vermedikleri için, maalesef burada vatandaşın aklına şu geliyor: Bu çetelerin arkasında emniyet gücü var deniyor. Onun için, ben, burada tüm emniyet mensuplarını zan altında bırakmak istemiyorum, iyi niyetli insanları tenzih ediyorum, iyi niyetli kamu görevlilerini tenzih ediyorum ama burada ağır bir hizmet kusurunun olduğu aşikâr çünkü bu son hadiselerden önce cumhuriyet başsavcılığına verilmiş olan şikâyet dilekçesi de var. Şikâyet dilekçesinde…",
  "para_ids": [
   "tbmm-2013-10-02sit02spe0040par0148"
  ]
 },
 {
  "speech_id": "tbmm-2013-06-04sit01spe0068",
  "speaker": "Milletvekili",
  "date": "2013-06-04",
  "excerpt": "Kameralar, şehirde suç işlendiği zaman, suçluların ve delillerin yakalanması için konulmuştur. Eğer, polisler caddelerde o silahlarla, su tanklarıyla, biber gazlarıyla hukuksuz bir işlem yapmıyorlarsa ana caddelerdeki o kameralar, o mobesalar niçin devre dışı bırakılır Sayın Bakan?\n\nTahrip edildiği için…",
  "passage_id": "tbmm-2013-06-04sit01spe0068-c00",
  "speaker_name": "Mahmut Tanal",
  "party": "CHP",
  "side": "opposition",
  "topic": "law_and_crime",
  "passage": "Sayın Bakan, gece, İstiklal Caddesi'nde biz dolaşırken ve polislerin o hışımlı saldırılarıyla birlikte kameraların hepsi kapalıydı. Kameralar, şehirde suç işlendiği zaman, suçluların ve delillerin yakalanması için konulmuştur. Eğer, polisler caddelerde o silahlarla, su tanklarıyla, biber gazlarıyla hukuksuz bir işlem yapmıyorlarsa ana caddelerdeki o kameralar, o mobesalar niçin devre dışı bırakılır Sayın Bakan?\n\nTahrip edildiği için… Yalan söylüyorsunuz!\n\nHepsi tahrip değil, yalan söylüyorsunuz siz!\n\nBana silah çekildiği zaman o delilleri kararttınız siz!\n\nOnun için, ben, hakla birlikte Boğaz'da yürüdüm, halkla birlikte bir daha Boğaz'da yürüyeceğim. Sizin o \"çapulcu\" dediğiniz halkla yürüdüm. Eğer, o halka çapulcu diyorsanız ben de o çapulculardan birisiyim.\n\nAma, bilin ki, bu ülke, bu halk, bu vatandaş ülkesine sahip çıkacak, çapulcu vatandaşa sahip çıkacak.\n\nBiz, sizin bu diktatörlüğünüze son vereceğiz, son vereceğiz diktatörlüğünüze.",
  "para_ids": [
   "tbmm-2013-06-04sit01spe0068par0235",
   "tbmm-2013-06-04sit01spe0068par0238",
   "tbmm-2013-06-04sit01spe0068par0241",
   "tbmm-2013-06-04sit01spe0068par0243",
   "tbmm-2013-06-04sit01spe0068par0245",
   "tbmm-2013-06-04sit01spe0068par0251",
   "tbmm-2013-06-04sit01spe0068par0253"
  ]
 },
 {
  "speech_id": "tbmm-2020-06-02sit03spe0134",
  "speaker": "Milletvekili",
  "date": "2020-06-02",
  "excerpt": "Cumhuriyet Halk Partisinin grup önerisi hakkında söz aldım, AK PARTİ Grubu adına. Sınavları önce temmuza aldık sonra neden tekrar Haziranın 27-28'ine çekilmesi -YKS'de ve LGS'de- konusunu gündeme getirdik? Şimdi, dünyada ilk defa karşılaşılan, bu boyutta bir pandemiden bahsediyoruz.",
  "passage_id": "tbmm-2020-06-02sit03spe0134-c00",
  "speaker_name": "Orhan Erdem",
  "party": "AKP",
  "side": "government",
  "topic": "education",
  "passage": "Şehit olan askerlerimize Allah'tan rahmet, şu an yaralı olanlara acil şifalar diliyorum ve rahmetli Genel Başkan Ahmet Tekdal'ı da burada anmak istiyorum. Cumhuriyet Halk Partisinin grup önerisi hakkında söz aldım, AK PARTİ Grubu adına. Sınavları önce temmuza aldık sonra neden tekrar Haziranın 27-28'ine çekilmesi -YKS'de ve LGS'de- konusunu gündeme getirdik? Şimdi, dünyada ilk defa karşılaşılan, bu boyutta bir pandemiden bahsediyoruz. Hükûmet, haklı olarak -o kargaşa içerisinde önce sağlık sisteminin çalıştığını görmek, vakaların sayısını azaltmak gerekiyordu- çok ciddi kararlar aldı ve normalleşmeyi sağlayacak günleri bize gösterdi. Aldığı her kararda da Bilim Kurulunun önerilerini yerine getirdi. Bilim Kurulu önce bu sınavların ertelenmesini önerdi, normalleşmeyle birlikte de öne alındı. Şimdi biz burada, çocukların psikolojisiyle daha fazla oynamayalım. Bu çocuklar -2,5 milyon- sınava girecek. Temmuz ayında sınav yapılmasını Yıldırım Bey, İsmail Bey, eğitimi bilenler içine sindirebilir mi? Bu bir tedbir kararıydı. O sıcakta, siz bu çocukları nasıl sınava alacaksınız? 700 bin yükseköğretim sınavında, 200 bin LGS'de görevli bulmanız gerekiyor. Talep olmazsa öğretmenleri zorla başlarına nasıl dikeceksiniz? Bunların hepsi hesap edilerek planlanmış şeyler ve öğrencilerimize bir avantaj sağlandı. İlk defa bir dönemin müfredatı konmadı, büyük bir avantaj. Yine, 190 puanlık merkezî sınavla girmede 10 puanlık düşüşle en az 200 bin öğrenciye avantaj sağlandı ve salonların çoğaltılması tedbirleriyle, bu normalleşmenin ilk adımlarıyla adımlar atıldı. Şimdi, durup dururken, hani normalleşmeyi görmüşken temmuzda sınav yapmanın bir anlamı var mı? O sıcakta, o görevli bulamama ve birçok başka problemin içinde. Burada bizim bakmamız gereken, ölçme ve değerlendirmede bir sıkıntı var mı? Yok. Hatta avantajlar var.",
  "para_ids": [
   "tbmm-2020-06-02sit03spe0134par0172"
  ]
 },
 {
  "speech_id": "tbmm-2020-06-10sit02spe0088",
  "speaker": "Milletvekili",
  "date": "2020-06-10",
  "excerpt": "Türkiye'de LGS ve YKS'de 4 milyon çocuğumuzu korumak için Bilim Kurulunun kararıyla sınavlar ertelendi. Bu erteleme tarihi kesin değildi, kesin olsa ÖSYM, sınav sorularını hazırlama grubunun kapalı ortama girme tarihini de açıklardı.",
  "passage_id": "tbmm-2020-06-10sit02spe0088-c00",
  "speaker_name": "Orhan Erdem",
  "party": "AKP",
  "side": "government",
  "topic": "education",
  "passage": "İYİ PARTİ Grubunun önerisi üzerinde AK PARTİ Grubu adına söz almış bulunmaktayım. Geçen hafta da aynı konuda konuşmuştuk CHP'nin önerisinde. Bir kere, bu sınav durup dururken ertelenmedi. Seyri belli olmayan bir salgınla dünya karşılaştı, sokaklarda yerlere düşerek ölen insanları gördük, ülkelerin sağlık sistemleri çöktü. Türkiye'de LGS ve YKS'de 4 milyon çocuğumuzu korumak için Bilim Kurulunun kararıyla sınavlar ertelendi. Bu erteleme tarihi kesin değildi, kesin olsa ÖSYM, sınav sorularını hazırlama grubunun kapalı ortama girme tarihini de açıklardı. Bu bir tedbir tarihiydi ve sonradan, sağlık sistemi dünyada çok örnek bir şekilde Türkiye tarafından yürütüldü, bu işi götürülebileceğimiz anlaşılınca tekrar bir hafta sonrasına tarih açıklandı. Bunların hepsi Bilim Kurulunun kararıyla yapıldı. Bu sınav bir başka sınava benzemiyor. Sınavın öncesinde hazırlık için kırk beş gün kapalı ortama giren heyet var. Arkasından bir ayda sınav sonuçları açıklanıyor. Tercihler, kayıtlar, ek yerleştirmeler; kırk beş gün-iki ay da böyle bir süreç var, eylülün ikinci yarısında bitiyor. Eylülde, temmuz sonunda yapacağınız bir sınav; yeni dönemin, okulların üç ay sonra açılması demek. Tabii ki bir tehdit varsa bunların hepsi dikkate alınır ama kontrol altına aldıysanız -Allah göstermesin- yeni bir salgın gelmediği takdirde, büyümediği takdirde bu sınavlar tarihinde yapılacak. İYİ PARTİ \"çocukların sınav kaygısı, yoğun endişe\" diyor, geçen hafta da aynı şeyi konuştuk, biz iki haftadır üst üste bu yoğun endişeyi, bu kaygıyı artırıyoruz. Çocukların üzerinden bu kaygıyı alalım, bu sınav tarihinde yapılacak, bu iş bitmiştir, bunun kararını Bilim Kuruluna dayanarak yetkililer vermiştir ve çocuklarımıza da hiçbir dönemde olmayan avantajlarla.",
  "para_ids": [
   "tbmm-2020-06-10sit02spe0088par0462"
  ]
 },
 {
  "speech_id": "tbmm-2020-06-02sit03spe0126",
  "speaker": "Milletvekili",
  "date": "2020-06-02",
  "excerpt": "Çocuklarımızın böyle şeyler konuşması… Ben bir öğretmen olarak bundan hicap duyuyorum. YKS ve LGS'ye girecek çocuklar korktuklarını, psikolojik sorun yaşadıklarını, hazırlıklarını yapamadıklarını döne döne anlatıyorlar.",
  "passage_id": "tbmm-2020-06-02sit03spe0126-c00",
  "speaker_name": "Yıldırım Kaya",
  "party": "CHP",
  "side": "opposition",
  "topic": "education",
  "passage": "Millî Eğitim Bakanlığı kendi bünyesinde yaptığı sınavları erteledi. 6 Haziranda yapacağı Bursluluk Sınavı'nı 5 Eylül 2020 tarihine erteledi, Kalfalık ve Ustalık Sınavını ise ağustosun sonuna erteledi. Millî Eğitim Bakanlığı kendi yapacağı sınavları ertelerken neden YKS sınavları bir ay geriye çekildi, bunun izahatı orta yerde duruyor. Covid-19 riski varsa LGS'ye girecek çocuklar için de YKS'ye girecek gençler için de o gün sokaklara çıkacak milyonlar için de bu tehlike devam ediyor. Sosyal mesafe kurallarını hayata geçirebilmeniz için sınavların 80 metrekarelik sınıflarda yapılması gerekiyor ama siz de biliyorsunuz ki bizim sınıflarımızın en büyüğü 40 metrekarelik. Bu sınıflarda bu sınavların yapılması mümkün değil. Diğer yandan, LGS ve YKS'nin haziran ayında yapılmama nedeninin turizm sektörüyle ve Turizm Bakanının otelleriyle ilgili olduğu, öğrenciler arasında konuşuluyor. Çocuklarımızın böyle şeyler konuşması… Ben bir öğretmen olarak bundan hicap duyuyorum. YKS ve LGS'ye girecek çocuklar korktuklarını, psikolojik sorun yaşadıklarını, hazırlıklarını yapamadıklarını döne döne anlatıyorlar. Değerli milletvekilleri, bu çağrım sizlere; bir siyasetçi kimliğiyle çağrı yapmıyorum, bir öğretmen kimliğimle konuşuyorum, bir baba kimliğimle konuşuyorum: İçinizde torunu, çocuğu YKS sınavına girecekler var, ben eminim ki evinizde sizin başınızın etini yiyorlar \"Bu koşullarda biz bu sınava hazırlanamıyoruz.\" diyorlar. Bu çocukların feryadını duyalım. Gelin, bugün siyaseti bir kenara bırakalım; Adalet ve Kalkınma Partisi, Cumhuriyet Halk Partisi, Halkların Demokratik Partisi, Milliyetçi Hareket Partisi, İYİ PARTİ hep birlikte 3,5 milyon çocuğumuzun sesine kulak verelim. Ne olur buna kulak versek, bu çocukların sorununu çözsek? Yani temmuzun sonunda bu sınav yapılsa neyi kaybederiz? Kaybedeceğimiz hiçbir şey yok. Eğer buna uymaz, bu kuralları yok sayarsak kaybedeceğimiz çocuklarımız olabilir.",
  "para_ids": [
   "tbmm-2020-06-02sit03spe0126par0131"
  ]
 },
 {
  "speech_id": "tbmm-2020-06-10sit02spe0057",
  "speaker": "Milletvekili",
  "date": "2020-06-10",
  "excerpt": "Bu sene LGS'ye 1,8 milyon, YKS'ye ise 2,5 milyon öğrenci girecek. Millî Eğitim Bakanlığı kendi bünyesinde yaptığı sınavları ertelerken bu sınavların ertelenmemesi demek, 4,3 milyon öğrencinin ve ailelerinin hayatının riske atılması demek.",
  "passage_id": "tbmm-2020-06-10sit02spe0057-c00",
  "speaker_name": "Bekir Başevirgen",
  "party": "CHP",
  "side": "opposition",
  "topic": "education",
  "passage": "Teşekkür ederim Sayın Başkan. Pandemi süreci devam ederken yapılmak istenen LGS ve YKS sınavlarının ertelenmesi hakkındaki teklifimiz geçen hafta AKP ve MHP oylarıyla reddedildi. Bu sene LGS'ye 1,8 milyon, YKS'ye ise 2,5 milyon öğrenci girecek. Millî Eğitim Bakanlığı kendi bünyesinde yaptığı sınavları ertelerken bu sınavların ertelenmemesi demek, 4,3 milyon öğrencinin ve ailelerinin hayatının riske atılması demek. Gelecekleri bir sınava bağlı olan çocuklarımızın şimdi, o sınav yüzünden hayatlarını riske atmak vicdanlara sığmaz. Bu sınavların daha uygun bir tarihe ertelenmesi hâlen bütün öğrencilerimizin ortak talebidir. Bakanlığın sınavda uygulanacak tedbirleri açıklamak yerine, öğrencilerimizin bu haklı çağrısını dikkate almasını ve sınavların ileri bir tarihe ertelenmesini tekrar talep ediyoruz. Teşekkür ederim. BAŞKAN- Sayın Tutdere...",
  "para_ids": [
   "tbmm-2020-06-10sit02spe0057par0269"
  ]
 },
 {
  "speech_id": "tbmm-2018-10-17sit01spe0030",
  "speaker": "Milletvekili",
  "date": "2018-10-17",
  "excerpt": "O, başta gıda olmak üzere, giyim, barınma, eğitim, sağlık, altyapı, kültür, değerler, ortak yaşama ve bunun gibi ihtiyaçları olan kutsal bir varlıktır. Yoksulluğun etkili olduğu yerde ilerleme sağlanamaz. Yoksulluğun zorladığı hayatlar genelde acımasız olur. Yoksulluk insanları marjinalleştirebilir.",
  "passage_id": "tbmm-2018-10-17sit01spe0030-c00",
  "speaker_name": "İmran Kılıç",
  "party": "AKP",
  "side": "government",
  "topic": "social_welfare",
  "passage": "Teşekkür ederim Sayın Başkanım. Bugün Dünya Yoksullukla Mücadele Günü'dür. \"Yoksulluk, toplam gelirin biyolojik varlığın devamı için gerekli olan giyecek, yiyecek ve bunun gibi asgari düzeydeki fiziki ihtiyaçları karşılamaya yetmemesi\" denmişse de yoksulluğu sadece bu yönüyle değerlendirmemeli, insan sadece fiziki olarak ele alınmamalıdır. O, başta gıda olmak üzere, giyim, barınma, eğitim, sağlık, altyapı, kültür, değerler, ortak yaşama ve bunun gibi ihtiyaçları olan kutsal bir varlıktır. Yoksulluğun etkili olduğu yerde ilerleme sağlanamaz. Yoksulluğun zorladığı hayatlar genelde acımasız olur. Yoksulluk insanları marjinalleştirebilir. İnsanların bilgi ve bakış açıları anlamlı ve kalıcı bir çözüm için hayati önem taşımaktadır. Yoksulluğun tüm şekilleri yok edilmeli, hedef herkes için refahın sağlanması olmalıdır. İnsanlığın en büyük düşmanı cehalet, fakirlik ve ihtilaftır.",
  "para_ids": [
   "tbmm-2018-10-17sit01spe0030par0123"
  ]
 },
 {
  "speech_id": "tbmm-2021-10-27sit01spe0050",
  "speaker": "Milletvekili",
  "date": "2021-10-27",
  "excerpt": "Afet zamanlarında milletinin yanına ilk önce koşan Kızılay, yüz elli üç yıldır yurt dışında da pek çok ülkede, gıda başta olmak üzere her türlü yardım çalışmalarını yürütmektedir. Kızılayın hayati öneme sahip faaliyetlerinin başında kan hizmetleri gelmektedir.",
  "passage_id": "tbmm-2021-10-27sit01spe0050-c00",
  "speaker_name": "Ali Cumhur Taşkın",
  "party": "AKP",
  "side": "government",
  "topic": "social_welfare",
  "passage": "Teşekkür ederim Sayın Başkan. 1868'de kurulan Türk Kızılayı, yardım ve hizmetleri karşılıksız, kamu yararına çalışan, millî bir gönüllü sosyal hizmet kuruluşumuzdur. Kurulduğu yıldan bu yana toplumsal dayanışmayı sağlamak, sosyal refahın gelişmesine katkıda bulunmak, yoksul ve muhtaç insanlara barınma, beslenme ve sağlık yardımı ulaştırmak gibi çalışmalar yapmaktadır. Afet zamanlarında milletinin yanına ilk önce koşan Kızılay, yüz elli üç yıldır yurt dışında da pek çok ülkede, gıda başta olmak üzere her türlü yardım çalışmalarını yürütmektedir. Kızılayın hayati öneme sahip faaliyetlerinin başında kan hizmetleri gelmektedir. Ülkemizin ihtiyacı olan kan gönüllü ve sürekli bağışlardan Kızılay vasıtasıyla karşılanmaya çalışılmakta olup bu vesileyle tüm vatandaşlarımızı Kızılaya kan bağışında bulunmaya davet ediyor, Genel Kurulu saygıyla selamlıyorum.",
  "para_ids": [
   "tbmm-2021-10-27sit01spe0050par0201"
  ]
 },
 {
  "speech_id": "tbmm-2012-03-29sit01spe0094",
  "speaker": "Milletvekili",
  "date": "2012-03-29",
  "excerpt": "TÜRK-İŞ tarafından yapılan Açlık ve Yoksulluk Sınırı Araştırması'nın 2012 Mart ayı sonuçlarına göre, 4 kişilik bir ailenin sağlıklı, dengeli ve yeterli beslenebilmesi için yapması gereken gıda harcaması tutarı yani açlık sınırı 954,40 lira.",
  "passage_id": "tbmm-2012-03-29sit01spe0094-c04",
  "speaker_name": "Mustafa Kalaycı",
  "party": "MHP",
  "side": "opposition",
  "topic": "social_welfare",
  "passage": "TÜRK-İŞ tarafından yapılan Açlık ve Yoksulluk Sınırı Araştırması'nın 2012 Mart ayı sonuçlarına göre, 4 kişilik bir ailenin sağlıklı, dengeli ve yeterli beslenebilmesi için yapması gereken gıda harcaması tutarı yani açlık sınırı 954,40 lira. Gıda harcamasıyla birlikte giyim, konut, ulaşım, eğitim, sağlık ve benzeri ihtiyaçlar için yapılması zorunlu diğer harcamaların toplam tutarı yani yoksulluk sınırı ise 3.108, 78 liradır. Bu verilere göre, emekli, dul ve yetimlerin tamamı yoksulluk sınırının altında, tamamına yakını da açlık sınırının altında aylık almaktadır. AKP Hükûmeti emeklilere hep umut vermiştir ancak emeklileri sürekli aldatmış ve hayal kırıklığına uğratmıştır. Emeklilere banka promosyonu verileceğini söylemiş ancak bunu da vermemiştir. Emekliler arasındaki maaş adaletsizliğini gidereceğini vadetmesine karşın intibak konusunda da emeklilerimiz aldatmacaya konu edilmiştir. Çıkarılan kanun, 2000 yılı sonrası SSK emeklilerini, BAĞ-KUR emeklileri kapsamamış, Emekli Sandığı ile SSK ve BAĞ-KUR emekli aylıkları arasındaki eşitsizlikleri hiç dikkate almamıştır. Kanunun kapsadığı emeklilerin hakkının da 2013 yılında verilmesi öngörülmüş, haklarına bir yıl daha el konulmuştur. Meclis araştırmasına destek verdiğimizi belirtiyorum, tekrar saygılar sunuyorum.",
  "para_ids": [
   "tbmm-2012-03-29sit01spe0094par0697"
  ]
 },
 {
  "speech_id": "tbmm-2022-03-16sit01spe0095",
  "speaker": "Milletvekili",
  "date": "2022-03-16",
  "excerpt": "4.250 lira. Yani devletin resmî kurumunun ortaya koyduğu, sadece gıda ihtiyacı için verilen rakam asgari ücretin üzerinde. Ailelerin tek ihtiyacı gıda değil; kirası, elektriği, suyu, okul parası, yol parası derken bir sürü masrafı var.",
  "passage_id": "tbmm-2022-03-16sit01spe0095-c01",
  "speaker_name": "Erhan Usta",
  "party": "IYI",
  "side": "opposition",
  "topic": "social_welfare",
  "passage": "4.250 lira. Yani devletin resmî kurumunun ortaya koyduğu, sadece gıda ihtiyacı için verilen rakam asgari ücretin üzerinde. Ailelerin tek ihtiyacı gıda değil; kirası, elektriği, suyu, okul parası, yol parası derken bir sürü masrafı var. Dolayısıyla bunun mutlak suretle bir dikkate alınması lazım; bu, ülkemizin geldiği fakirleşmeyi gösteriyor. Hatta burada bu hesabı bir de şöyle yapmak lazım: 2020 yılında fitre 27 liraydı -her şeye el attıkları gibi, her şeyi bozdukları gibi Diyanete de müdahale eden bir Hükûmet vardı- 2021'e gelindiğinde çok yüksek gıda enflasyonuna rağmen fitre 27 liradan 28 liraya çıkmıştı. Dolayısıyla 2020 yılına göre baz aldığımızda, son iki yılda yüzde 95 gıda enflasyonu var. Efendim, bu hesap üzerinden yaptığımızda da 53 lira olması gerekiyor 1 kişinin günlük ihtiyacı. 53x4x30 dersek 6.360 liraya geliyor; aslında olması gereken rakam da bu. Şu andaki gelirlerin ne kadar düşük olduğunu göstermesi açısından ben bunu sizin dikkatinize sunmak istiyorum. İki gündür Sayın Nebati'den bir kısım açıklamalar var, bugün ve dün açıklamaları oldu. Yani tabii, bunları hakikaten insan üzülerek dinliyor.\n\nÇünkü Sayın Başkan, Hazine ve Maliye Bakanlarının konuşmasının piyasaya güven vermesini beklersiniz. Yani öyle bir konuşur ki o konuştuğu zaman \"Hakikaten ya, tamam, bak, benim kafamda bir endişe vardı ama yani işler iyi gidecek demek ki bu ülkede.\" filan dersiniz. Ya, bizim Hazine ve Maliye Bakanı konuşunca bir miktar güven kırıntısı varsa o da kayboluyor.",
  "para_ids": [
   "tbmm-2022-03-16sit01spe0095par0293",
   "tbmm-2022-03-16sit01spe0095par0299"
  ]
 },
 {
  "speech_id": "tbmm-2014-07-17sit10spe0290",
  "speaker": "Milletvekili",
  "date": "2014-07-17",
  "excerpt": "Asgari ücret ne kadar?\n\nDeğil. Sen asgari ücreti öğren de gel.\n\n891 lira.\n\nNet olarak, evet, net.\n\nBrüt 1.134 lira.\n\nSen asgari ücreti bilmiyorsun ki daha.\n\nAsgari ücreti bilmiyorsun, asgari ücreti öğren de gel.\n\nSen asgari ücreti yanlış söylüyorsun.",
  "passage_id": "tbmm-2014-07-17sit10spe0290-c00",
  "speaker_name": "Yılmaz Tunç",
  "party": "AKP",
  "side": "government",
  "topic": "labor",
  "passage": "Asgari ücret ne kadar?\n\nDeğil. Sen asgari ücreti öğren de gel.\n\n891 lira.\n\nNet olarak, evet, net.\n\nBrüt 1.134 lira.\n\nSen asgari ücreti bilmiyorsun ki daha.\n\nAsgari ücreti bilmiyorsun, asgari ücreti öğren de gel.\n\nSen asgari ücreti yanlış söylüyorsun.",
  "para_ids": [
   "tbmm-2014-07-17sit10spe0290par0108",
   "tbmm-2014-07-17sit10spe0290par0110",
   "tbmm-2014-07-17sit10spe0290par0112",
   "tbmm-2014-07-17sit10spe0290par0114",
   "tbmm-2014-07-17sit10spe0290par0116",
   "tbmm-2014-07-17sit10spe0290par0118",
   "tbmm-2014-07-17sit10spe0290par0120",
   "tbmm-2014-07-17sit10spe0290par0122"
  ]
 },
 {
  "speech_id": "tbmm-2021-11-18sit01spe0040",
  "speaker": "Milletvekili",
  "date": "2021-11-18",
  "excerpt": "Kara yollarımızı açık tutmak için çalışmalarını özveriyle sürdürmektedirler fakat işçiler arasında bir ayrım vardır. Aynı işi yapan, aynı kademe ve derecede olan işçiler arasında ücret konusunda büyük farklılık vardır. 2005'ten sonra işe girenlerin yevmiyeleri 2005'ten önce işe girenlerin yaklaşık yarısıdır.",
  "passage_id": "tbmm-2021-11-18sit01spe0040-c00",
  "speaker_name": "Sefer Aycan",
  "party": "MHP",
  "side": "government",
  "topic": "labor",
  "passage": "Sayın Başkan, Karayolları Genel Müdürlüğünün merkez ve taşra teşkilatında çalışan tüm işçiler, özveriyle çalışmaktadır. Kara yollarımızı açık tutmak için çalışmalarını özveriyle sürdürmektedirler fakat işçiler arasında bir ayrım vardır. Aynı işi yapan, aynı kademe ve derecede olan işçiler arasında ücret konusunda büyük farklılık vardır. 2005'ten sonra işe girenlerin yevmiyeleri 2005'ten önce işe girenlerin yaklaşık yarısıdır. Toplu sözleşmelerde de yevmiye artışı yüzde olarak verildiğinden artıştan faydalanmada da eşitsizlik olmaktadır ve fark açılmaktadır, aynı işi yapanlar artışlardan da farklı yararlanmaktadır. Karayolları çalışanları bu durumdan rahatsızdır. Aynı işi yapanın aynı ücreti alması ilkesi gereği kurumlarda aynı işi yapanların ücretleri de eşit olmalıdır, çalışanlar arasındaki farklılıklar giderilmelidir, iş yerinde huzur için ücret farklılığı giderilmelidir diyoruz, saygılar sunuyorum.",
  "para_ids": [
   "tbmm-2021-11-18sit01spe0040par0165"
  ]
 },
 {
  "speech_id": "tbmm-2017-06-06sit01spe0008",
  "speaker": "Milletvekili",
  "date": "2017-06-06",
  "excerpt": "Teşekkür ediyorum Sayın Başkan. Staj yapan bazı meslek gruplarının staj süreleri sigorta başlangıcı sayılmakta, fiilî çalışmaya dayanmayan askerlik ve doğum gibi nedenler borçlanılarak sigorta başlangıcı sayılmaktadır ancak verilen bu borçlanma hakkı meslek lisesi öğrencileri olarak staj yapanlara tanınmamaktadır.",
  "passage_id": "tbmm-2017-06-06sit01spe0008-c00",
  "speaker_name": "Fatma Kaplan Hürriyet",
  "party": "CHP",
  "side": "opposition",
  "topic": "labor",
  "passage": "Teşekkür ediyorum Sayın Başkan. Staj yapan bazı meslek gruplarının staj süreleri sigorta başlangıcı sayılmakta, fiilî çalışmaya dayanmayan askerlik ve doğum gibi nedenler borçlanılarak sigorta başlangıcı sayılmaktadır ancak verilen bu borçlanma hakkı meslek lisesi öğrencileri olarak staj yapanlara tanınmamaktadır. Bu, Anayasa'mızda yer alan eşitlik ilkesine aykırı bir düzenlemedir. Madem meslek lisesi öğrencilerimiz herhangi bir sigorta koluna dayandırılmadan sigortasız bir şekilde çalıştırılıyor, o zaman meslek liselilere staj zorunluluğunun yasal bir zemini de bulunmamaktadır ve bu durum evrensel eşitlik ilkelerine aykırılık teşkil etmektedir. Bu yasal çarpıklık ve yaşanan ve bu aykırılık nedeniyle, çırak ve stajyer olarak çalışan emekçiler mağdur edilmektedir ne yazık ki. Bu konuda gerekli düzenlemelerin yapılmasını ve yaşanan çarpıklığa son verilerek mağduriyetlerin giderilmesini talep ediyoruz.",
  "para_ids": [
   "tbmm-2017-06-06sit01spe0008par0069"
  ]
 },
 {
  "speech_id": "tbmm-2016-07-20sit03spe0069",
  "speaker": "Milletvekili",
  "date": "2016-07-20",
  "excerpt": "\"3308 sayılı Kanun kapsamındaki çıraklar ile meslek lisesinde okumaktayken ve yükseköğrenimleri sırasında zorunlu staja tabi tutulan öğrencilerin çıraklık ve staj süreleri bu maddenin birinci fıkrasının (k) bendine göre yapılan borçlanmalarda sigortalılığın başlangıç tarihi staj ve çıraklığa başlandığı tarihtir.\" diye",
  "passage_id": "tbmm-2016-07-20sit03spe0069-c00",
  "speaker_name": "Ömer Fethi Gürer",
  "party": "CHP",
  "side": "opposition",
  "topic": "labor",
  "passage": "Sayın Başkan, çıraklık, kalfalık belgesi bulunanlar ile staj yaptıkları sabit olan ve sigorta girişleri bu çalışma süreçlerinde başlamayan tüm çocuk ve gençlerin bu haktan yararlanmalarını kapsayacak düzenlemeyle, hak kaybı yaşamakta olan kişilerin sorunlarının aşılması gerektiğini düşünüyorum. Sosyal Sigortalar ve Genel Sağlık Sigortası Kanunu'nun 41'inci maddesinin birinci fıkrasına eklenmek üzere \"3308 sayılı Kanun kapsamındaki çıraklar ile meslek lisesinde okumaktayken ve yükseköğrenimleri sırasında zorunlu staja tabi tutulan öğrencilerin çıraklık ve staj süreleri bu maddenin birinci fıkrasının (k) bendine göre yapılan borçlanmalarda sigortalılığın başlangıç tarihi staj ve çıraklığa başlandığı tarihtir.\" diye kanun teklifi verdim. Bu konuda Bakanlık olarak düşüncenizi öğrenmek istiyorum. Çıraklıkla ilgili meslek kurslarına katılıp belge alanlar ve meslek lisesi öğrencisiyken staj yapan öğrencilerin staj süreçleri ve meslek kurslarında geçen süreleri boyunca sigortalı olmaları bir mağduriyeti önleyecektir. Bu konuda sizin görüşlerinizi merak ediyorum. Teşekkür ediyorum.",
  "para_ids": [
   "tbmm-2016-07-20sit03spe0069par0233"
  ]
 },
 {
  "speech_id": "tbmm-2012-03-13sit02spe0095",
  "speaker": "Milletvekili",
  "date": "2012-03-13",
  "excerpt": "Millî Eğitim Bakanlığı ile sürdürülen çalışmalar sonucunda okul kantinlerinde gıda satışıyla ilgili olarak 2011/41 sayılı Genelge 21 Temmuz 2011 tarihinde yayınlanmıştır. Bunu gerçekten çok önemsiyoruz, çünkü, bu, çocuklarımızın kantinlerde sağlıksız beslenmesinin önünü bir derece kısıtlamıştır.",
  "passage_id": "tbmm-2012-03-13sit02spe0095-c02",
  "speaker_name": "Çiğdem Münevver Ökten",
  "party": "AKP",
  "side": "government",
  "topic": "education",
  "passage": "Bu nedenle de çocuklar için sağlıklı beslenme şarttır, gereklidir ve önemlidir. Özellikle Millî Eğitim Bakanlığımızca, sağlıklı beslenme, obeziteyle mücadele ve fiziksel aktivite alışkanlıkları kazandırma konularında okullarda çalışmalar yapılmıştır. Bunları sizlerle paylaşmak istiyorum: Türkiye'de Okul Çağı Çocuklarında Büyümenin İzlenmesi Projesi (TOÇBİ) yürütülmektedir. İlköğretim çağı çocuklarında, altı-on yaş grubu, beslenme, fiziksel aktivite alışkanlıkları ile şişmanlık ve zayıflık durumunun belirlenmesine yönelik, Türkiye'de Okul Çağı Çocuklarında Büyümenin İzlenmesi Projesi yürütülmüş, 26 ilimizde 140 okulda yaklaşık 12.500 çocuğumuza ulaşılmıştır. Araştırma raporu 2011 yılında yayımlanmıştır. Türkiye genelinde çocukların yüzde 6,5'inin şişman, yüzde 14,3'ünün hafif şişman, kilolu, yüzde 7,9'unun zayıf ve yüzde 1,3'ünün ise çok zayıf vücut ağırlığında olduğu bulunmuştur. Obezite, zayıflık durumunun yanı sıra, çocukların beslenme alışkanlıkları, fiziksel aktivite alışkanlıkları ve bunun gibi pek çok bilgi ve veri elde edilmiştir. İkinci olarak da Beslenme Dostu Okul Programı başlatılmış ve bu program dâhilinde Şubat 2010 tarihinde başlatılan bu proje içerisinde bugüne kadar üç yüz okulumuza Beslenme Dostu Okul Sertifikası verilmiştir. Millî Eğitim Bakanlığı ile sürdürülen çalışmalar sonucunda okul kantinlerinde gıda satışıyla ilgili olarak 2011/41 sayılı Genelge 21 Temmuz 2011 tarihinde yayınlanmıştır. Bunu gerçekten çok önemsiyoruz, çünkü, bu, çocuklarımızın kantinlerde sağlıksız beslenmesinin önünü bir derece kısıtlamıştır.",
  "para_ids": [
   "tbmm-2012-03-13sit02spe0095par0115"
  ]
 },
 {
  "speech_id": "tbmm-2022-10-19sit01spe0020",
  "speaker": "Milletvekili",
  "date": "2022-10-19",
  "excerpt": "Okullar aynı zamanda çocuklarımızın sosyal ve fiziksel çevresidir, günün önemli bir süresi okullarda geçmektedir. Okul ortamı çocuğun çevresidir ve okul ortamı çocuğun sağlığını olumlu veya olumsuz etkileyebilir. Okul binasının fiziksel uygunluğu, okul içerisindeki öğrenci sayısı önemli faktörlerdir.",
  "passage_id": "tbmm-2022-10-19sit01spe0020-c00",
  "speaker_name": "Sefer Aycan",
  "party": "MHP",
  "side": "government",
  "topic": "education",
  "passage": "Sayın Başkan, okullarımız açıldı, yeni eğitim dönemi başladı. Okullar çocuklarımız için zorunluluktur, her çocuk okula kolay bir şekilde ulaşmalıdır. Okullar aynı zamanda çocuklarımızın sosyal ve fiziksel çevresidir, günün önemli bir süresi okullarda geçmektedir. Okul ortamı çocuğun çevresidir ve okul ortamı çocuğun sağlığını olumlu veya olumsuz etkileyebilir. Okul binasının fiziksel uygunluğu, okul içerisindeki öğrenci sayısı önemli faktörlerdir. Bu nedenle, okullarda mutlaka okul sağlık birimi kurulmalıdır. Öğrenci, öğretmen sayısı az olan okullarda ise ortak okul sağlık birimi kurulmalıdır. Çocuğun fiziksel ve ruhsal gelişimi takip edilmelidir; beslenme ve temizlik alışkanlıkları, bulaşıcı hastalıklar yönünden izlenmelidir. Kantinler mutlaka denetlenmeli ve sağlıklı olmaları sağlanmalıdır. Ayrıca, her okulda mutlaka rehberlik ve danışmanlık birimi kurulmalı, her öğrencinin bu birime ulaşması sağlanmalıdır.",
  "para_ids": [
   "tbmm-2022-10-19sit01spe0020par0089"
  ]
 },
 {
  "speech_id": "tbmm-2021-10-12sit02spe0116",
  "speaker": "Milletvekili",
  "date": "2021-10-12",
  "excerpt": "Zira okul kantini de eğitim ortamını bütünleyen parçalardan biridir. Okul ortamı, eğitim ortamı diye bir ortam vardır; bu ortamda spor salonu, kütüphane, laboratuvar, resim odası, müzik odası, bilişim odası, çok amaçlı salon ve benzeri gibi parçacıklar birleşerek okul ortamını, eğitim ortamını oluşturmaktalar.",
  "passage_id": "tbmm-2021-10-12sit02spe0116-c00",
  "speaker_name": "Kemal Bülbül",
  "party": "HDP",
  "side": "opposition",
  "topic": "education",
  "passage": "Genel Kurulu saygıyla selamlıyorum ve bu öneriyi hiç koşulsuz desteklediğimizi başlangıçta belirtmek istiyorum. Ancak tabii ki bu konunun aynı zamanda bir sosyolojik aynı zamanda da bir pedagojik konu olduğunu belirtmek lazım. Zira okul kantini de eğitim ortamını bütünleyen parçalardan biridir. Okul ortamı, eğitim ortamı diye bir ortam vardır; bu ortamda spor salonu, kütüphane, laboratuvar, resim odası, müzik odası, bilişim odası, çok amaçlı salon ve benzeri gibi parçacıklar birleşerek okul ortamını, eğitim ortamını oluşturmaktalar. Bunun vazgeçilmezlerinden biri de kantindir ve kantinin iki yönü var: Bir, kantin esnafının geçimi, devridaimi, ekonomik sorunları; iki, kantinden yaşamsal ihtiyacı için alışveriş yapan öğrenci ve öğretmenler. Şimdi, bunun ikisi birden ıskalanmıştır. Dolayısıyla burada hem kantin esnafının ekonomik, demokratik özlük hakları ihlal edilmekte hem de aynı zamanda okulda yaşayan öğrencilerin, öğretmenlerin ve okul çalışanlarının hakları ihlal edilmektedir; iki türlü hak ihlali söz konusudur burada. Sayın Gamze Hanım da ifade ettiler, 300 bine yakın kantin çalışanının çoğunluğu kadın. Burada bir kadın emeği ihlali… Aslında pozitif ayrımcılık yapılması ve iş önceliği tanınması gereken kadın yoksulluğu için iş önceliği tanınması gereken bir kadın hakları ihlali de söz konusu. Aynı zamanda bir çocuk hakları ihlali de söz konusu. Dolayısıyla kantin, sadece bir ekonomik sorunmuş gibi gözüküyor ama içerisinde sosyolojik, pedagojik, insan haklarına dayalı hak ihlallerinin çok bariz bir şekilde olduğu görülüyor. Şimdi, pandemi sürecinde, bu salgın, bu Covid sürecinde örneğin, sessiz sedasız, Millî Eğitim Bakanı Sayın Ziya Selçuk istifa etti, gitti. Sayın Ziya Selçuk, niye istifa ettiğinizin ayrıntılarını niye açıklamadınız? AKP'nin sayın yetkilileri, Sayın Ziya Selçuk niye istifa etti?",
  "para_ids": [
   "tbmm-2021-10-12sit02spe0116par0139"
  ]
 },
 {
  "speech_id": "tbmm-2016-11-30sit09spe0444",
  "speaker": "Milletvekili",
  "date": "2016-11-30",
  "excerpt": "Sayın Bakanım, Bursa'nın İznik ilçesindeki Kılıçaslan İlköğretim Okulunda eğitim gören öğrenciler beslenme saatinde kantinden aldıkları çiğ köfte, tost, kızarmış patates ve köfte gibi yiyeceklerle beslenmişler ve 3'üncü, 4'üncü sınıf öğrencileri evlerine gittiklerinde, çoğu kusma, yüksek ateş, hâlsizlik belirtileriyle",
  "passage_id": "tbmm-2016-11-30sit09spe0444-c00",
  "speaker_name": "Nurhayat Altaca Kayışoğlu",
  "party": "CHP",
  "side": "opposition",
  "topic": "education",
  "passage": "Teşekkür ediyorum Sayın Başkan. Sayın Bakanım, Bursa'nın İznik ilçesindeki Kılıçaslan İlköğretim Okulunda eğitim gören öğrenciler beslenme saatinde kantinden aldıkları çiğ köfte, tost, kızarmış patates ve köfte gibi yiyeceklerle beslenmişler ve 3'üncü, 4'üncü sınıf öğrencileri evlerine gittiklerinde, çoğu kusma, yüksek ateş, hâlsizlik belirtileriyle 12 öğrenci hastaneye kaldırılmış akşamüstü. Biraz önceki haberlerden… Yani okulların kantinleri denetleniyor mu, herhangi bir denetim var mı, yaptırım var mı? Bununla ilgili ve öğrencilerle ilgili bilgi isteyecektim. Teşekkürler.",
  "para_ids": [
   "tbmm-2016-11-30sit09spe0444par0482"
  ]
 },
 {
  "speech_id": "tbmm-2017-06-01sit02spe0136",
  "speaker": "Milletvekili",
  "date": "2017-06-01",
  "excerpt": "Ömer Fethi Gürer Bey'in (6/669) esas numaralı Sözlü Soru Önergesi'ne cevaben: Ülkemizde yaz saatinin yıl boyunca uygulanmasına geçilmiş olup uygulamanın etkileri Enerji Bakanlığımızca yakından izlenmekle birlikte bu aşamada saat uygulamasının yeniden değerlendirilmesine yönelik alınmış herhangi bir karar veya bu yönde",
  "passage_id": "tbmm-2017-06-01sit02spe0136-c19",
  "speaker_name": "Veysi Kaynak",
  "party": "AKP",
  "side": "government",
  "topic": "energy",
  "passage": "Bölgedeki yenilenmeyi veya yeni tesis edilmeyi bekleyen tesis yatırımlarının öncelik sıralaması ve aciliyet durumları göz önüne alınarak yapılan değerlendirmeye göre Burhaniye ilçesi Kırtık Mahallesi Yaylalarına elektrik şebekesi tesis edilmesi işi üçüncü uygulama dönemi 2020 yatırım programında değerlendirilebilecektir. Niğde Milletvekilimiz Ömer Fethi Gürer Bey'in (6/668) esas numaralı Sözlü Soru Önergesi'ne cevaben: Niğde ilimizde tarımsal sulama abone grubuna ait elektrik fiyatları mesken, ticarethane ve aydınlatma abone gruplarından daha düşüktür. Ayrıca bölgede görev yapan özel dağıtım şirketi Meram Elektrik Dağıtım Anonim Şirketinden önergede yer alan hususlara ilişkin bilgi talep edilmiş olup iletilen bilgi şu şekildedir: Şirket kayıtlarında yapılan araştırmada Niğde ilinde son beş yıl içerisinde borçtan dolayı elektriği kesilen abone sayısı 1.370'tir. Elektrik fiyatları düzenlemesinde şirketin herhangi bir tasarruf yetkisi olmayıp bu yetki Enerji Piyasası Düzenleme Kurumuna aittir. Aynı zamanda borç faizi silinmesiyle ilgili olarak dağıtım şirketinin bir çalışması bulunmamaktadır. Ömer Fethi Gürer Bey'in (6/669) esas numaralı Sözlü Soru Önergesi'ne cevaben: Ülkemizde yaz saatinin yıl boyunca uygulanmasına geçilmiş olup uygulamanın etkileri Enerji Bakanlığımızca yakından izlenmekle birlikte bu aşamada saat uygulamasının yeniden değerlendirilmesine yönelik alınmış herhangi bir karar veya bu yönde yapılan herhangi bir hazırlık bulunmamaktadır. Kış saati uygulamasına geçilmeyerek yaz saati uygulamasının etkilerinin görüldüğü dönem başlamıştır. Daha detaylı çalışmalara veri miktarı, çeşidi, istatistiksel karşılaştırılabilirlik yöntemleri geliştirilerek devam edilmektedir. Ancak kısa süreli veriler üzerinde yapılan analizlerde tasarruf açısından olumlu sonuç verdiği görülmüştür.",
  "para_ids": [
   "tbmm-2017-06-01sit02spe0136par0360"
  ]
 },
 {
  "speech_id": "tbmm-2021-11-16sit02spe0178",
  "speaker": "Milletvekili",
  "date": "2021-11-16",
  "excerpt": "Sayın Başkan, değerli milletvekilleri; gün ışığından daha fazla yararlanmak amacıyla bütün yurtta 27 Mart 2016 Pazar günü saat 03. 00'ten itibaren bir saat ileri almak suretiyle ülkemizde başlatılan yaz saati uygulamasının tüm yıl boyunca uygulanmasıyla önemli ölçüde enerji tasarrufu sağlanmaktadır.",
  "passage_id": "tbmm-2021-11-16sit02spe0178-c00",
  "speaker_name": "Hacı Özkan",
  "party": "AKP",
  "side": "government",
  "topic": "energy",
  "passage": "Son on dokuz yılda kendi akarsularımızdan, rüzgârımızdan, güneşimizden, jeotermal kaynaklarımızdan elde ettiğimiz enerjinin payı yüzde 290 arttı. Bugün, yenilenebilir enerji kurulu gücümüz 52.140 megavat değeriyle toplam kurulu gücümüzün yüzde 53'lük kısmını oluşturuyor. Enerji havuzumuza nükleer enerjiyi de ekleyerek üretim portföyümüzü daha da zenginleştirmeyi arzu ediyoruz. Akkuyu Nükleer Santrali'mizin de hizmete girmesiyle hem ülkemizin bu alandaki eksiğini giderecek hem de iklim değişikliğiyle mücadelemize önemli bir katkı sağlayacağız. Cumhurbaşkanımız Sayın Recep Tayyip Erdoğan liderliğinde ülkemize eser kazandırmaya, altyapı yatırımlarını geliştirmeye, ülkemizde artan enerji ihtiyacını giderecek dev projeleri milletimizin hizmetine sunmak için kararlılıkla çalışmaya devam edeceğiz. Sayın Başkan, değerli milletvekilleri; gün ışığından daha fazla yararlanmak amacıyla bütün yurtta 27 Mart 2016 Pazar günü saat 03. 00'ten itibaren bir saat ileri almak suretiyle ülkemizde başlatılan yaz saati uygulamasının tüm yıl boyunca uygulanmasıyla önemli ölçüde enerji tasarrufu sağlanmaktadır. Uygulamanın başlamasından 2021 yılı Ekim ayına kadar olan dönemde, elde edilen toplam tasarrufun 3 zamanlı tarifeye göre 5,94 milyar TL civarında olduğu hesaplanmaktadır. Mesai ve eğitim saatlerindeki karanlık süre azalarak geçiş dönemindeki olumsuzluklar ortadan kalkmıştır. Ülkemizin ve milletimizin yararına, ekonomimize katkı sağladığına inandığımız tüm düzenlemeleri kararlılıkla uygulamaya devam edeceğiz. Türkiye'nin faydasına olan yeni düzenlemelere hep birlikte imza atarak ülkemizi geleceğe daha güçlü hazırlamayı sürdüreceğimize inanıyor, Genel Kurulu saygıyla selamlıyorum.",
  "para_ids": [
   "tbmm-2021-11-16sit02spe0178par0089"
  ]
 },
 {
  "speech_id": "tbmm-2021-11-16sit02spe0171",
  "speaker": "Milletvekili",
  "date": "2021-11-16",
  "excerpt": "Şimdi, bunu savunurken tabii, şöyle bir savunma meydana getirildi, denildi ki: \"Biz enerjiden tasarruf için bunu yapıyoruz.\" İşin ilginç tarafı şu; bundan önceki yaz saati-kış saati uygulaması yapılırken de her dönemde bütün veriler şunun üzerine kuruluydu: \"Bu uygulamayı yaptık, işte, yaz saati uygulamasını yaptık.",
  "passage_id": "tbmm-2021-11-16sit02spe0171-c01",
  "speaker_name": "Ali Kenanoğlu",
  "party": "HDP",
  "side": "opposition",
  "topic": "energy",
  "passage": "Pedagoglar dahi bu konuda çocukların ruh sağlığını etkileyen bir sonuca evirdiğini ifade ediyorlar. Şimdi, bunu savunurken tabii, şöyle bir savunma meydana getirildi, denildi ki: \"Biz enerjiden tasarruf için bunu yapıyoruz.\" İşin ilginç tarafı şu; bundan önceki yaz saati-kış saati uygulaması yapılırken de her dönemde bütün veriler şunun üzerine kuruluydu: \"Bu uygulamayı yaptık, işte, yaz saati uygulamasını yaptık. Bu yaz saati uygulamasından dolayı da şu kadar enerji tasarrufu sağladık.\" E, şimdi bunun hangisi doğru? Madem yaz saati uygulaması, kış saati uygulaması farklılığı varken Türkiye, işte, bilmem ne kadar enerji tasarrufu sağlıyorsa -ki her sene değişiyordu bu- peki bunu sabitlediğiniz zaman tekrar nasıl sağlanmış oluyor? Yani ortada duran çok ciddi bir çelişki var. Şimdi, bir taraftan da Türkiye'nin bütün ekonomik ilişkileri Batı'yla, ithalat olarak da ihracat olarak da yoğunluklu olarak Batı'yla, Avrupa'yla bir ilişki söz konusu. Burada ticaret yapanlar, ihracat yapanlar, ithalatçılar, finans piyasaları da bu zaman farklılığından kaynaklı olarak yaşadıkları mağduriyetleri de dikkate alıyorlar ve bunun üzerinde çok duruyorlar. Şimdi, 2016'da bitirildi, bu uygulama bitirilirken ortaya bir veri de sunulmadı yani gözlemlenmiş, ikna eden, hakikaten hepimizin de \"Ya, haklısınız.\" diyebileceğimiz bir veri de yok. Bu veri olmadan tıpkı bu iktidarın mantığıyla, \"Ben yaptım, oldu.\" mantığıyla yaz saati uygulaması, kış saati uygulaması ortadan kaldırılarak sabitlendi. Aynı mantık çerçevesinde, şimdi, 2016'dan bu tarafa elimizde veri var. Bu veri üzerine çalışan bilim insanları ortaya çıktılar ve bu süreci değerlendirdiler. Örneğin, Londra Cambridge Üniversitesinde Sinan Küfeoğlu var, akademisyen, bunu incelemiş, araştırmış ve diyor ki: \"Kesinlikle bu iddia yalan yanlış bir iddia.\"",
  "para_ids": [
   "tbmm-2021-11-16sit02spe0171par0047"
  ]
 },
 {
  "speech_id": "tbmm-2019-11-28sit01spe0011",
  "speaker": "Milletvekili",
  "date": "2019-11-28",
  "excerpt": "Sayın Başkan, yaz saati uygulamasına toplumumuzun her kesimi büyük bir tepki göstermektedir. Uygulamadan eğitim öğretim çağındaki öğrencilerimiz ve çalışma hayatında olan vatandaşlarımız olumsuz etkilenmektedir.",
  "passage_id": "tbmm-2019-11-28sit01spe0011-c00",
  "speaker_name": "Ayhan Barut",
  "party": "CHP",
  "side": "opposition",
  "topic": "energy",
  "passage": "Sayın Başkan, yaz saati uygulamasına toplumumuzun her kesimi büyük bir tepki göstermektedir. Uygulamadan eğitim öğretim çağındaki öğrencilerimiz ve çalışma hayatında olan vatandaşlarımız olumsuz etkilenmektedir. Yaz saati uygulaması insanlarımızda can güvenliği, psikolojik, sosyal ve kültürel sağlık sorunları yarattığı gibi, çocukların bedensel gelişimini de olumsuz etkilemektedir. Yaz saati için vaktiyle yetkililer, Avrupa ülkelerinin de bu uygulamaya geçeceğini ve elektrikte tasarrufa gidildiğini söylemişlerdi fakat böyle bir gelişme olmadı. Sadece, ülkemizi Avrupa ülkelerinden uzaklaştırıp Orta Doğu ülkeleriyle aynı zaman dilimine getirdi. Uygulamayla tasarruf olmadığı, daha çok tüketimin yapıldığı, faturanın ise vatandaşımıza kesildiği, tek kazançlı çıkan kesimin de elektrik üretim ve dağıtım şirketleri olduğu tespitlerine rağmen uygulamada neden ısrar edilmektedir? Sorunun çözümü için verdiğimiz kanun teklifi işleme alınmadan Komisyonda neden bekletilmektedir? Yaz saati uygulamasının insanlarımıza, üreticilerimize, tüketiciye sağladığı kazanç ne olmuştur?",
  "para_ids": [
   "tbmm-2019-11-28sit01spe0011par0071"
  ]
 },
 {
  "speech_id": "tbmm-2019-12-14sit06spe0563",
  "speaker": "Milletvekili",
  "date": "2019-12-14",
  "excerpt": "Yine, geçtiğimiz mart ve nisan ayında ilimizde meydana gelen depremlerde Arguvan, Pütürge, Doğanyol ilçelerimizde maddi zarar meydana gelmiştir. Büyükşehir Yasası'ndan dolayı, zarar gören hanelerden DASK sigortası isteniyor. Bu depremlerden etkilenen yerlerin çoğu kırsal kesim, bundan dolayı çoğunda DASK yok.",
  "passage_id": "tbmm-2019-12-14sit06spe0563-c00",
  "speaker_name": "Mehmet Celal Fendoğlu",
  "party": "MHP",
  "side": "government",
  "topic": "housing",
  "passage": "Teşekkür ederim Başkanım. Sorum İçişleri Bakanımız Sayın Soylu'ya: 2018 yılında kuruluşu yapılan, 2019 yılında projesi ve Malatya Battalgazi'de 2.200 dönümlük arazi tahsisi yapılan, ilimiz ve bölgemiz için önem arz eden Malatya Özel Harekât Bölge Başkanlığının inşaatına ne zaman başlanacak? Yine, geçtiğimiz mart ve nisan ayında ilimizde meydana gelen depremlerde Arguvan, Pütürge, Doğanyol ilçelerimizde maddi zarar meydana gelmiştir. Büyükşehir Yasası'ndan dolayı, zarar gören hanelerden DASK sigortası isteniyor. Bu depremlerden etkilenen yerlerin çoğu kırsal kesim, bundan dolayı çoğunda DASK yok. Depremden zarar gören vatandaşlarımızın mağduriyetinin giderilmesi için, 2017 yılında 696 sayılı Kararname'yle bir kereye mahsus çıkarılan DASK muafiyetiyle aynı yönde bir kararname çıkarılması düşünülmekte midir? Teşekkür ederim.",
  "para_ids": [
   "tbmm-2019-12-14sit06spe0563par0339"
  ]
 },
 {
  "speech_id": "tbmm-2021-10-05sit04spe0264",
  "speaker": "Milletvekili",
  "date": "2021-10-05",
  "excerpt": "2011 yılında Ulusal Deprem Stratejisi ve Eylem Planı hazırlanmış, 2012 yılında 6305 sayılı Afet Sigortaları Kanunu ve 6306 sayılı Afet Riski Altındaki Alanların Dönüştürülmesi Hakkında Kanun çıkarılmıştır.",
  "passage_id": "tbmm-2021-10-05sit04spe0264-c01",
  "speaker_name": "Necip Nasır",
  "party": "AKP",
  "side": "government",
  "topic": "housing",
  "passage": "Başta depremler olmak üzere afetlerin sebep olduğu bütün kayıpların kalkınma hamlelerini sekteye uğratması, afet dirençliliğinin stratejik olarak bir kalkınma meselesi olduğunu göstermektedir. Sürdürülebilir kalkınmayla afetlere dirençli toplumlar günümüz dünyasında birbirinden ayrılması mümkün olmayan ve hatta birlikte gelişimi zaruri olan iki önemli unsurdur. Dolayısıyla, sürdürülebilir kalkınma için deprem gibi afet risklerinin azaltılmasına ilişkin politika ve tedbirlerin yer aldığı deprem zararlarını azaltmaya yönelik yol haritası niteliğindeki önemli plan ve strateji belgelerinin kalkınma planlarıyla birlikte aktif olarak uygulanır olması ve güncel tutulması ülkemiz için hayati önemi haizdir. Depremlere dirençli bir toplum olması yolunda özellikle 1999 depremleri sonrasında ciddi ilerleme kaydetmiş olan afet yönetim sistemimizin kurumsal organizasyonlar ve mevzuat güncellemesini içerecek şekilde daha da iyileştirilerek eş güdümün sağlanması ve bütüncül bir sürdürülebilir sistem olarak yürütülmesi gerekmektedir. Kalkınma planlarında, depremler başta olmak üzere, afetlerle ilgili politika ve tedbirler Sekizinci Beş Yıllık Kalkınma Planı'na kadar konut, çevre, yerleşim ve şehirleşme alanlarında ele alınmıştır. Ekonomik ve sosyal etkileri oldukça büyük olan 1999 Marmara depremlerinden sonra hazırlanan 2001-2005 tarihleri arasındaki Sekizinci Beş Yıllık Kalkınma Planı'nda afetlere ilişkin ayrı bir bölüm ilk defa yer almış olup afet öncesinde afet risklerini de azaltmaya yönelik yatırımlara öncelik verilmiştir. 2007-2013 tarihleri arasında Dokuzuncu Kalkınma Planı Ulusal Afet Yönetimi Stratejisi ve Eylem Planı'nın hazırlanmasını içermiştir. Dokuzuncu Kalkınma Planı döneminde 2009 yılında 5902 sayılı Kanun'la Afet ve Acil Durum Yönetim Başkanlığı kurulmuştur. 2011 yılında Ulusal Deprem Stratejisi ve Eylem Planı hazırlanmış, 2012 yılında 6305 sayılı Afet Sigortaları Kanunu ve 6306 sayılı Afet Riski Altındaki Alanların Dönüştürülmesi Hakkında Kanun çıkarılmıştır.",
  "para_ids": [
   "tbmm-2021-10-05sit04spe0264par0097"
  ]
 },
 {
  "speech_id": "tbmm-2020-06-17sit02spe0166",
  "speaker": "Milletvekili",
  "date": "2020-06-17",
  "excerpt": "Aslında meseleyi kökten çözüme kavuşturmak için devamlılık gerektiren uygulamalar yapılmalıdır. Mesele, zorunlu deprem sigortasının yaygınlığının istenen düzeye çıkarılamamış olmasıdır. İstisnasız tüm binalar sigorta kapsamına alınmalıdır. Zorunlu deprem sigortasının yaygınlaşması için neler yapılabilir?",
  "passage_id": "tbmm-2020-06-17sit02spe0166-c00",
  "speaker_name": "Arslan Kabukcuoğlu",
  "party": "IYI",
  "side": "opposition",
  "topic": "housing",
  "passage": "Görüşmekte olduğumuz teklifin 2'nci maddesi üzerine İYİ PARTİ Grubu adına söz almış bulunuyorum. Öncelikle, 14 Haziran tarihinde Bingöl'de meydana gelen depremde canını kaybeden vatandaşlarımıza Allah'tan rahmet, yaralananlara şifalar dilerim. Bilindiği üzere, bu yıl 22 Ocakta Manisa, Akhisar ve Kırkağaç'ta, 24 Ocakta Elâzığ ve Malatya'da, 23 Şubatta Van Başkale'de deprem yaşandı. Deprem sonrası yaklaşık 31.500 konut/iş yeri tümüyle yıkıldı veya orta derecede hasar gördü. Meri kanunlara göre DASK yaptırmayanlar devletin sunduğu kredilerden faydalanamıyorlar, depremde zarar gören binaları için tazminat alamıyorlar. Yaşanan her depremden sonra 7269 sayılı Yasa'ya deprem bölgeleri eklenerek vatandaşın zararı telafi edilmektedir. Aslında meseleyi kökten çözüme kavuşturmak için devamlılık gerektiren uygulamalar yapılmalıdır. Mesele, zorunlu deprem sigortasının yaygınlığının istenen düzeye çıkarılamamış olmasıdır. İstisnasız tüm binalar sigorta kapsamına alınmalıdır. Zorunlu deprem sigortasının yaygınlaşması için neler yapılabilir? Buna odaklanmamız lazım. Değerli milletvekilleri, devletin anayasal görevlerinden biri de sağlıklı, güvenli kentler oluşturmaktır. Bunun için, yapılan yapıların sağlam olması zorunludur. Öncelikle, depreme dayanıklı binalar yapmalıyız, sonra da tüm konutları depreme karşı sigortalandırmalıyız. Bu felsefeyi zedeleyen, hükûmetin, iki uygulaması bulunmaktadır: Birincisi, yıllar boyunca oy uğruna, rant uğruna defalarca imar affı çıkarılmış olmasıdır; bu, tıpkı vergi aflarına benzemektedir. Vergi aflarıyla, vergisini ödeyen cezalandırılmakta, vergisini ödemeyen ise ödüllendirilmektedir. Bunun son örneğinde 9 milyon 210 bin yapı için af çıkarıldı. Bunlar, bir nevi, devlet eliyle garantili mezarlardır, maalesef böyledir. Siz bu affı çıkardınız da ne oldu? Bu 9 milyon yapı sağlamlık mı kazandı? Bu imar barışıyla izin verilen yapıların bırakın deprem beklemesini kendi kendine ayakta durması bile mümkün değildir, bunun örnekleri vardır.",
  "para_ids": [
   "tbmm-2020-06-17sit02spe0166par0287"
  ]
 },
 {
  "speech_id": "tbmm-2016-03-07sit07spe0786",
  "speaker": "Milletvekili",
  "date": "2016-03-07",
  "excerpt": "Bir de asrın felaketi Gölcük depreminden bu yana, Kocaeli'de 150 bini aşkın yeni konut inşa edilmiştir ama zorunlu olan DASK poliçelerinde aynı oranda artış olmaması sizce anormal değil midir? Elektrik, su abonelik işlemleri DASK olmadan yapılamazken 200 bine yakın DASK'sız binayı nasıl açıklayacaksınız?",
  "passage_id": "tbmm-2016-03-07sit07spe0786-c00",
  "speaker_name": "Fatma Kaplan Hürriyet",
  "party": "CHP",
  "side": "opposition",
  "topic": "housing",
  "passage": "Teşekkür ediyorum Sayın Başkan. Sayın Bakan, İstanbul'un su ihtiyacı için Kocaeli Kandıra'nın 18 köyünü sular altında bırakacak Sungurlu Barajı nedeniyle yerinden yurdundan edilecek köylülerimize barınma hakları için yeni bir yer gösterecek misiniz? Baraj alanında şimdiden rantçılar devrededir. Arazileri ucuza kapatmaya çalışan rantçılarla ilgili bir inceleme başlatacak mısınız? Bir de asrın felaketi Gölcük depreminden bu yana, Kocaeli'de 150 bini aşkın yeni konut inşa edilmiştir ama zorunlu olan DASK poliçelerinde aynı oranda artış olmaması sizce anormal değil midir? Elektrik, su abonelik işlemleri DASK olmadan yapılamazken 200 bine yakın DASK'sız binayı nasıl açıklayacaksınız?",
  "para_ids": [
   "tbmm-2016-03-07sit07spe0786par0351"
  ]
 },
 {
  "speech_id": "tbmm-2019-02-21sit03spe0100",
  "speaker": "Milletvekili",
  "date": "2019-02-21",
  "excerpt": "Şu anda belediyeler kendileri işletmekte ve neredeyse 4 katı düşük fiyatla bunu yapabilmektedirler. Yine, Hazineye ve DSİ Genel Müdürlüğüne ait su ürünlerinin işletilme hakkı daha önce il özel idarilerine aitken, Tarım ve Orman Bakanlığına devriyle ilgili bir süreç vardı.",
  "passage_id": "tbmm-2019-02-21sit03spe0100-c03",
  "speaker_name": "Tamer Dağlı",
  "party": "AKP",
  "side": "government",
  "topic": "social_welfare",
  "passage": "Şu anda da yüzde 25'e kadar artırma ve yüzde sıfıra kadar çekme yetkisi Cumhurbaşkanına aittir. Bu yetkinin, özellikle cep telefonları için yüzde 50'ye çıkarılması amaçlanmaktadır. Ayrıca özel tüketim vergisi matrahının da dilimlere ayrılması öngörülmüştür. 5015 sayılı Petrol Piyasası Kanunu'nda bir düzenleme yapılmaktadır. Bu düzenlemeyle de \"serbest kullanıcılar\" dediğimiz yıllık tüketimi 5 bin tonun üzerinde motorin, fuel-oil veya kalorifer yakıtı tüketmekte olan belediyeler, Devlet Demiryolları, EÜAŞ gibi firmaların 5 bin tonun üzerindeki tüketimlerinin ulusal stok bulundurma yükümlülüğü olan 20 bin tonu aşma riskine karşılık, ulusal stok bulundurma yükümlülüğünden muaf tutulması öngörülmektedir. Burada kamu kurumlarının maliyetlerini azaltıcı bir amaç güdülmektedir. Bunun toplam içerisindeki payı da binde 1'dir yani ulusal stok bulundurma yükümlülüğümüz içerisindeki bu serbest kullanıcıların payı binde 1'dir. Yine, 5393 sayılı Belediye Kanunu'na eklenecek maddeyle, konusu suç teşkil etmemek üzere -yani belediye başkanlarının affedildiği söylendi ama- bu maddenin yürürlük tarihine kadar, personelin çocukları için kreş ve gündüz bakımevi hizmetini bütçesinden hizmet alımı yoluyla karşılamış olan belediyeler, büyükşehir belediyeleri ve bağlı kuruluşların yetkili ve görevli personeli hakkında idari veya mali yargılama ve takibat yapılamaması, başlamış olanların işlemden kaldırılması amaçlanmaktadır. Burada da Sayıştayla yaptığımız görüşmede -ki belediyenin bize verdiği raporda da- belediyeler, hizmet alımı yöntemiyle 5 milyon gibi bir rakama bu işi çözerken, şu anki maliyeti, 18 milyon liraya çıkmış, bunu da belediyeler belgelemektedir. Şu anda belediyeler kendileri işletmekte ve neredeyse 4 katı düşük fiyatla bunu yapabilmektedirler. Yine, Hazineye ve DSİ Genel Müdürlüğüne ait su ürünlerinin işletilme hakkı daha önce il özel idarilerine aitken, Tarım ve Orman Bakanlığına devriyle ilgili bir süreç vardı.",
  "para_ids": [
   "tbmm-2019-02-21sit03spe0100par0187"
  ]
 },
 {
  "speech_id": "tbmm-2016-05-10sit01spe0053",
  "speaker": "Milletvekili",
  "date": "2016-05-10",
  "excerpt": "Yine, 5378 sayılı Engelliler Hakkında Kanun'un geçici 3'üncü maddesiyle büyükşehir belediyeleri ile belediyelerin sundukları ya da denetledikleri şehir içi toplu taşıma hizmetlerinin engellilerin kullanımına uygun hâle getirilmesi zorunluluğu getirilmiştir.",
  "passage_id": "tbmm-2016-05-10sit01spe0053-c01",
  "speaker_name": "Bennur Karaburun",
  "party": "AKP",
  "side": "government",
  "topic": "social_welfare",
  "passage": "Evde bakım hizmeti için 2005 yılında 1 asgari ücret, özel bakım merkezlerinde ise 2 asgari ücret düzeyinde ödeme yapılacağı hükme bağlanmıştır. 2014 yılında yapılan değişiklikle bu ödeme gösterge rakamına bağlanarak evde bakım için 10 bin, özel bakım merkezlerinde bakım içinse 20 bin gösterge rakamlarının memur aylık katsayısı çarpımıyla bulunacak tutar kadar ödeme yapılması düzenlenmiştir. Çağdaşlığın önemli göstergelerinden olan bu hizmetlere ayrılan bu bütçe oldukça yüksektir. Engelliye evde bakım hizmeti uygulamasında, ayrıca sosyal yardım verilmek suretiyle bakıma muhtaç engellinin evde bakımına destek verilmesi olarak yeniden formüle edilerek, birden fazla bakıma muhtaç engellisi bulunan aileler açısından, durumun aile fertlerinin psikososyal ve ekonomik durumları üzerindeki olumsuz etkileri ve ailenin bir ferdinin istihdam ile ilişkisini koparması hususu dikkate alınarak, söz konusu gelir kriterine ilişkin hesaplama yapılırken hanede bulunan birden fazla bakıma muhtaç engellinin, hesaplamada hane lehine etki yapacak şekilde değerlendirilmesi amaçlanmıştır. 5378 sayılı Engelliler Hakkında Kanun'un geçici 2'nci maddesi kapsamında, engellilerin toplumsal hayata katılımı önündeki engelleri kaldırmak üzere, kamuya açık her türlü yol, kaldırım, yaya geçidi, açık ve yeşil alanlar, spor alanları ve benzeri sosyal ve kültürel altyapı alanları ile binaların engellilerin kullanımına uygun hâle getirilmesi zorunluluğu getirilmiştir. Yine, 5378 sayılı Engelliler Hakkında Kanun'un geçici 3'üncü maddesiyle büyükşehir belediyeleri ile belediyelerin sundukları ya da denetledikleri şehir içi toplu taşıma hizmetlerinin engellilerin kullanımına uygun hâle getirilmesi zorunluluğu getirilmiştir.",
  "para_ids": [
   "tbmm-2016-05-10sit01spe0053par0454"
  ]
 },
 {
  "speech_id": "tbmm-2021-12-22sit01spe0032",
  "speaker": "Milletvekili",
  "date": "2021-12-22",
  "excerpt": "Ayrıca Halk Kart ödemeleri de yüzde 50 artırıldı. Ben bu bağlamda, Mersin'in çağdaş bir kent, çağdaş bir marka kent olması yönünde büyük adımlar atan Büyükşehir Belediyemize ve Başkanı Sayın Vahap Seçer'e teşekkür ediyor, Mersin'in düşman işgalinden kurtuluşunun 100'üncü yıl dönümünü kutluyorum.",
  "passage_id": "tbmm-2021-12-22sit01spe0032-c00",
  "speaker_name": "Alpay Antmen",
  "party": "CHP",
  "side": "opposition",
  "topic": "social_welfare",
  "passage": "Teşekkür ederim Sayın Başkan. Değerli milletvekilleri, 3 Ocakta düşman işgalinden kurtuluşunun 100'üncü yılını kutlayacağımız Mersin'de, dün, pandemi sürecinde olduğu gibi, bugün de kara kışta Mersin Büyükşehir Belediyesi sosyal belediyecilikte çığır açıyor. Hiç kimse ve özellikle çocuklar yatağa aç girmesin diye 3 kap yemek ve ekmek 3 liradan halkımıza sunuluyor. Ayrıca Halk Kart ödemeleri de yüzde 50 artırıldı. Ben bu bağlamda, Mersin'in çağdaş bir kent, çağdaş bir marka kent olması yönünde büyük adımlar atan Büyükşehir Belediyemize ve Başkanı Sayın Vahap Seçer'e teşekkür ediyor, Mersin'in düşman işgalinden kurtuluşunun 100'üncü yıl dönümünü kutluyorum.",
  "para_ids": [
   "tbmm-2021-12-22sit01spe0032par0157"
  ]
 },
 {
  "speech_id": "tbmm-2020-03-24sit03spe0149",
  "speaker": "Milletvekili",
  "date": "2020-03-24",
  "excerpt": "ihtiyaçlarının, su parasının, elektrik parasının, doğal gaz parasının devlet tarafından karşılanmasının, belediyeler tarafından karşılanmasının ve belediyelere yapılan ödeneğin artırılmasının uygun olacağı kanaatindeyiz.",
  "passage_id": "tbmm-2020-03-24sit03spe0149-c01",
  "speaker_name": "Ayhan Erel",
  "party": "IYI",
  "side": "opposition",
  "topic": "social_welfare",
  "passage": "Yine, \"Evde kal, hayatta kal.\" sloganıyla kahveler, lokantalar, berberler ve buna benzer serbest meslek erbabının çalıştığı iş yerleri kapatılmıştır ama burada çalışan ustalar, kalfalar, garsonlar, aşçılar, bu insanlar evlerine maalesef artık ekmek götürememektedirler, kiralarını ödeyememektedirler; elektrik, su, doğal gaz paralarını ödeyemez hâle gelmişlerdir. Sosyal devlet anlayışı gereği devletimizin 2 milyon aileye yapacağı bin lira civarındaki yardımdan bu tür durumda olan insanlarımızın da faydalanması yönünde çalışma yapmasının; en azından bu vatandaşlarımızın temel ihtiyaçlarının, su parasının, elektrik parasının, doğal gaz parasının devlet tarafından karşılanmasının, belediyeler tarafından karşılanmasının ve belediyelere yapılan ödeneğin artırılmasının uygun olacağı kanaatindeyiz. Bu, sosyal yardıma kayıtlı vatandaşlara yapılacak yardım ne kadar sağlıklı, ne kadar verimli olacak bilemiyorum. Daha önceden buraya kayıtlı olanların ne şekilde kaydolduğunu biz bilmekteyiz. Çeşitli ilçe teşkilatlarından aldıkları referanslarla Sosyal Yardımlaşma ve Dayanışmayı Teşvik Fonu'na kayıtlarını yaptırmakta ve siyasi iradeye yakın olan vatandaşlar bu yardımdan \"full\" anlamda faydalanırken siyasi iktidarla aynı görüşü paylaşmayan vatandaşlarımızın bu konuda çok mağdur oldukları maalesef hepimiz tarafından bilinmektedir. Bu ayrımın ortadan kaldırılarak, gerçekten ihtiyaç sahibi olan insanların siyasi parti tercihlerine bakılmaksızın, ihtiyaç sahibi olup olmadıkları gözetilerek gerekli yardımların yapılmasını beklemekteyiz. Söylenecek çok söz var, süre bitti. Hepinize teşekkür ediyorum.",
  "para_ids": [
   "tbmm-2020-03-24sit03spe0149par0273"
  ]
 }
];
