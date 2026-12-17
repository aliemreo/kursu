"""Migrations run on a throwaway SQLite file, never on DATABASE_URL, so CI needs no database."""

import json
import uuid
from pathlib import Path
from typing import get_args

import pytest
from alembic import command
from alembic.autogenerate import compare_metadata
from alembic.config import Config
from alembic.migration import MigrationContext
from alembic.script import ScriptDirectory
from sqlalchemy import Uuid, bindparam, create_engine, inspect, text
from sqlalchemy.exc import IntegrityError

import app.models  # noqa: F401  (registers the models on Base.metadata)
from app.config import BACKEND_DIR
from app.db import Base
from app.models import DebateSession
from app.schemas import SessionStatus


@pytest.fixture
def alembic_config(tmp_path: Path) -> Config:
    config = Config()
    config.set_main_option("script_location", str(BACKEND_DIR / "migrations"))
    config.set_main_option("sqlalchemy.url", f"sqlite:///{tmp_path / 'migrations.db'}")
    return config


def table_names(config: Config) -> set[str]:
    engine = create_engine(config.get_main_option("sqlalchemy.url"))
    try:
        return set(inspect(engine).get_table_names())
    finally:
        engine.dispose()


def test_migrations_have_a_single_head(alembic_config: Config) -> None:
    """Two branches that each add a migration must be merged before both reach main."""
    heads = ScriptDirectory.from_config(alembic_config).get_heads()

    assert len(heads) == 1, f"Multiple migration heads: {heads}"


def test_migrations_create_exactly_the_models(alembic_config: Config) -> None:
    """Fails when a model changes without a migration, or a migration without the model."""
    command.upgrade(alembic_config, "head")

    engine = create_engine(alembic_config.get_main_option("sqlalchemy.url"))
    try:
        with engine.connect() as connection:
            context = MigrationContext.configure(connection, opts={"compare_type": True})
            differences = compare_metadata(context, Base.metadata)
    finally:
        engine.dispose()

    assert differences == []


def test_migrations_downgrade_and_upgrade_again(alembic_config: Config) -> None:
    command.upgrade(alembic_config, "head")
    command.downgrade(alembic_config, "base")

    assert table_names(alembic_config) == {"alembic_version"}

    command.upgrade(alembic_config, "head")

    assert set(Base.metadata.tables) <= table_names(alembic_config)


def test_username_migration_names_existing_users(alembic_config: Config) -> None:
    """0003 makes username required, so accounts created before it get a placeholder."""
    command.upgrade(alembic_config, "0002")
    engine = create_engine(alembic_config.get_main_option("sqlalchemy.url"))
    insert = text(
        "INSERT INTO users (id, email, password_hash, created_at) "
        "VALUES (:id, :email, 'hash', :created_at)"
    ).bindparams(bindparam("id", type_=Uuid()))
    # Inserted out of order: names follow the creation date.
    existing = [("b@example.com", "2026-10-02"), ("a@example.com", "2026-10-01")]
    try:
        with engine.begin() as connection:
            for email, created_at in existing:
                connection.execute(
                    insert, {"id": uuid.uuid4(), "email": email, "created_at": created_at}
                )

        command.upgrade(alembic_config, "head")

        with engine.connect() as connection:
            rows = connection.execute(text("SELECT email, username FROM users ORDER BY email"))
            assert rows.all() == [("a@example.com", "player1"), ("b@example.com", "player2")]
    finally:
        engine.dispose()


def test_token_version_migration_starts_existing_users_at_zero(alembic_config: Config) -> None:
    """0004 makes token_version required, so accounts created before it need a value."""
    command.upgrade(alembic_config, "0003")
    engine = create_engine(alembic_config.get_main_option("sqlalchemy.url"))
    insert = text(
        "INSERT INTO users (id, email, username, password_hash, created_at) "
        "VALUES (:id, 'a@example.com', 'a', 'hash', '2026-10-01')"
    ).bindparams(bindparam("id", type_=Uuid()))
    try:
        with engine.begin() as connection:
            connection.execute(insert, {"id": uuid.uuid4()})

        command.upgrade(alembic_config, "head")

        with engine.connect() as connection:
            assert connection.execute(text("SELECT token_version FROM users")).all() == [(0,)]
    finally:
        engine.dispose()


def test_email_verification_migration_keeps_existing_users_able_to_log_in(
    alembic_config: Config,
) -> None:
    """0008: accounts created before email verification count as verified since then."""
    command.upgrade(alembic_config, "0007")
    engine = create_engine(alembic_config.get_main_option("sqlalchemy.url"))
    insert = text(
        "INSERT INTO users (id, email, username, password_hash, created_at) "
        "VALUES (:id, 'a@example.com', 'a', 'hash', '2026-10-01 10:00:00')"
    ).bindparams(bindparam("id", type_=Uuid()))
    try:
        with engine.begin() as connection:
            connection.execute(insert, {"id": uuid.uuid4()})

        command.upgrade(alembic_config, "head")

        with engine.connect() as connection:
            row = connection.execute(
                text("SELECT email_verified_at, verification_sent_at FROM users")
            ).one()
            assert str(row[0]).startswith("2026-10-01 10:00:00")
            assert row[1] is None

        command.downgrade(alembic_config, "0007")

        assert "email_verified_at" not in {
            column["name"] for column in inspect(engine).get_columns("users")
        }
    finally:
        engine.dispose()


UUID_COLUMNS = {"id", "owner_id", "game_id", "session_id", "client_turn_id"}


def insert(connection, table: str, **values) -> None:
    columns = ", ".join(values)
    params = ", ".join(f":{name}" for name in values)
    statement = text(f"INSERT INTO {table} ({columns}) VALUES ({params})").bindparams(
        *(bindparam(name, type_=Uuid()) for name in values if name in UUID_COLUMNS)
    )
    connection.execute(statement, values)


def test_game_setup_migration_prepares_existing_games(alembic_config: Config) -> None:
    """0005 gives v0.2 games a catalog version, topic snapshots and v0.3 session statuses."""
    command.upgrade(alembic_config, "0004")
    engine = create_engine(alembic_config.get_main_option("sqlalchemy.url"))
    user_id, game_id = uuid.uuid4(), uuid.uuid4()
    try:
        with engine.begin() as connection:
            insert(
                connection,
                "users",
                id=user_id,
                email="a@example.com",
                username="a",
                password_hash="hash",
            )
            insert(
                connection,
                "games",
                id=game_id,
                owner_id=user_id,
                status="active",
                current_session=1,
                metrics="{}",
            )
            for no, topic_id, status in (
                (1, "public-transport", "in_progress"),
                (2, "retired-topic", "pending"),
            ):
                insert(
                    connection,
                    "debate_sessions",
                    id=uuid.uuid4(),
                    game_id=game_id,
                    session_no=no,
                    topic_id=topic_id,
                    player_side="for",
                    status=status,
                    max_rounds=3,
                )

        command.upgrade(alembic_config, "0008")

        with engine.connect() as connection:
            assert connection.execute(text("SELECT catalog_version FROM games")).all() == [
                ("0.1-placeholder",)
            ]
            rows = connection.execute(
                text("SELECT status, topic FROM debate_sessions ORDER BY session_no")
            ).all()
    finally:
        engine.dispose()

    (first_status, first_topic), (second_status, second_topic) = rows
    assert (first_status, second_status) == ("awaiting_player", "pending")
    assert json.loads(first_topic)["title"] == "Toplu taşıma"
    assert json.loads(first_topic)["positions"].keys() == {"for", "against"}
    assert json.loads(second_topic)["id"] == "retired-topic"


def test_game_setup_migration_downgrades_sessions_without_a_side(alembic_config: Config) -> None:
    command.upgrade(alembic_config, "head")
    engine = create_engine(alembic_config.get_main_option("sqlalchemy.url"))
    user_id, game_id = uuid.uuid4(), uuid.uuid4()
    try:
        with engine.begin() as connection:
            insert(
                connection,
                "users",
                id=user_id,
                email="a@example.com",
                username="a",
                password_hash="hash",
            )
            insert(
                connection,
                "games",
                id=game_id,
                owner_id=user_id,
                status="active",
                current_session=1,
                metrics="{}",
                catalog_version="0.1-placeholder",
            )
            insert(
                connection,
                "debate_sessions",
                id=uuid.uuid4(),
                game_id=game_id,
                session_no=1,
                topic_id="public-transport",
                topic="{}",
                status="choosing_side",
                max_rounds=3,
            )

        command.downgrade(alembic_config, "0004")

        with engine.connect() as connection:
            rows = connection.execute(text("SELECT player_side, status FROM debate_sessions"))
            assert rows.all() == [("for", "in_progress")]
    finally:
        engine.dispose()


def test_every_session_status_fits_its_column() -> None:
    """SQLite ignores VARCHAR lengths, so only this test catches a status PostgreSQL rejects."""
    length = DebateSession.__table__.c.status.type.length

    assert max(len(status) for status in get_args(SessionStatus)) <= length


def test_client_turn_ids_are_unique_per_session(alembic_config: Config) -> None:
    """0006: a resent player turn cannot be stored twice, even by concurrent requests."""
    command.upgrade(alembic_config, "head")
    engine = create_engine(alembic_config.get_main_option("sqlalchemy.url"))
    user_id, game_id, session_id = uuid.uuid4(), uuid.uuid4(), uuid.uuid4()
    client_turn_id = uuid.uuid4()
    try:
        with engine.begin() as connection:
            insert(
                connection,
                "users",
                id=user_id,
                email="a@example.com",
                username="a",
                password_hash="hash",
            )
            insert(
                connection,
                "games",
                id=game_id,
                owner_id=user_id,
                status="active",
                current_session=1,
                metrics="{}",
                catalog_version="0.1-placeholder",
            )
            insert(
                connection,
                "debate_sessions",
                id=session_id,
                game_id=game_id,
                session_no=1,
                topic_id="public-transport",
                topic="{}",
                player_side="for",
                status="awaiting_player",
                max_rounds=3,
            )
            for seq in (0, 1):  # opponent turns have no client id; nulls never collide
                insert(
                    connection,
                    "turns",
                    id=uuid.uuid4(),
                    session_id=session_id,
                    seq=seq,
                    speaker="opponent",
                    text="x",
                    citations="[]",
                )
            insert(
                connection,
                "turns",
                id=uuid.uuid4(),
                session_id=session_id,
                seq=2,
                speaker="player",
                text="x",
                citations="[]",
                client_turn_id=client_turn_id,
            )

        with pytest.raises(IntegrityError), engine.begin() as connection:
            insert(
                connection,
                "turns",
                id=uuid.uuid4(),
                session_id=session_id,
                seq=3,
                speaker="player",
                text="x",
                citations="[]",
                client_turn_id=client_turn_id,
            )

        command.downgrade(alembic_config, "0005")
        with engine.connect() as connection:
            columns = {c["name"] for c in inspect(connection).get_columns("turns")}
        assert "client_turn_id" not in columns
    finally:
        engine.dispose()


def test_verdict_migration_gives_v02_verdicts_their_v03_fields(alembic_config: Config) -> None:
    """0007: stored v0.2 verdicts get a result kind, the adopted side and metric changes, and
    a v0.2 draw becomes a narrow opponent win; the downgrade restores the v0.2 columns."""
    command.upgrade(alembic_config, "0006")
    engine = create_engine(alembic_config.get_main_option("sqlalchemy.url"))
    user_id, game_id = uuid.uuid4(), uuid.uuid4()
    applied, rejected, draw = uuid.uuid4(), uuid.uuid4(), uuid.uuid4()

    def qualitative(winner: str) -> str:
        return json.dumps(
            {"winner": winner, "victory_strength": "clear", "narrative": "n", "categories": []}
        )

    def quantitative(delta: float) -> str:
        return json.dumps({"metric_deltas": [{"metric_id": "a", "delta": delta}]})

    try:
        with engine.begin() as connection:
            insert(
                connection,
                "users",
                id=user_id,
                email="a@example.com",
                username="a",
                password_hash="hash",
            )
            insert(
                connection,
                "games",
                id=game_id,
                owner_id=user_id,
                status="active",
                current_session=1,
                metrics="{}",
                catalog_version="0.1-placeholder",
            )
            sides = ((1, applied, "for"), (2, rejected, "against"), (3, draw, "for"))
            for no, session_id, side in sides:
                insert(
                    connection,
                    "debate_sessions",
                    id=session_id,
                    game_id=game_id,
                    session_no=no,
                    topic_id="public-transport",
                    topic="{}",
                    player_side=side,
                    status="finished",
                    max_rounds=3,
                )
            # A player win whose +6 the metric's upper bound cut to +2.
            insert(
                connection,
                "verdicts",
                session_id=applied,
                qualitative=qualitative("player"),
                quantitative=quantitative(6),
                applied=True,
                metrics_before=json.dumps({"a": 98, "b": 50}),
                metrics_after=json.dumps({"a": 100, "b": 50}),
                judge_model="mock-judge",
            )
            insert(
                connection,
                "verdicts",
                session_id=rejected,
                qualitative=qualitative("player"),
                quantitative=quantitative(99),
                applied=False,
                rejection_reason="too big",
                metrics_before=json.dumps({"a": 50, "b": 50}),
                metrics_after=json.dumps({"a": 50, "b": 50}),
                judge_model="mock-judge",
            )
            insert(
                connection,
                "verdicts",
                session_id=draw,
                qualitative=qualitative("draw"),
                quantitative=quantitative(0),
                applied=True,
                metrics_before=json.dumps({"a": 50, "b": 50}),
                metrics_after=json.dumps({"a": 50, "b": 50}),
                judge_model="mock-judge",
            )

        command.upgrade(alembic_config, "0008")

        select_v03 = text(
            "SELECT session_id, result_kind, adopted_side, metric_changes, qualitative, "
            "needs_review FROM verdicts"
        ).columns(session_id=Uuid())
        with engine.connect() as connection:
            rows = {row.session_id: row for row in connection.execute(select_v03)}

        assert rows[applied].result_kind == "full"
        assert rows[applied].adopted_side == "for"
        assert json.loads(rows[applied].metric_changes) == [
            {
                "metric_id": "a",
                "before": 98,
                "proposed_delta": 6,
                "applied_delta": 2,
                "after": 100,
                "capped": True,
            },
            {
                "metric_id": "b",
                "before": 50,
                "proposed_delta": None,
                "applied_delta": 0,
                "after": 50,
                "capped": False,
            },
        ]
        # The player argued `against`, so a player win adopts `against`.
        assert (rows[rejected].result_kind, rows[rejected].adopted_side) == (
            "narrative_only",
            "against",
        )
        first_change = json.loads(rows[rejected].metric_changes)[0]
        assert (first_change["proposed_delta"], first_change["capped"]) == (99, False)
        draw_report = json.loads(rows[draw].qualitative)
        assert (draw_report["winner"], draw_report["victory_strength"]) == ("opponent", "narrow")
        assert rows[draw].adopted_side == "against"
        assert {bool(row.needs_review) for row in rows.values()} == {False}

        command.downgrade(alembic_config, "0006")

        select_v02 = text(
            "SELECT session_id, applied, metrics_before, metrics_after FROM verdicts"
        ).columns(session_id=Uuid())
        with engine.connect() as connection:
            rows = {row.session_id: row for row in connection.execute(select_v02)}
        assert (bool(rows[applied].applied), bool(rows[rejected].applied)) == (True, False)
        assert json.loads(rows[applied].metrics_before) == {"a": 98, "b": 50}
        assert json.loads(rows[applied].metrics_after) == {"a": 100, "b": 50}
    finally:
        engine.dispose()


def test_verdict_downgrade_fills_a_missing_stage_2_report(alembic_config: Config) -> None:
    """v0.2 needs a stage 2 report for every verdict; a skipped stage 2 gets an empty one."""
    command.upgrade(alembic_config, "head")
    engine = create_engine(alembic_config.get_main_option("sqlalchemy.url"))
    user_id, game_id, session_id = uuid.uuid4(), uuid.uuid4(), uuid.uuid4()
    try:
        with engine.begin() as connection:
            insert(
                connection,
                "users",
                id=user_id,
                email="a@example.com",
                username="a",
                password_hash="hash",
            )
            insert(
                connection,
                "games",
                id=game_id,
                owner_id=user_id,
                status="active",
                current_session=1,
                metrics="{}",
                catalog_version="0.1-placeholder",
            )
            insert(
                connection,
                "debate_sessions",
                id=session_id,
                game_id=game_id,
                session_no=1,
                topic_id="public-transport",
                topic="{}",
                player_side="for",
                status="finished",
                max_rounds=3,
            )
            insert(
                connection,
                "verdicts",
                session_id=session_id,
                result_kind="neutral",
                qualitative="{}",
                adopted_side="for",
                metric_changes=json.dumps(
                    [
                        {
                            "metric_id": "a",
                            "before": 50,
                            "proposed_delta": None,
                            "applied_delta": 1,
                            "after": 51,
                            "capped": False,
                        }
                    ]
                ),
                judge_model="mock-judge",
            )

        command.downgrade(alembic_config, "0006")

        with engine.connect() as connection:
            row = connection.execute(
                text("SELECT applied, quantitative, metrics_after FROM verdicts")
            ).one()
        assert bool(row.applied) is True
        assert json.loads(row.quantitative) == {"metric_deltas": []}
        assert json.loads(row.metrics_after) == {"a": 51}
    finally:
        engine.dispose()


def test_metric_set_migration_deletes_the_games_of_the_old_metrics(alembic_config: Config) -> None:
    """0009: games of the three old metrics, and of the country metrics without debate
    performance, go with their sessions, turns and verdicts; users and games of the current
    metrics stay."""
    command.upgrade(alembic_config, "0008")
    engine = create_engine(alembic_config.get_main_option("sqlalchemy.url"))
    user_id, new_game = uuid.uuid4(), uuid.uuid4()
    old_metrics = {"social_cohesion": 50, "economic_stability": 50, "institutional_trust": 50}
    try:
        with engine.begin() as connection:
            insert(
                connection,
                "users",
                id=user_id,
                email="a@example.com",
                username="a",
                password_hash="hash",
            )
            for game_id, metrics in (
                (uuid.uuid4(), old_metrics),
                (uuid.uuid4(), {"budget": 50}),
                (new_game, {"budget": 50, "debate_performance": 50}),
            ):
                insert(
                    connection,
                    "games",
                    id=game_id,
                    owner_id=user_id,
                    status="finished",
                    current_session=1,
                    catalog_version="x",
                    metrics=json.dumps(metrics),
                    final_score=60,
                )
                session_id = uuid.uuid4()
                insert(
                    connection,
                    "debate_sessions",
                    id=session_id,
                    game_id=game_id,
                    session_no=1,
                    topic_id="public-transport",
                    topic="{}",
                    player_side="for",
                    status="finished",
                    max_rounds=3,
                )
                insert(
                    connection,
                    "turns",
                    id=uuid.uuid4(),
                    session_id=session_id,
                    seq=0,
                    speaker="player",
                    text="Metin",
                    citations="[]",
                )
                insert(
                    connection,
                    "verdicts",
                    session_id=session_id,
                    result_kind="full",
                    qualitative="{}",
                    adopted_side="for",
                    metric_changes="[]",
                    judge_model="mock-judge",
                )

        command.upgrade(alembic_config, "head")

        with engine.connect() as connection:
            count = {
                table: connection.execute(text(f"SELECT COUNT(*) FROM {table}")).scalar_one()
                for table in ("users", "games", "debate_sessions", "turns", "verdicts")
            }
            select_ids = text("SELECT id FROM games").columns(id=Uuid())
            games = connection.execute(select_ids).scalars().all()
    finally:
        engine.dispose()

    assert games == [new_game]
    assert count == {"users": 1, "games": 1, "debate_sessions": 1, "turns": 1, "verdicts": 1}


def test_business_metric_migration_renames_the_old_metric_and_adds_the_new_one(
    alembic_config: Config,
) -> None:
    """0011: economic_prosperity becomes public_welfare in games and verdicts, and every game
    with metrics gets business_satisfaction at 50; the downgrade reverses both."""
    command.upgrade(alembic_config, "0010")
    engine = create_engine(alembic_config.get_main_option("sqlalchemy.url"))
    user_id, game_id, empty_game, session_id = (uuid.uuid4() for _ in range(4))
    old = "economic_prosperity"
    qualitative = {
        "winner": "player",
        "categories": [{"category_id": "main_benefit", "choice_id": old, "explanation": None}],
        "narrative": f"Metin {old} kelimesini içerir ama alan değildir.",
    }
    quantitative = {"metric_deltas": [{"metric_id": old, "delta": 4}]}
    changes = [{"metric_id": old, "before": 50, "after": 54, "delta": 4}]
    try:
        with engine.begin() as connection:
            insert(
                connection,
                "users",
                id=user_id,
                email="a@example.com",
                username="a",
                password_hash="h",
            )
            for game, metrics in ((game_id, {"budget": 50, old: 54}), (empty_game, {})):
                insert(
                    connection,
                    "games",
                    id=game,
                    owner_id=user_id,
                    status="active",
                    current_session=1,
                    catalog_version="2.0",
                    metrics=json.dumps(metrics),
                )
            insert(
                connection,
                "debate_sessions",
                id=session_id,
                game_id=game_id,
                session_no=1,
                topic_id="workplace-childcare",
                topic="{}",
                player_side="for",
                status="evaluated",
                max_rounds=3,
            )
            insert(
                connection,
                "verdicts",
                session_id=session_id,
                result_kind="full",
                qualitative=json.dumps(qualitative),
                quantitative=json.dumps(quantitative),
                adopted_side="for",
                metric_changes=json.dumps(changes),
                judge_model="mock-judge",
            )

        def stored() -> tuple[dict, dict, dict, dict, list]:
            with engine.connect() as connection:
                metrics = {
                    game: json.loads(
                        connection.execute(
                            text("SELECT metrics FROM games WHERE id = :id").bindparams(
                                bindparam("id", type_=Uuid())
                            ),
                            {"id": game},
                        ).scalar_one()
                    )
                    for game in (game_id, empty_game)
                }
                row = connection.execute(
                    text("SELECT qualitative, quantitative, metric_changes FROM verdicts")
                ).one()
            return (metrics[game_id], metrics[empty_game], *(json.loads(value) for value in row))

        command.upgrade(alembic_config, "head")
        metrics, empty, qual, quant, metric_changes = stored()

        assert metrics == {"budget": 50, "public_welfare": 54, "business_satisfaction": 50}
        assert empty == {}
        assert qual["categories"][0]["choice_id"] == "public_welfare"
        assert qual["narrative"] == qualitative["narrative"]
        assert quant == {"metric_deltas": [{"metric_id": "public_welfare", "delta": 4}]}
        assert [c["metric_id"] for c in metric_changes] == ["public_welfare"]

        # A verdict of catalog 3.0 also changes the new metric; the downgrade drops it.
        with engine.begin() as connection:
            added = {"metric_id": "business_satisfaction", "before": 50, "after": 44, "delta": -6}
            connection.execute(
                text("UPDATE verdicts SET metric_changes = :changes, quantitative = :quant"),
                {
                    "changes": json.dumps([*metric_changes, added]),
                    "quant": json.dumps({"metric_deltas": [*quant["metric_deltas"], added]}),
                },
            )
        command.downgrade(alembic_config, "0010")
        metrics, empty, qual, quant, metric_changes = stored()
    finally:
        engine.dispose()

    assert metrics == {"budget": 50, old: 54}
    assert empty == {}
    assert qual["categories"][0]["choice_id"] == old
    assert [d["metric_id"] for d in quant["metric_deltas"]] == [old]
    assert [c["metric_id"] for c in metric_changes] == [old]


def test_final_score_migration_recomputes_finished_games_with_the_balanced_formula(
    alembic_config: Config,
) -> None:
    """0012: the final score of a finished game follows ADR 0023; an unfinished game keeps no
    score; the downgrade restores the plain mean."""
    from app import content

    command.upgrade(alembic_config, "0011")
    engine = create_engine(alembic_config.get_main_option("sqlalchemy.url"))
    user_id, finished, unfinished = (uuid.uuid4() for _ in range(3))
    metrics = {m.id: 50.0 for m in content.GAME_METRICS} | {
        "budget": 40.0,
        "freedoms": 60.0,
        "debate_performance": 80.0,
    }

    def scores() -> dict:
        with engine.connect() as connection:
            rows = connection.execute(text("SELECT id, final_score FROM games")).all()
        return {uuid.UUID(str(game_id)): score for game_id, score in rows}

    try:
        with engine.begin() as connection:
            insert(
                connection,
                "users",
                id=user_id,
                email="a@example.com",
                username="a",
                password_hash="h",
            )
            for game, score in ((finished, 59.0), (unfinished, None)):
                insert(
                    connection,
                    "games",
                    id=game,
                    owner_id=user_id,
                    status="finished" if score else "active",
                    current_session=1,
                    catalog_version="3.0",
                    metrics=json.dumps(metrics),
                    final_score=score,
                )

        command.upgrade(alembic_config, "0012")
        # The migration's copy of the formula gives what the app gives.
        assert scores() == {finished: content.final_score(metrics), unfinished: None}
        assert scores()[finished] < 59

        command.downgrade(alembic_config, "0011")
        # 0.7 x 50 (the plain mean) + 0.3 x 80.
        assert scores() == {finished: 59.0, unfinished: None}
    finally:
        engine.dispose()
