# Kürsü

Kürsü is a browser-based educational strategy game. A player debates an AI opponent over a configurable number of sessions on predefined social and policy topics. An independent AI judge evaluates each debate transcript in two structured stages, and the game engine validates the judge's output before updating the game metrics and the final score.

Kürsü is a fictional simulation. Judge assessments and metric changes are game outcomes, not predictions of real policy effects or public opinion.

BLG411E Software Engineering, fall 2026, group **Beetropic**.

**Live:** https://kursu.duckdns.org (staging; the game is in Turkish).

## How a game goes

1. **Set up.** Choose how many sessions to play, and pick a topic for each one or let the game pick. There are 15 topics, such as street cameras, food donation and urban green space.
2. **Prepare (optional).** In the study room (*Çalışma Salonu*), search real Turkish parliamentary speeches on the topic and ask questions; the answers cite the speeches they use.
3. **Choose a side and debate.** Defend or oppose the motion against the AI opponent, turn by turn, on a 3D debate stage.
4. **The judge decides.** An AI judge reads the debate and names the winner. The winning side's policy is adopted, and the judge proposes how it changes ten country metrics (budget, public welfare, business satisfaction and others).
5. **Final score.** After the last session: 30% your debate performance, 70% the state of the country, with metrics that fall below 50 weighing more than those above it. Best scores go on the leaderboard.

Around the game: accounts with email verification and password reset, a profile page, the results of each game with its transcripts and verdicts, first-run tours, and an admin page for monitoring.

## Where AI is used

| Part | What it does | Model on staging | Decision |
|---|---|---|---|
| Opponent | Argues the other side, streamed word by word | **v8**: Qwen3.5-9B fine-tuned on ParlaMint-TR (LoRA, preference tuning), served with llama.cpp on Modal | [0008](docs/decisions/0008-opponent-fine-tuning.md), [0021](docs/decisions/0021-opponent-game-prompt.md) |
| Side check | Drops an opponent reply that argues the player's side | DeepSeek (`deepseek-flash`) | [0021](docs/decisions/0021-opponent-game-prompt.md) |
| Judge, stage 1 | Scores both sides on four criteria without knowing which one is the player; the code adds a small player advantage and decides the winner; the model writes the verdict | DeepSeek (`deepseek-flash`) | [0016](docs/decisions/0016-deepseek-judge.md) |
| Judge, stage 2 | Sizes how the adopted policy changes the topic's metrics; the direction of each change is fixed per side in the topic catalog | DeepSeek (`deepseek-flash`) | [0016](docs/decisions/0016-deepseek-judge.md), [0023](docs/decisions/0023-metric-directions-and-balanced-score.md) |
| Study room answers | Answers a question from the retrieved speeches, with quotes checked in code | DeepSeek (`deepseek-flash`) | [0013](docs/decisions/0013-study-room-answers.md) |
| Study room search | Finds speeches in ParlaMint-TR (not an LLM) | BM25 search service in `rag/` | [0011](docs/decisions/0011-parlamint-retrieval.md), [0012](docs/decisions/0012-study-room.md) |

The game never applies model output unchecked. The engine validates both judge stages against each topic's limits and the adopted side's direction before any metric changes, and player text is sent to the models as data, not as instructions. Failed calls are retried within time limits: if the judge still fails, the session can be evaluated again, and if only stage 2 fails, the verdict stands without metric changes. When the models are busy, the server asks the player to try again and changes nothing. The judge's evaluation against labelled debates is in [tests/judge](tests/judge/README.md).

Every AI part has a mock. With the default settings (`LLM_PROVIDER=mock`), the whole game runs and is tested without any model.

## Team

| Member | Role |
|---|---|
| Ali Emre Özcan | Project Manager; AI and Evaluation Engineer |
| Furkan Kalay | Backend & Database Engineer; Game Logic Designer |
| Ömer Faruk Ekmekçi | Backend & AI Inference Engineer |
| Beyza Kaya | Frontend & DevOps Engineer |

## Repository layout

```
backend/     FastAPI service (Python 3.12)
frontend/    React + TypeScript app (Vite)
tests/       Backend tests, judge evaluation, load tests and test evidence (see tests/README.md)
contracts/   OpenAPI contract shared by frontend and backend
finetune/    How the v8 opponent model was trained and evaluated (see finetune/README.md)
rag/         ParlaMint-TR search service for the study room, and its evaluation (see rag/README.md)
docs/        Charter, project plan, design decisions, AI-assistance log
deploy/      Staging server setup and deployment script (see docs/staging.md)
.github/     CI and deploy workflows, pull request and issue templates
```

## Getting started

Requirements: Python 3.12, Node.js 22 and a PostgreSQL database on [Neon](https://neon.tech).

1. Copy the settings files: `cp backend/.env.example backend/.env` and `cp frontend/.env.example frontend/.env`. Never commit them. The backend reads only `backend/.env` and Vite only `frontend/.env`; the root `.env.example` holds docker compose's own settings.
2. In `backend/.env`, set:
   - `DATABASE_URL`: the Neon connection string from *Dashboard > Connect*, with connection pooling turned off (no `-pooler` in the host) and `?sslmode=require` kept.
   - `JWT_SECRET`: a random value, e.g. from `python -c "import secrets; print(secrets.token_urlsafe(48))"`.
   - Nothing for email in development: a new account must open the link in its verification email
     before it can log in, and with `MAIL_BACKEND=console` (the default) that link is written to
     the backend's log instead of being sent. Real sending needs the `SMTP_*` settings (ADR 0014).
   - Optionally `ADMIN_EMAILS`: your own account's email, to open the admin page (`/admin`)
     with the server's load, request times and page counts (ADR 0026).

   - Nothing for the AI: the opponent, the judge and the study room run on mocks. To use real models, fill in the `OPPONENT_*`, `LLM_*`/`JUDGE_*` and `RESEARCH_*` settings as the comments in `backend/.env.example` describe (the staging values are in [docs/staging.md](docs/staging.md)).

   In `frontend/.env`, `VITE_USE_MOCKS=false` uses the backend started below; `true` runs the frontend alone on mock data.
3. Start the backend in one terminal:

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate               # Windows; on macOS/Linux: source .venv/bin/activate
pip install -e ".[dev]"
alembic upgrade head                 # create or update the database tables
uvicorn app.main:app --reload        # http://localhost:8000/docs
```

   and the frontend in another:

```bash
cd frontend
npm ci
npm run dev                          # http://localhost:5173
```

Run the same checks as CI before opening a pull request:

```bash
cd backend && ruff check . ../tests && pytest
cd frontend && npm run lint && npm run typecheck && npm test && npm run build
```

## Database

The database runs on Neon; there is no local PostgreSQL. Tables are created and changed only through Alembic migrations in `backend/migrations/`:

- After pulling changes, run `alembic upgrade head`.
- After changing `backend/app/models.py`, generate a migration with `alembic revision --autogenerate -m "short description"`, review it, then run `alembic upgrade head`. CI fails if the models and the migrations do not match.
- Each member should use their own Neon branch (and its connection string), so that a migration on a feature branch does not change the database the others use.

The tests do not need a database: they use SQLite and never connect to `DATABASE_URL`.

## Working agreement

Work happens in feature branches and reaches `main` only through reviewed pull requests with a green CI. See [CONTRIBUTING.md](CONTRIBUTING.md). Changes to the API start in [contracts/openapi.yaml](contracts/openapi.yaml).

## Documents

- [Project charter](docs/charter_v1.1.md)
- [Project plan](docs/Project_Plan_v1.1.md)
- [Requirements specification v2.0](docs/Kursu_Requirements_Specification_v2.0.pdf)
- [Design decisions](docs/decisions/)
- [AI-assistance log](docs/AI_CONTRIBUTIONS.md)
- [Staging: CI/CD, deployment and monitoring](docs/staging.md)
- [Tests and test evidence](tests/README.md)
- [Opponent model card (v8)](finetune/reports/model_card_v8.md)

## Data

Debate content is based on the ParlaMint-TR corpus (ParlaMint 5.0, http://hdl.handle.net/11356/2004), licensed under CC BY 4.0. The dataset itself is not stored in this repository. The opponent model is built on Qwen3.5-9B (Apache 2.0).
