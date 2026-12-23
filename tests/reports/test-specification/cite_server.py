"""The backend with an opponent that cites a curated ParlaMint-TR speech (BB-42).

usage, in backend/ with its virtual environment: python cite_server.py PORT
"""

import sys

import uvicorn

from app import ai
from app.ai import MockOpponent, OpponentReply
from app.schemas import Citation
from app.speeches import SPEECHES


class CitingOpponent(MockOpponent):
    def text(self, request):
        s = next(s for s in SPEECHES if s.topic_id == request.topic.id and s.side == request.side)
        return OpponentReply(
            super().text(request).text,
            [
                Citation(
                    speech_id=s.speech_id, speaker=s.speaker_role, date=s.date, excerpt=s.excerpt
                )
            ],
        )


ai.get_opponent = CitingOpponent
uvicorn.run("app.main:app", host="127.0.0.1", port=int(sys.argv[1]))
