"""Study room content: the topics search can filter by, and what each catalog topic opens.

The research topics are the policy topics of the Comparative Agendas Project (CAP) that
ParlaMint-TR tags every speech with; `Mix` and `Other` are left out because they say nothing
about the subject. The game's catalog topics are fictional motions, so each one is linked to
the CAP topic it belongs to and to searches that find the real debates around it. A new or
renamed catalog topic needs an entry here (tests/backend/research checks it).
"""

import datetime as dt
from dataclasses import dataclass

from app.content import TOPICS
from app.research.schemas import (
    Coverage,
    CuratedExcerpt,
    GameTopicResearch,
    ResearchOverview,
    ResearchTopic,
    Source,
    TopicLabel,
)
from app.speeches import SPEECHES


@dataclass(frozen=True)
class CapTopic:
    id: ResearchTopic
    index_name: str  # as the retrieval index stores it
    label: str  # as ParlaMint-TR's Turkish metadata names it


CAP_TOPICS: tuple[CapTopic, ...] = (
    CapTopic("macroeconomics", "Macroeconomics", "Makro Ekonomi"),
    CapTopic("labor", "Labor", "Çalışma"),
    CapTopic("education", "Education", "Eğitim"),
    CapTopic("health", "Health", "Sağlık"),
    CapTopic("social_welfare", "Social Welfare", "Sosyal Refah"),
    CapTopic("housing", "Housing", "Barınma"),
    CapTopic("transportation", "Transportation", "Ulaşım"),
    CapTopic("energy", "Energy", "Enerji"),
    CapTopic("environment", "Environment", "Çevre"),
    CapTopic("agriculture", "Agriculture", "Tarım"),
    CapTopic("immigration", "Immigration", "Göç"),
    CapTopic("civil_rights", "Civil Rights", "Vatandaşlık Hakları"),
    CapTopic("law_and_crime", "Law and Crime", "Hukuk ve Suç"),
    CapTopic("government_operations", "Government Operations", "Hükümet İşleyişi"),
    CapTopic("domestic_commerce", "Domestic Commerce", "Yurtiçi Ticaret"),
    CapTopic("foreign_trade", "Foreign Trade", "Uluslararası Ticaret"),
    CapTopic("international_affairs", "International Affairs", "Dışişleri"),
    CapTopic("defense", "Defense", "Savunma"),
    CapTopic("technology", "Technology", "Teknoloji"),
    CapTopic("public_lands", "Public Lands", "Kamu Arazileri"),
    CapTopic("culture", "Culture", "Kültür"),
)
BY_ID = {topic.id: topic for topic in CAP_TOPICS}
BY_INDEX_NAME = {topic.index_name: topic for topic in CAP_TOPICS}


@dataclass(frozen=True)
class GamePreset:
    research_topic: ResearchTopic
    # The first search runs when a player arrives from the game; the others are suggestions.
    queries: tuple[str, ...]


GAME_PRESETS: dict[str, GamePreset] = {
    "public-transport": GamePreset(
        "transportation",
        ("öğrencilere ücretsiz toplu taşıma", "şehir içi toplu taşıma ve ulaşım desteği"),
    ),
    "renewable-energy": GamePreset(
        "energy",
        ("yenilenebilir enerji ve dışa bağımlılık", "nükleer enerji ve arz güvenliği"),
    ),
    "remote-work": GamePreset(
        "labor",
        ("uzaktan çalışma ve esnek çalışma", "evden çalışan işçilerin hakları"),
    ),
    "school-meals": GamePreset(
        "education",
        ("okullarda öğrencilere ücretsiz yemek", "öğrencilerin beslenme yardımı"),
    ),
    "urban-green": GamePreset(
        "environment",
        ("kentlerde kişi başına yeşil alan", "konut arzı ve imar planları"),
    ),
    "single-use-plastics": GamePreset(
        "environment",
        ("tek kullanımlık plastik poşet yasağı", "plastik atık ve geri dönüşüm"),
    ),
    "workplace-childcare": GamePreset(
        "labor",
        ("işyerlerinde kreş açma zorunluluğu", "çalışan annelere kreş desteği"),
    ),
    "street-cameras": GamePreset(
        "law_and_crime",
        (
            "şehirlerde güvenlik kameraları ve MOBESE",
            "kamera kayıtları ve kişisel verilerin korunması",
        ),
    ),
    "exam-support": GamePreset(
        "education",
        ("LGS ve YKS'ye hazırlanan öğrencilere destek kursları", "ücretsiz test kitabı dağıtımı"),
    ),
    "food-donation": GamePreset(
        # Food-waste speeches are tagged agriculture in ParlaMint-TR (none under social welfare).
        "agriculture",
        ("gıda bankacılığı ve gıda israfı", "marketlerde satılmayan gıdaların bağışlanması"),
    ),
    "intern-pay": GamePreset(
        "labor",
        ("zorunlu staj yapan öğrencilere ücret", "stajyerlerin sigortası ve hakları"),
    ),
    "school-canteens": GamePreset(
        "education",
        ("okul kantinlerinde sağlıklı beslenme", "okul kantini fiyatları ve denetimi"),
    ),
    "daylight-saving": GamePreset(
        "energy",
        ("kalıcı yaz saati uygulaması", "yaz saati ve kış saati uygulamasına dönüş"),
    ),
    "earthquake-insurance": GamePreset(
        "housing",
        ("zorunlu deprem sigortası DASK", "deprem sigortası olmayan konutlar"),
    ),
    "city-restaurants": GamePreset(
        "social_welfare",
        (
            "belediyelerin uygun fiyatlı kent lokantaları",
            "belediyelerin ucuz yemek ve halk ekmek hizmeti",
        ),
    ),
}

SOURCE = Source(name="ParlaMint-TR 5.0", licence="CC BY 4.0", url="http://hdl.handle.net/11356/2004")
COVERAGE = Coverage(date_from=dt.date(2011, 6, 28), date_to=dt.date(2022, 11, 17))
# Questions, since the study room answers them (ADR 0013); the first three are on the cover.
EXAMPLES = (
    "Asgari ücretin artırılmasını kimler destekledi?",
    "İstanbul Sözleşmesi'nden çekilme nasıl tartışıldı?",
    "Kanal İstanbul projesine hangi itirazlar yapıldı?",
    "Suriyeli sığınmacıların geri dönüşü için neler önerildi?",
    "Şehir hastaneleri neden eleştirildi?",
)


def overview() -> ResearchOverview:
    game_topics = []
    for topic_id, config in TOPICS.items():
        preset = GAME_PRESETS[topic_id]
        excerpts = [
            CuratedExcerpt(
                speech_id=s.speech_id,
                speaker=s.speaker_role,
                date=s.date,
                excerpt=s.excerpt,
                position=s.side,
            )
            for s in SPEECHES
            if s.topic_id == topic_id
        ]
        game_topics.append(
            GameTopicResearch(
                topic_id=topic_id,
                title=config.topic.title,
                research_topic=preset.research_topic,
                queries=list(preset.queries),
                excerpts=excerpts,
            )
        )
    return ResearchOverview(
        source=SOURCE,
        coverage=COVERAGE,
        topics=[TopicLabel(id=t.id, label=t.label) for t in CAP_TOPICS],
        game_topics=game_topics,
        examples=list(EXAMPLES),
    )
