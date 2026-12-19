# Load test: browse-1-worker

- **Measured:** 2026-12-18T16:19:05+03:00, 3 run(s) per load, 75 s each, first 25.0 s left out; a turn written in 8–20 s; browsing players wait 1–3 s between pages; players started: all within 10 s a second.
- **Machine:** Intel(R) Core(TM) Ultra 9 185H, 16 cores / 22 threads, 31.4 GB, Windows-11-10.0.26300-SP0; Locust 2.48.0 on the same machine.
- **Backend:** Docker, PostgreSQL 16 in memory, 1 worker, backend capped at 4 CPUs, database at 2; version 0.1.0, opponent `mock`, judge `mock`.

Times in milliseconds. `ordinary`: requests that call no model (NFR-11: p95 within 1000 ms). `Busy`: answered 503 at once (a gate, or the server's own limit); times are those of the served requests. With several runs per load, p95 is the median of the runs, with the lowest and highest in brackets; requests, failures and busy answers are totals.

| Scenario | Browsing | Debating | Group | Runs | Requests | Req/s | Served | p50 | p95 | p99 | Failed | Busy |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| browse | 25 | 0 | login | 3 | 75 | 0.5 | 75 | 59 | 81 (69–91) | 92 | 0 | 0 |
| browse | 25 | 0 | ordinary | 3 | 1843 | 12.2 | 1843 | 6 | 8 (8–9) | 10 | 0 | 0 |
| browse | 50 | 0 | login | 3 | 150 | 1.0 | 150 | 193 | 253 (230–271) | 255 | 0 | 0 |
| browse | 50 | 0 | ordinary | 3 | 3705 | 24.7 | 3705 | 6 | 9 (9–10) | 12 | 0 | 0 |
| browse | 100 | 0 | login | 3 | 300 | 2.0 | 300 | 546 | 621 (594–697) | 628 | 0 | 0 |
| browse | 100 | 0 | ordinary | 3 | 7403 | 49.4 | 7403 | 6 | 11 (11–11) | 14 | 0 | 0 |
| browse | 200 | 0 | login | 3 | 600 | 4.0 | 600 | 1649 | 30369 (2402–31192) | 30752 | 45 | 0 |
| browse | 200 | 0 | ordinary | 3 | 11429 | 66.3 | 11429 | 6 | 1374 (13–2187) ✗ | 30045 | 83 | 0 |
| browse | 400 | 0 | login | 2 | 292 | 2.9 | 292 | 46271 | 60515 (58742–62288) | 60754 | 224 | 0 |
| browse | 400 | 0 | ordinary | 1 | 42 | 0.8 | 42 | 55952 | 58627 ✗ | 58707 | 31 | 0 |
