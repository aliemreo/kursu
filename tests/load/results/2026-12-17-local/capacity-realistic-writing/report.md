# Load test: capacity-realistic-writing

- **Measured:** 2026-12-17, 1 run(s) per load, 120 s each, first 30 s left out; a turn written in [8, 20] s.
- **Machine:** Intel(R) Core(TM) Ultra 9 185H, 16 cores / 22 threads, 31.4 GB, Windows-11-10.0.26300-SP0; Locust 2.48.0 on the same machine.
- **Backend:** uvicorn on Windows, 1 worker, SQLite file; gate, 100 threads; version 0.1.0, opponent `mock`, judge `mock`.

Times in milliseconds. `ordinary`: requests that call no model (NFR-11: p95 within 1000 ms). `Busy`: answered 503 SERVER_BUSY by the gate; the times of model rows are those of the served requests. With several runs per load, p95 is the median of the runs, with the lowest and highest in brackets; requests, failures and busy answers are totals.

| Scenario | Browsing | Debating | Group | Runs | Requests | Req/s | Served | p50 | p95 | p99 | Failed | Busy |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mixed | 25 | 40 | model: evaluation | 1 | 52 | 0.6 | 24 | 22816 | 25543 | 25563 | 0 | 28 |
| mixed | 25 | 40 | model: opponent stream | 1 | 139 | 1.5 | 112 | 9915 | 11580 | 12634 | 0 | 27 |
| mixed | 25 | 40 | ordinary | 1 | 1233 | 13.7 | 1233 | 11 | 38 | 57 | 0 | 0 |
| mixed | 25 | 80 | model: evaluation | 1 | 17 | 0.2 | 17 | 16065 | 16135 | 16135 | 0 | 0 |
| mixed | 25 | 80 | model: opponent stream | 1 | 556 | 6.2 | 134 | 10762 | 12428 | 13182 | 0 | 422 |
| mixed | 25 | 80 | ordinary | 1 | 1232 | 13.7 | 1232 | 11 | 42 | 66 | 0 | 0 |
| mixed | 25 | 120 | model: evaluation | 1 | 6 | 0.1 | 6 | 16083 | 16095 | 16095 | 0 | 0 |
| mixed | 25 | 120 | model: opponent stream | 1 | 978 | 10.9 | 132 | 11074 | 12553 | 12814 | 0 | 846 |
| mixed | 25 | 120 | ordinary | 1 | 1228 | 13.6 | 1228 | 12 | 45 | 74 | 0 | 0 |
| mixed | 25 | 160 | model: evaluation | 1 | 4 | 0.0 | 4 | 16058 | 16078 | 16078 | 0 | 0 |
| mixed | 25 | 160 | model: opponent stream | 1 | 1362 | 15.1 | 134 | 10846 | 12664 | 13200 | 0 | 1228 |
| mixed | 25 | 160 | ordinary | 1 | 1243 | 13.8 | 1243 | 12 | 46 | 79 | 0 | 0 |
