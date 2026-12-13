"""Study room search over the curated excerpts (ADR 0006), for development, CI and staging.

Deterministic: an excerpt matches when it shares content words with the search (see
app.research.text); the catalog topic's title and motion count as well, so a game topic's
suggested searches always find its excerpts. Speakers appear by role only, as in the game.
"""

from app.content import TOPICS
from app.research import SearchQuery, SpeechNotFound
from app.research.schemas import Paragraph, ResearchHit, ResearchSpeech
from app.research.text import overlap, stems
from app.research.topics import GAME_PRESETS
from app.speeches import SPEECHES, Speech


def speech_id_of(paragraph_id: str) -> str:
    """tbmm-2022-10-05sit01spe0168par0863 -> tbmm-2022-10-05sit01spe0168"""
    return paragraph_id.split("par", 1)[0]


def _hit(speech: Speech) -> ResearchHit:
    return ResearchHit(
        speech_id=speech_id_of(speech.speech_id),
        passage_id=speech.speech_id,
        date=speech.date,
        speaker=speech.speaker_role,
        speaker_name=None,
        party=None,
        side=speech.bloc,
        topic=GAME_PRESETS[speech.topic_id].research_topic,
        excerpt=speech.excerpt,
        passage=speech.excerpt,
        para_ids=[speech.speech_id],
    )


class MockResearch:
    def search(self, query: SearchQuery) -> list[ResearchHit]:
        wanted = stems(query.text)
        if not wanted:
            return []
        scored: list[tuple[float, int, Speech]] = []
        for n, speech in enumerate(SPEECHES):
            if query.topic and GAME_PRESETS[speech.topic_id].research_topic != query.topic:
                continue
            if query.date_from and speech.date < query.date_from:
                continue
            if query.date_to and speech.date > query.date_to:
                continue
            topic = TOPICS[speech.topic_id].topic
            score = overlap(wanted, speech.excerpt) + 0.5 * overlap(
                wanted, f"{topic.title} {topic.motion}"
            )
            if score > 0:
                scored.append((score, n, speech))
        scored.sort(key=lambda item: (-item[0], item[1]))
        hits = []
        for side in query.sides:
            hits += [_hit(s) for _, _, s in scored if s.bloc == side][: query.k]
        return hits

    def speech(self, speech_id: str) -> ResearchSpeech:
        parts = [s for s in SPEECHES if speech_id_of(s.speech_id) == speech_id]
        if not parts:
            raise SpeechNotFound(speech_id)
        first = parts[0]
        return ResearchSpeech(
            speech_id=speech_id,
            date=first.date,
            speaker=first.speaker_role,
            speaker_name=None,
            party=None,
            side=first.bloc,
            topic=GAME_PRESETS[first.topic_id].research_topic,
            paragraphs=[Paragraph(id=s.speech_id, text=s.excerpt) for s in parts],
        )

