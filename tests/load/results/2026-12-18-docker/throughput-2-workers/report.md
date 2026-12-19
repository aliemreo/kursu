# Load test: throughput-2-workers

- **Measured:** 2026-12-18T17:31:53+03:00, 3 run(s) per load, 90 s each, first 50.0 s left out; a turn written in 8–20 s; browsing players wait 0.1–0.5 s between pages; players started: 5.0 a second.
- **Machine:** Intel(R) Core(TM) Ultra 9 185H, 16 cores / 22 threads, 31.4 GB, Windows-11-10.0.26300-SP0; Locust 2.48.0 on the same machine.
- **Backend:** Docker, PostgreSQL 16 in memory, 2 worker(s), backend capped at 4 CPUs, database at 2; throughput test; version 0.1.0, opponent `mock`, judge `mock`.

Times in milliseconds. `ordinary`: requests that call no model (NFR-11: p95 within 1000 ms). `Busy`: answered 503 at once (a gate, or the server's own limit); times are those of the served requests. With several runs per load, p95 is the median of the runs, with the lowest and highest in brackets; requests, failures and busy answers are totals.

| Scenario | Browsing | Debating | Group | Runs | Requests | Req/s | Served | p50 | p95 | p99 | Failed | Busy |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| browse | 50 | 0 | login | 3 | 150 | 1.2 | 150 | 218 | 295 (276–299) | 301 | 0 | 0 |
| browse | 50 | 0 | ordinary | 3 | 19236 | 160.2 | 19236 | 6 | 12 (12–12) | 17 | 0 | 0 |
| browse | 100 | 0 | login | 3 | 300 | 2.5 | 300 | 246 | 350 (316–371) | 370 | 0 | 0 |
| browse | 100 | 0 | ordinary | 3 | 38292 | 318.6 | 38292 | 6 | 20 (19–21) | 34 | 0 | 0 |
| browse | 200 | 0 | login | 3 | 600 | 5.0 | 600 | 305 | 379 (378–385) | 428 | 0 | 0 |
| browse | 200 | 0 | ordinary | 3 | 70526 | 583.5 | 70526 | 28 | 94 (81–101) | 130 | 0 | 0 |
