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
  judge/            The judge evaluation (WBS-4.6): labelled debates, thresholds, reports
  reports/          Evidence of the Test Specification: results of its test runs and the scripts
```

`judge/` is not run by pytest: it evaluates the real judge with paid model calls. See
[judge/README.md](judge/README.md). What CI runs is `backend/ai/test_judge_eval.py`, which checks the
cases and that the evaluation catches a biased judge, without a model.

Add new backend tests to the folder that matches what they check, for example game rule
tests next to the API tests or in a new `backend/game/` folder. Planned addition from the
project plan: end-to-end tests (WBS-6.1).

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
