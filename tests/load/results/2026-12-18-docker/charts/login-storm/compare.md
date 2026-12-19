| Run | Browsing | Debating | Runs | Ordinary req/s | Ordinary p95 (ms) | Ordinary failed | Model busy |
|---|---|---|---|---|---|---|---|
| browse-1-worker | 25 | 0 | 3 | 12.2 | 8 (8–9) | 0 of 1843 | 0 |
| browse-1-worker | 50 | 0 | 3 | 24.7 | 9 (9–10) | 0 of 3705 | 0 |
| browse-1-worker | 100 | 0 | 3 | 49.4 | 11 (11–11) | 0 of 7403 | 0 |
| browse-1-worker | 200 | 0 | 3 | 66.3 | 1374 (13–2187) | 83 of 11429 | 0 |
| browse-1-worker | 400 | 0 | 1 | 0.8 | 58627 | 31 of 42 | 0 |
| login-storm-first-fix | 200 | 0 | 3 | 98.5 | 15 (14–15) | 0 of 14772 | 0 |
| login-storm-first-fix | 400 | 0 | 1 | 2.7 | 63639 | 79 of 134 | 0 |
| login-storm-after-fix | 200 | 0 | 3 | 98.7 | 16 (16–18) | 0 of 14830 | 0 |
| login-storm-after-fix | 400 | 0 | 2 | 3.8 | 29284 (66–58502) | 95 of 376 | 513 |
| login-storm-final | 200 | 0 | 3 | 97.9 | 16 (16–17) | 0 of 14735 | 0 |
| login-storm-final | 400 | 0 | 3 | 30.3 | 23378 (99–23418) | 1645 of 9795 | 561 |
| login-storm-2-workers | 400 | 0 | 3 | 196.3 | 19 (18–24) | 0 of 29490 | 372 |
