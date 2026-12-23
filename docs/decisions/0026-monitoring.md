# 0026: Monitoring on an admin page inside the app

- **Status:** proposed
- **Date:** 2026-12-21
- **Builds on:** ADR 0025 (model capacity and load tests); contract 0.12.0

## Context

The team could not see how staging was doing. Nothing recorded request times, errors or how
many players were online; the only times in the log were the opponent's and the judge's
tries. The gates of ADR 0025 counted waiting requests in memory but showed them nowhere. The
container logs had no size limit, and every deployment removed them with the old container.
Nobody knew which pages and buttons players used. NFR-11 asks for timed requests on staging;
the load tests measured them on a laptop.

Monitoring is not in the Requirements Specification. It serves the team, not the players.

## Decision

**An admin page inside the app,** not a separate monitoring stack. Kürsü is a course project
on one small server: Prometheus, Grafana or a hosted service would add containers, accounts and
upkeep out of proportion to it.

- **Who sees it.** The accounts named in the `ADMIN_EMAILS` setting. `GET /admin/stats` answers
  anyone else, with or without a token, with the same 404 as an unknown path. `User.is_admin`
  tells the client whether to show the link.
- **Requests and model calls** (`app/monitoring.py`). A plain ASGI middleware times every request
  and records it under its route template (`/games/{game_id}`, never the ids), method, kind and
  status. Kinds: `ordinary` (NFR-11's 1 s target), `model` (waits for a model), `search` (the
  study room, 1-5 s by design) and `admin` (the page's own polling, kept apart). The model
  adapters' existing log points also record each try's time and outcome. Kept in memory for the
  last 60 minutes in one-minute buckets, at most 500 times per minute and route; counts stay
  exact, percentiles come from the sample.
- **Online and playing.** Online: a logged-in request in the last 5 minutes, kept in memory by
  id. Playing: a stored turn in the last 10 minutes, from the database.
- **Server and database.** Read when the page asks: CPU use, load, memory and swap from
  `/proc` (inside the container they show the server), disk, the backend's memory; the pool of
  connections, the time of a `SELECT 1`, and on PostgreSQL the open connections and the size.
- **Games.** Counts from the existing tables: games started and finished, sessions waiting for or
  failed in evaluation, verdicts and their kinds, average game length, most played topics, and a
  funnel from registration to a finished game.
- **Pages and buttons.** The client sends page views (route templates) and clicks on buttons
  marked `data-track` to the public `POST /events` in batches. The server keeps one row per day,
  kind and name (`ui_event_counts`, migration 0014): nothing about who sent it, so no cookie and
  no consent banner. Only the names listed in the contract are counted, and an address may send
  `UI_EVENTS_PER_MINUTE` batches a minute; anything else is dropped with 204.
- **Logs.** At most 5 files of 10 MB per container on staging (`docker-compose.staging.yml`).

## Consequences

- The page shows NFR-11 on staging as it happens: the ordinary p95 next to its 1 s target.
- What is kept in memory starts empty with every deployment, which on staging is every merge,
  and with several workers each counts only its own requests, like the gates. The database
  counts (players, games, pages) stay.
- Nobody is told when something breaks: there are no alerts. An external uptime check of
  `/api/health` (for example UptimeRobot) can be added without code.
- Player text is never recorded: routes, counts and times only.
- Monitoring adds a route to the public API (`/events`), but it can only raise counters of
  known names, and the admin route does not show that it exists.

## Alternatives considered

- **Prometheus and Grafana on the server.** History, charts and alerts, but three more
  containers on one small server next to the study room's search, and a dashboard to protect.
- **A hosted service** (Grafana Cloud, Umami, Sentry). Little code, but accounts for the team,
  player behaviour sent to a third party, and a page the demo depends on outside the project.
- **An internal endpoint reached through an SSH tunnel,** like the API docs. Not public, but
  only the team members with the server's key could see it.
