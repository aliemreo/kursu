# Tests

All tests outside the frontend live here and run in CI on every pull request.

```
tests/
  backend/
    conftest.py     Shared fixtures: in-memory SQLite database and an API test client
    api/            Endpoint tests through the HTTP API (auth, games, turns, evaluation, results)
    ai/             The real judge adapter against a fake model server
    contract/       The backend serves exactly the endpoints in contracts/openapi.yaml
    game/           Game rules without the API: topic catalog, speaking order, judge reports
    corpus/         Curated ParlaMint-TR excerpts and the corpus tool
    research/       Study room API: mock provider, the http provider against a fake service, excerpts
    mail/           Verification emails and the console and SMTP senders (no mail server)
    db/             Migrations match the models, have a single head and can be rolled back
    config/         Where the backend reads its settings from (backend/.env)
    monitoring/     Request and model-call timing, server and database figures (ADR 0026)
  judge/            The judge evaluation (WBS-4.6): labelled debates, thresholds, reports
  load/             Locust load tests on a Docker stack with mock models (NFR-11, ADR 0025)
  reports/          Evidence of the Test Specification: results of its test runs and the scripts
```

`judge/` is not run by pytest: it evaluates the real judge with paid model calls. See
[judge/README.md](judge/README.md). What CI runs is `backend/ai/test_judge_eval.py`, which checks the
cases and that the evaluation catches a biased judge, without a model.

Add new backend tests to the folder that matches what they check, for example game rule
tests in `backend/game/`. There are no automated browser end-to-end tests; the end-to-end
checks of the release are the black box tests over HTTP and the walkthrough of the Test
Specification, with their scripts and results in `reports/test-specification/`.

Frontend unit tests stay next to the components in `frontend/src` (`*.test.tsx`), because
Vitest resolves their imports from `frontend/node_modules`.

## Running

```bash
cd backend
pytest                      # all backend tests
pytest ../tests/backend/db  # one folder
ruff check . ../tests       # lint the backend and the tests

cd frontend
npm test
```

No database is needed: API tests use in-memory SQLite and migration tests use a temporary
SQLite file. They never connect to `DATABASE_URL`.
