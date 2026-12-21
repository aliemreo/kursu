"""Page views and button clicks for the admin page (WBS-6.2, ADR 0026).

The client sends what was opened and clicked in batches; the server keeps one count per name
and day. Nothing about who sent it is stored. Only the names in schemas.UI_PAGES and
schemas.UI_CLICKS are counted, and an address may send ui_events_per_minute batches a minute;
anything else is dropped without an error, since the page has nothing to do about it.
"""

from collections import Counter

from fastapi import APIRouter, Request, Response, status
from sqlalchemy.dialects import postgresql, sqlite

from app import monitoring
from app.api.deps import DbSession
from app.config import settings
from app.models import UiEventCount
from app.research.answer import RateLimiter
from app.schemas import UI_CLICKS, UI_PAGES, UiEventBatch

router = APIRouter(tags=["monitoring"])

KNOWN = {"page": frozenset(UI_PAGES), "click": frozenset(UI_CLICKS)}
limiter = RateLimiter(lambda: settings.ui_events_per_minute)


def _address(request: Request) -> str:
    # Behind the frontend's Nginx every request comes from it; it passes the client's address.
    return request.headers.get("x-real-ip") or (request.client.host if request.client else "")


@router.post("/events", status_code=status.HTTP_204_NO_CONTENT, response_class=Response)
def count_events(batch: UiEventBatch, request: Request, db: DbSession) -> Response:
    """Public: adds the batch to today's counts."""
    counts = Counter((e.kind, e.name) for e in batch.events if e.name in KNOWN[e.kind])
    if not counts or limiter.acquire(_address(request)) is not None:
        return Response(status_code=status.HTTP_204_NO_CONTENT)
    day = monitoring.today_in_turkey()
    insert = postgresql.insert if db.get_bind().dialect.name == "postgresql" else sqlite.insert
    statement = insert(UiEventCount).values(
        [{"day": day, "kind": kind, "name": name, "count": n} for (kind, name), n in counts.items()]
    )
    statement = statement.on_conflict_do_update(
        index_elements=["day", "kind", "name"],
        set_={"count": UiEventCount.count + statement.excluded["count"]},
    )
    db.execute(statement)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
