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
