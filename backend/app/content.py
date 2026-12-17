"""Topic catalog, game settings, metrics and outcome rules (WBS-3.4, ADR 0010).

Every catalog must pass validate_catalog, and CATALOG_VERSION changes whenever the catalog
does. Every topic needs at least two ParlaMint-TR excerpts per side in app/speeches.py, and every
category and choice id needs a Turkish label in frontend/src/lib/labels.ts; tests check both.
"""

import random
from collections.abc import Iterable, Mapping
from dataclasses import dataclass, field
from typing import Literal, get_args

from app.schemas import MAX_TURN_LENGTH, GameConfig, Positions, Side, Topic

# Stored with every game, so it is known which catalog its topics came from (FR-17).
CATALOG_VERSION = "4.0"
MIN_TOPICS = 5
# The sum of a topic's max_delta. Every topic puts the same total at stake in a session; a topic
# only spreads it over the metrics it affects, by relevance.
TOPIC_STAKE = 40
# Largest max_delta of one metric in a topic. With SESSION_LIMIT sessions a metric moves at most
# SESSION_LIMIT * MAX_LIMIT from its start of 50, so no game reaches the 0-100 bounds.
MAX_LIMIT = 10

MIN_SESSIONS = 1
# Upper limit on sessions per game; a smaller catalog lowers it further.
SESSION_LIMIT = 5
ROUNDS_PER_SESSION = 3

# Choice id the judge may use for an outcome the options do not cover; needs an explanation.
OTHER_CHOICE = "other"

# What a session gets when the judge reports an outcome the options do not cover (a choice
# of OTHER_CHOICE): stage 2 is skipped, and the session gets a narrative without metric
# changes, or the topic's neutral_deltas.
UnknownClaimRule = Literal["narrative_only", "neutral"]


@dataclass(frozen=True)
class MetricDefinition:
    id: str
    name: str
    # What the metric measures, for the judge. A higher value is always better for the country.
    description: str
    min: float = 0
    max: float = 100
    initial: float = 50


METRICS: tuple[MetricDefinition, ...] = (
    MetricDefinition("budget", "Bütçe", "the state's finances: revenue against spending"),
    MetricDefinition(
        "urban_satisfaction",
        "Kentte memnuniyet",
        "how satisfied people in cities are with their living conditions",
    ),
    MetricDefinition(
        "rural_satisfaction",
        "Kırsalda memnuniyet",
        "how satisfied people in villages and small towns are with their living conditions",
    ),
    MetricDefinition(
        "social_peace", "Toplumsal huzur", "low tension and conflict between groups in society"
    ),
    MetricDefinition("freedoms", "Özgürlükler", "personal freedoms, privacy and free choice"),
    MetricDefinition("public_security", "Kamu güvenliği", "safety from crime and disasters"),
    MetricDefinition(
        "income_equality", "Gelir eşitliği", "how evenly income and opportunities are shared"
    ),
    MetricDefinition(
        "public_welfare",
        "Halk refahı",
        "the living standard of households: their income, purchasing power and jobs",
    ),
    MetricDefinition(
        "business_satisfaction",
        "İş dünyası memnuniyeti",
        "how satisfied businesses, from small shops to large employers, are with their costs, "
        "obligations and room to run and grow",
    ),
    MetricDefinition(
        "public_services",
        "Kamu hizmetleri",
        "the reach and quality of education, health, transport and other public services",
    ),
)
METRIC_BY_ID: dict[str, MetricDefinition] = {metric.id: metric for metric in METRICS}

# Not a metric of the country but of the player: how well they debate. No topic puts it at
# stake and the judge proposes no change for it; the engine changes it after every verdict
# (PERFORMANCE_CHANGE). Every game holds GAME_METRICS.
DEBATE_PERFORMANCE = MetricDefinition(
    "debate_performance", "Münazara performansı", "how well the player argues"
)
GAME_METRICS: tuple[MetricDefinition, ...] = (*METRICS, DEBATE_PERFORMANCE)
# Share of debate performance in the final score; the country metrics share the rest.
PERFORMANCE_WEIGHT = 0.3
# How a country metric counts in the final score (ADR 0023): a point above the balance point
# counts ABOVE_WEIGHT, a point below it BELOW_WEIGHT, so that a metric that falls costs more
# than one that rises earns, and a balanced country scores best.
BALANCE_POINT = 50
ABOVE_WEIGHT = 0.5
BELOW_WEIGHT = 3
# PROVISIONAL until the judge rates the player's arguments itself (ADR 0015): the change of
# debate performance after a session, by the verdict's winner and victory strength. A loss
# costs more than a win earns.
PERFORMANCE_CHANGE: dict[str, dict[str, float]] = {
    "player": {"narrow": 4, "clear": 7, "decisive": 10},
    "opponent": {"narrow": -5, "clear": -10, "decisive": -15},
}


@dataclass(frozen=True)
class Category:
    id: str
    name: str
    choices: tuple[str, ...]


# Ids of the categories every topic offers. Their choices are the metrics the topic affects; the
# main benefit must be a metric the adopted side raises and the main cost one it lowers, when it
# has such metrics (ADR 0023).
MAIN_BENEFIT = "main_benefit"
MAIN_COST = "main_cost"


def benefit_and_cost(metric_ids: Iterable[str]) -> tuple[Category, Category]:
    choices = tuple(metric_ids)
    return Category(MAIN_BENEFIT, "Temel kazanım", choices), Category(
        MAIN_COST, "Temel maliyet", choices
    )


# Offered in every topic's own category, so that the judge rarely needs OTHER_CHOICE, which
# would cost the session its metric changes.
GENERAL_PUBLIC = "general_public"


def most_affected(*groups: str) -> Category:
    """A topic's own category: the group the adopted policy affects most."""
    return Category("most_affected", "En çok etkilenen kesim", (*groups, GENERAL_PUBLIC))


@dataclass(frozen=True)
class TopicConfig:
    topic: Topic
    # Largest allowed absolute change per metric in one session. Only the metrics the topic
    # affects are named: the judge proposes a change for these, and the others stay unchanged.
    max_delta: dict[str, float]
    categories: tuple[Category, ...]
    unknown_claim_rule: UnknownClaimRule = "narrative_only"
    # Changes applied under the "neutral" rule; each names a metric of max_delta and stays
    # within its limit. A metric left out does not change.
    neutral_deltas: dict[str, float] = field(default_factory=dict)
    # What adopting each side's policy typically does to each metric of max_delta, measured from
    # the country as it is today (ADR 0023). The sign is the only direction stage 2 may move the
    # metric in, and a metric left out (0) must not move; the judge chooses the size from the
    # policy as the winner defended it, up to the limit.
    effects: dict[Side, dict[str, float]] = field(default_factory=dict)

    def effect(self, side: Side, metric_id: str) -> float:
        """The typical change of `metric_id` when `side` is adopted; 0 when it must not move."""
        return self.effects.get(side, {}).get(metric_id, 0)


def _topic(
    id: str,
    title: str,
    motion: str,
    for_: str,
    against: str,
    *,
    limits: dict[str, float],
    affected: tuple[str, ...],
    for_effects: dict[str, float],
    against_effects: dict[str, float],
) -> TopicConfig:
    """`limits` are the max_delta of the metrics the topic affects, the most affected first;
    `affected` are the groups of the topic's own category; the effects are those of adopting
    each side, typical values with their direction (ADR 0023)."""
    return TopicConfig(
        Topic(id=id, title=title, motion=motion, positions=Positions(for_=for_, against=against)),
        max_delta=limits,
        categories=(*benefit_and_cost(limits), most_affected(*affected)),
        effects={"for": for_effects, "against": against_effects},
    )


CATALOG: tuple[TopicConfig, ...] = (
    _topic(
        "public-transport",
        "Toplu taşıma",
        "Büyükşehirlerde toplu taşıma öğrencilere ücretsiz olmalıdır.",
        "Ücretsiz toplu taşıma eğitime erişimi kolaylaştırır.",
        "Kaynaklar hat ve sefer sayısını artırmaya ayrılmalıdır.",
        limits={
            "urban_satisfaction": 10,
            "budget": 10,
            "income_equality": 8,
            "public_services": 6,
            "public_welfare": 6,
        },
        affected=("students", "low_income", "public_budget", "city_residents"),
        # Students ride free: the fares are lost, more students reach school, the same buses
        # get fuller. More lines and trips serve everyone, but students keep paying.
        for_effects={
            "income_equality": 5,
            "public_welfare": 3,
            "urban_satisfaction": 3,
            "public_services": 2,
            "budget": -5,
        },
        against_effects={
            "public_services": 5,
            "urban_satisfaction": 4,
            "income_equality": -1,
            "budget": -5,
        },
    ),
    _topic(
        "renewable-energy",
        "Yenilenebilir enerji",
        "Yeni enerji yatırımlarının yarısı yenilenebilir kaynaklara ayrılmalıdır.",
        "Yenilenebilir enerji dışa bağımlılığı azaltır.",
        "Kota yerine maliyet ve arz güvenliği esas alınmalıdır.",
        limits={
            "public_welfare": 8,
            "business_satisfaction": 8,
            "budget": 8,
            "public_services": 8,
            "rural_satisfaction": 8,
        },
        affected=("consumers", "future_generations", "public_budget"),
        # Public services stand for a reliable power supply here. The quota brings land rents
        # and jobs to villages and steadier prices, for state guarantees and less flexibility;
        # without it, energy stays cheap and secure but imported.
        for_effects={
            "rural_satisfaction": 3,
            "public_welfare": 3,
            "budget": -4,
            "business_satisfaction": -2,
            "public_services": -2,
        },
        against_effects={
            "business_satisfaction": 3,
            "public_services": 2,
            "budget": -1,
            "public_welfare": -2,
        },
    ),
    _topic(
        "remote-work",
        "Uzaktan çalışma",
        "Kamuda haftada iki gün uzaktan çalışma hakkı tanınmalıdır.",
        "Uzaktan çalışma verimliliği ve şehir trafiğini iyileştirir.",
        "Kamu hizmetinin yüz yüze sunulması önceliklidir.",
        limits={
            "public_services": 10,
            "urban_satisfaction": 10,
            "public_welfare": 8,
            "budget": 6,
            "social_peace": 6,
        },
        affected=("public_servants", "city_residents", "families"),
        # Less traffic and lower office costs; civil servants are harder to reach, and other
        # workers resent the privilege. Without it, the traffic keeps growing.
        for_effects={
            "urban_satisfaction": 4,
            "public_welfare": 2,
            "budget": 2,
            "public_services": -2,
            "social_peace": -1,
        },
        against_effects={"public_services": 1, "urban_satisfaction": -2},
    ),
    _topic(
        "school-meals",
        "Okul yemeği",
        "İlkokullarda tüm öğrencilere ücretsiz öğle yemeği verilmelidir.",
        "Ücretsiz yemek beslenmeyi ve okula devamı artırır.",
        "Destek yalnızca ihtiyacı olan ailelere yöneltilmelidir.",
        limits={
            "income_equality": 10,
            "budget": 10,
            "public_services": 8,
            "rural_satisfaction": 6,
            "urban_satisfaction": 6,
        },
        affected=("children", "families", "low_income", "public_budget"),
        # A meal for every pupil costs the most; targeted support reaches the poorest for less.
        for_effects={
            "income_equality": 5,
            "public_services": 4,
            "rural_satisfaction": 2,
            "urban_satisfaction": 2,
            "budget": -8,
        },
        against_effects={
            "income_equality": 3,
            "public_services": 2,
            "rural_satisfaction": 1,
            "budget": -3,
        },
    ),
    _topic(
        "urban-green",
        "Kentsel yeşil alan",
        "Belediyeler imar planlarında kişi başına asgari yeşil alanı iki katına çıkarmalıdır.",
        "Yeşil alan halk sağlığını ve yaşam kalitesini artırır.",
        "Konut arzı ve arsa maliyetleri öncelikli tutulmalıdır.",
        limits={
            "urban_satisfaction": 10,
            "public_welfare": 8,
            "income_equality": 8,
            "public_services": 8,
            "budget": 6,
        },
        affected=("city_residents", "homeowners", "municipalities", "future_generations"),
        # Parks and gathering places for earthquakes, paid for with expropriations and dearer
        # housing; putting housing first keeps rents down while the city stays grey.
        for_effects={
            "urban_satisfaction": 5,
            "public_services": 3,
            "public_welfare": -3,
            "income_equality": -2,
            "budget": -4,
        },
        against_effects={
            "public_welfare": 2,
            "income_equality": 1,
            "urban_satisfaction": -2,
        },
    ),
    _topic(
        "single-use-plastics",
        "Tek kullanımlık plastik",
        "Poşet, pipet, tabak ve çatal-bıçak gibi tek kullanımlık plastik ürünler yasaklanmalıdır.",
        "Yasak, doğaya ve denizlere karışan plastik atığı kaynağında durdurur.",
        "Ücretlendirme, depozito ve geri dönüşümle kademeli azaltım sürdürülmelidir.",
        limits={
            "business_satisfaction": 10,
            "public_welfare": 8,
            "urban_satisfaction": 8,
            "rural_satisfaction": 8,
            "freedoms": 6,
        },
        affected=("consumers", "small_businesses", "future_generations"),
        # No metric measures nature: cleaner towns and countryside stand for it. The ban costs
        # businesses and consumers and removes a choice; fees and deposits cost them a little.
        for_effects={
            "urban_satisfaction": 4,
            "rural_satisfaction": 4,
            "business_satisfaction": -6,
            "public_welfare": -2,
            "freedoms": -2,
        },
        against_effects={
            "urban_satisfaction": 2,
            "rural_satisfaction": 1,
            "business_satisfaction": 1,
            "public_welfare": -1,
        },
    ),
    _topic(
        "workplace-childcare",
        "İşyeri kreşi",
        "Elliden fazla çalışanı olan her işyeri kreş açmak ya da kreş hizmeti satın almakla "
        "yükümlü olmalıdır.",
        "İşyeri kreşi kadınların çalışma hayatında kalmasını kolaylaştırır.",
        "Kreş işverene yük olmamalı; kamu kreşleri ve kreş desteği yaygınlaştırılmalıdır.",
        limits={
            "business_satisfaction": 10,
            "income_equality": 10,
            "public_welfare": 8,
            "public_services": 6,
            "budget": 6,
        },
        affected=("women_workers", "children", "employers", "public_budget"),
        # Mothers stay at work either way; the employer or the state pays for the places.
        for_effects={
            "income_equality": 5,
            "public_welfare": 4,
            "public_services": 2,
            "business_satisfaction": -6,
        },
        against_effects={
            "public_services": 4,
            "income_equality": 3,
            "public_welfare": 2,
            "business_satisfaction": 1,
            "budget": -5,
        },
    ),
    _topic(
        "street-cameras",
        "Güvenlik kamerası",
        "Büyükşehirlerde her caddeye ve ana sokağa güvenlik kamerası yerleştirilmelidir.",
        "Yaygın kamera ağı suçu caydırır ve faillerin bulunmasını hızlandırır.",
        "Her yeri izlemek mahremiyeti zedeler ve suçu tek başına azaltmaz; mevcut kameralara "
        "kayıt ve erişim sınırı getirilmeli, kaynak önleyici hizmetlere ayrılmalıdır.",
        limits={
            "public_security": 10,
            "freedoms": 10,
            "budget": 8,
            "urban_satisfaction": 6,
            "social_peace": 6,
        },
        affected=("city_residents", "small_businesses", "public_budget"),
        # Cameras everywhere catch offenders and watch everyone. Prevention works more slowly,
        # and limits on the cameras there are today protect privacy.
        for_effects={
            "public_security": 6,
            "urban_satisfaction": 2,
            "freedoms": -6,
            "budget": -5,
        },
        against_effects={
            "public_security": 2,
            "social_peace": 2,
            "freedoms": 2,
            "urban_satisfaction": 1,
            "budget": -4,
        },
    ),
    _topic(
        "exam-support",
        "Sınav desteği",
        "LGS ve YKS'ye hazırlanan öğrencilere devletin verdiği ücretsiz test kitabı ve kurs "
        "desteği artırılmalıdır.",
        "Test kitapları ve kurslar çok pahalı; devletin mevcut desteği yetersiz kaldıkça fırsat "
        "eşitsizliği büyür.",
        "Devlet kaynak ve kursları zaten ücretsiz sağlıyor; bütçe sınav yarışına değil okul "
        "eğitimine ayrılmalıdır.",
        limits={
            "income_equality": 10,
            "budget": 10,
            "public_services": 8,
            "rural_satisfaction": 6,
            "social_peace": 6,
        },
        affected=("students", "families", "low_income", "public_budget"),
        # Free books and courses widen the public education service for those who cannot pay;
        # schools are the slower, broader way, partly paid from the exam support.
        for_effects={
            "income_equality": 5,
            "rural_satisfaction": 3,
            "public_services": 2,
            "social_peace": 1,
            "budget": -5,
        },
        against_effects={
            "public_services": 4,
            "income_equality": 2,
            "rural_satisfaction": 2,
            "budget": -3,
        },
    ),
    _topic(
        "food-donation",
        "Gıda bağışı",
        "Büyük marketler satamadıkları ama tüketilebilir durumdaki gıdaları gıda bankalarına "
        "bağışlamak zorunda olmalıdır.",
        "Zorunlu bağış israfı azaltır ve gıdayı ihtiyaç sahiplerine ulaştırır.",
        "Bağış gönüllü ve vergi teşvikli kalmalı; israfla mücadele hanelerden başlamalıdır.",
        limits={
            "business_satisfaction": 10,
            "income_equality": 10,
            "social_peace": 8,
            "public_welfare": 6,
            "budget": 6,
        },
        affected=("low_income", "businesses", "consumers", "public_budget"),
        # Food reaches those in need, and the chains carry the logistics. Tax incentives cost
        # the state and bring some food; households waste less.
        for_effects={
            "income_equality": 4,
            "public_welfare": 2,
            "social_peace": 2,
            "business_satisfaction": -4,
        },
        against_effects={
            "business_satisfaction": 2,
            "income_equality": 1,
            "public_welfare": 1,
            "budget": -2,
        },
    ),
    _topic(
        "intern-pay",
        "Stajyer ücreti",
        "Zorunlu staj yapan üniversite öğrencilerine asgari ücretin en az yarısı kadar ücret "
        "ödenmelidir.",
        "Stajyer ucuz iş gücü olarak kullanılmamalı, emeğinin karşılığını almalıdır.",
        "Ücret yükü staj yerlerini azaltır; staj bir eğitim süreci olarak kalmalıdır.",
        limits={
            "business_satisfaction": 10,
            "income_equality": 10,
            "public_welfare": 8,
            "social_peace": 6,
            "budget": 6,
        },
        affected=("students", "employers", "public_budget"),
        # Paid interns, employers who pay; public bodies pay their own interns. Unpaid
        # internships keep shutting out students who cannot afford them.
        for_effects={
            "income_equality": 4,
            "public_welfare": 3,
            "social_peace": 2,
            "business_satisfaction": -6,
            "budget": -1,
        },
        against_effects={"business_satisfaction": 2, "income_equality": -1},
    ),
    _topic(
        "school-canteens",
        "Okul kantini",
        "Okul kantinlerinde yalnızca sağlıklı ürünler satılmalı ve fiyatlar devletin belirlediği "
        "tavanı aşmamalıdır.",
        "Sağlıklı ürün zorunluluğu ve fiyat tavanı her öğrencinin uygun fiyata sağlıklı "
        "beslenmesini sağlar.",
        "Ürün ve fiyat kısıtlaması kantin esnafını zorlar, öğrenciler okul dışından alır; "
        "denetim ve beslenme eğitimi yeterlidir.",
        limits={
            "business_satisfaction": 10,
            "public_services": 10,
            "freedoms": 10,
            "income_equality": 10,
        },
        affected=("children", "families", "small_businesses"),
        # Healthier, cheaper food at school (health counts as a public service), for the
        # canteens' margins and the pupils' choice. Inspection and lessons help a little, and
        # prices stay what they are.
        for_effects={
            "public_services": 4,
            "income_equality": 3,
            "freedoms": -3,
            "business_satisfaction": -6,
        },
        against_effects={
            "public_services": 2,
            "business_satisfaction": 2,
            "income_equality": -1,
        },
    ),
    _topic(
        "daylight-saving",
        "Yaz saati",
        "Türkiye kalıcı yaz saatinden vazgeçip yeniden yaz-kış saati uygulamasına dönmelidir.",
        "Kışın karanlık sabahlar öğrencilerin ve çalışanların güvenliğini ve sağlığını etkiler.",
        "Tek saat uygulaması enerji tasarrufu sağlar ve yılda iki kez saat değiştirmeyi önler.",
        limits={
            "public_security": 10,
            "public_welfare": 10,
            "rural_satisfaction": 10,
            "urban_satisfaction": 10,
        },
        affected=("students", "workers", "consumers"),
        # Light winter mornings, most of all in villages, for darker evenings and two clock
        # changes a year. Keeping the single time changes nothing.
        for_effects={
            "public_security": 3,
            "rural_satisfaction": 3,
            "urban_satisfaction": 1,
            "public_welfare": -2,
        },
        against_effects={},
    ),
    _topic(
        "earthquake-insurance",
        "Deprem sigortası",
        "Zorunlu deprem sigortası olmayan konutlarda elektrik, su ve tapu işlemleri "
        "yapılmamalıdır.",
        "Sigortayı işlemlere bağlamak kapsamı genişletir ve deprem sonrası yükü devletten alır.",
        "Bu şart dar gelirlileri ve köylüleri cezalandırır; öncelik binaları güçlendirmektir.",
        limits={
            "public_security": 10,
            "rural_satisfaction": 10,
            "budget": 8,
            "income_equality": 6,
            "freedoms": 6,
        },
        affected=("homeowners", "rural_residents", "public_budget"),
        # Insurance pays for rebuilding, so the state pays less, but it saves no life; the
        # condition hits villages and the poor. Strengthening saves lives at the state's cost.
        for_effects={
            "budget": 5,
            "public_security": 1,
            "rural_satisfaction": -4,
            "income_equality": -2,
            "freedoms": -3,
        },
        against_effects={
            "public_security": 5,
            "rural_satisfaction": 1,
            "income_equality": 1,
            "budget": -5,
        },
    ),
    _topic(
        "city-restaurants",
        "Kent lokantası",
        "Büyükşehir belediyeleri her ilçede uygun fiyatlı yemek sunan bir kent lokantası açmakla "
        "yükümlü olmalıdır.",
        "Kent lokantası dar gelirlilere ucuz ve sağlıklı yemek sağlar, fiyatları da dengeler.",
        "Belediye, maliyetini bütçeden karşılayarak esnafla haksız rekabete girer; destek "
        "ihtiyaç sahiplerine doğrudan verilmelidir.",
        limits={
            "income_equality": 10,
            "budget": 10,
            "business_satisfaction": 8,
            "urban_satisfaction": 6,
            "public_services": 6,
        },
        affected=("low_income", "small_businesses", "municipalities", "public_budget"),
        # Cheap meals in every district, paid by the city and felt by nearby eateries; direct
        # support costs less and is spent in local shops.
        for_effects={
            "income_equality": 5,
            "urban_satisfaction": 3,
            "public_services": 2,
            "budget": -5,
            "business_satisfaction": -3,
        },
        against_effects={
            "income_equality": 4,
            "urban_satisfaction": 1,
            "business_satisfaction": 2,
            "budget": -4,
        },
    ),
)

TOPICS: dict[str, TopicConfig] = {config.topic.id: config for config in CATALOG}


def game_config() -> GameConfig:
    """The limits for new games. Read at call time, so it follows the current catalog."""
    return GameConfig(
        min_sessions=MIN_SESSIONS,
        max_sessions=min(SESSION_LIMIT, len(TOPICS)),
        rounds_per_session=ROUNDS_PER_SESSION,
        max_turn_length=MAX_TURN_LENGTH,
        catalog_version=CATALOG_VERSION,
    )


_rng = random.Random()


def pick_topics(
    count: int, played: Mapping[str, int] | None = None, *, rng: random.Random | None = None
) -> list[str]:
    """`count` different topic ids in random order, one per session: the topics the player has
    played least (`played` counts sessions per topic), so that every topic comes before any
    topic comes again."""
    rng = rng or _rng
    played = played or {}
    # Sorted first, so that a seeded generator always gives the same topics; shuffled, so that
    # topics played equally often come in random order (sort is stable).
    topic_ids = sorted(TOPICS)
    rng.shuffle(topic_ids)
    topic_ids.sort(key=lambda topic_id: played.get(topic_id, 0))
    picked = topic_ids[:count]
    rng.shuffle(picked)
    return picked


def validate_catalog(
    catalog: Iterable[TopicConfig], metrics: Iterable[MetricDefinition]
) -> list[str]:
    """Every problem that makes the catalog unusable; empty when it is valid."""
    catalog, metrics = tuple(catalog), tuple(metrics)
    problems: list[str] = []
    metric_ids = [metric.id for metric in metrics]

    if len(set(metric_ids)) != len(metric_ids):
        problems.append("Metric ids repeat")
    for metric in metrics:
        if not metric.min <= metric.initial <= metric.max:
            problems.append(f"Metric {metric.id!r}: initial value is outside its bounds")

    topic_ids = [config.topic.id for config in catalog]
    if len(set(topic_ids)) < MIN_TOPICS:
        problems.append(f"The catalog has {len(set(topic_ids))} topics; {MIN_TOPICS} are needed")
    if len(set(topic_ids)) != len(topic_ids):
        problems.append("Topic ids repeat")

    for config in catalog:
        topic, where = config.topic, f"Topic {config.topic.id!r}"
        if not topic.title.strip() or not topic.motion.strip():
            problems.append(f"{where}: title or motion is empty")
        if not topic.positions.for_.strip() or not topic.positions.against.strip():
            problems.append(f"{where}: a position is empty")
        if not config.max_delta:
            problems.append(f"{where}: max_delta names no metric")
        if unknown := sorted(set(config.max_delta) - set(metric_ids)):
            problems.append(f"{where}: max_delta names unknown metrics {unknown}")
        if any(not 0 < limit <= MAX_LIMIT for limit in config.max_delta.values()):
            problems.append(f"{where}: every max_delta must be positive and at most {MAX_LIMIT}")
        if sum(config.max_delta.values()) != TOPIC_STAKE:
            problems.append(f"{where}: max_delta must add up to {TOPIC_STAKE}")
        if not set(config.neutral_deltas) <= set(config.max_delta):
            problems.append(f"{where}: neutral_deltas names a metric that is not in max_delta")
        elif any(
            abs(delta) > config.max_delta.get(metric_id, 0)
            for metric_id, delta in config.neutral_deltas.items()
        ):
            problems.append(f"{where}: every neutral delta must be within max_delta")
        if set(config.effects) != {"for", "against"}:
            problems.append(f"{where}: effects must name the sides 'for' and 'against'")
        for side, effects in config.effects.items():
            if not set(effects) <= set(config.max_delta):
                problems.append(f"{where}: {side} effects name a metric that is not in max_delta")
            elif any(abs(value) > config.max_delta[m] for m, value in effects.items()):
                problems.append(f"{where}: every {side} effect must be within max_delta")
        category_ids = [category.id for category in config.categories]
        if not category_ids:
            problems.append(f"{where}: no outcome categories")
        if len(set(category_ids)) != len(category_ids):
            problems.append(f"{where}: category ids repeat")
        for category in config.categories:
            if not category.choices or len(set(category.choices)) != len(category.choices):
                problems.append(f"{where}: category {category.id!r} needs distinct choices")
            if OTHER_CHOICE in category.choices:
                problems.append(f"{where}: choice {OTHER_CHOICE!r} is reserved for the judge")
        if config.unknown_claim_rule not in get_args(UnknownClaimRule):
            problems.append(f"{where}: unknown_claim_rule {config.unknown_claim_rule!r}")
    return problems


def country_value(value: float) -> float:
    """What one country metric counts in the final score: above the balance point each point
    counts ABOVE_WEIGHT, below it BELOW_WEIGHT (ADR 0023)."""
    gap = value - BALANCE_POINT
    return BALANCE_POINT + gap * (ABOVE_WEIGHT if gap >= 0 else BELOW_WEIGHT)


def final_score(values: dict[str, float]) -> float:
    """The final debate performance weighs PERFORMANCE_WEIGHT and the country the rest: the mean
    of country_value over the final country metrics (ADRs 0015, 0023). Between 0 and 100."""
    country = sum(country_value(values[metric.id]) for metric in METRICS) / len(METRICS)
    performance = values[DEBATE_PERFORMANCE.id]
    score = (1 - PERFORMANCE_WEIGHT) * country + PERFORMANCE_WEIGHT * performance
    return round(min(100.0, max(0.0, score)), 1)


# A broken catalog stops the app at startup instead of failing during a game.
_problems = validate_catalog(CATALOG, METRICS)
if _problems:
    raise RuntimeError("Invalid topic catalog: " + "; ".join(_problems))
