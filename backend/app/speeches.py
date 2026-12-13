"""Curated parliamentary speech excerpts for the playable topics (WBS-4.2, D-07).

Source: ParlaMint-TR 5.0, http://hdl.handle.net/11356/2004, licensed under CC BY 4.0. The
excerpts are verbatim; scripts/parlamint.py checks them against the corpus. Speakers appear by
role, never by name or party (NFR-10).

`bloc` is the speaker's side in parliament on that date (government or opposition, as the
retrieval index derives it, rag/README.md); the study room (ADR 0012) groups excerpts by it.
"""

import datetime as dt
from dataclasses import dataclass
from typing import Literal

from app.schemas import Side

SpeakerRole = Literal["Milletvekili", "Bakan"]
Bloc = Literal["government", "opposition"]


@dataclass(frozen=True)
class Speech:
    topic_id: str
    # The position the excerpt gives an argument for. It says nothing about how the speaker
    # would vote on the game's motion, which was never put to them.
    side: Side
    speech_id: str
    date: dt.date
    bloc: Bloc
    speaker_role: SpeakerRole
    excerpt: str


def _speech(
    topic_id: str,
    side: Side,
    speech_id: str,
    bloc: Bloc,
    speaker_role: SpeakerRole,
    excerpt: str,
) -> Speech:
    # Corpus ids start with the sitting's date: tbmm-2022-10-05sit01spe0168par0863.
    date = dt.date.fromisoformat(speech_id.removeprefix("tbmm-")[:10])
    return Speech(topic_id, side, speech_id, date, bloc, speaker_role, excerpt)


SPEECHES: tuple[Speech, ...] = (
    _speech(
        "public-transport",
        "for",
        "tbmm-2022-10-05sit01spe0168par0863",
        "opposition",
        "Milletvekili",
        "Eğitim, sağlık ve ulaşım gibi bu tür hizmetlerin tümüyle kamu hizmeti olarak "
        "görülmesi gerekiyor.",
    ),
    _speech(
        "public-transport",
        "for",
        "tbmm-2022-10-12sit01spe0097par0366",
        "opposition",
        "Milletvekili",
        "Orta, az gelir grubuna mensup öğrenci gençlerin barınma, beslenme, ulaşım, eğitim "
        "giderlerini karşılayamadığı; spor ve kültürel sanat faaliyetlerine katılamadığı da "
        "günümüzün gerçeklerinden.",
    ),
    _speech(
        "public-transport",
        "against",
        "tbmm-2021-01-27sit03spe0102par0011",
        "opposition",
        "Milletvekili",
        "Türkiye genelinde ve Nevşehir’de şehir içi taşımacılık yapan özel halk otobüsleri 30 "
        "kaleme yaklaşan bedava kartlarla seyahat eden yolculardan dolayı ciddi zarara "
        "uğramaktadırlar. Adalet duygusuna aykırı bir şekilde 30’a yakın bedava kart yükünün "
        "tamamını özel halk otobüsü esnafına bırakmak yerine devlet de elini taşın altına "
        "koyarak kart bedelinin en az yarısını aylık olarak özel halk otobüsü esnafına "
        "vermelidir.",
    ),
    _speech(
        "public-transport",
        "against",
        "tbmm-2022-02-01sit03spe0172par0278",
        "government",
        "Milletvekili",
        "Şehirlerimizin çevre dostu, akıllı şehirler hâline getirilmesi için yeşil bina "
        "uygulamaları ile toplu taşıma, raylı sistem ve demir yolunu yaygınlaştırmalıyız.",
    ),
    _speech(
        "renewable-energy",
        "for",
        "tbmm-2019-12-12sit05spe0362par0009",
        "government",
        "Milletvekili",
        "Yenilenebilir enerji, arz güvenliği ve kaynak çeşitliliğinin yanı sıra, düşük "
        "karbonlu ekonomiye geçiş, sürdürülebilir kalkınmaya katkısı açısından ilk "
        "sıralardadır.",
    ),
    _speech(
        "renewable-energy",
        "for",
        "tbmm-2018-12-12sit03spe0143par0049",
        "opposition",
        "Milletvekili",
        "Bu politikalar yenilenebilir enerji kaynaklarıyla desteklenirse, çevreyi ve insan "
        "yaşamını merkezine alırsa hem yaşanabilir bir dünya hem de ithalatın azaldığı, "
        "ihracatın arttığı bir ülke hâline gelebiliriz.",
    ),
    _speech(
        "renewable-energy",
        "against",
        "tbmm-2018-04-18sit01spe0002par0017",
        "government",
        "Milletvekili",
        "Rüzgâra da ihtiyaç var, güneşe de ihtiyaç var ama şunu unutmayın: Nükleer enerji "
        "kesintisiz enerji demektir; üç yüz altmış beş günün üç yüz altmış beş günü enerji "
        "üretirsiniz.",
    ),
    _speech(
        "renewable-energy",
        "against",
        "tbmm-2017-12-11sit01spe0023par0181",
        "opposition",
        "Milletvekili",
        "Enerjinin tüm tüketicilere yeterli, kaliteli, sürekli, düşük maliyetli ve "
        "sürdürülebilir bir şekilde sunulması temel bir enerji politikası olmalıdır.",
    ),
    _speech(
        "remote-work",
        "for",
        "tbmm-2021-01-26sit04spe0216par0046",
        "government",
        "Milletvekili",
        "Gelinen noktada, AR-GE ve yenilik faaliyetlerinin yalnızca dört duvar arasında "
        "yapılmakla sınırlı tutulabilecek faaliyetler olmadığını, uzaktan esnek çalışmayla "
        "faaliyetlerin başarılı bir şekilde yürütülebildiğini de bu süreçte görüyoruz.",
    ),
    _speech(
        "remote-work",
        "for",
        "tbmm-2016-03-09sit03spe0177par0042",
        "government",
        "Milletvekili",
        "Esnek çalışma imkânı tanıyan ve beraberinde geçici iş ilişkisi kurma ve uzaktan "
        "çalışma haklarını getiren tasarının hayata geçirilmesiyle birlikte, ben inanıyorum ki"
        " hem gençlerimizin hem kadınlarımızın istihdamı artacak ve Türkiye’de istihdam düzeyi"
        " ve gelir düzeyi daha da artacaktır.",
    ),
    _speech(
        "remote-work",
        "against",
        "tbmm-2021-03-16sit02spe0133par0193",
        "opposition",
        "Milletvekili",
        "Evden çalışınca mesai ve zaman kısıtları ortadan kalktı. Sanki hiçbir sınır ve "
        "çalışanın da hakkı yokmuş gibi davranılmaya başlandı.",
    ),
    _speech(
        "remote-work",
        "against",
        "tbmm-2021-12-11sit03spe0213par0250",
        "government",
        "Milletvekili",
        "Tapu ve Kadastro Genel Müdürlüğü, gayrimenkullere ait mülkiyet bilgilerinin "
        "muhafazasında, güncellenmesinde teknolojiyi de kullanarak vatandaşımıza kaliteli "
        "hizmet veren yüz yetmiş beş yıllık köklü bir kuruluştur. Ülke genelinde yılda 12 "
        "milyonun üzerinde işlem yaparken, 20 milyonun üzerinde vatandaşımıza yüz yüze, "
        "kaliteli hizmet vermektedir.",
    ),
    _speech(
        "school-meals",
        "for",
        "tbmm-2022-11-15sit01spe0113par0456",
        "opposition",
        "Milletvekili",
        "Yoksulluk çocukların sağlığını etkiliyor ve özellikle bedensel, zihinsel ve duygusal "
        "gelişimine zarar veriyor.",
    ),
    _speech(
        "school-meals",
        "for",
        "tbmm-2020-03-10sit01spe0062par0362",
        "opposition",
        "Milletvekili",
        "Dolayısıyla bu problemi çözmek adına sadece üniversitelerde değil, ilkokuldan "
        "başlayarak üniversiteleri de kapsayacak bir şekilde ücretsiz yemek uygulamasını "
        "başlatmak zorundayız.",
    ),
    _speech(
        "school-meals",
        "against",
        "tbmm-2022-11-15sit01spe0118par0490",
        "government",
        "Milletvekili",
        "Türkiye genelinde yeni projeyle 60 bin öğrencimize bir öğünlük beslenme yardımı "
        "yapılıyor, 1,5 milyon taşımalı öğrencimize de her gün bir öğün yemek zaten "
        "verilmektedir, ayrıca, ekonomik durumu iyi olmayan çocuklarımıza da gerekli destekler"
        " verilmektedir.",
    ),
    _speech(
        "school-meals",
        "against",
        "tbmm-2014-11-05sit03spe0094par0203",
        "government",
        "Bakan",
        "Şimdi, bu yıldan itibaren bir okulda taşımalı gelen öğrencilere yemek veriliyorsa, "
        "ihtiyacı olan, talep eden, taşımayla gelmeyen öğrencilere de o yemek imkânı "
        "veriliyor.",
    ),
    _speech(
        "urban-green",
        "for",
        "tbmm-2020-12-12sit01spe0027par0248",
        "government",
        "Milletvekili",
        "Dünya Sağlık Örgütü şehirlerde kişi başına düşen yeşil alanın en az 9 metrekare "
        "olması gerektiğini, 10 ila 15 metrekarenin ise ideal olduğunu belirtmektedir. "
        "Gelişmiş ülkelerde kişi başına düşen yeşil alan ortalama 20 metrekare civarındadır. "
        "Yerel yönetimlerimiz, planlama çalışmalarında kişi başına düşen yeşil alan "
        "hedeflerini en az 15 metrekare olacak şekilde yapmalıdır.",
    ),
    _speech(
        "urban-green",
        "for",
        "tbmm-2019-07-03sit02spe0337par0990",
        "opposition",
        "Milletvekili",
        "Ülkemizde kişi başına düşmesi gereken yeşil alan miktarı 15 metrekare olması "
        "gerekirken ne yazık ki 8 metrekare.",
    ),
    _speech(
        "urban-green",
        "against",
        "tbmm-2014-09-01sit02spe0010par0100",
        "government",
        "Milletvekili",
        "Kaliteli ve ekonomik konut arzını temin etmek üzere yeterli altyapısı hazır arsa "
        "geliştirilmesine önem verecek, kendi konutunu yapanlara kapsamlı teknik destek "
        "sunacağız.",
    ),
    _speech(
        "urban-green",
        "against",
        "tbmm-2021-03-03sit02spe0243par0227",
        "opposition",
        "Milletvekili",
        "Bugün geleneksel kalabalık ailelerin yerini çekirdek ailelerin alması, eğitim ve iş "
        "nedeniyle göçler, aynı evde yaşama tercihi, konut ihtiyacına olan talebi artırıyor "
        "ancak konut pahalı, arsa pahalı, kira pahalı.",
    ),
    _speech(
        "single-use-plastics",
        "for",
        "tbmm-2019-10-15sit01spe0050par0188",
        "opposition",
        "Milletvekili",
        "Tek kullanımlık plastikleri yasaklayalım, yaşamı iki dakikada tüketmeyelim.",
    ),
    _speech(
        "single-use-plastics",
        "for",
        "tbmm-2022-06-09sit03spe0119par0107",
        "opposition",
        "Milletvekili",
        "Plastik poşetleri paralı yapmak yerine onları tamamen hayatımızdan çıkarmalıyız.",
    ),
    _speech(
        "single-use-plastics",
        "against",
        "tbmm-2019-12-14sit05spe0449par0207",
        "government",
        "Bakan",
        "Biliyorsunuz, bütün vekillerimizin de desteğiyle plastik poşetleri ücretli hâle "
        "getirdik ve bu çerçevede yüzde 77 oranında azalma sağladık.",
    ),
    _speech(
        "single-use-plastics",
        "against",
        "tbmm-2018-11-21sit06spe0397par0041",
        "government",
        "Milletvekili",
        "Plastik poşet kullanımı ne yazık ki yasaklanamıyor çünkü bunu üretenler var ve bu "
        "sektör önemli bir geçim kaynağı.",
    ),
    _speech(
        "workplace-childcare",
        "for",
        "tbmm-2011-12-14sit03spe0157par0442",
        "opposition",
        "Milletvekili",
        "Kreş açma zorunluluğunu esnetirseniz, kadın istihdamını hiç desteklemiş olmazsınız.",
    ),
    _speech(
        "workplace-childcare",
        "for",
        "tbmm-2018-03-07sit11spe0247par0021",
        "opposition",
        "Milletvekili",
        "Kreş açma veya hizmet satın alma zorunluluğu, 150’den fazla kadın işçi çalıştıran iş"
        " yerlerini kapsaması sebebiyle çok küçük bir kesime hitap ediyor.",
    ),
    _speech(
        "workplace-childcare",
        "against",
        "tbmm-2016-01-20sit05spe0357par0076",
        "opposition",
        "Milletvekili",
        "Hayır, bence bizim hiçbir firmaya kreş açma zorunluluğu getirmememiz lazım. Bu, "
        "devletin bir görevidir, devletin politikaları gereği yapılan bir şeydir.",
    ),
    _speech(
        "workplace-childcare",
        "against",
        "tbmm-2018-03-06sit05spe0156par0238",
        "government",
        "Bakan",
        "Bundan sonra, bu yasal düzenleme çıktığı takdirde artık bir iş yerinde çalışan bir "
        "kadın çalışanın eğer çocuğu bir kreşe gitmişse bu kreş için yapılan ödemenin "
        "yaklaşık 1.015 lirasına kadar devletin buna vergi istisnası olarak destek vermesini "
        "sağlıyoruz.",
    ),
    _speech(
        "street-cameras",
        "for",
        "tbmm-2013-12-14sit02spe0120par0097",
        "government",
        "Bakan",
        "Sayın Başkan, değerli milletvekilleri; suç işlenmesinin önlenmesi ve işlenen "
        "suçların faillerinin yakalanması konusunda büyük yararlarını gördüğümüz MOBESE "
        "sistemi bütün ülkeye yaygınlaştırılmış bulunuyor.",
    ),
    _speech(
        "street-cameras",
        "for",
        "tbmm-2016-10-12sit01spe0029par0134",
        "opposition",
        "Milletvekili",
        "Taksici cinayetlerini önlemek, taksici esnafımızın can güvenliğini sağlamak adına "
        "çalışma yapılması, araçlara kurşun geçirmez cam ya da güvenlik kamerası takılması "
        "suretiyle kötü niyetli insanlar için caydırıcı önlemler alınması artık elzem hâle "
        "gelmiştir.",
    ),
    _speech(
        "street-cameras",
        "against",
        "tbmm-2018-02-20sit01spe0007par0040",
        "government",
        "Milletvekili",
        "Günümüzde jandarma, polis, güvenlik kameraları, hapishaneler, mahkemeler ve kanunlar"
        " olmasına rağmen suçlar azalmamakta, bilakis artmaktadır.",
    ),
    _speech(
        "street-cameras",
        "against",
        "tbmm-2016-03-23sit08spe0796par0642",
        "opposition",
        "Milletvekili",
        "Başka biri, yaygın olan bir uygulama, trafik hızını tespit etmeye yarayan "
        "düzeneklerde video kaydının yapılamaması çünkü orada trafik hızını ihlal etmeyen "
        "insanın görüntüsünü almaya devletin hakkı yoktur ama burada bizim polisimiz kapı "
        "kapı gezip dükkânlara güvenlik kamerası taktırıyor, bir yerde bir olay oldu mu iş "
        "yerlerinin kameralarına bakıyor.",
    ),
    _speech(
        "exam-support",
        "for",
        "tbmm-2022-04-07sit01spe0069par0298",
        "opposition",
        "Milletvekili",
        "Devlet okullarının destekleme ve yetiştirme kurslarında görülen yetersizlik "
        "öğrencileri özel ders almaya ve kurslara itmektedir. Uygulamadaki farklı fiyatların "
        "ortalaması esas alındığında soru ve test kitaplarının fiyatı aylık 1.200 liradan "
        "fazladır, kursların ücreti de yıllık ortalama olarak 18 bin lira; ayrıca, özel "
        "dersler için de yılda 20 bin lira gerekmektedir.",
    ),
    _speech(
        "exam-support",
        "for",
        "tbmm-2019-11-06sit01spe0032par0142",
        "government",
        "Milletvekili",
        "Böylece sınav harcamaları artmış durumdadır, ortalama yıllık maliyet 15 bin Türk "
        "lirası olmuştur. Bu, tam bir fırsat eşitsizliğidir.",
    ),
    _speech(
        "exam-support",
        "against",
        "tbmm-2022-06-09sit01spe0060par0337",
        "government",
        "Milletvekili",
        "Şimdi de yardımcı kaynakları öğrencilerimize ücretsiz vermek suretiyle eğitimde "
        "fırsat adaletini sağlayacak her adımı attık.",
    ),
    _speech(
        "exam-support",
        "against",
        "tbmm-2015-03-16sit09spe0173par0256",
        "government",
        "Bakan",
        "Örgün ve yaygın eğitimi destekleme ve yetiştirme kursları öğrencilerin talebi "
        "üzerine öğrenciden herhangi bir bedel alınmadan açılan kurslardır, bu şekilde tarif "
        "ediliyor.",
    ),
    _speech(
        "food-donation",
        "for",
        "tbmm-2017-10-16sit01spe0033par0140",
        "opposition",
        "Milletvekili",
        "Birleşmiş Milletler verilerine göre, gıda israfının sıfıra indirilebilmesi hâlinde 2"
        " milyar kişi daha doyabilecektir.",
    ),
    _speech(
        "food-donation",
        "for",
        "tbmm-2018-12-13sit03spe0176par0434",
        "government",
        "Milletvekili",
        "Dünyada 800 milyondan fazla insan şu anda açlık çekmekte, 1,3 milyon ton kadar da "
        "gıda israfı yapılmakta.",
    ),
    _speech(
        "food-donation",
        "against",
        "tbmm-2019-11-14sit08spe0316par0022",
        "opposition",
        "Milletvekili",
        "Gıda bankacılığı yapan vakıflara ve derneklere yapılan gıda maddesi bağışlarının "
        "tamamı gelir vergisi ve kurumlar vergisinden düşürülmekte, aynı zamanda KDV’den de "
        "istisna edilmektedir.",
    ),
    _speech(
        "food-donation",
        "against",
        "tbmm-2021-04-06sit02spe0012par0039",
        "government",
        "Milletvekili",
        "Gıda israfının yüzde 42’si hanelerde yapılmaktadır, buradan da gıda israfının "
        "önlenmesine evimizden başlamamız gerektiği sonucuna ulaşmak mümkündür.",
    ),
    _speech(
        "intern-pay",
        "for",
        "tbmm-2017-06-15sit08spe0480par0316",
        "opposition",
        "Milletvekili",
        "Yapılması gereken, staj ücretlerinin kaldırılması ya da insafa bırakılması değildir;"
        " olması gereken, staj yapanların daha üstün bir verim almaları için ücretlerin "
        "artırılması, staj sürelerinin uzatılmasıdır.",
    ),
    _speech(
        "intern-pay",
        "for",
        "tbmm-2022-06-07sit02spe0215par0091",
        "opposition",
        "Milletvekili",
        "Stajyer avukatlar, avukatlık bürolarının, patronlarının elinde neredeyse ücretsiz iş"
        " gücü olmuş durumda.",
    ),
    _speech(
        "intern-pay",
        "against",
        "tbmm-2016-01-14sit06spe0303par0161",
        "opposition",
        "Milletvekili",
        "İş yerlerinde çırak ve stajyer öğrenci istihdam eden işverenlerin ücret yüklerini "
        "hafifletecek herhangi bir düzenleme yapılmamıştır.",
    ),
    _speech(
        "intern-pay",
        "against",
        "tbmm-2022-06-07sit02spe0247par0234",
        "opposition",
        "Milletvekili",
        "Bir kere, işverene bir işçi statüsüyle bağlı olan bir stajyer gerçek anlamda "
        "avukatlık stajını yapamaz yani stajyerlik anlamında öğrenmesi gereken şeyleri "
        "öğrenemez.",
    ),
    _speech(
        "school-canteens",
        "for",
        "tbmm-2013-05-14sit02spe0118par0432",
        "government",
        "Bakan",
        "Özellikle gençlerimizi ve çocuklarımızı korumak adına okul kantinlerinde sağlıksız "
        "gıdaların bulundurulmamasına yönelik düzenlemeleri Millî Eğitim ve Gıda, Tarım ve "
        "Hayvancılık Bakanlığımız ile yaptık.",
    ),
    _speech(
        "school-canteens",
        "for",
        "tbmm-2018-11-15sit03spe0121par0067",
        "opposition",
        "Milletvekili",
        "Yine, kilo problemi yüzünden anasının, babasının evde ekmeği yasakladığı "
        "çocuklarımızın okul kantinlerinde günde iki üç ekmek yediğini de tespit etmekteyiz.",
    ),
    _speech(
        "school-canteens",
        "against",
        "tbmm-2021-10-12sit02spe0111par0108",
        "opposition",
        "Milletvekili",
        "Bugün kantinlerde satılması gereken logolu ürünler satışa dahi çıkarılamadı, "
        "piyasada yok yani; ancak öğrenciler kantinlerde satışı yasak ürünleri dışarıdan "
        "kolaylıkla alıp tüketebildiler.",
    ),
    _speech(
        "school-canteens",
        "against",
        "tbmm-2021-10-12sit02spe0111par0108",
        "opposition",
        "Milletvekili",
        "Bir kantinci, bu durumu şöyle isyan ederek seslendiriyor: “Eskiden 100 ürün satarken"
        " son yasaklarla 5 ürüne indik; kira artıyor, vergi artıyor ama bizler yasalara "
        "uyduğumuz için resmen cezalandırılıyoruz.”",
    ),
    _speech(
        "daylight-saving",
        "for",
        "tbmm-2017-11-07sit04spe0196par0394",
        "opposition",
        "Milletvekili",
        "Yaz saati uygulamasıyla birlikte öğrenciler, zifirî karanlıkta uyanıp "
        "alacakaranlıkta okul yoluna düşmeye başlamaktadır.",
    ),
    _speech(
        "daylight-saving",
        "for",
        "tbmm-2018-12-12sit04spe0326par0631",
        "opposition",
        "Milletvekili",
        "Kış saati uygulamasından vazgeçilen 2016 yılında ise tüketim artışı 15 milyar "
        "kilovatsaat olmuştur yani yaz saati uygulaması, vatandaşımıza tasarruf "
        "sağlamamıştır.",
    ),
    _speech(
        "daylight-saving",
        "against",
        "tbmm-2018-12-12sit04spe0334par0662",
        "government",
        "Bakan",
        "Hakikaten, İstanbul Teknik Üniversitesine son derece bilimsel bir çalışma "
        "yaptırmıştık. Bu sürekli yaz saati uygulamasına geçince tek zamanlı tarifeler için "
        "yaklaşık 540 milyon liralık, 3 zamanlı tarifeler için de 800 milyon liralık bir "
        "tasarruf söz konusu.",
    ),
    _speech(
        "daylight-saving",
        "against",
        "tbmm-2018-12-12sit04spe0334par0662",
        "government",
        "Bakan",
        "Avrupa Birliği de bunu tartışmaya başladı. Avrupa'daki vatandaşlar da diyor ki: "
        "“Artık, gerçekten bir şehir efsanesi, verimliliği yok ve herkesin psikolojisi "
        "bozuluyor.” Şimdi onlar da tek saat uygulamasına geçmek üzere harekete geçti "
        "biliyorsunuz, biz iki yıl oldu geçtik.",
    ),
    _speech(
        "earthquake-insurance",
        "for",
        "tbmm-2021-10-05sit03spe0237par0096",
        "opposition",
        "Milletvekili",
        "DASK başta olmak üzere binaların depreme karşı güvende olup olmadığı o binaya dair "
        "her işlem esnasında sorgulanmalıdır.",
    ),
    _speech(
        "earthquake-insurance",
        "for",
        "tbmm-2013-12-20sit05spe0257par0033",
        "government",
        "Milletvekili",
        "Türkiye’de, on dört ay gibi çok kısa bir süre içerisinde deprem sigortası olan "
        "evlerin sayısı hızla artarak 6 milyonu buldu.",
    ),
    _speech(
        "earthquake-insurance",
        "against",
        "tbmm-2016-12-15sit02spe0107par0364",
        "opposition",
        "Milletvekili",
        "Ayrıca, köylülerden deprem sigortası istenmesi de köylüleri mağdur ediyor, “Köydeki "
        "kerpiç evin sigortası mı olur?” diye soruyorlar köylüler.",
    ),
    _speech(
        "earthquake-insurance",
        "against",
        "tbmm-2019-10-30sit05spe0086par0350",
        "government",
        "Milletvekili",
        "DASK sigortasından dolayı ne yazık ki bugün Acıpayam’da sadece 24 vatandaşımız "
        "yardımlardan faydalanabilmekte ama 960 tane ev hasar görmüş, ağır hasarlı.",
    ),
    _speech(
        "city-restaurants",
        "for",
        "tbmm-2021-12-16sit04spe0388par0368",
        "opposition",
        "Milletvekili",
        "Vatandaş, halk ekmekten aldığı her 1,25 TL’lik ekmekle en az 1,75 TL tasarruf ediyor.",
    ),
    _speech(
        "city-restaurants",
        "for",
        "tbmm-2018-05-15sit03spe0111par0034",
        "government",
        "Milletvekili",
        "Halk Ekmek gibi yerel yönetim tarafından işletilen işletmelerde ürün çeşitliliğinin "
        "artırılması, bu yönde yerel yönetimlerde farkındalık oluşturulması uygun olacaktır.",
    ),
    _speech(
        "city-restaurants",
        "against",
        "tbmm-2018-05-10sit01spe0047par0235",
        "government",
        "Milletvekili",
        "Ama daha spesifik konular olarak, örneğin şimdi -hakikaten böyle bir şey başladı- "
        "belediyeler her işi yapıyor, yani lokanta açıyor, kafe açıyor, her türlü hizmet "
        "sektörüne özellikle belediyeler girmiş durumda. Belediye ile özel bir kuruluşun "
        "rekabet etmesi imkânı yok çünkü bir sürü maliyet belediye bütçesinden karşılanıyor.",
    ),
    _speech(
        "city-restaurants",
        "against",
        "tbmm-2012-01-31sit01spe0054par0525",
        "opposition",
        "Milletvekili",
        "Fırıncılar, fırıncı esnafı, belediyelerin haksız rekabetiyle karşı karşıyalar.",
    ),
)


def speeches_for(topic_id: str, side: Side) -> list[Speech]:
    """The excerpts that support one side of a topic."""
    return [s for s in SPEECHES if s.topic_id == topic_id and s.side == side]
