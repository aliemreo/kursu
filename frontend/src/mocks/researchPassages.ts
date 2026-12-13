import type { ResearchHit } from '../types/api';

/*
 * Mock modun tutanak bölümleri: ParlaMint-TR 5.0 (http://hdl.handle.net/11356/2004, CC BY 4.0).
 * Metinler, konuşmacılar ve partiler kayıttaki gibidir; hiçbiri uydurulmamıştır. 2026-12-12'de
 * gerçek arşivden (rag/app/api.py, RESEARCH_PROVIDER=http) şu aramaların sonuçları alındı, her
 * taraftan üç bölüm: kapaktaki örnekler ve oyun konularının ilk hazır araması
 * (backend/app/research/topics.py). Yalnızca ilk mock aramada yüklenir (mockApi.ts).
 */
export const RESEARCH_PASSAGES: ResearchHit[] = [
 {
  "speech_id": "tbmm-2016-10-12sit02spe0112",
  "speaker": "Bakan",
  "date": "2016-10-12",
  "excerpt": "2016 yılında asgari ücretin net 1.300,99 TL olduğu göz önüne alındığında nominal artış oranı yüzde 29,3 olarak gerçekleşmiştir. 2002-2016 döneminde statülerine göre ocak ayı itibarıyla aylıklara yapılan artış oranları nominal ve reel olmak üzere, diğer bir ifadeyle enflasyondan arındırılmış olarak aşağıda sunulmuştur.",
  "passage_id": "tbmm-2016-10-12sit02spe0112-c01",
  "speaker_name": "Mehmet Müezzinoğlu",
  "party": "AKP",
  "side": "government",
  "topic": "labor",
  "passage": "Yine İstanbul Milletvekilimiz Sayın Hüseyin Bürge'nin (6/15) esas numaralı sözlü soru önergesinin cevabı: Asgari ücretteki artış oranı 2015 yılında nominal yüzde 12,3; reel olarak ise yüzde 5,5 olarak gerçekleşmiştir. 2016 yılında asgari ücretin net 1.300,99 TL olduğu göz önüne alındığında nominal artış oranı yüzde 29,3 olarak gerçekleşmiştir. 2002-2016 döneminde statülerine göre ocak ayı itibarıyla aylıklara yapılan artış oranları nominal ve reel olmak üzere, diğer bir ifadeyle enflasyondan arındırılmış olarak aşağıda sunulmuştur. 2002-2016 aylık seviyeleri ve artış oranları asgari olarak: SSK işçisi 2002 yılının Aralık ayında 257 TL aylık alırken 2016 Ocak-Haziran itibarıyla 1.339 TL; nominal artış oranı yüzde 421, reel artış oranı yüzde 64. Emekli Sandığına baktığımızda, 2002 yılının Aralık ayında 367 TL aylık alırken 2016 Ocak-Haziran itibarıyla 1.698 TL ve nominal artış oranı yüzde 351, reel artış oranı yüzde 42. Diğer bütün tabloyu tam olarak okumayacağım zaman kaybı olmasın diye. Aylık miktarlarına ek ödeme tutarları dâhildir. TÜİK tarafından 2015 yılı için açıklanan enflasyon oranı yüzde 8,81 ve Kalkınma Bakanlığınca yayınlanan 2016-2018 Orta Vadeli Program'da 2016 yılı için öngörülen enflasyon oranının ilk altı aya denk gelen kısmı için yarısı dikkate alınarak reel artış hesaplanmıştır. Aylık seviyeleri gösterge sisteminde bağlanan aylıkların aylık artışları ile 2016 Ocak ayına taşınmış değerleri olup 5510 sayılı Kanun'da yaşlılık aylıkları için alt sınır uygulaması bulunmamaktadır. Emeklilik hizmetleri alanında vatandaşlara kolaylık sağlayan yeni uygulamalar ise şunlardır: Sadece emeklilere hizmet vermek üzere Emeklilik Hizmetleri Genel Müdürlüğü kurulmuştur. Hiçbir koşula tabi tutulmadan isteyen aylığını konutundan herhangi bir ücret ödemeden alabilmektedir.",
  "para_ids": [
   "tbmm-2016-10-12sit02spe0112par0443"
  ]
 },
 {
  "speech_id": "tbmm-2016-01-20sit05spe0378",
  "speaker": "Bakan",
  "date": "2016-01-20",
  "excerpt": "Ama şöyle bir hesap yapılırsa bu da, bu hesap da doğru olur: Eğer asgari ücret 2016'nın 1 Ocak tarihi itibarıyla normal artış yani 6+5 veya yüzde 10'luk, yüzde 11'lik bir artış olmuş olsaydı asgari ücretteki bu artıştan kaynaklanan BAĞ-KUR'daki toplam artış miktarı ancak 80 lira olacaktı.",
  "passage_id": "tbmm-2016-01-20sit05spe0378-c00",
  "speaker_name": "Süleyman Soylu",
  "party": "AKP",
  "side": "government",
  "topic": "education",
  "passage": "Çok teşekkür ediyorum. Sayın Başkan, sayın milletvekilleri; öncelikle, BAĞ-KUR'la ilgili başlamak isterim. BAĞ-KUR primlerinin artışı asgari ücretle ilintilendirilmiştir ve daha önce de, bildiğiniz gibi, BAĞ-KUR primlerinin artışı esas itibarıyla asgari ücretin toplam yüzde 40'ı olarak nitelendirilmişti. Biz bu hesabın üzerinden kendi iktidarımız döneminde bunu yüzde 34,5'a düşürdük ve şu anda yüzde 34,5 üzerinden yürümektedir. Ancak, asgari ücretin artışıyla ve asgari ücretteki bu bağıntıyla birlikte BAĞ-KUR primlerinde de asgari ücret miktarı kadar bir artış söz konusu olmuştur. Ortalama artış miktarı 128 liradır. Ama şöyle bir hesap yapılırsa bu da, bu hesap da doğru olur: Eğer asgari ücret 2016'nın 1 Ocak tarihi itibarıyla normal artış yani 6+5 veya yüzde 10'luk, yüzde 11'lik bir artış olmuş olsaydı asgari ücretteki bu artıştan kaynaklanan BAĞ-KUR'daki toplam artış miktarı ancak 80 lira olacaktı. Yani, artı 80 liralık bir artış söz konusudur. Bunu bütün arkadaşlarımızla birlikte değerlendiriyoruz, özellikle Çalışma ve Sosyal Güvenlik Bakanlığı olarak da değerlendiriyoruz, Maliye Bakanlığıyla beraber değerlendiriyoruz \"Bu konuda neler yapabiliriz, nasıl bir adım atabiliriz?\" diye. Bu, Plan ve Bütçe Komisyonu görüşmeleri esnasında da tarafımıza özellikle esnaf teşkilatları tarafından söylendi ve dillendirildi. Zannımız odur ki, bu konudaki değerlendirmeden sonra inşallah Sosyal Güvenlik Kurumunun gelir gider dengesi üzerinden yapılacak bir hesap üzerinden bir karar verilecek. Şunu ifade etmek istiyorum: Nasıl Türkiye'nin bir mali disiplin anlayışı varsa, bilinmesini isteriz ki Sosyal Güvenlik Kurumunun da bir mali disiplin anlayışı olması gerekir. Yani, şu rakamı size vermek isterim, özellikle Türkiye Büyük Millet Meclisini bu konuda bilgilendirmek isterim: Geçen hafta OECD Bakanlar Konseyi Toplantısı sebebiyle bir günlüğüne Paris'teydik.",
  "para_ids": [
   "tbmm-2016-01-20sit05spe0378par0169"
  ]
 },
 {
  "speech_id": "tbmm-2016-10-26sit02spe0209",
  "speaker": "Bakan",
  "date": "2016-10-26",
  "excerpt": "Sayın Başkanım, teşekkür ediyorum. Sayın Demirtaş asgari ücretlilerle ilgili olarak bir soru sordular. Öncelikle şunu ifade edeyim ki: Asgari ücretliler AK PARTİ hükûmetleri döneminde her zaman enflasyonun üzerinde ücret artışı almışlardır. Bir iki rakamı sizlerle paylaşayım.",
  "passage_id": "tbmm-2016-10-26sit02spe0209-c00",
  "speaker_name": "Naci Ağbal",
  "party": "AKP",
  "side": "government",
  "topic": "education",
  "passage": "Sayın Başkanım, teşekkür ediyorum. Sayın Demirtaş asgari ücretlilerle ilgili olarak bir soru sordular. Öncelikle şunu ifade edeyim ki: Asgari ücretliler AK PARTİ hükûmetleri döneminde her zaman enflasyonun üzerinde ücret artışı almışlardır. Bir iki rakamı sizlerle paylaşayım. 2002 Aralık ayında asgari ücretlinin eline geçen net tutar 184 liraydı, 2016 yılı başında bu rakam 1.300 liraya çıktı. Bu dönemde gerçekleşen enflasyon yüzde 229; 2002 Aralıkla 2016 Aralık arasında toplam enflasyon yüzde 229. Hâlbuki yapılan artış yüzde 606. Reel olarak asgari ücretlinin gelirinde yüzde 115 artış yapıldı. Dolayısıyla, burada, hiçbir tereddüt yok ki AK PARTİ hükûmetleri döneminde, gerçekten, asgari ücretlilerimiz başta olmak üzere, tüm sosyal kesimlerin refah düzeyi artmıştır, gelirleri artmıştır. Değişik sorularda farklı milletvekillerimiz de gündeme getirdiği için topluca cevap vereyim: AK PARTİ hükûmetleri döneminde ne memurumuz ne emeklimiz ne BAĞ-KUR'lumuz ne 65 yaş aylığı alan vatandaşımız ne şeref aylığı alan vatandaşımız herhangi bir şekilde gelir kaybına uğramamıştır; tam tersine, bu dönemde, bütün bu sosyal kesimlerin gelirlerinde önemli derecede artış olmuştur. Biraz önce ifade etmiştim, tekrar ifade edeyim: Bakın, bu dönemde, en düşük memur maaşında reel olarak -bakın, enflasyondan arındırıyorum- yüzde 97 oranında refah artışı sağlanmıştır. Aile yardımı hariç, ortalama memur maaşında reel olarak yüzde 56,7 artış olmuştur. En düşük emekli aylığında, SSK, yüzde 62 reel artış olmuştur. Tarım BAĞ-KUR emekli aylığında yüzde 352 reel artış olmuştur. Esnaf BAĞ-KUR emekli aylığında yüzde 151 reel artış olmuştur. 65 yaş aylığı alan vatandaşımızın bu dönemdeki aylığında reel olarak yüzde 191 artış olmuştur.",
  "para_ids": [
   "tbmm-2016-10-26sit02spe0209par0227"
  ]
 },
 {
  "speech_id": "tbmm-2017-11-08sit09spe0339",
  "speaker": "Milletvekili",
  "date": "2017-11-08",
  "excerpt": "Bildiğiniz üzere 2016 yılında asgari ücrette yapılan artışla 2017 Ocak ayında bekâr ve çocuksuz asgari ücretlinin eline net 1.404 lira ücret geçmektedir. 2017 Eylül, Ekim, Kasım ve Aralık itibarıyla bazı ücretlilerin net eline geçen miktar artan vergi oranı sebebiyle 1.404 liranın altına düşmüştür.",
  "passage_id": "tbmm-2017-11-08sit09spe0339-c00",
  "speaker_name": "Fahrettin Oğuz Tor",
  "party": "MHP",
  "side": "opposition",
  "topic": "labor",
  "passage": "Bildiğiniz üzere 2016 yılında asgari ücrette yapılan artışla 2017 Ocak ayında bekâr ve çocuksuz asgari ücretlinin eline net 1.404 lira ücret geçmektedir. 2017 Eylül, Ekim, Kasım ve Aralık itibarıyla bazı ücretlilerin net eline geçen miktar artan vergi oranı sebebiyle 1.404 liranın altına düşmüştür. Bekâr ve çocuksuz asgari ücretlinin eline Eylül 2017'de 29 lira, Ekim, Kasım ve Aralık aylarında da 75'er lira olmak üzere toplam 256 lira daha az ücret ödenmiştir. İleride de ifade edeceğim üzere, yıllık enflasyonun asgari ücret artışının iki katı oranına ulaştığını birlikte düşündüğümüzde zaten zar zor geçinen asgari ücretli 2017 yılında fevkalade güç durumda kalmıştır. Bu sebeple tasarının 16'ncı maddesiyle ücretlilerin 2017 yılı Eylül, Ekim, Kasım ve Aralık aylarındaki ücretlerindeki düşüşün net asgari ücret düzeyine telafi edilmesini olumlu karşılıyoruz. Düzenlemeyi olumlu karşılamakla birlikte yeterli olmadığını da belirtmek isterim. Değerli milletvekilleri, 2016 yılında asgari ücretlinin eline net 1.300 lira geçmekteydi. 2017 yılında bu miktar 1.404 liraya yükselmiştir. 2016 yılından 2017 yılına ücret artışı yüzde 8'dir. Bir ayda ekim ayı enflasyonu yüzde 1,7, on aylık enflasyon 11,6, Ekim 2016'ya göre on iki aylık enflasyon yüzde 17,2'dir, on iki aylık ortalamalara göre ise 14,4'tür. Gerçekleşen dört enflasyon oranı fiyat artışlarının kasım ve aralıkta da devam edeceğini göstermektedir. Vatandaş motorine, benzine yapılan günübirlik zamları takip edemez hâle gelmiştir. Bu durumda yıl sonunda on iki aylık enflasyonun yüzde 14-15 aralığında gerçekleşmesi kuvvetle muhtemeldir. Bu tasarıyla yapılacak zamlarla fiyat artışları gelecekte daha da yüksek oranlara ulaşacaktır.",
  "para_ids": [
   "tbmm-2017-11-08sit09spe0339par0026"
  ]
 },
 {
  "speech_id": "tbmm-2017-01-04sit05spe0235",
  "speaker": "Milletvekili",
  "date": "2017-01-04",
  "excerpt": "Teşekkür ediyorum Sayın Başkan. Sayın Bakanım, 1 Ocak 2016 tarihinde asgari ücret, 1.300 TL yani yaklaşık 490 dolardı. 1 Ocak 2017'de asgari ücret, 1.404 TL yani 390 dolar.",
  "passage_id": "tbmm-2017-01-04sit05spe0235-c00",
  "speaker_name": "Baki Şimşek",
  "party": "MHP",
  "side": "opposition",
  "topic": "macroeconomics",
  "passage": "Teşekkür ediyorum Sayın Başkan. Sayın Bakanım, 1 Ocak 2016 tarihinde asgari ücret, 1.300 TL yani yaklaşık 490 dolardı. 1 Ocak 2017'de asgari ücret, 1.404 TL yani 390 dolar. Geçen yıla göre yaklaşık 100 dolarlık bir azalma var ama dönüyoruz, 9 bin dolar olan millî gelir, dolardaki artışla beraber, normal teknik hesaplara göre 7 bin dolarlara düşecekken yapılan revizyonla 11 bin dolara çıkarıldı. Siz buna inanıyor musunuz? Gerçekten millî gelir bu şekilde arttı mı? Artmışsa, asgari ücret alan insanlara bu niye yansımamıştır? Bu konuda bir açıklama yapar mısınız? Teşekkür ediyorum.",
  "para_ids": [
   "tbmm-2017-01-04sit05spe0235par0247"
  ]
 },
 {
  "speech_id": "tbmm-2016-01-21sit01spe0052",
  "speaker": "Milletvekili",
  "date": "2016-01-21",
  "excerpt": "Teşekkürler Sayın Başkan. Sayın Bakan, asgari ücrete göre prim ödeyen ve 1 Mayıs sonrası giriş yapan tarım sigortalıları 2015 yılında 322 lira prim ödemekteydi, bu tutar 2016 için 436 lira gibi bir rakama yükselmiştir. Bu rakam neredeyse yüzde 35 oranında bir artışa tekabül etmektedir.",
  "passage_id": "tbmm-2016-01-21sit01spe0052-c00",
  "speaker_name": "Serdal Kuyucuoğlu",
  "party": "CHP",
  "side": "opposition",
  "topic": "agriculture",
  "passage": "Teşekkürler Sayın Başkan. Sayın Bakan, asgari ücrete göre prim ödeyen ve 1 Mayıs sonrası giriş yapan tarım sigortalıları 2015 yılında 322 lira prim ödemekteydi, bu tutar 2016 için 436 lira gibi bir rakama yükselmiştir. Bu rakam neredeyse yüzde 35 oranında bir artışa tekabül etmektedir. Ödeme güçlüğü çeken birçok tarım sigortalımız bu artıştan dolayı mağdur durumdadır. Ayrıca prim ödemeyi aksatan tarım çalışanlarımız sağlık güvencesi haklarından da yararlanamamaktadır. Asgari ücretin daha fazla artmasına taraftar olan ve mevcut artışın da gerçekleşmesine neden olan bir partinin milletvekili olarak soruyorum: Bu artıştan mağdur olacak kesimlere ne gibi önlemler almayı düşünüyorsunuz? Yüzde 8 gibi bir enflasyon oranıyla girdiğimiz 2016 yılında ödeme güçlüğü çeken veya primlerini aksatması nedeniyle sağlık güvencesinden yoksun kalan tarım sigortalılarımız için Hükûmetimizin bir politikası var mıdır? Teşekkür ederim.",
  "para_ids": [
   "tbmm-2016-01-21sit01spe0052par0255"
  ]
 },
 {
  "speech_id": "tbmm-2015-12-15sit03spe0278",
  "speaker": "Bakan",
  "date": "2015-12-15",
  "excerpt": "Yasal çalışmalara bakıldığında, ülkemiz, Avrupa Konseyi Dönem Başkanlığımız döneminde İstanbul'da imzaya açılan, Kadınlara Yönelik Şiddet ve Aile İçi Şiddetin Önlenmesi ve Bunlarla Mücadeleye İlişkin Avrupa Konseyi Sözleşmesi yani İstanbul Sözleşmesi'ni ilk imzalayan ülkeler arasında yer almış olup 24 Kasım 2011",
  "passage_id": "tbmm-2015-12-15sit03spe0278-c11",
  "speaker_name": "Sema Ramazanoğlu",
  "party": "AKP",
  "side": "government",
  "topic": "social_welfare",
  "passage": "Bu kapsamda öncelikli başlıklarımız, kadına yönelik şiddetle mücadelede mevzuat çalışmaları, eğitim ve farkındalık artırma çalışmaları, kurumlar arası iş birliği ve koordinasyonu artırmayı, şiddet mağduru kadınların korunması ve desteklenmesine yönelik kurumsal mekanizmaların güçlendirilmesine yönelik çalışmalardır. Yasal çalışmalara bakıldığında, ülkemiz, Avrupa Konseyi Dönem Başkanlığımız döneminde İstanbul'da imzaya açılan, Kadınlara Yönelik Şiddet ve Aile İçi Şiddetin Önlenmesi ve Bunlarla Mücadeleye İlişkin Avrupa Konseyi Sözleşmesi yani İstanbul Sözleşmesi'ni ilk imzalayan ülkeler arasında yer almış olup 24 Kasım 2011 tarihinde Parlamentoda diğer ülkelerden önce onaylamış ve 14 Mart 2012 tarihinde onay belgesini Avrupa Konseyi Sekretaryasına ileten ilk ülke olmuştur. İstanbul Sözleşmesi'nin imzalanmasıyla birlikte, sözleşme hükümlerinin yerine getirilmesi kapsamında, 6284 sayılı Ailenin Korunması ve Kadına Karşı Şiddetin Önlenmesine Dair Kanun'un hazırlanması sürecinde sözleşmeyle getirilen yükümlülüklerin karşılanmasına özellikle önem verilmiştir. 6284 sayılı Kanun'un söz konusu sözleşme hükümleri çerçevesinde yürürlüğe girmesi yasal altyapının güçlendirildiğini ve kadına yönelik şiddetle mücadelenin bir üst seviyeye taşındığının en önemli göstergesidir. Yasal altyapının yanı sıra kadına yönelik şiddetle mücadelede kurumsal hizmet birimlerinin geliştirilmesi konusunda önemli adımlar atılmıştır. Şiddet önleme ve izleme merkezleri yani ŞÖNİM, şiddet olgusunun nedenleri, varlığı ve sonuçlarıyla tek elden ve çok yönlü mücadele edebilmek için 14 pilot ilde hizmete açılan, hâlihazırda 40 ilde hizmet veren şiddet önleme ve izleme merkezlerinin 81 ilde yaygınlaştırılması 2016 yılı sonuna kadar sağlanacaktır. Ayrıca, kadına yönelik şiddetle mücadelede koruyucu ve önleyici hizmetlerin vazgeçilmezleri olan kadın konukevleri kapsamında da önemli gelişmeler kaydedilmiştir.",
  "para_ids": [
   "tbmm-2015-12-15sit03spe0278par0298"
  ]
 },
 {
  "speech_id": "tbmm-2021-03-23sit01spe0068",
  "speaker": "Milletvekili",
  "date": "2021-03-23",
  "excerpt": "İstanbul Sözleşmesi'yle ilgili şunu ifade etmek isterim ki: Evet, 2011 yılında bu sözleşme imzalanmış ancak on yıla yakın uygulamalar neticesinde görülmüştür ki birtakım marjinal grupların kendilerini meşrulaştırmaya ilişkin, bu sözleşmenin arkasına gizlenildiği bir zemin oluşmuştur.",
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
  "speech_id": "tbmm-2020-11-25sit01spe0010",
  "speaker": "Milletvekili",
  "date": "2020-11-25",
  "excerpt": "Yine, ilk imzacılarından olduğumuz ve ismini de İstanbul'dan alan kadına yönelik şiddetle mücadelede koruma, önleme, yargılama ve politika üretme içeriğiyle sahip çıktığımız İstanbul Sözleşmesi'ne taraf olduk.",
  "passage_id": "tbmm-2020-11-25sit01spe0010-c01",
  "speaker_name": "Emine Sare Aydın Yılmaz",
  "party": "AKP",
  "side": "government",
  "topic": "civil_rights",
  "passage": "İktidarımız döneminde yapılan hukuki düzenlemelerin başında, herkesin kanun önünde eşit olduğunu güvence altına alan Anayasa'nın 10'uncu maddesine ekleme yaptık, 2010 yılında maddeye eklenen \"Bu maksatla alınacak tedbirler eşitlik ilkesine aykırı olarak yorumlanamaz.\" ifadesi, her şeyden önce, kadını merkeze alarak kadınlara pozitif ayrımcılık ilkesinin uygulanmasının önünü açmıştır. Yine, ilk imzacılarından olduğumuz ve ismini de İstanbul'dan alan kadına yönelik şiddetle mücadelede koruma, önleme, yargılama ve politika üretme içeriğiyle sahip çıktığımız İstanbul Sözleşmesi'ne taraf olduk. Her ne kadar toplumda bu sözleşmeye ilişkin farklı yorumlar çıksa da günümüzde aile içi şiddete uğramış kadını koruyan güçlü bir sözleşme olduğunu inkâr edemeyiz. Kadınlarımızın ölmemesi için, aile içi şiddetin daha fazla kadınlarımızı mağdur etmemesi için, kadına yönelik nefretin, ayrımcılığın, dışlanmanın son bulması için İstanbul Sözleşmesi'nin toplumumuza daha iyi anlatılması gerekliliğine tüm kalbimle inanıyorum. Ve yine iktidarımızın döneminde çıkan 6284 sayılı Ailenin Korunması ve Kadına Karşı Şiddetin Önlenmesine Dair Kanun, cumhuriyetten günümüze kadını ve aileyi merkeze alan, koruyan en kapsamlı kanunumuz olmuştur. ŞÖNİM'ler, Kadın Acil Destek İhbar Sistemi (KADES), elektronik kelepçe gibi birçok uygulama şiddete geçit vermek istemediğimizi gösteren uygulamalardır. Ancak beni rahatsız eden bir konuya değinmeden geçmek istemiyorum, şöyle ki: Bu kürsüden şiddetle ilgili söz alan muhalefet milletvekillerinin sürekli iktidar sıralarına yönelik sanki yukarıda saydığım düzenlemeler hiç yapılmamış gibi itham edici konuşmalarını ve meseleyi de sadece kendi tekellerinde görmelerini asla kabul etmiyorum. Kendimi bildim bileli bu konu üzerinde mücadele eden ben ve benim gibi arkadaşlarım bu konuyu muhalefetin iktidarı eleştirmek adına politik bir araç hâline getirmek istemelerinin farkındayız ve meseleyi araçsallaştırmalarına da asla müsaade etmeyeceğiz.",
  "para_ids": [
   "tbmm-2020-11-25sit01spe0010par0044"
  ]
 },
 {
  "speech_id": "tbmm-2022-03-16sit02spe0193",
  "speaker": "Milletvekili",
  "date": "2022-03-16",
  "excerpt": "Kadınlara Yönelik Şiddet ve Aile İçi Şiddetin Önlenmesi ve Bunlarla Mücadeleye İlişkin Avrupa Konseyi Sözleşmesi, Türkiye öncülüğünde İstanbul'da imzalandığı için \"İstanbul Sözleşmesi\" olarak anılıyor.",
  "passage_id": "tbmm-2022-03-16sit02spe0193-c00",
  "speaker_name": "Muhammet Naci Cinisli",
  "party": "IYI",
  "side": "opposition",
  "topic": "civil_rights",
  "passage": "Kadınlara Yönelik Şiddet ve Aile İçi Şiddetin Önlenmesi ve Bunlarla Mücadeleye İlişkin Avrupa Konseyi Sözleşmesi, Türkiye öncülüğünde İstanbul'da imzalandığı için \"İstanbul Sözleşmesi\" olarak anılıyor. Sözleşme, kadına yönelik şiddetin \"insan hakkı ihlali\" olarak sayılması ve şiddetle mücadele için kurumsal mekanizma öngörmesi bakımından çok önemli. AK PARTİ Hükûmetinin imkânı olmasına rağmen şerh ve şart koymadan ilk imza sahibi olduğu İstanbul Sözleşmesi'nin şiddeti sona erdirme ve ayrımcılığı sonlandırma konularında sosyal boyutu bulunuyor. İstanbul Sözleşmesi, aynı zamanda, AK PARTİ iktidarında kadınların pamuk ipliğine bağlanmış hak ve güvenliklerini korumaya vesile olan 6284 sayılı Kanun'a dayanan uluslararası bir belge. İstanbul Sözleşmesi'nin kadınlara sağladığı avantajların yanı sıra, sözleşme, aynı zamanda, imzalayan ülkelerin ISO belgesine sahip kurumlar gibi yüksek bir standarda sahip olduğunu; birinci sınıf, üst lig ülkeler arasında bulunduğunu kanıtlayan bir siyasi belgedir. Bu belgeyi yırtmak \"Üst lig standartlarına uymuyorum.\" demektir; bu, bir AK PARTİ tavrı ve ayıbıdır. Görülüyor ki AK PARTİ sözleşmeden çıkarak milletimizi ahlak ölçen bir sıfatla ayrıştırma gayriciddiliğine, sorumsuzluğuna gitti. Buradan soruyorum: Eğer ki sözleşmeden çıkılmasına itiraz edenlere ve muhalefete \"ahlaksız\" deniyorsa bu sözleşmeyi imzalayanlar hangi ahlak ölçüsüyle imza attılar? Konunun önemli bir diğer boyutu ise Türkiye Büyük Millet Meclisinin iradesini hiçe sayan sorumsuz tavırdır. Cumhurbaşkanlığı hükûmet sistemine uygun böylesine bir sorumsuzluk, kurumsal yapısı sağlam parlamenter sistem içerisinde düşünülemez bile. Sayın Genel Başkanımız Meral Akşener Hanımefendi'nin ısrarla üzerinde durduğu ve milletimizin değerini daha da iyi anladığı iyileştirilmiş, güçlendirilmiş parlamenter sisteme geçiş seçimlerden sonra Allah'ın izniyle gerçekleşecektir.",
  "para_ids": [
   "tbmm-2022-03-16sit02spe0193par0120"
  ]
 },
 {
  "speech_id": "tbmm-2020-07-21sit01spe0007",
  "speaker": "Milletvekili",
  "date": "2020-07-21",
  "excerpt": "Bir yandan erkek terörü kadınları hedef alırken, diğer yandan da birileri İstanbul Sözleşmesi'ni hedef alıyor. İstanbul Sözleşmesi'nin ailelerin dağılmasına yol açtığı, İstanbul Sözleşmesi'nin sanki boşanmaları arttıran bir sözleşmeymiş gibi saçmalığa varan yorumların köpürtüldüğünü görüyoruz.",
  "passage_id": "tbmm-2020-07-21sit01spe0007-c00",
  "speaker_name": "Candan Yüceer",
  "party": "CHP",
  "side": "opposition",
  "topic": "civil_rights",
  "passage": "Bir yandan erkek terörü kadınları hedef alırken, diğer yandan da birileri İstanbul Sözleşmesi'ni hedef alıyor. İstanbul Sözleşmesi'nin ailelerin dağılmasına yol açtığı, İstanbul Sözleşmesi'nin sanki boşanmaları arttıran bir sözleşmeymiş gibi saçmalığa varan yorumların köpürtüldüğünü görüyoruz. Özellikle, son dönemde, ne yazık ki bu kampanyalara AKP Genel Başkan Vekili ve ardından AKP Genel Başkanının da \"Gereği neyse yaparız, çıkarız. Halk istemiyorsa kaldırın.\" diyerek katılmasını gerçekten hayretle izliyoruz çünkü bu sözleşmeyi ya okumamışlar ya da okuduklarını anlamamışlar. İstanbul'da imzalanan, adını da İstanbul'dan alan, dokuz yıl önce imzalanan, altı yıl önce yürürlüğe giren bu sözleşme diyor ki: \"Ayrımcılık ve şiddete kimse maruz kalmasın. Ayrımcılık şiddeti arttırır, şiddet de daha fazla bir şekilde ayrımcılığı arttırır.\" Bu sözleşme \"Devletin görevi yalnızca iş işten geçtikten sonra suçluların peşine düşmek değil, o suç oluşmasın diye toplumsal koşulları dönüştürmektir.\" diyor. Adını bile İstanbul'dan alan, İstanbul gibi güzel olan bu sözleşmenin nesine karşısınız? Eşitlik politikalarına mı karşısınız? Kadınların şiddetten korunmasına, önlenmesine mi karşısınız, yoksa devlete ödev ve görevler yüklenmesine mi karşısınız? \"Aileyi korumaz.\" deniliyor; ailenin tüm bireylerini koruyan bu sözleşme aileyi korur ama tecavüzcüleri, katilleri, ailesine, sevdiklerine şiddet uygulayanları korumaz. İnsan korunmadan da aile korunmaz. Değerli arkadaşlar, İstanbul Sözleşmesi'ni hedef alanların ana argümanı, bu sözleşmenin –biraz önce de söylediğim gibi- aile kurumunu zayıflattığı iddiası üzerine oturtuluyor. Diyoruz ki: Amacı kadını şiddetten korumak olan sözleşme aileyi nasıl zayıflatır? Buna bir cevap verilmiyor. Sanırım, arzu edilen, kadınların şiddete karşı savunmasız kalması, kadınların şiddete karşı susması ve bunu kabullenmesi.",
  "para_ids": [
   "tbmm-2020-07-21sit01spe0007par0064"
  ]
 },
 {
  "speech_id": "tbmm-2022-06-23sit01spe0004",
  "speaker": "Milletvekili",
  "date": "2022-06-23",
  "excerpt": "Bugünlerde yine, ısıtılarak önümüze getirilen küresel dayatmanın bir eseri olan İstanbul Sözleşmesi de bunun en somut göstergelerinden bir tanesidir. Kadına şiddeti önlemek İstanbul Sözleşmesi'nin sadece bir kılıfıdır.",
  "passage_id": "tbmm-2022-06-23sit01spe0004-c01",
  "speaker_name": "Abdulkadir Karaduman",
  "party": "Saadet",
  "side": "opposition",
  "topic": "civil_rights",
  "passage": "Milletimiz bir taraftan iş birlikçi yönetimler tarafından yoksullaştırılırken diğer yandan küresel oluşumlar aracılığıyla da inancına saldırılmaktadır. Son zamanlarda artan sapkınlıkları meşru göstermeye çalışmaları, diğer yandan aile yapımızı bozmaya dönük hamleleri de bunun en somut göstergesidir. Bugünlerde yine, ısıtılarak önümüze getirilen küresel dayatmanın bir eseri olan İstanbul Sözleşmesi de bunun en somut göstergelerinden bir tanesidir. Kadına şiddeti önlemek İstanbul Sözleşmesi'nin sadece bir kılıfıdır. Kadını kalkan olarak, maske olarak kullanıp hem kadınlığı hem erkekliği bitirmenin, bir toplumu çökertmenin adıdır İstanbul Sözleşmesi. İstanbul Sözleşmesi'nin kadına şiddeti önleyeceğini savunmak, Amerika'nın Irak'a demokrasi götüreceğini savunmakla eş değerdir. ABD işgal için nasıl ki demokrasiyi istismar ediyorsa İstanbul Sözleşmesi'ni bize dayatan Batı da kadını istismar etmektedir. İstanbul Sözleşmesi'ni savunarak kadını savunmuş olmuyorsunuz, bizatihi kadını istismar etmiş oluyorsunuz. Bakın, raporlar ortada, bu sözleşmenin en iyi uygulandığı İskandinav ülkelerinde cinsiyet değiştirenlerin sayısı korkunç bir şekilde artarken kadına şiddet düşmemiş ve daha da artmıştır. İşte, tam da burada Genel Başkanımız Sayın Temel Karamollaoğlu'nun da ifadesiyle İstanbul Sözleşmesi şiddeti değil, cinsiyeti ortadan kaldırmak istiyor. Bu sözleşme, aile kurumunun dibine bir bomba yerleştiriyor. Aileyi korumadan kadına şiddeti önleyemezsiniz. Sadece hukuki düzenlemelerle bu konunun üstesinden gelmek mümkün değildir. Şiddeti oluşturan bütün sebepler bütünüyle ele alınmalı ve temel değerlerimizin topluma aktarılmasına ihtiyaç vardır. Bizler Saadet Partisi olarak buradan ilan ediyoruz ki biz var olduğumuz müddetçe bu sapkınlıkların meşrulaştırmaya hiçbir fâninin gücü yetmeyecektir. Biz bu ülkeyi sokakta bulmadık.",
  "para_ids": [
   "tbmm-2022-06-23sit01spe0004par0017"
  ]
 },
 {
  "speech_id": "tbmm-2021-06-29sit01spe0012",
  "speaker": "Milletvekili",
  "date": "2021-06-29",
  "excerpt": "Kanal İstanbul Türkiye'yi müthiş bir rekabetin yaşanacağı 21'inci yüzyıla hazırlayan, şehirlerini birbirlerine ve küresel merkeze bağlayan, büyük altyapı yatırımlarının tamamlayıcısı bir proje.",
  "passage_id": "tbmm-2021-06-29sit01spe0012-c00",
  "speaker_name": "Ali Cumhur Taşkın",
  "party": "AKP",
  "side": "government",
  "topic": "transportation",
  "passage": "Teşekkür ederim Sayın Başkan. Cumartesi günü İstanbul ve Türkiye için tarihî bir gün yaşandı. Cumhurbaşkanımız Sayın Recep Tayyip Erdoğan'ın on yıl önce duyurduğu çılgın projenin ilk temeli atıldı. On dokuz yıllık AK PARTİ iktidarında bir baştan bir başa otobanlar, duble yollar, tüneller, köprüler, demir, deniz ve hava yollarıyla donatılan Türkiye artık yeni bir su yoluyla tanışacak. Kanal İstanbul Türkiye'yi müthiş bir rekabetin yaşanacağı 21'inci yüzyıla hazırlayan, şehirlerini birbirlerine ve küresel merkeze bağlayan, büyük altyapı yatırımlarının tamamlayıcısı bir proje. Kanal İstanbul'la Türkiye'nin kalkınma tarihinde yeni bir sayfa açıldı, ülkemizin gelişmesi, milletimizin güçlenmesi yolunda atılan adımlara bir yenisi daha eklendi. Sadece Türkiye'nin değil, dünyanın en önemli projesi olarak değerlendirilen Kanal İstanbul'u ülkemize kazandıracak Cumhurbaşkanımız Sayın Recep Tayyip Erdoğan'a şükranlarımızı arz ediyor, Genel Kurulu saygıyla selamlıyorum.",
  "para_ids": [
   "tbmm-2021-06-29sit01spe0012par0067"
  ]
 },
 {
  "speech_id": "tbmm-2019-12-19sit03spe0414",
  "speaker": "Milletvekili",
  "date": "2019-12-19",
  "excerpt": "İşte bu başarı da hükûmetlerimizin bütçe politikalarının bir sonucu. Değerli milletvekilleri, İstanbul Milletvekili olarak İstanbul'daki dev bir projeye de işaret etmek, dikkat çekmek istiyorum, o da Kanal İstanbul Projesi. Ülkemiz için çok önemli bir proje, bir anlamda Boğaziçi'ni koruma ve kurtarma projesi.",
  "passage_id": "tbmm-2019-12-19sit03spe0414-c01",
  "speaker_name": "Tülay Kaynarca",
  "party": "AKP",
  "side": "government",
  "topic": "macroeconomics",
  "passage": "İşte bu başarı da hükûmetlerimizin bütçe politikalarının bir sonucu. Değerli milletvekilleri, İstanbul Milletvekili olarak İstanbul'daki dev bir projeye de işaret etmek, dikkat çekmek istiyorum, o da Kanal İstanbul Projesi. Ülkemiz için çok önemli bir proje, bir anlamda Boğaziçi'ni koruma ve kurtarma projesi. Kanal İstanbul, âdeta Boğaz'ın özgürlük projesi. Sayın Cumhurbaşkanımızın desteğiyle, yaklaşık sekiz yıldır bir proje üzerine çalışılıyor. 13 bin sayfalık bir rapor var, 57 kuruluştan alınan bilgiler; akademisyenler, çevre uzmanları, belediyeler, her kuruluştan alınan görevlerin birleştirildiği raporlarla hazırlanan çalışmalar. Halkımıza da soruldu ve Kanal İstanbul'a yüzde 70 destek veriliyor. Yani uzmanlar \"Tamam.\" diyor, halk destek veriyor ama İstanbul Belediye Başkanı karşıymış. Olabilir, karşıdırlar...\n\n... tıpkı Marmaray'a karşı oldukları gibi, tıpkı yeni havaalanı İstanbul Havaalanı'na karşı oldukları gibi hatta tünellere, köprülere karşı oldukları gibi hatta Keban Barajı, hatırlıyor musunuz \"Kurbağalarla ilgili göl yapıyorsunuz.\" demişlerdi, bugün Keban, Türkiye'nin en büyük enerji kaynakları arasında. O yüzden biz hizmet yolculuğumuza devam edeceğiz. Biz kulağımızı aziz milletimize dayadık ve bu yolculuk içerisinde, tıpkı Marmaray'ı yaptığımız gibi, Avrasya Tüneli'ni, Yavuz Sultan Selim'i, Osmangazi Köprüsü'nü, İstanbul Havaalanı'nı yaptığımız gibi...",
  "para_ids": [
   "tbmm-2019-12-19sit03spe0414par0249",
   "tbmm-2019-12-19sit03spe0414par0257"
  ]
 },
 {
  "speech_id": "tbmm-2018-07-25sit02spe0165",
  "speaker": "Milletvekili",
  "date": "2018-07-25",
  "excerpt": "Başkanım, sizin yolunuzla Komisyona bir soru sormak istiyorum. Kanal İstanbul çok önemli bir proje. Bu büyük ve önemli projenin İstanbul'umuza ekonomik katkıları neler olacak? İstanbul'da yaşayan halkımıza, vatandaşımıza ne sunacak? Biz bu projeyi anlatırken vatandaşımıza nasıl anlatmalıyız?",
  "passage_id": "tbmm-2018-07-25sit02spe0165-c00",
  "speaker_name": "Asuman Erdoğan",
  "party": "AKP",
  "side": "government",
  "topic": "transportation",
  "passage": "Başkanım, sizin yolunuzla Komisyona bir soru sormak istiyorum. Kanal İstanbul çok önemli bir proje. Bu büyük ve önemli projenin İstanbul'umuza ekonomik katkıları neler olacak? İstanbul'da yaşayan halkımıza, vatandaşımıza ne sunacak? Biz bu projeyi anlatırken vatandaşımıza nasıl anlatmalıyız? 1869'da açılan Süveyş Kanalı dikkate alındığında stratejik anlamda ondan çok daha üstün, çok daha gelecek vadeden bir kanal projesi olması itibarıyla, belki de dünyada birçok dengeyi değiştireceğini de göz önünde bulundurursak ülkemizin geleceği ve refahı açısından uzun vadede gelecek nesillere neler sunacağıyla ilgili bize bilgiler verir misiniz? Başka açılardan, trafik açısından, gemilerin geçişi açısından ne tür kolaylıklar sağlayacak? Bu konulara değinebilir misiniz? Bu kadar, sağ olun.",
  "para_ids": [
   "tbmm-2018-07-25sit02spe0165par0276"
  ]
 },
 {
  "speech_id": "tbmm-2021-02-18sit01spe0028",
  "speaker": "Milletvekili",
  "date": "2021-02-18",
  "excerpt": "Teşekkür ederim Sayın Başkan. AK PARTİ iktidarının Kanal İstanbul inadı sürüyor. Arnavutköy'de hayvancılık yapana çiftçilere Bakanlık talimatıyla \"Ahırlarınızı boşaltın.\" tebligatı gönderildi. Coronanın başlangıcında millet can derdindeyken maskeyle kanal ihalesi düzenleyen bir yönetimden başka ne beklenirdi ki?",
  "passage_id": "tbmm-2021-02-18sit01spe0028-c00",
  "speaker_name": "Mahmut Tanal",
  "party": "CHP",
  "side": "opposition",
  "topic": "environment",
  "passage": "Teşekkür ederim Sayın Başkan. AK PARTİ iktidarının Kanal İstanbul inadı sürüyor. Arnavutköy'de hayvancılık yapana çiftçilere Bakanlık talimatıyla \"Ahırlarınızı boşaltın.\" tebligatı gönderildi. Coronanın başlangıcında millet can derdindeyken maskeyle kanal ihalesi düzenleyen bir yönetimden başka ne beklenirdi ki? Tekrar uyarı görevimizi yapıyoruz. Kanal İstanbul, bir rant, talan, yıkım projesidir. Kanal İstanbul denilen projeyle, dünyanın incisi olan İstanbul kentimiz yaşanmaz bir hâl alacak. Kuzey ormanlarımız, su kaynaklarımız, meralarımız yok edilecek; tarım, hayvancılık iyice bitirilecek, yurttaşlarımız sağlıklı ve dengeli bir çevrede yaşama hakkından yoksun bırakılacak. Kanal İstanbul'la birlikte afet riski artacak. Kanal Projesi uluslararası hukuk ve uluslararası ilişkiler açısından da birçok sorunu beraberinde getirecektir. İktidar akıl tutulması yaşıyor. Gelin, bu sefer söz dinleyin, Kanal İstanbul projesinden vazgeçin. Teşekkür ediyorum, saygılarımı sunarım.",
  "para_ids": [
   "tbmm-2021-02-18sit01spe0028par0090"
  ]
 },
 {
  "speech_id": "tbmm-2020-12-12sit05spe0458",
  "speaker": "Milletvekili",
  "date": "2020-12-12",
  "excerpt": "Kısaca, Kanal İstanbul bir emlak ve rant projesidir.",
  "passage_id": "tbmm-2020-12-12sit05spe0458-c01",
  "speaker_name": "Gökan Zeybek",
  "party": "CHP",
  "side": "opposition",
  "topic": "housing",
  "passage": "Kısaca, Kanal İstanbul bir emlak ve rant projesidir. Reel ücretlerin enflasyon karşısında eridiği, hane halkı borçlarının son yirmi yılda onlarca kat arttığı, işsizliğin giderek tırmandığı, pandemiyle ekonomik buhran yaşayan Türkiye'de, Kanal İstanbul ve bunun bedeli cumhuriyet tarihinde hiç görülmemiş kadar ağır olacaktır. Dünyanın tatlı su kaynaklarının üzerine titrediği, herkes için sağlıklı ve ucuz gıdaya erişebilme konusunda yeni yöntemler aradığı bir dönemde, geri getirilemeyecek olan tarım, mera, sulak alanlarımız ve orman alanlarımız üzerinden hafriyat kamyonlarınızı geçireceksiniz. Kanalın özellikle Küçükçekmece ve Marmara arasındaki kısmı en zayıf halkayı oluşturmaktadır. Burası depremden en az 9 şiddetinde etkilenecektir. Yağma projeciliği ve ulusötesi borçlanmaya dayanan bir finansman modelinin öne çıkarıldığı Kanal İstanbul Projesi, iktidarın ideolojik olarak çıkmaza girdiğinin temel bir göstergesidir. Bilimsel çalışmalar önümüzdeki otuz yıl içinde 7 ve üzeri büyüklükteki bir deprem olma olasılığını yüzde 65 gösteriyor. Her geçen yıl bu risk daha da artmaktadır. Kanal İstanbul için tüketilecek kaynaklarla İstanbul depremine ilişkin yıkım ve can kaybı risklerini büyük ölçüde azaltarak, İstanbul depreme karşı güvenli bir kent kimliğine kavuşturulabilir. Genel Başkanımız Sayın Kemal Kılıçdaroğlu'nun dediği gibi, Türkiye Cumhuriyeti'nin tüm gayreti İstanbul'u depreme hazırlamak olmalıdır. Kanal İstanbul Projesi için verilen finansman rakamlarıyla bile İstanbul'da en az 1,5 milyon konutun depreme karşı yenilenmesi mümkündür.",
  "para_ids": [
   "tbmm-2020-12-12sit05spe0458par0229"
  ]
 },
 {
  "speech_id": "tbmm-2021-03-31sit03spe0372",
  "speaker": "Milletvekili",
  "date": "2021-03-31",
  "excerpt": "Teşekkürler Sayın Başkan. Süveyş Kanalı'nda yaşanan kazadan sonra \"İstanbul Boğazı'nı kazalardan korumak amacıyla Kanal İstanbul'u yapacağız.\" diyenler düşüncelerini değiştirmiş olmalıdır.",
  "passage_id": "tbmm-2021-03-31sit03spe0372-c00",
  "speaker_name": "Hayrettin Nuhoğlu",
  "party": "IYI",
  "side": "opposition",
  "topic": "environment",
  "passage": "Teşekkürler Sayın Başkan. Süveyş Kanalı'nda yaşanan kazadan sonra \"İstanbul Boğazı'nı kazalardan korumak amacıyla Kanal İstanbul'u yapacağız.\" diyenler düşüncelerini değiştirmiş olmalıdır. Süveyş Kanalı 313 metre, Kanal İstanbul 275 metre genişliğinde, İstanbul Boğazı'nın ise en dar yeri 698 metredir; genişlik ve derinlik bakımından mukayese bile edilemez. Zaten, Kanal İstanbul'un hiçbir haklı gerekçesi yoktur. Süveyş Kanalı'ndaki olaylardan ders çıkarmak gerektiğini düşünüyorum, hiçbir proje inatla yapılmaz. Akademik camiadan onay almamış, ÇED raporu çok yetersiz, hesaplamaları yanlış, 1/100. 000 ölçekli çevre düzeni planına aykırı olan, İstanbul'u ve bölgeyi geriye dönüşü olmayan tehlikeye atacak Kanal İstanbul'dan vazgeçildiğini, bilimin ve aklın gereği olarak ummak istiyorum.",
  "para_ids": [
   "tbmm-2021-03-31sit03spe0372par0055"
  ]
 },
 {
  "speech_id": "tbmm-2018-12-16sit03spe0324",
  "speaker": "Milletvekili",
  "date": "2018-12-16",
  "excerpt": "Suriye'nin kuzeyine yapılan Fırat Kalkanı ve Zeytin Dalı askerî harekâtları sonrasında Suriye'nin bütünlüğünü bozmaya yönelik bu tehditlerin önüne geçilmiştir. Türkiye'nin yaptığı bu başarılı harekâtlar sonrasında küçük bir grup da olsa Suriyeli sığınmacıların ülkelerine dönüşüne sebep olunmuştur.",
  "passage_id": "tbmm-2018-12-16sit03spe0324-c06",
  "speaker_name": "Metin Nurullah Sazak",
  "party": "MHP",
  "side": "government",
  "topic": null,
  "passage": "Durumları ülkelerine dönmeye müsait olanlar tespit edilip geri gönderilmeli, bunun yanı sıra, Suriye'deki iç karışıklığın giderilmesi ve toprak bütünlüğünün bozulmaması için diplomatik temaslar sağlanmalıdır. Ülke bütünlüğü sağlanmadığı sürece bölge âdeta bir terör yuvası olmakta ve Türkiye'ye tehdit oluşturmakta, yaşanan göç dalgası alınan önlemlere rağmen devam etmektedir. Suriye'nin kuzeyine yapılan Fırat Kalkanı ve Zeytin Dalı askerî harekâtları sonrasında Suriye'nin bütünlüğünü bozmaya yönelik bu tehditlerin önüne geçilmiştir. Türkiye'nin yaptığı bu başarılı harekâtlar sonrasında küçük bir grup da olsa Suriyeli sığınmacıların ülkelerine dönüşüne sebep olunmuştur. Bu harekâtlarda gösterilen başarılar Fırat'ın doğusuna yapılacak bir harekâtla devam etmeli, besleme ve dış destekli terör örgütleri bölgeden temizlenmeli, sığınmacılar emniyet içinde ülkelerine dönmelidir. Devletimizin ve büyük Türk milletinin bu sorunları çözecek güçte olduğuna ve asli vazifesi olan adaletin tesisine, cihan hâkimiyetine doğru yöneleceği inancıyla konuşmama son vermeden önce, kardeş ülke Azerbaycan'ın merhum Cumhurbaşkanı Ebulfez Elçibey'in sözünü bir kez daha hatırlatmak isterim: \"Sen Türk olduğunu unutsan da düşman asla unutmaz.\" Bütçenin hayırlı olmasını diliyor, yüce heyetinizi saygılarımla selamlıyorum.",
  "para_ids": [
   "tbmm-2018-12-16sit03spe0324par0559"
  ]
 },
 {
  "speech_id": "tbmm-2019-12-14sit01spe0044",
  "speaker": "Milletvekili",
  "date": "2019-12-14",
  "excerpt": "Buraların yeniden inşası ve iş imkânlarının yaratılmasıyla Suriyelilerin ülkelerine geri dönüşü cazip hâle getirilmelidir, bunun maliyetinin ülkemiz tarafından karşılanabilmesi de mümkün görünmemektedir.",
  "passage_id": "tbmm-2019-12-14sit01spe0044-c05",
  "speaker_name": "Ümit Yılmaz",
  "party": "MHP",
  "side": "government",
  "topic": "public_lands",
  "passage": "Yerel entegrasyonun ekonomik boyutuna göz atacak olursak, Sayın Cumhurbaşkanımızın ifadesiyle, şu ana kadar ülkemizin Suriyeli göçmenlere harcadığı para 40 milyar dolar civarındadır. Suriyelilerin ekonomiye getirdiği söylenen 2 milyar dolarlık katkı ve Avrupa Birliğinden alınan 3 milyar euro, yapılan masrafların faizini bile karşılamamaktadır. Oysa 40 milyar doların ekonomiye ve yatırıma yönlendirilmesinin ülkemize getireceği kazanç ve refah hesap edildiğinde, Düzce'de tamamlanmayan yolları ve yatırımları, ülkemizde yapılacak projeleri göz önünde bulundurmak gerekmektedir. Değerli milletvekilleri, bir diğer kalıcı çözüm, gönüllü geri dönüşün sağlanmasıdır. Maalesef, bu da kısa zaman içinde sağlanabilecek gibi görünmemektedir. Ülkemizin yapmış olduğu Zeytin Dalı, Fırat Kalkanı, Barış Pınarı Harekâtlarıyla oluşturulan güvenli bölgelere 370 bin civarında Suriyelinin yerleşmesi sağlanmıştır ancak bu sayı yeterli değildir. Buraların yeniden inşası ve iş imkânlarının yaratılmasıyla Suriyelilerin ülkelerine geri dönüşü cazip hâle getirilmelidir, bunun maliyetinin ülkemiz tarafından karşılanabilmesi de mümkün görünmemektedir. Yerleşim yerlerinin imkânı ve iskânı için Avrupa Birliği ve Birleşmiş Milletler elini taşın altına koymak mecburiyetindedir. Gönüllü geri dönüşün sağlanmasının hem ülkemiz hem de dünya açısından en ucuz maliyeti ise yeni Suriye Anayasası'nın düzenlenmesidir. Ülkemizde yaşayan Suriyelilerin canını, malını, inancını, kültürünü koruyacak ve güvenliğini sağlayacak bir yeni anayasa yazımı sonucunda ülkelerine gönüllü olarak dönmelerinin önünü açmak en mantıklı çözümdür. Güvenlikleri sağlanan Suriyelilerin kendi ülkelerine dönmeleri, ağır bir yıkım geçiren ve nitelikli eleman ihtiyacı olan ülkelerinin toparlanması için de gereklidir. Bu yüzden, Suriyelilere vatandaşlık verilirken bu durumun göz önünde bulundurulması ve Türk vatandaşlığının verilmesinde gözetilen istisnai vatandaşlık hükümleri tekrar gözden geçirilmelidir. Ayrıca, Türk vatandaşlığı verilirken sadece maddi yatırımları göz önünde bulundurmak da yanlış bir bakış açısıdır.",
  "para_ids": [
   "tbmm-2019-12-14sit01spe0044par0319"
  ]
 },
 {
  "speech_id": "tbmm-2019-12-14sit04spe0392",
  "speaker": "Milletvekili",
  "date": "2019-12-14",
  "excerpt": "Sığınmacıların savaştan ve terörden arınmış topraklarına geri dönüp eski mutlu yaşamlarına kavuştuklarını görmek en büyük dileğimiz. Her ne kadar onlara güvenli bir hayat ve birtakım hizmetler sunulsa da kendi vatanlarındaki hayatlarından daha güzel bir yaşamı onlara sunduğumuzu söyleyemeyiz.\n\nTeşekkürler Başkanım.",
  "passage_id": "tbmm-2019-12-14sit04spe0392-c02",
  "speaker_name": "Serap Yaşar",
  "party": "AKP",
  "side": "government",
  "topic": "immigration",
  "passage": "Ne mutlu bize ki aziz milletimiz nezdinde bu zihniyet bir kabul görmemektedir. Tüm dünya ırkçılık ve yabancı düşmanlığının pençesine düşmüşken ülkemizde bu neviden olayların yaşanmaması inanıyorum ki hepimiz için gurur kaynağıdır. İçişleri Bakanlığının verilerine göre 2018-2019 yılları arasında tüm asayiş olayları içinde Suriyelilerin suça karışma oranı binde 8'dir, bunlara da adil yargılama çerçevesinde gerekli cezalar verilmektedir. Sığınmacıların savaştan ve terörden arınmış topraklarına geri dönüp eski mutlu yaşamlarına kavuştuklarını görmek en büyük dileğimiz. Her ne kadar onlara güvenli bir hayat ve birtakım hizmetler sunulsa da kendi vatanlarındaki hayatlarından daha güzel bir yaşamı onlara sunduğumuzu söyleyemeyiz.\n\nTeşekkürler Başkanım. İnanıyorum ki ülkemize sığınanlar için yaptıklarımız bugünle sınırlı kalmayacaktır. Tarih nezdinde topraklarımızda doğup eğitim alarak hayata hazırlanan çocukların, meslek sahibi olan kadınların, yaşamlarını bir dönem burada geçirenlerin hayatına dokunmuş olmanın elbette bizim için de olumlu bir geri dönüşü olacaktır; hem insanlık hem de göç tarihindeki müstesna yerini alacaktır bu yapılanlar. Sadece ülkemize sığınanların değil, dünyanın dört bir yanındaki göçmenlerin, Arakan'dan Filistin'e, Ürdün'den Lübnan'a tüm mazlumların sesini Birleşmiş Milletler Genel Kurulu da dâhil olmak üzere her platformda duyuran Sayın Cumhurbaşkanımıza şükranlarımı sunuyorum. 2020 yılı bütçesinin ülkemiz için hayırlı olmasını diliyor, hepinize saygılar sunuyorum.",
  "para_ids": [
   "tbmm-2019-12-14sit04spe0392par0431",
   "tbmm-2019-12-14sit04spe0392par0440"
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
  "speech_id": "tbmm-2019-06-19sit03spe0243",
  "speaker": "Milletvekili",
  "date": "2019-06-19",
  "excerpt": "Lübnan gibi, Ürdün gibi, Mısır gibi diğer Arap ülkelerine baktığımızda, sığınan sığınmacılar bu ülkelerde toplumlara entegre edilmeden Suriye'ye geri yollanmaya başlamışlardır. Biz sığınmacıları asker yapacak düzenlemeler içinde olmamalıyız diyorum.",
  "passage_id": "tbmm-2019-06-19sit03spe0243-c00",
  "speaker_name": "Şenol Sunat",
  "party": "IYI",
  "side": "opposition",
  "topic": "immigration",
  "passage": "Değişiklik önergesi vermiş olduğumuz 43'üncü madde, sonradan vatandaş olanların askerlik yükümlülüklerini düzenleyen bir madde. 1111 sayılı Askerlik Kanunu'nda bu madde var ama o dönemde kitlesel hâlde bir sığınmacı sorunu yok ülkemizde ve sığınmacılara vatandaşlık vermek için de bir uğraş yok. Açık sınır politikaları sonucunda -ki dünyada böyle bir örnek yok- Türkiye'ye gelen sığınmacıların Türkiye'de kalmasına yönelik AKP'nin popülist politikaları sonucunda bugün ülkemizde kayıtlı 3 milyon 800 bin, kayıtsız 1 milyon 500 bin, toplam 5 milyon 300 bin Suriyeli sığınmacı yaşamaktadır. Lübnan gibi, Ürdün gibi, Mısır gibi diğer Arap ülkelerine baktığımızda, sığınan sığınmacılar bu ülkelerde toplumlara entegre edilmeden Suriye'ye geri yollanmaya başlamışlardır. Biz sığınmacıları asker yapacak düzenlemeler içinde olmamalıyız diyorum. Vatandaş olmanın en kolay ve en ucuz olduğu ülke durumuna düşürüldüğü bir Türkiye tablosu yaşıyoruz. Ocak ayında, İçişleri Bakanımız var ya, Soylu, açıkladı, 76.443 Suriyeliye vatandaşlık verildiğini söyledi. Ne kadar doğrudur, emin olamıyoruz. \"Ülkemiz için bu nüfus artışı avantajlıdır.\" dediler. Ya, biz kabile devleti miyiz? Sınırlarımızı açıp herkesin vatandaş olmasını sağlayacak bir yapı, ancak kabile devletlerinde var olur. Türk vatandaşlığına geçirilen ve geçirilmesi hedeflenen Suriyeli sığınmacıları Türk Silahlı Kuvvetleri bünyesine dâhil mi edeceğiz? Ki bunlar içinde selefi cihatçı grupların olduğu düşünüldüğünde gelecekteki tehlikeyi hepimizin çok iyi algılaması gerekir. Savaştan kaçan, kendi vatanlarını terk eden askerlik çağında 1 milyona yakın sığınmacı var ülkemizde sayın milletvekilleri, bunun önünü açamayız. Suriyelilere vatandaşlık değil, Suriye'de vatanlarını geri vermenin yolunu bulmalıyız. Suriyelilere ayrılmak zorunda kaldıkları vatanlarını geri vermek emperyalizmin kazdığı tuzağı bozmak demektir. Suriye'nin toprak bütünlüğünün korunması, Türkiye'nin toprak bütünlüğünün korunmasıdır.",
  "para_ids": [
   "tbmm-2019-06-19sit03spe0243par0194"
  ]
 },
 {
  "speech_id": "tbmm-2018-12-16sit04spe0386",
  "speaker": "Bakan",
  "date": "2018-12-16",
  "excerpt": "2023 hedefine yürüyen güçlü Türkiye'de şehir hastanelerini sağlıkta gelinen ve hizmetin alınabildiği son nokta olarak planlıyoruz. Amacımız, bu hastanelere başvuran her hastanın sağlıkla ilgili sorunlarının tamamını bir merkezde sonuçlandırabilmesidir.",
  "passage_id": "tbmm-2018-12-16sit04spe0386-c08",
  "speaker_name": "Fahrettin Koca",
  "party": "AKP",
  "side": "government",
  "topic": "health",
  "passage": "2019-2021 yılları arasında 19.782 yataklı 168 hastanemizi tamamlamayı hedefliyoruz. Önümüzdeki yıl 67 hastaneyi daha hizmete alarak 6.480 nitelikli yatak kapasitesi daha kazandırmayı hedefledik. Kamu-özel ortaklığı projeleriyle Türkiye'de geleceğin hastanelerini vatandaşlarımızın hizmetine sunmaya başladık. 2023 hedefine yürüyen güçlü Türkiye'de şehir hastanelerini sağlıkta gelinen ve hizmetin alınabildiği son nokta olarak planlıyoruz. Amacımız, bu hastanelere başvuran her hastanın sağlıkla ilgili sorunlarının tamamını bir merkezde sonuçlandırabilmesidir. Şehir hastanelerinin kapılarını üniversitelerimize açarak buralarda mükemmeliyet merkezleri kurmayı planlıyoruz. Şehir hastanelerimizin üniversitelere açılması hem hizmet kalitesine hem de üniversitelerimizin yeni bir açılım yapmasına fırsat sağlayacaktır. Nitelikli insan kaynağına altyapısı güçlü modern tesislerde görev yapma fırsatının verilmesi, bu esnada belli teşvik modelleriyle desteklenmesi, ileri eğitim ve beceri gerektiren özellikli tıbbi hizmetlerin başarıyla verildiği mükemmeliyet merkezleri kurmamızı kolaylaştıracaktır. Ayrıca, Türkiye'yi sağlık turizminde önemli bir marka hâline getirmek hedefinin en önemli yapı taşlarından birisi 30 bin nitelikli yatağıyla şehir hastaneleri olacaktır. Şu ana kadar Adana, Isparta, Mersin, Yozgat, Kayseri, Elâzığ, Eskişehir ve Manisa şehir hastaneleri hizmete girmiştir. Önümüzdeki günlerde 3.704 yataklı dünyanın 3'üncü büyük hastaneler kompleksini Ankara'da açmayı hedefliyoruz. Değerli milletvekilleri, bu arada şehir hastaneleriyle ilgili asılsız söylemlere cevaben bazı hususlara değinmek istiyorum. Kamu-özel iş birliğiyle hastane inşa süremiz çok kısalmış, ortalama sekiz on yıldan iki üç yıla inmiş olmasının yanında, yatırım yükünün uzun yıllara yayılması ve uzun süreli tüm bakım ve onarım maliyetleri ile idame risklerinden kamunun sıyrılması gibi avantajları bilinmektedir. Kamuoyunda bazı platformlarda ve burada dile getirildiği gibi, şehir hastanelerinde özellikle garanti konusu çok konuşulan bir konu. Altını çizerek söylüyorum, hasta garantisi verildiği iddiaları gerçek dışıdır.",
  "para_ids": [
   "tbmm-2018-12-16sit04spe0386par0350"
  ]
 },
 {
  "speech_id": "tbmm-2017-06-17sit01spe0069",
  "speaker": "Milletvekili",
  "date": "2017-06-17",
  "excerpt": "Şehir hastanelerini bir kez daha sizlere anlatabilme fırsatı verdiğiniz için ayrıca teşekkürlerimi sunuyorum. AK PARTİ'yle birlikte, Türkiye, büyük bir gelişim ve değişimi yaşıyor, yaşamakta. Bunun da önceliğini sağlık politikalarında ve sağlık alanında görüyoruz.",
  "passage_id": "tbmm-2017-06-17sit01spe0069-c00",
  "speaker_name": "Vural Kavuncu",
  "party": "AKP",
  "side": "government",
  "topic": "health",
  "passage": "Şehir hastanelerini bir kez daha sizlere anlatabilme fırsatı verdiğiniz için ayrıca teşekkürlerimi sunuyorum. AK PARTİ'yle birlikte, Türkiye, büyük bir gelişim ve değişimi yaşıyor, yaşamakta. Bunun da önceliğini sağlık politikalarında ve sağlık alanında görüyoruz. Topluma çıkarsanız, konuştuğunuzda \"Yiğidi öldür ama hakkını ver.\" diye muhalefete bağlı olan seçmenlerin bile söylediği, sağlıkta gelişmeleri ve hakkımızı teslim eden önemli bir gelişmeyi de görmüş olursunuz. Bu dönemde şehir hastaneleri de bu dönüşüm açısından en önemli paydalardan bir tanesi. Evet, şu anda 42 bin yataklı 30 tane şehir hastanesi projemiz var. Bunlardan 3 tanesi -Isparta, Mersin ve Yozgat- açıldı, 18 proje devam ediyor, 2 tanesi ihale sürecinde, 7 tanesinin ise ihalesi yapılacak. Biz bunlarla birlikte, vatandaşımıza hak ettiği ölçüde, dünya standartlarında, gelişmiş, nitelikli sağlık hizmetini verecek özellikle altyapılara kavuşturmak istiyoruz. Bir hastaya, bir hasta yatağı başına yaklaşık 280 ile 300 metrekarelik alanlar ayırdığımız doğrudur; bu, bir politikadır. Biz diyoruz ki, vatandaşımıza biz bunu layık görüyoruz, vatandaşımızın bu şekilde hizmet almasını istiyoruz, bu şekilde hastaneler yapıyoruz. Siz de söyleyin ki: \"Bu, bizim halkımız için lükstür, biz bu şekilde bir hastane yapılmasına karşıyız, biz başka türlü bir hastane veya sağlık modeli söylüyoruz.\" Bakın, eğer bunlar yapılmıyor olsaydı, burada bunların eksikleri ve sorunları konuşuluyor olacaktı. Geçmiş dönemlerde değişik aksamalar gelişince burada muhalefet milletvekilleri \"Şehir hastanesi mi, şehir efsanesi mi, niye bizim oradaki şehir hastanesi gecikti?\" diye söylüyorlardı. Şimdi yapıyoruz, şimdi çamurun ve karalamanın bini bir para. Tabii ki bunların içerisinde vatandaşımıza doğru bilgilerle bunları aktarmakta yarar var. Öncelikle hazine ve kira garantisinden bahsediyorsunuz.",
  "para_ids": [
   "tbmm-2017-06-17sit01spe0069par0445"
  ]
 },
 {
  "speech_id": "tbmm-2013-01-02sit04spe0108",
  "speaker": "Milletvekili",
  "date": "2013-01-02",
  "excerpt": "Sağlık Bakanlığı, 45.000 yatak kapasiteli, yaklaşık 44.635 yatak kapasiteli şehir hastaneleri modelini… 18 tane hastanenin projesi Yüksek Planlama Kurulundan geçmiş olup yine 4 tane hastanenin de yapım aşamasına ihaleleri yapılmıştır. Bunlardan bir tanesi Kayseri'deki olan…",
  "passage_id": "tbmm-2013-01-02sit04spe0108-c02",
  "speaker_name": "İsmail Tamer",
  "party": "AKP",
  "side": "government",
  "topic": "health",
  "passage": "Arsa üzerindeki yüklenicilere ticari alanlar oluşturarak ödenecek olan rakamı daha da aşağıya çekmek de ayrıca amaçlanmaktadır. Sağlık Bakanlığı, 45.000 yatak kapasiteli, yaklaşık 44.635 yatak kapasiteli şehir hastaneleri modelini… 18 tane hastanenin projesi Yüksek Planlama Kurulundan geçmiş olup yine 4 tane hastanenin de yapım aşamasına ihaleleri yapılmıştır. Bunlardan bir tanesi Kayseri'deki olan… Hiçbir problem yoktur, Sayın Başbakanımız tarafından temeli atılmıştır, hâlâ yapımı da devam etmektedir. Onun yanında, onların da belirttiği gibi Etlik, Bilkent ve Elâzığ hastaneleri Danıştay tarafından yürütmeyi durdurma kararı almıştır. Niçin almıştır? Bunun ihalelerle ilgili de bir problemi yoktur aslında. Aldığı olay, orada belirtilen arsanın yanındaki Millî Emlake bağlı arsalar var ise bu arsaların kullanımını daha az bir bedelle bu yüklenici firmanın kullanmasıyla ilgili bir madde vardır. Bu maddeyle ilgili yapmıştır, kanuni süreç devam etmektedir, ben inanıyorum ki bu mahkeme sonucunda da rahatlıkla buradaki durdurulan karar da ortadan kaldırılacaktır. Bunun yanında 2.680 yataklı İstanbul İkitelli –bunların isimlerini sayarak geçeceğim, 18 tane hastanenin- Yozgat hastanesi, Manisa şehir hastanesi, Konya şehir hastanesi, Mersin şehir hastanesi; yine, 9 proje içerisindeki Adana şehir hastanesi, Bursa şehir hastanesi, Gaziantep fizik tedavi ve psikiyatri bölümlerinin birlikte olduğu hastaneler, İzmir Bayraklı Hastanesi… Yine İzmir Bayraklı Hastanesiyle ilgili, geçenlerde Cumhuriyet gazetesinde, defalarca ihale yapılan bir sistemi orada ifade etmektedir. Bu nedir biliyor musunuz? Bu, açıklığın ifadesidir; bu, herkesin, basının önünde yapıldığının bir ifadesidir. Üstelik, Cumhuriyet gazetesi tarafından da yazılmıştır ki \"Basına kapalı, herkese kapalı.\" diye ifade ettiğiniz için bunları söylüyorum.",
  "para_ids": [
   "tbmm-2013-01-02sit04spe0108par0226"
  ]
 },
 {
  "speech_id": "tbmm-2018-04-12sit01spe0052",
  "speaker": "Milletvekili",
  "date": "2018-04-12",
  "excerpt": "Kalkınma Bakanlığının raporuna göre 18 şehir hastanesinin toplam yatırım tutarı 10,5 milyar dolar. Yirmi beş yılda devlet tarafından şirketlere ödenecek kira tutarı ise 30,2 milyar dolar. Birkaç yılda sabit yatırım tutarı karşılanacak hastaneler için yirmi beş yıl boyunca yüksek miktarlarda ödemeler yapılacaktır.",
  "passage_id": "tbmm-2018-04-12sit01spe0052-c00",
  "speaker_name": "Hüseyin Çamak",
  "party": "CHP",
  "side": "opposition",
  "topic": "health",
  "passage": "Kalkınma Bakanlığının raporuna göre 18 şehir hastanesinin toplam yatırım tutarı 10,5 milyar dolar. Yirmi beş yılda devlet tarafından şirketlere ödenecek kira tutarı ise 30,2 milyar dolar. Birkaç yılda sabit yatırım tutarı karşılanacak hastaneler için yirmi beş yıl boyunca yüksek miktarlarda ödemeler yapılacaktır. Yapılan hesaba göre 18 şehir hastanesi için ödenecek yıllık kira miktarı 3 milyar lirayı geçmiştir. Planlanan 31 şehir hastanesi tamamlandığında ise yıllık kira bedelinin yaklaşık 5 milyar lira olması beklenmektedir. 31 şehir hastanesi üzerinden yapılan hesaplamaya göre, şehir hastanesi başına 1.311 yatak düşmektedir. Oysa araştırmalar, 200 yatağın altında ve 600 yatağın üzerinde verimliliğin önemli oranda azaldığını göstermektedir. Şehirden uzak büyük hastanelerin yapılmasının yerine kent içinde 200 ila 600 yatak kapasiteli hastaneler kapatılmadan, yerinde kalması ve ihtiyaca göre bu kapasiteye sahip hastanelerin yaygınlaştırılmasının önemine işaret ediyor. Şehir hastanelerinin yapılmasına Başbakanın Başkanlığındaki Yüksek Planlama Kurulu karar veriyor. Bu kurul şehir hastanelerinin yapılmasına, yapılacak hastanedeki yatak sayısı kadar yatağın mevcut hastanelerden azaltılması ya da mevcut hastanelerin kapatılması kaydıyla izin vermektedir. Böylece, şehir hastanesi kurulan illerde Sağlık Bakanlığı hastanelerinde anlamlı miktarda yeni hasta yatağı oluşmamaktadır. Örneğin kapatılan Mersin Devlet Hastanesi ile Mersin Kadın Doğum ve Çocuk Hastanesinin toplam yatak kapasitesi 812'ydi. Mersin Şehir Hastanesinde belirtilen yatak kapasitesi 1.259. Mevcut hastaneler kapatıldığı için aslında Mersin'imizde önemli oranda bir yatak artışı söz konusu olmamıştır. Bütün bu yatırım ve bedellerle kentimiz sadece 447 yatak kazanmış oldu. Son edindiğim bilgilere göre Mersin Şehir Hastanesinin aylık cirosu 22 ile 24 milyon lira arasında değişmektedir. Oysa devlet yatırımcı firmaya aylık 35-40 milyon lira arasında ödeme gerçekleştiriyor.\n\nHem de doluluk oranı yüzde 90-95 olmasına rağmen. SUT fiyatları sekiz on yıldır artmadığından böyle bir fark meydana gelmektedir. SUT sabit kaldığından sağlık çalışanlarının döner sermayeden aldıkları ücret de yıllardır artmıyor. Çok daha önemlisi, devlet hazine garantisi vermesine karşın şehir hastanelerine sağlanan krediler bütçede görülmemektedir. Sonuç olarak, çok daha az harcama yapılarak vatandaşın kaliteli hizmet alacağı, kolay ulaşabileceği, sağlık çalışanlarının haklarının korunacağı bir sistem kurulabilirdi. Genel Kurulu saygıyla selamlıyorum.",
  "para_ids": [
   "tbmm-2018-04-12sit01spe0052par0302",
   "tbmm-2018-04-12sit01spe0052par0309"
  ]
 },
 {
  "speech_id": "tbmm-2021-07-17sit03spe0088",
  "speaker": "Milletvekili",
  "date": "2021-07-17",
  "excerpt": "Şehir hastaneleri konusunu ve uyguladığınız sağlık politikanızın yanlışlıklarını daha önce pek çok defa bu kürsüde anlattık, farklı şekillerde dile getirdik. Aslında dünya diyor ki: En verimli hastane modeli 200 ila 600 yatak, siz yatak sayısı 1.300'e varan hastaneler yaptınız.",
  "passage_id": "tbmm-2021-07-17sit03spe0088-c00",
  "speaker_name": "Aylin Cesur",
  "party": "IYI",
  "side": "opposition",
  "topic": "health",
  "passage": "Şehir hastaneleri konusunu ve uyguladığınız sağlık politikanızın yanlışlıklarını daha önce pek çok defa bu kürsüde anlattık, farklı şekillerde dile getirdik. Aslında dünya diyor ki: En verimli hastane modeli 200 ila 600 yatak, siz yatak sayısı 1.300'e varan hastaneler yaptınız. Ankara Şehir Hastanesinde bir poliklinikten diğerine gitmek aslında neredeyse yarım saat sürüyor, düşünün geri kalanını. Şehir merkezlerinden uzaktalar, ulaşım ayrı bir sorun; bunları hep defalarca dile getirdik. Mesela Bursa Şehir Hastanesi bir dağın tepesinde, hani Mudanya'ya Bursa'nın bazı mahallelerinden daha yakın. Ankara Numune Hastanesi kapandı, Keçiören'deki meslek hastalıkları hastanesine gitmeye başladı hastalar; hâlbuki oranın amacı meslek hastalıklarına yönelikti, başka bir şekilde hizmet vermeye başladı, amacından saptı hastane mecburen açığı kapatmak için. Çoğu hastaneye vakalar çok geç kalıyor, acillere çok geç ulaşıyor ve şehir hastaneleri kurulurken aslında kapatılan hastanelerin kapatılmasının ne kadar yanlış olduğunu, Numune Hastanesinin kapatılmasının ne kadar yanlış olduğunu defalarca burada söyledik. Ben de Numune Hastanesinde çalışmış bir hekim olarak gerçekten çok üzülüyorum. Sonra mecbur kaldınız, yeniden açtınız hastaneyi. Etlik ve Bilkent Şehir Hastaneleri için Ankara'da 11 tane hastane kapatılıyor değerli arkadaşlar yani durumun vahametini görün diye söylüyorum. Şimdi, bu 2 hastanenin sağladığı yatak sayısı 7.300 ama kapatılan hastanelerin yatak sayısı 7.150 yani bu kadar eziyete ve bütçeye katlanarak bu kadar çok hadiseye 150 yatak için mi başvuruldu? Bu da akıl alır bir şey değil. Şimdi, hastanelerin doktorları başka yerlere çekildi, ilçelerden doktorlar oralara gitti, şehir hastanelerine; ilçeler doktorsuz kaldı. İlçelerdeki insanlar merkeze gidip orada tedavi olmak, rapor çıkarmak, otellerde kalmak zorunda kaldılar.",
  "para_ids": [
   "tbmm-2021-07-17sit03spe0088par0044"
  ]
 },
 {
  "speech_id": "tbmm-2021-12-11sit02spe0103",
  "speaker": "Milletvekili",
  "date": "2021-12-11",
  "excerpt": "Üniversite hastanesi olmazsa doktor yetişmez, doktor olmazsa sağlık olmaz, uzman olmaz, böyle saçma sapan şey olmaz. Değerli arkadaşlarım, bitiriyorum, sürem de azaldı. Şehir hastaneleriyle ilgili arkadaşlarımız konuşacaktır. Şehir hastaneleri işte büyük bir olay olarak hâlâ anlatılıyor.",
  "passage_id": "tbmm-2021-12-11sit02spe0103-c04",
  "speaker_name": "Mehmet Bekaroğlu",
  "party": "CHP",
  "side": "opposition",
  "topic": "health",
  "passage": "Bunun sebebi nedir? Çıkıp bu kürsüden anlatması lazım. Üniversite hastanesi olmazsa doktor yetişmez, doktor olmazsa sağlık olmaz, uzman olmaz, böyle saçma sapan şey olmaz. Değerli arkadaşlarım, bitiriyorum, sürem de azaldı. Şehir hastaneleriyle ilgili arkadaşlarımız konuşacaktır. Şehir hastaneleri işte büyük bir olay olarak hâlâ anlatılıyor. Hayır, bakın, şehir hastaneleri nedir birkaç cümleyle söylüyorum: Bir adam geliyor, diyelim 250 milyon dolar harcayarak bir hastane yapıyor; bu kişiye, on beş, yirmi beş sene işletip; 1 milyar dolar geri kazanma garantisi veriliyor, her yıl muayene için, tetkik için hasta garantisi veriliyor, bu paralar karşılanmazsa devlet tarafından ödeniyor. Bir anlaşmazlık çıktığı zaman da Londra mahkemeleri -MHP sıraları nerede? - yetkili oluyor.\n\nEvet, teşekkür ediyorum. Değerli arkadaşlarım, bitirmek üzereyim. Şehir hastaneleri niye şehir dışında? İsimleri şehir, şehir hastaneleri. Ya, şehirde AVM kuruyorsunuz ama hastaneleri dağ başlarına taşıyorsunuz. Organize sanayi bölgeleri mi buralar anlaşılır gibi değil. Değerli arkadaşlarım, bakın -sürem doldu- Ankara'nın çok önemli simge hastanelerinin hepsi kapatıldı. Niye kapatıldı, bunların araç-gereci ne oldu, buraları ne yapacaksınız filan sormaya devam ediyoruz. \"Kullanıyoruz.\" diyor. Nasıl kullanacaksınız bilmiyoruz ama Sağlık Bakanına sizin huzurunuzda 1 tane önemli soru soracağım: Sayın Bakan, şehir hastanelerini dağ başına götürürken niçin kendi üniversitenizin hastanelerini İstanbul ve Ankara'nın en merkezi yerlerine kuruyorsunuz? İstanbul'da ikinci köprünün ayağına kurdunuz; Ankara'da yüksek hızlı tren istasyonunun yanında sizin bir diş hekimliği fakültesi inşaatı var. Bunlar nasıl yapılıyor, bunlar yapılırken sizin Bakan olmanızın bir katkısı var mıdır? Teşekkür ederim, saygılarımı sunuyorum.",
  "para_ids": [
   "tbmm-2021-12-11sit02spe0103par0260",
   "tbmm-2021-12-11sit02spe0103par0280"
  ]
 },
 {
  "speech_id": "tbmm-2022-04-13sit01spe0193",
  "speaker": "Milletvekili",
  "date": "2022-04-13",
  "excerpt": "Öğrenciye yapılan zammı geri çekin. \"Ulaşım ücretsiz olacak.\" dediniz.\n\n\"Ulaşım ücretsiz olacak.\" demiştiniz Onursal Bey, o zaman da mazotta KDV vardı, ÖTV vardı.\n\n2019 yılında \"Ulaşım ücretsiz olacak.\" demiştiniz, o zaman da mazot pahalıydı.\n\nO zaman da mazot pahalıydı, 2019'da \"Ulaşım ücretsiz olacak.\" demiştiniz.",
  "passage_id": "tbmm-2022-04-13sit01spe0193-c00",
  "speaker_name": "Salih Cora",
  "party": "AKP",
  "side": "government",
  "topic": "transportation",
  "passage": "Öğrenciye yapılan zammı geri çekin. \"Ulaşım ücretsiz olacak.\" dediniz.\n\n\"Ulaşım ücretsiz olacak.\" demiştiniz Onursal Bey, o zaman da mazotta KDV vardı, ÖTV vardı.\n\n2019 yılında \"Ulaşım ücretsiz olacak.\" demiştiniz, o zaman da mazot pahalıydı.\n\nO zaman da mazot pahalıydı, 2019'da \"Ulaşım ücretsiz olacak.\" demiştiniz.\n\n2019'da \"Ulaşım ücretsiz olacak.\" demiştiniz. O zaman ÖTV yok muydu?\n\nAllah'ını seversen ya, artık bu kadar yalan olmaz ya, bu kadar çark etmek olmaz!",
  "para_ids": [
   "tbmm-2022-04-13sit01spe0193par0787",
   "tbmm-2022-04-13sit01spe0193par0790",
   "tbmm-2022-04-13sit01spe0193par0792",
   "tbmm-2022-04-13sit01spe0193par0796",
   "tbmm-2022-04-13sit01spe0193par0798",
   "tbmm-2022-04-13sit01spe0193par0800"
  ]
 },
 {
  "speech_id": "tbmm-2014-07-09sit01spe0015",
  "speaker": "Milletvekili",
  "date": "2014-07-09",
  "excerpt": "Aile ve Sosyal Politikalar Bakanlığının, yüce Meclisten çıkan 4736 sayılı Kanun'la birlikte 5378 sayılı Kanun çerçevesinde çıkardığı iki tane yönetmeliği var: Bir tanesi Erişilebilirlik İzleme ve Denetleme Yönetmeliği, bir tanesi Ücretsiz Toplu Taşıma Yönetmeliği.",
  "passage_id": "tbmm-2014-07-09sit01spe0015-c00",
  "speaker_name": "Ahmet Arslan",
  "party": "AKP",
  "side": "government",
  "topic": "transportation",
  "passage": "Cumhuriyet Halk Partisinin verdiği Meclis araştırması önergesi açılmasına ilişkin sayın hatibi dinledik ve açıkçası hayretle dinledim. Neden hayretle dinledim? Minibüsler 14+ 1 yani şoförü dâhil 15 kişi, 14 tane yolcu taşıyan toplu taşıma araçları. Aile ve Sosyal Politikalar Bakanlığının, yüce Meclisten çıkan 4736 sayılı Kanun'la birlikte 5378 sayılı Kanun çerçevesinde çıkardığı iki tane yönetmeliği var: Bir tanesi Erişilebilirlik İzleme ve Denetleme Yönetmeliği, bir tanesi Ücretsiz Toplu Taşıma Yönetmeliği. Bu iki yönetmelik çerçevesinde, şoförü dâhil 16+1 yani 17 kişiyi geçen araçlarda indirimli taşıma söz konusu. Minibüsler ise 14+1 kişiliktir yani 15 kişiliktir. Minibüslerin hiçbirinde bu önergede ifade edilen 17 tane veya sayın hatibin bahsettiği 15 tane meslek grubu artı 3 tane meslek grubunun 15 tanesine bedava, 3 tanesine indirim konusu kesinlikle söz konusu değildir. Zira, 17'nin altında oldukları için böyle bir indirim yoktur. Minibüsçülerle ilgili ben de birkaç cümle söyleyeyim. Minibüsçü esnafını iyi tanıyorum. Minibüsler toplu taşımanın tamamlayıcısı anlamında, olmazsa olmaz, orta ölçekli taşıma araçları. Niye? Siz metroyla, siz trenle, siz raylı sistemle insanları bir yere götürürsünüz, ondan daha kenar mahallelere dağıtım ise minibüsler marifetiyle yapılır. Dolayısıyla minibüsçü –sayın hatibin de söylediği gibi- gece yarısına kadar, sabahın beşinden itibaren yine hizmet vermeye devam eder. Ve, yine, minibüsçünün başka bir sıkıntısı vardır: Minibüsçü âdeta bakkal gibidir, \"Bugün ben çalışmıyorum.\" diyemez; hafta sonu, bayram, seyran, tatil demez sürekli insanımızın hizmetinde olur.",
  "para_ids": [
   "tbmm-2014-07-09sit01spe0015par0294"
  ]
 },
 {
  "speech_id": "tbmm-2022-10-05sit01spe0166",
  "speaker": "Milletvekili",
  "date": "2022-10-05",
  "excerpt": "ve üzeri engelli olduğunu belgeleyenlerin kendileri, ağır engellilerin yanındaki refakatçileri şehir içi toplu taşıma hizmetlerinden ücretsiz olarak yararlanmaktadırlar.",
  "passage_id": "tbmm-2022-10-05sit01spe0166-c00",
  "speaker_name": "Mehmet Metanet Çulhaoğlu",
  "party": "MHP",
  "side": "government",
  "topic": "transportation",
  "passage": "Evet, engelli vatandaşlarımız ve 65 yaş üstü vatandaşlarımızın her türlü imkândan faydalanma hakkını biz de destekliyoruz. Ama diğer tarafta da özel halk otobüsü esnafı kamu hizmeti yapar ve bu sektör ücretsiz hizmet yapabilen tek sektör olup mutlaka sahip çıkılması gereklidir. Dolayısıyla, İYİ Parti olarak biz her seferinde iktidara bu sektöre sahip çıkılması gerektiğini ısrarla söylüyoruz yoksa bu esnaf kardeşlerimizi hızla iflasa doğru göndeririz. Özel halk otobüsü sektörünün giderleri AK PARTİ iktidarının ülkemize yaşattığı ekonomik krizlerle gittikçe artmış fakat gelirlerinde bir artış olmamıştır. Bunu özellikle altını çizerek söylemek istiyorum: Günümüzde özel halk otobüsleri, belediye otobüsleri ve özel halk minibüslerinde 65 yaş ve üzeri vatandaşlarımız ile yüzde 40 ve üzeri engelli olduğunu belgeleyenlerin kendileri, ağır engellilerin yanındaki refakatçileri şehir içi toplu taşıma hizmetlerinden ücretsiz olarak yararlanmaktadırlar. Toplu taşıma araç sahipleri, 65 yaş üzeri olanların ve engellilerin otobüslerinde taşınan tüm yolcuların neredeyse yüzde 50'sini bulduğunu, maliyetlerin çok fazla artmasından dolayı zarar ettiklerini belirtmektedirler. Bunun nedenleri olarak da bu vatandaşlar için araç başına kendilerine yapılan ödemelerin düzenli olarak yapılmamasını ve destek miktarının aylık bedelsiz taşınan yolcuların maliyetini karşılayamadığını belirtmektedirler. Engelli vatandaşlarımıza engelsiz bir yaşam sunma iktidarıyla muhalefetiyle bizim vazifemizdir; iktidarın bu konuda dikkatini çekerim. Evet, toplu taşıma araç sahipleri, 65 yaş üzeri olanların ve engellilerin otobüslerinde taşınan tüm yolcuların neredeyse yüzde 50'sini bulduğunu ifade etmişlerdi. Toplu taşıma sektöründe maliyetler arttığı için ilgili belediyelerce toplu taşıma bilet ve biniş ücretlerine zamlar yapılsa da Bakanlık tarafından belediye ve halk otobüslerine araç başına ödenen destek miktarı çok yetersiz kalmıştır.",
  "para_ids": [
   "tbmm-2022-10-05sit01spe0166par0852"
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
  "speech_id": "tbmm-2022-10-05sit01spe0168",
  "speaker": "Milletvekili",
  "date": "2022-10-05",
  "excerpt": "Evet, 65 yaş üzeri ve yüzde 40 ve üzerindeki engelli yurttaşlarımızın ücretsiz olarak toplu taşımadan faydalanması konusundaki sıkıntı. Öncelikle biz şunu söyleyelim: Biz, bu taşımanın kamu hizmeti olduğundan kaynaklı olarak tümden ücretsiz olmasını savunan, destekleyen bir partiyiz.",
  "passage_id": "tbmm-2022-10-05sit01spe0168-c00",
  "speaker_name": "Ali Kenanoğlu",
  "party": "HDP",
  "side": "opposition",
  "topic": "transportation",
  "passage": "Evet, 65 yaş üzeri ve yüzde 40 ve üzerindeki engelli yurttaşlarımızın ücretsiz olarak toplu taşımadan faydalanması konusundaki sıkıntı. Öncelikle biz şunu söyleyelim: Biz, bu taşımanın kamu hizmeti olduğundan kaynaklı olarak tümden ücretsiz olmasını savunan, destekleyen bir partiyiz. Eğitim, sağlık ve ulaşım gibi bu tür hizmetlerin tümüyle kamu hizmeti olarak görülmesi gerekiyor. Ancak şu anda yaşanan şöyle bir durum var: Belediye otobüslerinde ve belediye halk otobüslerinde bu, ücretsiz karşılananlarla ilgili olarak bir destek -indirim- söz konusu ve örneğin bu destek İstanbul'da 1.900 lira. Şimdi, bugün sabahleyin -daha doğrusu, bu önergeyi aldıktan sonra- İstanbul'da bir halk otobüsü sahibiyle görüştük ve dün 170 kişinin otobüsüne ücretsiz şekilde bindiğini söyledi yani bu hakka sahip olanlardan. Akbil 8,5 lira, toplamda günlük 1.445 lira yapıyor, bunu aylığa vurduğunuz zaman 43.350 lira yapıyor. 43.350 lira tutarındaki yolcuyu ücretsiz taşımış oluyor ama buradan aldığı destek 1.900 lira. Dolayısıyla \"Bizim bunu karşılama imkânımız yok.\" diyor. Yani yarısı kadar dahi bir destek söz konusu değil. Tabii, benzine, mazota, diğer masraflara, otobüslerin diğer masraflarına gelen zamlardan kaynaklı olarak yaşanan sıkıntılar var. Tümüyle bu, taşıma firmalarına ya da \"küçük işletmeciler\" dediğimiz taşıma yapan araç sahiplerine yüklenmiş oluyor. O nedenle bunun, bu mağduriyetin giderilmesi gerekir ve bu mağduriyetin giderilmesi açısından da bu desteğin artırılması gerekiyor ki bu anlamıyla bu işlem yürüyebilsin, en azından 65 yaş üstü ve engelli vatandaşlar açısından ücretsiz ulaşım sağlanabilsin.",
  "para_ids": [
   "tbmm-2022-10-05sit01spe0168par0863"
  ]
 },
 {
  "speech_id": "tbmm-2021-11-30sit02spe0120",
  "speaker": "Milletvekili",
  "date": "2021-11-30",
  "excerpt": "Türkiye'de 22 bin özel halk otobüsü bulunmaktadır ve bu düzenlenmiş esaslara göre ücretsiz veya yüzde 50 yani indirimli olarak taşıma işlemi gerçekleşmekte. Bu ücretsiz ve indirimli taşıma karşılığında da otobüslere belirli bir ücret verilmekte Bakanlık tarafından.",
  "passage_id": "tbmm-2021-11-30sit02spe0120-c00",
  "speaker_name": "Cavit Arı",
  "party": "CHP",
  "side": "opposition",
  "topic": "transportation",
  "passage": "Türkiye Cumhuriyeti devletinin sosyal bir devlet olmasından yola çıkarak belirlenen mevzuat kapsamında vatandaşlarımızın bir kısmının yüzde 50, bir kısmının da tamamen ücretsiz olarak şehir içinde halk otobüsleri tarafından taşınmasıyla ilgili bir uygulama var bildiğiniz gibi. Bu uygulama kapsamında belirlenen esaslara göre gazi, gazi yakınları, şehit yakınları, yüzde 40 ve üstü engelli vatandaşlarımız, 65 yaş üzeri vatandaşlarımız, devlet sporcuları, basın mensupları, Jandarma ve Emniyet mensupları gibi belirlenmiş olan vatandaşlarımızın da ücretsiz olarak halk otobüsleri tarafından taşınması gerçekleşmektedir. Türkiye'de 22 bin özel halk otobüsü bulunmaktadır ve bu düzenlenmiş esaslara göre ücretsiz veya yüzde 50 yani indirimli olarak taşıma işlemi gerçekleşmekte. Bu ücretsiz ve indirimli taşıma karşılığında da otobüslere belirli bir ücret verilmekte Bakanlık tarafından. Bu yıl hâlâ devam eden ücret -bakın değerli arkadaşlar- İstanbul, Ankara, İzmir gibi şehirlerde 1.330 TL, diğer büyük şehirlerde bin TL, diğer illerde yani büyükşehir olmayan illerde ise 800 TL olarak otobüslere bu ücretsiz taşıma karşılığında ödeme yapılmakta. Örneğin, Antalya ilimizde pandemi öncesinde günlük 350 bin-380 bin arası otobüsler tarafından yolcu taşınmaktadır. Ancak pandemi sürecinde günlük taşınan yolcu sayısı 230 binlere kadar düşmüş durumda. Bir önceki ay değerli arkadaşlar, Antalya'da ücretsiz olarak taşınan yolcu sayısı 1 milyon 767 bin civarında olmuştur, bunlar resmî rakamlardır değerli arkadaşlar. Şimdi, bakın, bir otobüs için toplamda ne dedik? Örneğin Antalya gibi yerlerde 1.000 TL. Şimdi, eğer ki bu ücretsiz taşımada ücretsiz taşınan ya da indirimli taşınana ücret ödenseydi örneğin Antalya'da tamamen ücretsiz taşımada bir otobüsçüye 14.500 TL, indirimli taşıyana da 12.900 TL ödeme yapılacaktı. Şimdi kaç para verilmekte? 1.000 TL.",
  "para_ids": [
   "tbmm-2021-11-30sit02spe0120par0011"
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
  "speech_id": "tbmm-2018-12-12sit04spe0271",
  "speaker": "Milletvekili",
  "date": "2018-12-12",
  "excerpt": "Bu noktada, dışa bağımlılığı azaltmanın enerji tasarrufuyla birlikte yenilenebilir enerji potansiyellerini harekete geçirmekten ve kaya gazı gibi konvansiyonel olmayan kaynaklara yönelmekten geçtiğini ifade etmek isterim.",
  "passage_id": "tbmm-2018-12-12sit04spe0271-c01",
  "speaker_name": "Tamer Osmanağaoğlu",
  "party": "MHP",
  "side": "government",
  "topic": "energy",
  "passage": "Enerji konusunda sürdürülebilir politikaları hayata geçirmekte maalesef başarılı olamayan ülkemiz, enerjide yüzde 75 oranında dışa bağımlıdır. 2017 yılında enerji ithalatının ekonomimize maliyeti 37,2 milyar dolar olmuştur. Bu maliyetin 2018 yılında 46 milyar dolar, 2019 yılında 43 milyar dolar, 2020 yılında ise 44,2 milyar dolar civarında olması öngörülmektedir. 2017 yılında ülkemizde elektrik üretiminin 293 milyar kilovatsaat olduğunu, bunun da yüzde 37'sinin doğal gazla üretildiğini düşünürsek, enerjide dışa bağımlılığın sebepleri arasında elektrik üretiminin öne çıktığını görüyoruz. Bu noktada, dışa bağımlılığı azaltmanın enerji tasarrufuyla birlikte yenilenebilir enerji potansiyellerini harekete geçirmekten ve kaya gazı gibi konvansiyonel olmayan kaynaklara yönelmekten geçtiğini ifade etmek isterim. Enerji arz ve güvenliği anlamında geçtiğimiz günlerde TürkAkımı Doğalgaz Boru Hattı Projesi'nin denizden geçen 930 kilometrelik kısmının tamamlanmasını önemli buluyoruz. TürkAkımı'yla taşınacak doğal gazın yarısının AB'ye gidecek olması, projenin AB açısından Türkiye'nin jeostratejik önemini artıracak olması, bu projeyi daha da değerli kılmaktadır. Ayrıca, yirmi iki yıldır Hazar Denizi'nin statüsü üzerinde süren tartışmaların 12 Ağustos 2018 tarihinde imzalanan bir anlaşmayla çözüme kavuştuğuna dikkatinizi çekmek istiyorum. Hem AB için önem arz eden hem de Türkiye'nin enerji alanındaki yüksek bağımlılığını azaltacak olan projeler hayata geçirilebilecektir. Türkmenistan ve Azerbaycan'ı birbirine bağlayacak olan Trans Hazar Boru Hattı için çok büyük bir engel ortadan kalkmıştır. Bu hattın Azerbaycan ve Türkiye üzerinden AB ülkelerine kadar uzanan TANAP'a eklenmesi ile Türkmenistan ve Kazakistan gazının AB'ye ihracı da mümkün olacaktır. Bu projelerle sadece ülkemizin eli rahatlamayacak, Türk dünyası için de çok büyük atılımların kaynağı olabilecek potansiyele sahip olacaktır.",
  "para_ids": [
   "tbmm-2018-12-12sit04spe0271par0131"
  ]
 },
 {
  "speech_id": "tbmm-2020-03-24sit01spe0089",
  "speaker": "Milletvekili",
  "date": "2020-03-24",
  "excerpt": "Dışa bağımlılığın en aza indirilerek enerji tedariki ve güvenliğinin sağlanması, enerjide verimliliğin ve millî kaynakların payının artırılması, aynı zamanda enerjinin çevre ve insan dostu olmasının temin edilmesi millî enerji politikamızın esası olmalıdır.",
  "passage_id": "tbmm-2020-03-24sit01spe0089-c01",
  "speaker_name": "Esin Kara",
  "party": "MHP",
  "side": "government",
  "topic": "energy",
  "passage": "Bununla birlikte, yenilenebilir enerji kaynaklarına yönelim dünyada olduğu gibi ülkemizde de artmaktadır. Dışa bağımlılığın en aza indirilerek enerji tedariki ve güvenliğinin sağlanması, enerjide verimliliğin ve millî kaynakların payının artırılması, aynı zamanda enerjinin çevre ve insan dostu olmasının temin edilmesi millî enerji politikamızın esası olmalıdır. Bunun için, seçim beyannamemizde ifade ettiğimiz gibi, yenilenebilir enerjinin yaygınlaştırılarak enerji üretimindeki payının artırılması, kamu enerji yatırımlarıyla birlikte yerli ve yabancı özel sermayenin enerji sektöründeki yatırımları için uygun zemin oluşturulması gerekmektedir. 2019 yılı sonu itibarıyla ülkemizde elektrik üretiminin yüzde 62'si yerli ve yenilenebilir kaynaklardan, kurulu gücün yüzde 48,7'si yenilenebilir enerji kaynaklarından karşılanmaktadır. Böylece, Türkiye yenilenebilir enerji kurulu gücünde Avrupa'da 6'ncı, dünyada ise 13'üncü sıradadır. Kanun teklifiyle, ülkemizde büyük ölçekli Yenilenebilir Enerji Kaynak Alanı (YEKA) oluşturularak enerji kaynaklarının etkin ve verimli kullanılması hedeflenmektedir. Yenilenebilir enerji kaynaklarına ilişkin dağınık mevzuatın bir araya toplanması, YEKA olarak ilan edilen yerlerde üç yıllık süre içinde kamulaştırma işlemlerinin başlaması ve YEKA yarışmaları kapsamında uygulanan döviz cinsinden taban fiyat yerine ihalelerin Türk lirası cinsinden yapılması öngörülmektedir. Ayrıca, kanun teklifiyle, güneş ve rüzgâr gibi sadece yenilenebilir enerji kaynaklarından üretilen elektriği tüketme imkânı getirilmektedir. Milliyetçi Hareket Partisi olarak elektrik üretiminde rüzgâr, güneş ve jeotermal kaynakların daha fazla değerlendirilmesi için etkili teşvik düzenlemelerinin hayata geçirilmesini gerekli görüyor, enerji bağımlılığını en aza indirmiş bir Türkiye'nin uluslararası enerji piyasasının önemli aktörlerinden birisi olacağına inanıyoruz. Değerli milletvekilleri, gazilik fazilet ve fedakârlık nişanesidir. Türk milleti, gazi bir millettir. Elbette şehitlerimize ve gazilerimize hem vefa hem gönül hem de manevi borcumuz bulunmaktadır.",
  "para_ids": [
   "tbmm-2020-03-24sit01spe0089par0484"
  ]
 },
 {
  "speech_id": "tbmm-2021-04-07sit03spe0105",
  "speaker": "Milletvekili",
  "date": "2021-04-07",
  "excerpt": "Ülkemizin en önemli sorunu dışa bağımlılık. Sağlıkta dışa bağımlıyız, sanayide dışa bağımlıyız, savunmada dışa bağımlıyız ve en önemlisi, enerjide dışa bağımlıyız. Enerji ve Tabii Kaynaklar Bakanlığı yenilenebilir enerji kaynaklarının payını artırmayı hedefliyor.",
  "passage_id": "tbmm-2021-04-07sit03spe0105-c00",
  "speaker_name": "Yasin Öztürk",
  "party": "IYI",
  "side": "opposition",
  "topic": "energy",
  "passage": "Ülkemizin en önemli sorunu dışa bağımlılık. Sağlıkta dışa bağımlıyız, sanayide dışa bağımlıyız, savunmada dışa bağımlıyız ve en önemlisi, enerjide dışa bağımlıyız. Enerji ve Tabii Kaynaklar Bakanlığı yenilenebilir enerji kaynaklarının payını artırmayı hedefliyor. Bu doğrultuda, Bakanlık tüm hidroelektrik potansiyelimizi harekete geçirme stratejisiyle hareket ediyor. Yenilenebilir enerji kaynaklarının payı tabii ki artırılmalıdır ancak tüm hidroelektrik potansiyelimizin harekete geçirilmesi doğru bir yaklaşım mıdır, insanın olduğu yerde bu tartışılır. Devlet Su İşlerinin 2020 yılı faaliyet raporlarına göre, işletmede olan hidroelektrik santrali adeti 714, inşaat hâlinde 37, inşaatına başlanmayan HES sayısı ise 493 adet; Elektrik Piyasası Kanunu çerçevesinde işletmede, inşaat hâlinde, planlamada, proje aşamasında olan özel sektörün işleteceği HES adeti toplamı ise 1.132'dir. Bu sayılara baktığımızda bu projelerin tamamının hayata geçirilmesi durumunda nehirlerin sağlığının, sunduğu hizmetlerin ve biyolojik çeşitliliğimizin ülke genelinde önemli ölçüde hasara uğraması kaçınılmaz olacaktır. Şu an ülkemizde firmaların HES projeleri için birbiriyle yarıştığı, akarsuların denetimsiz bir şekilde özel sektöre devredildiği, HES lisans borsalarının oluştuğu, ÇED raporlarının sorgulandığı karmaşık bir düzen hâkim olmaya başlamıştır. Ne yazık ki HES projelerinin geldiği noktada inşaat ve işletme sürecinde meydana gelecek tahribatın boyutu, enerji üretimi faydasının üzerine çıkmış durumdadır. Nehir havzaları korunmamaktadır, aynı dere üzerinde çok sayıda ardışık HES tesisi kurulmuştur. Gecekondulaşma benzeri plansız bir şekilde yapılaşan HES'ler yenilenebilir enerjinin kullanıldığı ama sürdürülebilir olmayan yatırımlara dönüşmüştür ve ne yazık ki bu plansızlık doğanın dengesini de bozmaya başlamıştır. HES'lerde üzerine inşa edilen dere içerisinde yaşayan canlılar için can suyu bırakılmaktadır ancak sular boruların ve tünellerin içinde hapsedildiğinde can suyu adı altında bırakılan su, ekolojik döngü için yeterli olmamaktadır.",
  "para_ids": [
   "tbmm-2021-04-07sit03spe0105par0033"
  ]
 },
 {
  "speech_id": "tbmm-2022-06-22sit03spe0244",
  "speaker": "Milletvekili",
  "date": "2022-06-22",
  "excerpt": "Teşekkür ederim Sayın Başkanım. 22 Haziran Dünya Yenilenebilir Enerji Günü olarak kabul edilmiştir. Yenilenebilir enerji kaynaklarıyla enerji üretiminde dışa bağımlılık azalır. Yenilenebilir enerji, karbon emisyonunu azaltır ve çevre dostu bir enerji tüketimi sağlar.",
  "passage_id": "tbmm-2022-06-22sit03spe0244-c00",
  "speaker_name": "Arslan Kabukcuoğlu",
  "party": "IYI",
  "side": "opposition",
  "topic": "energy",
  "passage": "Teşekkür ederim Sayın Başkanım. 22 Haziran Dünya Yenilenebilir Enerji Günü olarak kabul edilmiştir. Yenilenebilir enerji kaynaklarıyla enerji üretiminde dışa bağımlılık azalır. Yenilenebilir enerji, karbon emisyonunu azaltır ve çevre dostu bir enerji tüketimi sağlar. Özellikle Türkiye, yılın yaklaşık yüz on gününü güneş enerjisi üretimi yönünden oldukça verimli geçirmektedir. İYİ Parti iktidarında günümüz ve geleceğimiz için yenilenebilir enerjiden faydalanmak adına daha fazla proje üretilecek, yenilenebilir enerji üretimi artırılacak, gelişmişlik seviyesi artırılacak ve çevre temiz tutularak gelecek nesillere devredilecektir. Yüce Meclisi saygıyla selamlarım.",
  "para_ids": [
   "tbmm-2022-06-22sit03spe0244par0012"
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
  "speech_id": "tbmm-2017-12-16sit06spe0952",
  "speaker": "Milletvekili",
  "date": "2017-12-16",
  "excerpt": "Güvenceli esnek çalışma modelleriyle ilgili paydaşlar arasında çok görüş farklılıkları var ama güvenceli esnek çalışma modellerini de, özellikle kadınlar ve gençlerle ilgili olarak, güçlü bir alternatif olarak, sosyal devletten bahsediyorsak, çalışmayla ilgili her alanı düzenlemek Bakanlık olarak sorumluluğumuzdaysa,",
  "passage_id": "tbmm-2017-12-16sit06spe0952-c03",
  "speaker_name": "Jülide Sarıeroğlu",
  "party": "AKP",
  "side": "government",
  "topic": "labor",
  "passage": "Bu oranlarla birlikte inşallah, bizim faaliyetlerimizden kadınların daha çok faydalanmış olacağını ve istihdama katılımlarının, iş gücü piyasasına girişlerle ilgili engellerin ortadan kalkacağını düşünüyoruz. Güvenceli esnek çalışma modelleriyle ilgili paydaşlar arasında çok görüş farklılıkları var ama güvenceli esnek çalışma modellerini de, özellikle kadınlar ve gençlerle ilgili olarak, güçlü bir alternatif olarak, sosyal devletten bahsediyorsak, çalışmayla ilgili her alanı düzenlemek Bakanlık olarak sorumluluğumuzdaysa, bu alternatifi kurallı olarak, güçlü olarak kadınların ve gençlerin önüne bir tercih olarak sunma zorunluluğumuz var. Bundan sonrası, biz kuralları belirledikten sonra, bu uygulamaları ortaya koyduktan sonra tercihin kadınlara ve gençlere bağlı olduğunu düşünüyoruz. Bu anlamda da güvenceli esnek çalışma modelleri tüm dünyada uygulanan modellerdir; geçiş dönemlerinde geçici olarak, hayatlarındaki yaşanan süreçlerle bağlantılı olarak, dönemsel olarak tercih edilebilir. Bu dönemselliğe bağlı olarak emeklilik ve alacakları aylıklarla ilgili durumlar zaten sonuçlanır. Diğer taraftan, çocuk işçiliği ve mevsimlik tarım işçileri sizin üzerinde durduğunuz bir konu oldu. Çocuk işçiliği konusu göreve geldiğimiz andan itibaren Türkiye'nin en önemli başarı hikâyelerinden birinin olduğu alanlardan biri.",
  "para_ids": [
   "tbmm-2017-12-16sit06spe0952par0285"
  ]
 },
 {
  "speech_id": "tbmm-2016-02-18sit01spe0084",
  "speaker": "Milletvekili",
  "date": "2016-02-18",
  "excerpt": "Özellikle iş dünyası 1970'li yıllardan itibaren esnek çalışma modeliyle tanışmaya başlamış ve özel istihdam bürolarıyla da esnek çalışma sisteminin güvence altına alınması sağlanmıştır. Esnek çalışma biçimine geçilmesinde, iş gücü maliyetlerini azaltmak değil, aksine, iş gücüne katılımın artması hedeflenmektedir.",
  "passage_id": "tbmm-2016-02-18sit01spe0084-c00",
  "speaker_name": "Zehra Taşkesenlioğlu",
  "party": "AKP",
  "side": "government",
  "topic": "labor",
  "passage": "Sayın Başkan, kıymetli milletvekilleri; hepinizi saygıyla selamlıyorum. HDP grup önerisinin aleyhinde söz almış bulunuyorum. Ancak, sözlerime başlamadan önce, dün, hemen yanı başımızda menfur terör saldırısıyla hayatını kaybeden Türk Silahlı Kuvvetleri mensuplarına ve vatandaşlarımıza Allah'tan rahmet, yaralılara Rabb'imin El Şafi ismiyle en yakın zamanda şifalar diliyorum ve unutulmasın ki bu terör olaylarıyla bizim sadece sakalımız kesilir. Kesilen sakalın yerine daha gürü muhakkak ki çıkacaktır.\n\nHepimizin bildiği gibi, yaşanan ekonomik gelişmeler, uluslararası rekabetin gelişmesi, hizmet sektörünün giderek gelişmesi, ekonominin büyümesi, teknolojik ilerlemeler ve gelişmeler sonucu üretim biçimlerinde ve istihdam kaynaklarında farklılıklar ve gelişmeler meydana gelmiştir. Özellikle iş dünyası 1970'li yıllardan itibaren esnek çalışma modeliyle tanışmaya başlamış ve özel istihdam bürolarıyla da esnek çalışma sisteminin güvence altına alınması sağlanmıştır. Esnek çalışma biçimine geçilmesinde, iş gücü maliyetlerini azaltmak değil, aksine, iş gücüne katılımın artması hedeflenmektedir. İşsizliği azaltabilmek amacıyla çıkarılan esnek çalışma sistemiyle hem ekonomilerdeki büyüme hedeflenmiş hem de istihdamın gelişmesiyle işverenin rekabet gücünün artırılarak ekonomilerin derinleşmesine ve gelişmesine katkı yapması amaçlanmıştır. Esnek çalışma sistemi, aynı zamanda kayıt dışı istihdamı azaltmakta, sosyal güvenlik sistemi içine de bireylerin alınmasını sağlamaktadır. Yapılan düzenlemelerle, özellikle bizim çıkarmaya çalışacağımız yasayla, mevsimlik tarım işçilerinin, evde ev işi yapan hanımların özel istihdam bürolarıyla kayıt altına alınması sağlanmakta ve onların kayıtlı istihdam bireyleri hâline gelmesi hedeflenmektedir. Peki, Avrupa Birliği gibi bir sürecin içerisindeyken \"Avrupa Birliğindeki durum nedir?\" diye baktığımızda, Avrupa Birliğinde çalışan kadınların yaklaşık yüzde 56'sı ve özellikle hizmet sektöründe çalışan kadınların yüzde 82'si esnek çalışma sistemiyle karşı karşıyadır.",
  "para_ids": [
   "tbmm-2016-02-18sit01spe0084par0604",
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
  "speech_id": "tbmm-2016-05-05sit06spe0188",
  "speaker": "Milletvekili",
  "date": "2016-05-05",
  "excerpt": "Maddeyle, 4857 sayılı İş Kanunu'nun 14'üncü maddesinde tanımlanmış bulunan çağrı üzerine çalışmaya uzaktan çalışma istihdam şeklinin de eklenmesi öngörülmektedir. Uzaktan çalışma, işçinin işveren tarafından oluşturulan iş organizasyonu kapsamında iş görme edimini iş yeri dışında yerine getirmesidir.",
  "passage_id": "tbmm-2016-05-05sit06spe0188-c00",
  "speaker_name": "İsmail Faruk Aksu",
  "party": "MHP",
  "side": "opposition",
  "topic": "labor",
  "passage": "Maddeyle, 4857 sayılı İş Kanunu'nun 14'üncü maddesinde tanımlanmış bulunan çağrı üzerine çalışmaya uzaktan çalışma istihdam şeklinin de eklenmesi öngörülmektedir. Uzaktan çalışma, işçinin işveren tarafından oluşturulan iş organizasyonu kapsamında iş görme edimini iş yeri dışında yerine getirmesidir. İşçi, bu çalışma şeklinde bir sözleşme uyarınca seçtiği yerde, genellikle evinde, işverenin denetimi altında bulunmaksızın üretimde bulunmaktadır. Dünyada teknolojik, ekonomik ve sosyal değişimlerin etkisiyle çalışma ilişkileri de dikkat çekici gelişmeler göstermiş, ekonomik hayatı, işçi-işveren ilişkilerini ve uygulanan politikaları etkilemiştir. Çeşitlenen talepler ve kısalan üretim ve pazarlama zamanı karşısında işletmeler standart üretime yönelik mevcut yapılarını değiştirerek yeni gelişmelere ve rekabete uygun bir yapılanma ihtiyacı hissetmişlerdir. Esnek istihdam biçimlerinin iş gücü piyasasındaki etkisi, en çok çalışma süresi ve istihdam şekillerinde görülmektedir. Bu istihdam şekilleri klasik işçi-işveren ilişkilerini, çalışma yeri, süresi ve şartları bakımından önemli ölçüde değiştirmiştir. 4857 sayılı Kanun'la daha belirgin bir şekilde iş mevzuatımıza giren yeni istihdam türleri, sosyal tarafları ikna edecek bir güven tesis edilememesi ve mevzuatın buna uygun hâle getirilememesi nedeniyle henüz yaygın uygulama alanı bulamamıştır. Hizmet akdinin süre yönünden belirlenmesi taraflara serbesti tanımakla birlikte, işverenin kısa süreli hizmet akitlerini işçinin iş güvencesini ortadan kaldırmak adına kullanma çabası da yaygındır. Değerli milletvekilleri, esnek istihdam türleri işsizliğin azaltılmasına katkıda bulunacak bir yöntem olarak takdim edilmektedir. Gerçekten de işsizliğin arızi nitelik taşıdığı, ekonomik konjonktürle ilgili olduğu ülke ve dönemlerde, kısmi süreli çalışmaların iş piyasasındaki emek baskısını hafiflettiği bir gerçektir. Ancak istihdam yaratmanın yolu üretken yatırımlar yapmaktır. Türkiye sağlıklı bir yatırım, üretim ve istihdam zinciri oluşturamamıştır. Bu nedenle işsizlik azaltılamamaktadır.",
  "para_ids": [
   "tbmm-2016-05-05sit06spe0188par0221"
  ]
 },
 {
  "speech_id": "tbmm-2016-05-05sit06spe0184",
  "speaker": "Milletvekili",
  "date": "2016-05-05",
  "excerpt": "Bu kanun tasarısıyla özel istihdam bürolarına geçici iş ilişkisi kurma yetkisi verilmesi ve \"uzaktan çalışma\" adı altında evde çalışmayı içeren esneklik uygulamalarının getirilmesi hedeflenmektedir.",
  "passage_id": "tbmm-2016-05-05sit06spe0184-c00",
  "speaker_name": "Tur Yıldız Biçer",
  "party": "CHP",
  "side": "opposition",
  "topic": "labor",
  "passage": "Bu kanun tasarısıyla özel istihdam bürolarına geçici iş ilişkisi kurma yetkisi verilmesi ve \"uzaktan çalışma\" adı altında evde çalışmayı içeren esneklik uygulamalarının getirilmesi hedeflenmektedir. Sayın milletvekilleri, burada özellikle şu üç sözcüğe \"uzaktan\", \"geçici\" ve \"esnek\" sözcüklerine dikkatinizi çekmek istiyorum. Âdeta, zaman ve mekân kavramı içermeyen, tamamen belirsiz olan bu sözcüklerden oluşan kanun tasarısı \"Kurtlar puslu havayı sever.\" ve \"Bulanık suda balık avlamak.\" atasözlerini çağrıştırmaktadır. Bu kanun tasarısı, Anayasa'nın 48, 49, 50, 51, 53, 54, 55, 60'ıncı maddelerine doğrudan aykırıdır. Bu çalışma, hiçbir sendikanın görüşü alınmadan, AKP'nin tüm diğer icraatlarında olduğu gibi konunun muhataplarına danışılmadan tepeden inme bir yaklaşımla hazırlanmıştır. Tasarının 2'nci maddesi, özellikle kadınların kayıt dışı ve ağır çalışma koşullarında yoğun hak ihlallerinin kurbanı olacağı ev eksenli çalışmadır. Ev eksenli çalışma, başta kadınlar olmak üzere, işçileri sosyal güvenceden ve örgütlenmeden mahrum bırakacaktır. Buna karşılık, işverenin maliyetlerini, kira, su, elektrik giderleri gibi maliyetlerini azaltacak; bunun yanında, yine işçilere sunmakla mükellef olduğu servis ücreti, yemek ücreti, kreş, tatil, mesai gibi temel hizmetlerdeki giderlerini de azaltmaya yönelik bir amaç içindedir. Bu evlerde kullanılacak kimyasalların, ekipmanların ve binaların sağlık ve güvenlik açısından uygunluğunun ortaya çıkacak meslek hastalıkları ve bulaşıcı hastalıklar açısından denetimi ve kontrolü mümkün olmayacaktır. Kısacası, ev eksenli çalışmada iş sağlığından, işçi sağlığından ve iş güvenliğinden bahsetmek mümkün değildir. Yapılan işin miktarı ise çok uzun çalışma saatlerini içerecek, hatta işin bitirilmesi için evdeki yaşlıların ve çocukların da sağlıkları tamamen göz ardı edilerek yardımları gerekecek, çalışmaya katılmaları gerekecek ve kazanılan paranın azlığı kadınları çok uzun süreler çalışmaya mecbur bırakacaktır. Ev eksenli çalışma…",
  "para_ids": [
   "tbmm-2016-05-05sit06spe0184par0183"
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
  "speech_id": "tbmm-2011-12-11sit02spe0125",
  "speaker": "Milletvekili",
  "date": "2011-12-11",
  "excerpt": "Özel eğitime ihtiyaç duyan öğrencilerin okullara ücretsiz taşınması projesi AK PARTİ hükûmetlerinin projesidir. Özellikle kız çocuklarımızın ortaöğretime teşvik edilmesi amacıyla ortaöğretimde öğrencilerimizin ücretsiz taşınması projesi bir AK PARTİ İktidarı projesidir.",
  "passage_id": "tbmm-2011-12-11sit02spe0125-c01",
  "speaker_name": "Avni Erdemir",
  "party": "AKP",
  "side": "government",
  "topic": "education",
  "passage": "Özel eğitime ihtiyaç duyan öğrencilerin okullara ücretsiz taşınması projesi AK PARTİ hükûmetlerinin projesidir. Özellikle kız çocuklarımızın ortaöğretime teşvik edilmesi amacıyla ortaöğretimde öğrencilerimizin ücretsiz taşınması projesi bir AK PARTİ İktidarı projesidir.\n\nEğitimi teşvik amacıyla şartlı nakit yardımlarını AK PARTİ İktidarı verdi. Bugün ortaöğretime devam eden bir kız öğrencimizin annesinin hesabına aylık 55 lirayı AK PARTİ hükûmetleri yatırıyor.\n\nOrtaöğretim bursu 2002 yılında öğrenci başına 12 lira iken bugün 117 liralara çıkmışsa bunu AK PARTİ İktidarı ve hükûmetleri başarmıştır. Yatılı öğrenciler için öğrenci başına günlük ödenen yemek ve yatak bedelleri 2002 yılında 1,42 lira iken bugün 7 liraya çıkmışsa bunların arkasında AK PARTİ İktidarı vardır.\n\nÖzürlü yavrularımızdan eğitim ve rehabilitasyon merkezlerine devam etmeleri uygun görülenlerin eğitim giderleri -ki bugün aylık 475 liradır- devlet tarafından karşılanıyorsa bunun arkasında AK PARTİ İktidarı vardır. Değerli milletvekilleri, kısaca, dokuz yıllık İktidarımız döneminde; okullaşma oranında önemli artışlar yaşandı, ilköğretimde cinsiyet eşitsizliği aşıldı, okul öncesi eğitimde büyük gelişim sağlandı, bölgesel farklılıkların eğitime erişimdeki etkileri azaltıldı, Türkiye eğitime daha fazla para harcadı ve güzel sonuçlar elde etti. Bugün, millî eğitimde kullanılan toplam 473 bin dersliğin 169 bini yani kullanılan dersliklerin üçte 1'inden fazlası AK PARTİ iktidarları döneminde yapıldı. Bugün, kadrolu olarak çalışan 662 bin öğretmenin 301 bini bizim İktidarımızda, AK PARTİ İktidarı döneminde atandı.\n\nİnşallah, 2012 yılı sonu itibarıyla, çalışan öğretmenlerimizin yarısı AK PARTİ İktidarı döneminde atanmış olacak. Bütün bunları yeterli buluyor muyuz? Elbette yeterli bulmuyoruz çünkü hedef 2023. O zaman çok çalışmamız gerekiyor. Öğretmenlerimiz, çocuklarımız, gençlerimiz daha fazla ilgiyi ve daha fazla yatırımı hak ediyor. Bugüne kadar fedakârca çalışan öğretmenlerimizin sorunlarının farkındayız.\n\nİnşallah, bugüne kadarki sıkıntıları nasıl onların rehberliğiyle aşmışsak, önümüzdeki sorunları onlarla birlikte aşacağız diyorum, hepinizi saygıyla selamlıyorum.",
  "para_ids": [
   "tbmm-2011-12-11sit02spe0125par0399",
   "tbmm-2011-12-11sit02spe0125par0401",
   "tbmm-2011-12-11sit02spe0125par0403",
   "tbmm-2011-12-11sit02spe0125par0405",
   "tbmm-2011-12-11sit02spe0125par0408",
   "tbmm-2011-12-11sit02spe0125par0411"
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
  "speech_id": "tbmm-2022-11-02sit02spe0084",
  "speaker": "Milletvekili",
  "date": "2022-11-02",
  "excerpt": "Yani yurtta kalan öğrencilerin hesaplarına \"yemek parası\" diye yatan herhangi bir ücret yok.",
  "passage_id": "tbmm-2022-11-02sit02spe0084-c01",
  "speaker_name": "İmam Hüseyin Filiz",
  "party": "IYI",
  "side": "opposition",
  "topic": "education",
  "passage": "Yani yurtta kalan öğrencilerin hesaplarına \"yemek parası\" diye yatan herhangi bir ücret yok. Hatta bundan iki hafta öncesine kadar yemeğin yanında verilen ücretsiz 1 ekmeğe ilaveten 2'nci ekmek için ücret ödeniyordu ancak üniversite öğrencilerinin yemek problemlerinin basına yansıması ve kamuoyundan gelen tepkiler üzerine 2'nci ekmek de ücretsiz verilmeye başlandı. Üniversite yemekhanelerinde ücretler biraz daha makul seviyelerde olmasına rağmen yine yemek şirketleri kâr amacıyla kalitesiz yemekle öğrencilerimizin sağlıklarını tehlikeye atabilmektedir, denetim şarttır.\n\nDeğerli milletvekilleri, İYİ Parti olarak açıkladığımız projelerimizin başında rüzgâr gülü projesi yer alıyor. Rüzgâr gülü projesinin öncelikleri arasında çocuklarımızın dengeli ve doğru beslenerek sağlıklı bireyler olarak yetişmeleri amaçlanmaktadır. Bu büyük projeyi Genel Başkanımız Sayın Meral Akşener detaylarıyla açıklamıştı. Projemizle İYİ Parti iktidarında ilk, orta ve lise eğitiminde tüm çocuklarımıza ücretsiz kahvaltı ve öğle yemeği vereceğimizi belirtmiştik. Hangi yaşta olursa olsun öğrencilerimizin hepsi bizim çocuklarımızdır, evlatlarımızdır ve birbirinden ayırt edemeyiz. Bu bağlamda üniversite çağındaki çocuklarımızın beslenmeleri, barınmaları ve diğer her türlü sorunları da bizim için ivedilikle çözülmesi gereken problemlerdir diyor, Genel Kurulu saygılarımla selamlıyorum.",
  "para_ids": [
   "tbmm-2022-11-02sit02spe0084par0048",
   "tbmm-2022-11-02sit02spe0084par0054"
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
  "speech_id": "tbmm-2017-06-13sit01spe0020",
  "speaker": "Milletvekili",
  "date": "2017-06-13",
  "excerpt": "Geçen hafta Çevre Haftası'ydı, Kocaeli Büyükşehir Belediyemizin çevreyle ilgili yaptığı yatırımlarını paylaşmadan olmazdı. AK PARTİ öncesi gri kent olan Kocaeli'yi çevreyle barışık hâle getirmek için kişi başına düşen yeşil alan 0,40 metrekareden 12 metrekareye çıkarılırken 7 milyon 700 bin fidan dikildi.",
  "passage_id": "tbmm-2017-06-13sit01spe0020-c00",
  "speaker_name": "İlyas Şeker",
  "party": "AKP",
  "side": "government",
  "topic": "environment",
  "passage": "Teşekkürler Sayın Başkan. Geçen hafta Çevre Haftası'ydı, Kocaeli Büyükşehir Belediyemizin çevreyle ilgili yaptığı yatırımlarını paylaşmadan olmazdı. AK PARTİ öncesi gri kent olan Kocaeli'yi çevreyle barışık hâle getirmek için kişi başına düşen yeşil alan 0,40 metrekareden 12 metrekareye çıkarılırken 7 milyon 700 bin fidan dikildi. Atık su arıtma tesisi sayısı 4'ten 22'ye çıkarılırken atık suların yüzde 99'u arıtılarak günde 170 ton çamurun Körfez'e dökülmesi önlendi. Yapılan kentsel dönüşümle kentin çehresi değişirken çevreye yapılan yatırımlarla turizmde de iddialı konuma gelen Kocaeli toplam 3 adet Mavi Bayraklı plaja sahip oldu, dördüncüsü de yolda. Osman Gazi Köprüsü'yle süslenen İzmit Körfezi'nde güneşin sıfır kottan battığını izlemek için deniz ve florası zengin doğa turizminin tadını çıkarmak isteyen tüm milletvekillerimizi ve vatandaşlarımızı Kocaeli'de tatil yapmaya bekliyoruz. Yapılan çalışmalar için…",
  "para_ids": [
   "tbmm-2017-06-13sit01spe0020par0092"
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
  "speech_id": "tbmm-2017-12-15sit02spe0024",
  "speaker": "Milletvekili",
  "date": "2017-12-15",
  "excerpt": "Kayıplarımıza bakın arkadaşlar, on beş yıldır ağaç dikiyoruz diyoruz ama Avrupa'daki yeşil alan 20 metrekareyken bizde hâlâ bu -kişi başına düşen- 5 metrekare. En fazla ormanlık alana sahip 190 ülke arasında 139'uncu sıradayız. Doğayı korumada 180 ülke arasında 177'nci sıradayız arkadaşlar.",
  "passage_id": "tbmm-2017-12-15sit02spe0024-c01",
  "speaker_name": "Seyit Torun",
  "party": "CHP",
  "side": "opposition",
  "topic": "environment",
  "passage": "Doğayı tekrar geri dönüştürürken acaba hangi maliyetlerle karşı karşıya kalacağız? Değerli milletvekilleri, bu varlıklarımız inanın acımasızca elimizden çıkıyor. Her yerde, gittiğimizde, özellikle uçak seyahatlerinde de görüyoruz ki ormanlık alanlarımız ve meralarımız her geçen gün bozuluyor. Artık çocuklarımıza bırakacağımız emanetler üzerine iyi şeyler söylememiz de çok mümkün değil. Kayıplarımıza bakın arkadaşlar, on beş yıldır ağaç dikiyoruz diyoruz ama Avrupa'daki yeşil alan 20 metrekareyken bizde hâlâ bu -kişi başına düşen- 5 metrekare. En fazla ormanlık alana sahip 190 ülke arasında 139'uncu sıradayız. Doğayı korumada 180 ülke arasında 177'nci sıradayız arkadaşlar. Erozyonla kaybettiğimiz toprak miktarımız 1,2 milyar ton; 2,8 milyon hektar tarım arazimiz kaybedilmiş, tarımdaki istihdam payımız 2002'de 7,5 milyon kişiyken 5 milyon kişiye düşmüş ve ithal etmediğimiz tarım ürünü kalmamış. HES'lerle hapsedilen akarsular, Yeşil Yol'la bitirilen yaylalar, ekosistemde yaratılan geri dönüşsüz tahribat her geçen gün artıyor. Uluslararası çevre sözleşmelerine attığımız imzalar maalesef ülkemizde hâlâ geçerliliğini korumuyor. Biraz önce, bu salona gelmeden önce de değerli arkadaşlar, Esenyurt Belediye Başkanımızın da istifa ettiğini öğrendik. Türkiye nüfusunun yüzde 40'ının yaşadığı kentlerde artık belediye başkanları seçilmiş belediye başkanları değil maalesef, ya görevden alınmış ya açığa alınmış, millî iradenin temsili gerçekleşmemiş. Sayın Bakanım çok tecrübeli, birikimli bir belediye başkanımız aynı zamanda. Merak ediyorum, bu belediye başkanlarımız görevden alınırken -kimi sağlık sebebini, kimi farklı sebepleri gösteriyor ama- gerçek neden hiçbir türlü bize açıklanmıyor. Kimi belediye başkanımız zorla, kimi belediye başkanımız tehditle, kimi belediye başkanımız da gözyaşları içerisinde istifa ediyor. Bunu da anlamak mümkün değil.",
  "para_ids": [
   "tbmm-2017-12-15sit02spe0024par0010"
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
 }
];
