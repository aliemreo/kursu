"""Accounts for the load tests (WBS-6.1, tests/load/README.md).

Creates verified players directly in the database, because the register endpoint sends an
email, and deletes them again with all their games, so that no load-test player stays on the
leaderboard. Every account is named `loadtest_NNNN` (email `loadtest-NNNN@loadtest.example.com`);
`delete` removes only those.

    LOAD_TEST_PASSWORD=... python scripts/load_users.py create 200
    python scripts/load_users.py count
    python scripts/load_users.py delete

On staging, inside the backend container (the image does not contain scripts/), the script
is read from standard input:

    S=backend/scripts/load_users.py
    docker compose exec -T -e LOAD_TEST_PASSWORD=... backend python - create 200 < $S
    docker compose exec -T backend python - delete < $S
"""

import argparse
import os
import sys
from datetime import UTC, datetime

from sqlalchemy import delete, func, select

from app.db import SessionLocal
from app.models import Game, User
from app.security import hash_password

PREFIX = "loadtest_"
DOMAIN = "loadtest.example.com"
# "_" is a LIKE wildcard: escaped, so the pattern matches only names that start with
# "loadtest_" (not "loadtest1" or "loadtestx_ali", which a real player could have).
LOADTEST = f"{PREFIX.replace('_', '!_')}%"


def is_load_test_player():
    return User.username.like(LOADTEST, escape="!")


def name(number: int) -> tuple[str, str]:
    """The username and the email of load-test player `number`."""
    return f"{PREFIX}{number:04d}", f"loadtest-{number:04d}@{DOMAIN}"


def create(count: int) -> None:
    password = os.environ.get("LOAD_TEST_PASSWORD", "")
    if len(password) < 7 or not any(c.isdigit() for c in password):
        sys.exit("Set LOAD_TEST_PASSWORD (at least 7 characters with a digit).")
    # One hash for every account: hashing is deliberately slow, and the accounts are throwaway.
    password_hash = hash_password(password)
    now = datetime.now(UTC)
    with SessionLocal() as db:
        existing = set(db.scalars(select(User.username).where(is_load_test_player())))
        added = 0
        for number in range(1, count + 1):
            username, email = name(number)
            if username in existing:
                continue
            db.add(
                User(
                    username=username,
                    email=email,
                    password_hash=password_hash,
                    email_verified_at=now,
                )
            )
            added += 1
        db.commit()
    print(f"Created {added} load-test players ({count - added} already there).")


def count_players() -> int:
    with SessionLocal() as db:
        return db.scalar(select(func.count()).where(is_load_test_player())) or 0


def remove() -> None:
    with SessionLocal() as db:
        ids = list(db.scalars(select(User.id).where(is_load_test_player())))
        if not ids:
            print("No load-test players.")
            return
        # Games go first, because a game's owner may not be deleted while the game exists. They
        # are deleted through the ORM, so their sessions, turns and verdicts go with them on
        # every database (SQLite does not enforce ON DELETE CASCADE by default).
        games = 0
        for game in db.scalars(select(Game).where(Game.owner_id.in_(ids))):
            db.delete(game)
            games += 1
        db.flush()
        users = db.execute(delete(User).where(User.id.in_(ids))).rowcount
        db.commit()
    print(f"Deleted {users} load-test players and {games} games.")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("create").add_argument("count", type=int)
    sub.add_parser("count")
    sub.add_parser("delete")
    args = parser.parse_args()
    if args.command == "create":
        create(args.count)
    elif args.command == "count":
        print(count_players())
    else:
        remove()


if __name__ == "__main__":
    main()
