# Load test: after-gate-no-backoff

- **Measured:** 2026-12-17, 1 run(s) per load, 90 s each, first 20 s left out; a turn written in [1, 3] s.
- **Machine:** Intel(R) Core(TM) Ultra 9 185H, 16 cores / 22 threads, 31.4 GB, Windows-11-10.0.26300-SP0; Locust 2.48.0 on the same machine.
- **Backend:** uvicorn on Windows, 1 worker, SQLite file not reset after the run before; gate, 100 threads; debaters start a new game on a busy answer; version 0.1.0, opponent `mock`, judge `mock`.

Times in milliseconds. `ordinary`: requests that call no model (NFR-11: p95 within 1000 ms). `Busy`: answered 503 SERVER_BUSY by the gate; the times of model rows are those of the served requests. With several runs per load, p95 is the median of the runs, with the lowest and highest in brackets; requests, failures and busy answers are totals.

| Scenario | Browsing | Debating | Group | Runs | Requests | Req/s | Served | p50 | p95 | p99 | Failed | Busy |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mixed | 25 | 0 | model: evaluation | 1 | 20 | 0.3 | 20 | 16068 | 23711 | 23711 | 0 | 0 |
| mixed | 25 | 0 | model: opponent stream | 1 | 58 | 0.8 | 58 | 5890 | 8411 | 8822 | 0 | 0 |
| mixed | 25 | 0 | ordinary | 1 | 513 | 7.3 | 513 | 18 | 45 | 72 | 0 | 0 |
| mixed | 25 | 20 | model: evaluation | 1 | 22 | 0.3 | 22 | 16254 | 22620 | 23574 | 0 | 0 |
| mixed | 25 | 20 | model: opponent stream | 1 | 101 | 1.4 | 95 | 7667 | 11249 | 12303 | 6 | 6 |
| mixed | 25 | 20 | ordinary | 1 | 978 | 14.0 | 978 | 21 | 76 | 153 | 0 | 0 |
| mixed | 25 | 40 | model: evaluation | 1 | 3 | 0.0 | 3 | 16087 | 16089 | 16089 | 0 | 0 |
| mixed | 25 | 40 | model: opponent stream | 1 | 361 | 5.2 | 106 | 10440 | 12031 | 12424 | 255 | 255 |
| mixed | 25 | 40 | ordinary | 1 | 1695 | 24.2 | 1695 | 32 | 116 | 191 | 0 | 0 |
| mixed | 25 | 80 | model: evaluation | 1 | 2 | 0.0 | 2 | 16950 | 16950 | 16950 | 0 | 0 |
| mixed | 25 | 80 | model: opponent stream | 1 | 773 | 11.0 | 107 | 11237 | 13058 | 13595 | 666 | 666 |
| mixed | 25 | 80 | ordinary | 1 | 2853 | 40.8 | 2853 | 127 | 842 | 1962 | 0 | 0 |
| mixed | 25 | 120 | model: opponent stream | 1 | 868 | 12.4 | 92 | 13342 | 16691 | 18084 | 776 | 776 |
| mixed | 25 | 120 | ordinary | 1 | 2968 | 42.4 | 2968 | 699 | 2653 ✗ | 4436 | 6 | 0 |
