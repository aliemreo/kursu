"""Curated parliamentary speech excerpts for the playable topics (WBS-4.2, D-07).

Source: ParlaMint-TR 5.0, http://hdl.handle.net/11356/2004, licensed under CC BY 4.0. The
excerpts are verbatim; scripts/parlamint.py checks them against the corpus. Speakers appear by
role, never by name or party (NFR-10).

`bloc` is the speaker's side in parliament on that date (government or opposition, as the
retrieval index derives it, rag/README.md); the study room (ADR 0011) groups excerpts by it.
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
)


def speeches_for(topic_id: str, side: Side) -> list[Speech]:
    """The excerpts that support one side of a topic."""
    return [s for s in SPEECHES if s.topic_id == topic_id and s.side == side]
