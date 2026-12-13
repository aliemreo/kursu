import type { ResearchOverview } from '../types/api';

/*
 * Mock modda /research/overview yanıtı. backend/app/research/topics.py overview() çıktısının
 * kopyasıdır: konular, oyun konularının hazır aramaları ve ADR 0006'daki seçilmiş alıntılar
 * (konuşmacılar yalnızca rolüyle). Katalog veya alıntılar değişirse yeniden üretilir.
 */
export const MOCK_RESEARCH_OVERVIEW: ResearchOverview = {
  "source": {
    "name": "ParlaMint-TR 5.0",
    "licence": "CC BY 4.0",
    "url": "http://hdl.handle.net/11356/2004"
  },
  "coverage": {
    "date_from": "2011-06-28",
    "date_to": "2022-11-17"
  },
  "topics": [
    {
      "id": "macroeconomics",
      "label": "Makro Ekonomi"
    },
    {
      "id": "labor",
      "label": "Çalışma"
    },
    {
      "id": "education",
      "label": "Eğitim"
    },
    {
      "id": "health",
      "label": "Sağlık"
    },
    {
      "id": "social_welfare",
      "label": "Sosyal Refah"
    },
    {
      "id": "housing",
      "label": "Barınma"
    },
    {
      "id": "transportation",
      "label": "Ulaşım"
    },
    {
      "id": "energy",
      "label": "Enerji"
    },
    {
      "id": "environment",
      "label": "Çevre"
    },
    {
      "id": "agriculture",
      "label": "Tarım"
    },
    {
      "id": "immigration",
      "label": "Göç"
    },
    {
      "id": "civil_rights",
      "label": "Vatandaşlık Hakları"
    },
    {
      "id": "law_and_crime",
      "label": "Hukuk ve Suç"
    },
    {
      "id": "government_operations",
      "label": "Hükümet İşleyişi"
    },
    {
      "id": "domestic_commerce",
      "label": "Yurtiçi Ticaret"
    },
    {
      "id": "foreign_trade",
      "label": "Uluslararası Ticaret"
    },
    {
      "id": "international_affairs",
      "label": "Dışişleri"
    },
    {
      "id": "defense",
      "label": "Savunma"
    },
    {
      "id": "technology",
      "label": "Teknoloji"
    },
    {
      "id": "public_lands",
      "label": "Kamu Arazileri"
    },
    {
      "id": "culture",
      "label": "Kültür"
    }
  ],
  "game_topics": [
    {
      "topic_id": "public-transport",
      "title": "Toplu taşıma",
      "research_topic": "transportation",
      "queries": [
        "öğrencilere ücretsiz toplu taşıma",
        "şehir içi toplu taşıma ve ulaşım desteği"
      ],
      "excerpts": [
        {
          "speech_id": "tbmm-2022-10-05sit01spe0168par0863",
          "speaker": "Milletvekili",
          "date": "2022-10-05",
          "excerpt": "Eğitim, sağlık ve ulaşım gibi bu tür hizmetlerin tümüyle kamu hizmeti olarak görülmesi gerekiyor.",
          "position": "for"
        },
        {
          "speech_id": "tbmm-2022-10-12sit01spe0097par0366",
          "speaker": "Milletvekili",
          "date": "2022-10-12",
          "excerpt": "Orta, az gelir grubuna mensup öğrenci gençlerin barınma, beslenme, ulaşım, eğitim giderlerini karşılayamadığı; spor ve kültürel sanat faaliyetlerine katılamadığı da günümüzün gerçeklerinden.",
          "position": "for"
        },
        {
          "speech_id": "tbmm-2021-01-27sit03spe0102par0011",
          "speaker": "Milletvekili",
          "date": "2021-01-27",
          "excerpt": "Türkiye genelinde ve Nevşehir’de şehir içi taşımacılık yapan özel halk otobüsleri 30 kaleme yaklaşan bedava kartlarla seyahat eden yolculardan dolayı ciddi zarara uğramaktadırlar. Adalet duygusuna aykırı bir şekilde 30’a yakın bedava kart yükünün tamamını özel halk otobüsü esnafına bırakmak yerine devlet de elini taşın altına koyarak kart bedelinin en az yarısını aylık olarak özel halk otobüsü esnafına vermelidir.",
          "position": "against"
        },
        {
          "speech_id": "tbmm-2022-02-01sit03spe0172par0278",
          "speaker": "Milletvekili",
          "date": "2022-02-01",
          "excerpt": "Şehirlerimizin çevre dostu, akıllı şehirler hâline getirilmesi için yeşil bina uygulamaları ile toplu taşıma, raylı sistem ve demir yolunu yaygınlaştırmalıyız.",
          "position": "against"
        }
      ]
    },
    {
      "topic_id": "renewable-energy",
      "title": "Yenilenebilir enerji",
      "research_topic": "energy",
      "queries": [
        "yenilenebilir enerji ve dışa bağımlılık",
        "nükleer enerji ve arz güvenliği"
      ],
      "excerpts": [
        {
          "speech_id": "tbmm-2019-12-12sit05spe0362par0009",
          "speaker": "Milletvekili",
          "date": "2019-12-12",
          "excerpt": "Yenilenebilir enerji, arz güvenliği ve kaynak çeşitliliğinin yanı sıra, düşük karbonlu ekonomiye geçiş, sürdürülebilir kalkınmaya katkısı açısından ilk sıralardadır.",
          "position": "for"
        },
        {
          "speech_id": "tbmm-2018-12-12sit03spe0143par0049",
          "speaker": "Milletvekili",
          "date": "2018-12-12",
          "excerpt": "Bu politikalar yenilenebilir enerji kaynaklarıyla desteklenirse, çevreyi ve insan yaşamını merkezine alırsa hem yaşanabilir bir dünya hem de ithalatın azaldığı, ihracatın arttığı bir ülke hâline gelebiliriz.",
          "position": "for"
        },
        {
          "speech_id": "tbmm-2018-04-18sit01spe0002par0017",
          "speaker": "Milletvekili",
          "date": "2018-04-18",
          "excerpt": "Rüzgâra da ihtiyaç var, güneşe de ihtiyaç var ama şunu unutmayın: Nükleer enerji kesintisiz enerji demektir; üç yüz altmış beş günün üç yüz altmış beş günü enerji üretirsiniz.",
          "position": "against"
        },
        {
          "speech_id": "tbmm-2017-12-11sit01spe0023par0181",
          "speaker": "Milletvekili",
          "date": "2017-12-11",
          "excerpt": "Enerjinin tüm tüketicilere yeterli, kaliteli, sürekli, düşük maliyetli ve sürdürülebilir bir şekilde sunulması temel bir enerji politikası olmalıdır.",
          "position": "against"
        }
      ]
    },
    {
      "topic_id": "remote-work",
      "title": "Uzaktan çalışma",
      "research_topic": "labor",
      "queries": [
        "uzaktan çalışma ve esnek çalışma",
        "evden çalışan işçilerin hakları"
      ],
      "excerpts": [
        {
          "speech_id": "tbmm-2021-01-26sit04spe0216par0046",
          "speaker": "Milletvekili",
          "date": "2021-01-26",
          "excerpt": "Gelinen noktada, AR-GE ve yenilik faaliyetlerinin yalnızca dört duvar arasında yapılmakla sınırlı tutulabilecek faaliyetler olmadığını, uzaktan esnek çalışmayla faaliyetlerin başarılı bir şekilde yürütülebildiğini de bu süreçte görüyoruz.",
          "position": "for"
        },
        {
          "speech_id": "tbmm-2016-03-09sit03spe0177par0042",
          "speaker": "Milletvekili",
          "date": "2016-03-09",
          "excerpt": "Esnek çalışma imkânı tanıyan ve beraberinde geçici iş ilişkisi kurma ve uzaktan çalışma haklarını getiren tasarının hayata geçirilmesiyle birlikte, ben inanıyorum ki hem gençlerimizin hem kadınlarımızın istihdamı artacak ve Türkiye’de istihdam düzeyi ve gelir düzeyi daha da artacaktır.",
          "position": "for"
        },
        {
          "speech_id": "tbmm-2021-03-16sit02spe0133par0193",
          "speaker": "Milletvekili",
          "date": "2021-03-16",
          "excerpt": "Evden çalışınca mesai ve zaman kısıtları ortadan kalktı. Sanki hiçbir sınır ve çalışanın da hakkı yokmuş gibi davranılmaya başlandı.",
          "position": "against"
        },
        {
          "speech_id": "tbmm-2021-12-11sit03spe0213par0250",
          "speaker": "Milletvekili",
          "date": "2021-12-11",
          "excerpt": "Tapu ve Kadastro Genel Müdürlüğü, gayrimenkullere ait mülkiyet bilgilerinin muhafazasında, güncellenmesinde teknolojiyi de kullanarak vatandaşımıza kaliteli hizmet veren yüz yetmiş beş yıllık köklü bir kuruluştur. Ülke genelinde yılda 12 milyonun üzerinde işlem yaparken, 20 milyonun üzerinde vatandaşımıza yüz yüze, kaliteli hizmet vermektedir.",
          "position": "against"
        }
      ]
    },
    {
      "topic_id": "school-meals",
      "title": "Okul yemeği",
      "research_topic": "education",
      "queries": [
        "okullarda öğrencilere ücretsiz yemek",
        "öğrencilerin beslenme yardımı"
      ],
      "excerpts": [
        {
          "speech_id": "tbmm-2022-11-15sit01spe0113par0456",
          "speaker": "Milletvekili",
          "date": "2022-11-15",
          "excerpt": "Yoksulluk çocukların sağlığını etkiliyor ve özellikle bedensel, zihinsel ve duygusal gelişimine zarar veriyor.",
          "position": "for"
        },
        {
          "speech_id": "tbmm-2020-03-10sit01spe0062par0362",
          "speaker": "Milletvekili",
          "date": "2020-03-10",
          "excerpt": "Dolayısıyla bu problemi çözmek adına sadece üniversitelerde değil, ilkokuldan başlayarak üniversiteleri de kapsayacak bir şekilde ücretsiz yemek uygulamasını başlatmak zorundayız.",
          "position": "for"
        },
        {
          "speech_id": "tbmm-2022-11-15sit01spe0118par0490",
          "speaker": "Milletvekili",
          "date": "2022-11-15",
          "excerpt": "Türkiye genelinde yeni projeyle 60 bin öğrencimize bir öğünlük beslenme yardımı yapılıyor, 1,5 milyon taşımalı öğrencimize de her gün bir öğün yemek zaten verilmektedir, ayrıca, ekonomik durumu iyi olmayan çocuklarımıza da gerekli destekler verilmektedir.",
          "position": "against"
        },
        {
          "speech_id": "tbmm-2014-11-05sit03spe0094par0203",
          "speaker": "Bakan",
          "date": "2014-11-05",
          "excerpt": "Şimdi, bu yıldan itibaren bir okulda taşımalı gelen öğrencilere yemek veriliyorsa, ihtiyacı olan, talep eden, taşımayla gelmeyen öğrencilere de o yemek imkânı veriliyor.",
          "position": "against"
        }
      ]
    },
    {
      "topic_id": "urban-green",
      "title": "Kentsel yeşil alan",
      "research_topic": "environment",
      "queries": [
        "kentlerde kişi başına yeşil alan",
        "konut arzı ve imar planları"
      ],
      "excerpts": [
        {
          "speech_id": "tbmm-2020-12-12sit01spe0027par0248",
          "speaker": "Milletvekili",
          "date": "2020-12-12",
          "excerpt": "Dünya Sağlık Örgütü şehirlerde kişi başına düşen yeşil alanın en az 9 metrekare olması gerektiğini, 10 ila 15 metrekarenin ise ideal olduğunu belirtmektedir. Gelişmiş ülkelerde kişi başına düşen yeşil alan ortalama 20 metrekare civarındadır. Yerel yönetimlerimiz, planlama çalışmalarında kişi başına düşen yeşil alan hedeflerini en az 15 metrekare olacak şekilde yapmalıdır.",
          "position": "for"
        },
        {
          "speech_id": "tbmm-2019-07-03sit02spe0337par0990",
          "speaker": "Milletvekili",
          "date": "2019-07-03",
          "excerpt": "Ülkemizde kişi başına düşmesi gereken yeşil alan miktarı 15 metrekare olması gerekirken ne yazık ki 8 metrekare.",
          "position": "for"
        },
        {
          "speech_id": "tbmm-2014-09-01sit02spe0010par0100",
          "speaker": "Milletvekili",
          "date": "2014-09-01",
          "excerpt": "Kaliteli ve ekonomik konut arzını temin etmek üzere yeterli altyapısı hazır arsa geliştirilmesine önem verecek, kendi konutunu yapanlara kapsamlı teknik destek sunacağız.",
          "position": "against"
        },
        {
          "speech_id": "tbmm-2021-03-03sit02spe0243par0227",
          "speaker": "Milletvekili",
          "date": "2021-03-03",
          "excerpt": "Bugün geleneksel kalabalık ailelerin yerini çekirdek ailelerin alması, eğitim ve iş nedeniyle göçler, aynı evde yaşama tercihi, konut ihtiyacına olan talebi artırıyor ancak konut pahalı, arsa pahalı, kira pahalı.",
          "position": "against"
        }
      ]
    },
    {
      "topic_id": "single-use-plastics",
      "title": "Tek kullanımlık plastik",
      "research_topic": "environment",
      "queries": [
        "tek kullanımlık plastik poşet yasağı",
        "plastik atık ve geri dönüşüm"
      ],
      "excerpts": [
        {
          "speech_id": "tbmm-2019-10-15sit01spe0050par0188",
          "speaker": "Milletvekili",
          "date": "2019-10-15",
          "excerpt": "Tek kullanımlık plastikleri yasaklayalım, yaşamı iki dakikada tüketmeyelim.",
          "position": "for"
        },
        {
          "speech_id": "tbmm-2022-06-09sit03spe0119par0107",
          "speaker": "Milletvekili",
          "date": "2022-06-09",
          "excerpt": "Plastik poşetleri paralı yapmak yerine onları tamamen hayatımızdan çıkarmalıyız.",
          "position": "for"
        },
        {
          "speech_id": "tbmm-2019-12-14sit05spe0449par0207",
          "speaker": "Bakan",
          "date": "2019-12-14",
          "excerpt": "Biliyorsunuz, bütün vekillerimizin de desteğiyle plastik poşetleri ücretli hâle getirdik ve bu çerçevede yüzde 77 oranında azalma sağladık.",
          "position": "against"
        },
        {
          "speech_id": "tbmm-2018-11-21sit06spe0397par0041",
          "speaker": "Milletvekili",
          "date": "2018-11-21",
          "excerpt": "Plastik poşet kullanımı ne yazık ki yasaklanamıyor çünkü bunu üretenler var ve bu sektör önemli bir geçim kaynağı.",
          "position": "against"
        }
      ]
    },
    {
      "topic_id": "workplace-childcare",
      "title": "İşyeri kreşi",
      "research_topic": "labor",
      "queries": [
        "işyerlerinde kreş açma zorunluluğu",
        "çalışan annelere kreş desteği"
      ],
      "excerpts": [
        {
          "speech_id": "tbmm-2011-12-14sit03spe0157par0442",
          "speaker": "Milletvekili",
          "date": "2011-12-14",
          "excerpt": "Kreş açma zorunluluğunu esnetirseniz, kadın istihdamını hiç desteklemiş olmazsınız.",
          "position": "for"
        },
        {
          "speech_id": "tbmm-2018-03-07sit11spe0247par0021",
          "speaker": "Milletvekili",
          "date": "2018-03-07",
          "excerpt": "Kreş açma veya hizmet satın alma zorunluluğu, 150’den fazla kadın işçi çalıştıran iş yerlerini kapsaması sebebiyle çok küçük bir kesime hitap ediyor.",
          "position": "for"
        },
        {
          "speech_id": "tbmm-2016-01-20sit05spe0357par0076",
          "speaker": "Milletvekili",
          "date": "2016-01-20",
          "excerpt": "Hayır, bence bizim hiçbir firmaya kreş açma zorunluluğu getirmememiz lazım. Bu, devletin bir görevidir, devletin politikaları gereği yapılan bir şeydir.",
          "position": "against"
        },
        {
          "speech_id": "tbmm-2018-03-06sit05spe0156par0238",
          "speaker": "Bakan",
          "date": "2018-03-06",
          "excerpt": "Bundan sonra, bu yasal düzenleme çıktığı takdirde artık bir iş yerinde çalışan bir kadın çalışanın eğer çocuğu bir kreşe gitmişse bu kreş için yapılan ödemenin yaklaşık 1.015 lirasına kadar devletin buna vergi istisnası olarak destek vermesini sağlıyoruz.",
          "position": "against"
        }
      ]
    },
    {
      "topic_id": "street-cameras",
      "title": "Güvenlik kamerası",
      "research_topic": "law_and_crime",
      "queries": [
        "şehirlerde güvenlik kameraları ve MOBESE",
        "kamera kayıtları ve kişisel verilerin korunması"
      ],
      "excerpts": [
        {
          "speech_id": "tbmm-2013-12-14sit02spe0120par0097",
          "speaker": "Bakan",
          "date": "2013-12-14",
          "excerpt": "Sayın Başkan, değerli milletvekilleri; suç işlenmesinin önlenmesi ve işlenen suçların faillerinin yakalanması konusunda büyük yararlarını gördüğümüz MOBESE sistemi bütün ülkeye yaygınlaştırılmış bulunuyor.",
          "position": "for"
        },
        {
          "speech_id": "tbmm-2016-10-12sit01spe0029par0134",
          "speaker": "Milletvekili",
          "date": "2016-10-12",
          "excerpt": "Taksici cinayetlerini önlemek, taksici esnafımızın can güvenliğini sağlamak adına çalışma yapılması, araçlara kurşun geçirmez cam ya da güvenlik kamerası takılması suretiyle kötü niyetli insanlar için caydırıcı önlemler alınması artık elzem hâle gelmiştir.",
          "position": "for"
        },
        {
          "speech_id": "tbmm-2018-02-20sit01spe0007par0040",
          "speaker": "Milletvekili",
          "date": "2018-02-20",
          "excerpt": "Günümüzde jandarma, polis, güvenlik kameraları, hapishaneler, mahkemeler ve kanunlar olmasına rağmen suçlar azalmamakta, bilakis artmaktadır.",
          "position": "against"
        },
        {
          "speech_id": "tbmm-2016-03-23sit08spe0796par0642",
          "speaker": "Milletvekili",
          "date": "2016-03-23",
          "excerpt": "Başka biri, yaygın olan bir uygulama, trafik hızını tespit etmeye yarayan düzeneklerde video kaydının yapılamaması çünkü orada trafik hızını ihlal etmeyen insanın görüntüsünü almaya devletin hakkı yoktur ama burada bizim polisimiz kapı kapı gezip dükkânlara güvenlik kamerası taktırıyor, bir yerde bir olay oldu mu iş yerlerinin kameralarına bakıyor.",
          "position": "against"
        }
      ]
    },
    {
      "topic_id": "exam-support",
      "title": "Sınav desteği",
      "research_topic": "education",
      "queries": [
        "LGS ve YKS'ye hazırlanan öğrencilere destek kursları",
        "ücretsiz test kitabı dağıtımı"
      ],
      "excerpts": [
        {
          "speech_id": "tbmm-2022-04-07sit01spe0069par0298",
          "speaker": "Milletvekili",
          "date": "2022-04-07",
          "excerpt": "Devlet okullarının destekleme ve yetiştirme kurslarında görülen yetersizlik öğrencileri özel ders almaya ve kurslara itmektedir. Uygulamadaki farklı fiyatların ortalaması esas alındığında soru ve test kitaplarının fiyatı aylık 1.200 liradan fazladır, kursların ücreti de yıllık ortalama olarak 18 bin lira; ayrıca, özel dersler için de yılda 20 bin lira gerekmektedir.",
          "position": "for"
        },
        {
          "speech_id": "tbmm-2019-11-06sit01spe0032par0142",
          "speaker": "Milletvekili",
          "date": "2019-11-06",
          "excerpt": "Böylece sınav harcamaları artmış durumdadır, ortalama yıllık maliyet 15 bin Türk lirası olmuştur. Bu, tam bir fırsat eşitsizliğidir.",
          "position": "for"
        },
        {
          "speech_id": "tbmm-2022-06-09sit01spe0060par0337",
          "speaker": "Milletvekili",
          "date": "2022-06-09",
          "excerpt": "Şimdi de yardımcı kaynakları öğrencilerimize ücretsiz vermek suretiyle eğitimde fırsat adaletini sağlayacak her adımı attık.",
          "position": "against"
        },
        {
          "speech_id": "tbmm-2015-03-16sit09spe0173par0256",
          "speaker": "Bakan",
          "date": "2015-03-16",
          "excerpt": "Örgün ve yaygın eğitimi destekleme ve yetiştirme kursları öğrencilerin talebi üzerine öğrenciden herhangi bir bedel alınmadan açılan kurslardır, bu şekilde tarif ediliyor.",
          "position": "against"
        }
      ]
    },
    {
      "topic_id": "food-donation",
      "title": "Gıda bağışı",
      "research_topic": "social_welfare",
      "queries": [
        "gıda bankacılığı ve gıda israfı",
        "marketlerde satılmayan gıdaların bağışlanması"
      ],
      "excerpts": [
        {
          "speech_id": "tbmm-2017-10-16sit01spe0033par0140",
          "speaker": "Milletvekili",
          "date": "2017-10-16",
          "excerpt": "Birleşmiş Milletler verilerine göre, gıda israfının sıfıra indirilebilmesi hâlinde 2 milyar kişi daha doyabilecektir.",
          "position": "for"
        },
        {
          "speech_id": "tbmm-2018-12-13sit03spe0176par0434",
          "speaker": "Milletvekili",
          "date": "2018-12-13",
          "excerpt": "Dünyada 800 milyondan fazla insan şu anda açlık çekmekte, 1,3 milyon ton kadar da gıda israfı yapılmakta.",
          "position": "for"
        },
        {
          "speech_id": "tbmm-2019-11-14sit08spe0316par0022",
          "speaker": "Milletvekili",
          "date": "2019-11-14",
          "excerpt": "Gıda bankacılığı yapan vakıflara ve derneklere yapılan gıda maddesi bağışlarının tamamı gelir vergisi ve kurumlar vergisinden düşürülmekte, aynı zamanda KDV’den de istisna edilmektedir.",
          "position": "against"
        },
        {
          "speech_id": "tbmm-2021-04-06sit02spe0012par0039",
          "speaker": "Milletvekili",
          "date": "2021-04-06",
          "excerpt": "Gıda israfının yüzde 42’si hanelerde yapılmaktadır, buradan da gıda israfının önlenmesine evimizden başlamamız gerektiği sonucuna ulaşmak mümkündür.",
          "position": "against"
        }
      ]
    },
    {
      "topic_id": "intern-pay",
      "title": "Stajyer ücreti",
      "research_topic": "labor",
      "queries": [
        "zorunlu staj yapan öğrencilere ücret",
        "stajyerlerin sigortası ve hakları"
      ],
      "excerpts": [
        {
          "speech_id": "tbmm-2017-06-15sit08spe0480par0316",
          "speaker": "Milletvekili",
          "date": "2017-06-15",
          "excerpt": "Yapılması gereken, staj ücretlerinin kaldırılması ya da insafa bırakılması değildir; olması gereken, staj yapanların daha üstün bir verim almaları için ücretlerin artırılması, staj sürelerinin uzatılmasıdır.",
          "position": "for"
        },
        {
          "speech_id": "tbmm-2022-06-07sit02spe0215par0091",
          "speaker": "Milletvekili",
          "date": "2022-06-07",
          "excerpt": "Stajyer avukatlar, avukatlık bürolarının, patronlarının elinde neredeyse ücretsiz iş gücü olmuş durumda.",
          "position": "for"
        },
        {
          "speech_id": "tbmm-2016-01-14sit06spe0303par0161",
          "speaker": "Milletvekili",
          "date": "2016-01-14",
          "excerpt": "İş yerlerinde çırak ve stajyer öğrenci istihdam eden işverenlerin ücret yüklerini hafifletecek herhangi bir düzenleme yapılmamıştır.",
          "position": "against"
        },
        {
          "speech_id": "tbmm-2022-06-07sit02spe0247par0234",
          "speaker": "Milletvekili",
          "date": "2022-06-07",
          "excerpt": "Bir kere, işverene bir işçi statüsüyle bağlı olan bir stajyer gerçek anlamda avukatlık stajını yapamaz yani stajyerlik anlamında öğrenmesi gereken şeyleri öğrenemez.",
          "position": "against"
        }
      ]
    },
    {
      "topic_id": "school-canteens",
      "title": "Okul kantini",
      "research_topic": "education",
      "queries": [
        "okul kantinlerinde sağlıklı beslenme",
        "okul kantini fiyatları ve denetimi"
      ],
      "excerpts": [
        {
          "speech_id": "tbmm-2013-05-14sit02spe0118par0432",
          "speaker": "Bakan",
          "date": "2013-05-14",
          "excerpt": "Özellikle gençlerimizi ve çocuklarımızı korumak adına okul kantinlerinde sağlıksız gıdaların bulundurulmamasına yönelik düzenlemeleri Millî Eğitim ve Gıda, Tarım ve Hayvancılık Bakanlığımız ile yaptık.",
          "position": "for"
        },
        {
          "speech_id": "tbmm-2018-11-15sit03spe0121par0067",
          "speaker": "Milletvekili",
          "date": "2018-11-15",
          "excerpt": "Yine, kilo problemi yüzünden anasının, babasının evde ekmeği yasakladığı çocuklarımızın okul kantinlerinde günde iki üç ekmek yediğini de tespit etmekteyiz.",
          "position": "for"
        },
        {
          "speech_id": "tbmm-2021-10-12sit02spe0111par0108",
          "speaker": "Milletvekili",
          "date": "2021-10-12",
          "excerpt": "Bugün kantinlerde satılması gereken logolu ürünler satışa dahi çıkarılamadı, piyasada yok yani; ancak öğrenciler kantinlerde satışı yasak ürünleri dışarıdan kolaylıkla alıp tüketebildiler.",
          "position": "against"
        },
        {
          "speech_id": "tbmm-2021-10-12sit02spe0111par0108",
          "speaker": "Milletvekili",
          "date": "2021-10-12",
          "excerpt": "Bir kantinci, bu durumu şöyle isyan ederek seslendiriyor: “Eskiden 100 ürün satarken son yasaklarla 5 ürüne indik; kira artıyor, vergi artıyor ama bizler yasalara uyduğumuz için resmen cezalandırılıyoruz.”",
          "position": "against"
        }
      ]
    },
    {
      "topic_id": "daylight-saving",
      "title": "Yaz saati",
      "research_topic": "energy",
      "queries": [
        "kalıcı yaz saati uygulaması",
        "yaz saati ve kış saati uygulamasına dönüş"
      ],
      "excerpts": [
        {
          "speech_id": "tbmm-2017-11-07sit04spe0196par0394",
          "speaker": "Milletvekili",
          "date": "2017-11-07",
          "excerpt": "Yaz saati uygulamasıyla birlikte öğrenciler, zifirî karanlıkta uyanıp alacakaranlıkta okul yoluna düşmeye başlamaktadır.",
          "position": "for"
        },
        {
          "speech_id": "tbmm-2018-12-12sit04spe0326par0631",
          "speaker": "Milletvekili",
          "date": "2018-12-12",
          "excerpt": "Kış saati uygulamasından vazgeçilen 2016 yılında ise tüketim artışı 15 milyar kilovatsaat olmuştur yani yaz saati uygulaması, vatandaşımıza tasarruf sağlamamıştır.",
          "position": "for"
        },
        {
          "speech_id": "tbmm-2018-12-12sit04spe0334par0662",
          "speaker": "Bakan",
          "date": "2018-12-12",
          "excerpt": "Hakikaten, İstanbul Teknik Üniversitesine son derece bilimsel bir çalışma yaptırmıştık. Bu sürekli yaz saati uygulamasına geçince tek zamanlı tarifeler için yaklaşık 540 milyon liralık, 3 zamanlı tarifeler için de 800 milyon liralık bir tasarruf söz konusu.",
          "position": "against"
        },
        {
          "speech_id": "tbmm-2018-12-12sit04spe0334par0662",
          "speaker": "Bakan",
          "date": "2018-12-12",
          "excerpt": "Avrupa Birliği de bunu tartışmaya başladı. Avrupa'daki vatandaşlar da diyor ki: “Artık, gerçekten bir şehir efsanesi, verimliliği yok ve herkesin psikolojisi bozuluyor.” Şimdi onlar da tek saat uygulamasına geçmek üzere harekete geçti biliyorsunuz, biz iki yıl oldu geçtik.",
          "position": "against"
        }
      ]
    },
    {
      "topic_id": "earthquake-insurance",
      "title": "Deprem sigortası",
      "research_topic": "housing",
      "queries": [
        "zorunlu deprem sigortası DASK",
        "deprem sigortası olmayan konutlar"
      ],
      "excerpts": [
        {
          "speech_id": "tbmm-2021-10-05sit03spe0237par0096",
          "speaker": "Milletvekili",
          "date": "2021-10-05",
          "excerpt": "DASK başta olmak üzere binaların depreme karşı güvende olup olmadığı o binaya dair her işlem esnasında sorgulanmalıdır.",
          "position": "for"
        },
        {
          "speech_id": "tbmm-2013-12-20sit05spe0257par0033",
          "speaker": "Milletvekili",
          "date": "2013-12-20",
          "excerpt": "Türkiye’de, on dört ay gibi çok kısa bir süre içerisinde deprem sigortası olan evlerin sayısı hızla artarak 6 milyonu buldu.",
          "position": "for"
        },
        {
          "speech_id": "tbmm-2016-12-15sit02spe0107par0364",
          "speaker": "Milletvekili",
          "date": "2016-12-15",
          "excerpt": "Ayrıca, köylülerden deprem sigortası istenmesi de köylüleri mağdur ediyor, “Köydeki kerpiç evin sigortası mı olur?” diye soruyorlar köylüler.",
          "position": "against"
        },
        {
          "speech_id": "tbmm-2019-10-30sit05spe0086par0350",
          "speaker": "Milletvekili",
          "date": "2019-10-30",
          "excerpt": "DASK sigortasından dolayı ne yazık ki bugün Acıpayam’da sadece 24 vatandaşımız yardımlardan faydalanabilmekte ama 960 tane ev hasar görmüş, ağır hasarlı.",
          "position": "against"
        }
      ]
    },
    {
      "topic_id": "city-restaurants",
      "title": "Kent lokantası",
      "research_topic": "social_welfare",
      "queries": [
        "belediyelerin uygun fiyatlı kent lokantaları",
        "belediyelerin ucuz yemek ve halk ekmek hizmeti"
      ],
      "excerpts": [
        {
          "speech_id": "tbmm-2021-12-16sit04spe0388par0368",
          "speaker": "Milletvekili",
          "date": "2021-12-16",
          "excerpt": "Vatandaş, halk ekmekten aldığı her 1,25 TL’lik ekmekle en az 1,75 TL tasarruf ediyor.",
          "position": "for"
        },
        {
          "speech_id": "tbmm-2018-05-15sit03spe0111par0034",
          "speaker": "Milletvekili",
          "date": "2018-05-15",
          "excerpt": "Halk Ekmek gibi yerel yönetim tarafından işletilen işletmelerde ürün çeşitliliğinin artırılması, bu yönde yerel yönetimlerde farkındalık oluşturulması uygun olacaktır.",
          "position": "for"
        },
        {
          "speech_id": "tbmm-2018-05-10sit01spe0047par0235",
          "speaker": "Milletvekili",
          "date": "2018-05-10",
          "excerpt": "Ama daha spesifik konular olarak, örneğin şimdi -hakikaten böyle bir şey başladı- belediyeler her işi yapıyor, yani lokanta açıyor, kafe açıyor, her türlü hizmet sektörüne özellikle belediyeler girmiş durumda. Belediye ile özel bir kuruluşun rekabet etmesi imkânı yok çünkü bir sürü maliyet belediye bütçesinden karşılanıyor.",
          "position": "against"
        },
        {
          "speech_id": "tbmm-2012-01-31sit01spe0054par0525",
          "speaker": "Milletvekili",
          "date": "2012-01-31",
          "excerpt": "Fırıncılar, fırıncı esnafı, belediyelerin haksız rekabetiyle karşı karşıyalar.",
          "position": "against"
        }
      ]
    }
  ],
  "examples": [
    "Asgari ücretin artırılmasını kimler destekledi?",
    "İstanbul Sözleşmesi'nden çekilme nasıl tartışıldı?",
    "Kanal İstanbul projesine hangi itirazlar yapıldı?",
    "Suriyeli sığınmacıların geri dönüşü için neler önerildi?",
    "Şehir hastaneleri neden eleştirildi?"
  ]
};
