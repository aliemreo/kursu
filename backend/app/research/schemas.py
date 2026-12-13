"""Study room request and response models (contracts/openapi.yaml, `/research`, ADR 0012)."""

import datetime as dt
from typing import Literal

from pydantic import BaseModel, Field

from app.schemas import Citation, Side

ParliamentSide = Literal["government", "opposition", "other"]
SpeakerRole = Literal["Milletvekili", "Bakan"]
ResearchTopic = Literal[
    "agriculture",
    "civil_rights",
    "culture",
    "defense",
    "domestic_commerce",
    "education",
    "energy",
    "environment",
    "foreign_trade",
    "government_operations",
    "health",
    "housing",
    "immigration",
    "international_affairs",
    "labor",
    "law_and_crime",
    "macroeconomics",
    "public_lands",
    "social_welfare",
    "technology",
    "transportation",
]


class ResearchHit(Citation):
    passage_id: str
    date: dt.date
    speaker: SpeakerRole
    speaker_name: str | None
    party: str | None
    side: ParliamentSide
    topic: ResearchTopic | None
    passage: str
    para_ids: list[str]


class ResearchResults(BaseModel):
    query: str
    results: list[ResearchHit]


class Paragraph(BaseModel):
    id: str
    text: str


class ResearchSpeech(BaseModel):
    speech_id: str
    date: dt.date
    speaker: SpeakerRole
    speaker_name: str | None
    party: str | None
    side: ParliamentSide
    topic: ResearchTopic | None
    paragraphs: list[Paragraph]


class CuratedExcerpt(Citation):
    position: Side


class Source(BaseModel):
    name: str
    licence: str
    url: str


class Coverage(BaseModel):
    date_from: dt.date
    date_to: dt.date


class TopicLabel(BaseModel):
    id: ResearchTopic
    label: str


class GameTopicResearch(BaseModel):
    topic_id: str
    title: str
    research_topic: ResearchTopic
    queries: list[str] = Field(min_length=1)
    excerpts: list[CuratedExcerpt]


class ResearchOverview(BaseModel):
    source: Source
    coverage: Coverage
    topics: list[TopicLabel]
    game_topics: list[GameTopicResearch]
    examples: list[str]


# ---------------------------------------------------------------- answers (ADR 0013)
AnswerProblem = Literal["no_source", "invalid_source", "unverified_quote", "one_side"]


class AnswerRequest(BaseModel):
    q: str = Field(min_length=3, max_length=300)
    topic: ResearchTopic | None = None
    side: ParliamentSide | None = None
    date_from: dt.date | None = None
    date_to: dt.date | None = None


class AnswerSentence(BaseModel):
    text: str
    sources: list[int]
    problems: list[AnswerProblem] = []


class ResearchAnswer(BaseModel):
    query: str
    status: Literal["answered", "refused"]
    sentences: list[AnswerSentence]
    sources: list[ResearchHit]
    problems: list[AnswerProblem]
    model: str
