# Load test: login-storm-after-fix

- **Measured:** 2026-12-18T18:13:12+03:00, 3 run(s) per load, 75 s each, first 25.0 s left out; a turn written in 8–20 s; browsing players wait 1–3 s between pages; players started: all players within 10 s a second.
- **Machine:** Intel(R) Core(TM) Ultra 9 185H, 16 cores / 22 threads, 31.4 GB, Windows-11-10.0.26300-SP0; Locust 2.48.0 on the same machine.
- **Backend:** Docker, PostgreSQL 16 in memory, 1 worker, backend capped at 4 CPUs, database at 2; login fixes and authentication releasing its connection (ADR 0025); version 0.1.0, opponent `mock`, judge `mock`.

Times in milliseconds. `ordinary`: requests that call no model (NFR-11: p95 within 1000 ms). `Busy`: answered 503 at once (a gate, or the server's own limit); times are those of the served requests. With several runs per load, p95 is the median of the runs, with the lowest and highest in brackets; requests, failures and busy answers are totals.

| Scenario | Browsing | Debating | Group | Runs | Requests | Req/s | Served | p50 | p95 | p99 | Failed | Busy |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| browse | 200 | 0 | login | 3 | 600 | 4.0 | 600 | 812 | 1377 (1372–1429) | 1507 | 0 | 0 |
| browse | 200 | 0 | ordinary | 3 | 14830 | 98.7 | 14830 | 6 | 16 (16–18) | 24 | 0 | 0 |
| browse | 400 | 0 | login | 3 | 876 | 8.0 | 363 | 45702 | 49742 (32491–68148) | 49742 | 76 | 513 |
| browse | 400 | 0 | ordinary | 2 | 376 | 3.8 | 376 | 15594 | 29284 (66–58502) ✗ | 29789 | 95 | 0 |
