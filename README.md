# CareerOS

**A job-search copilot that decides with you — never for you.**

Add your resume, add a job. A team of AI agents scores the fit, flags scam signals, and drafts a
cover letter. You review, edit, and click submit yourself. **No auto-apply. No emails sent. Ever.**

![CareerOS dashboard](./docs/images/careeros-dashboard.png)

<p>
  <img alt="Python" src="https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white">
  <img alt="FastAPI" src="https://img.shields.io/badge/FastAPI-0.115-009688?logo=fastapi&logoColor=white">
  <img alt="Next.js" src="https://img.shields.io/badge/Next.js-14-000000?logo=nextdotjs&logoColor=white">
  <img alt="PostgreSQL" src="https://img.shields.io/badge/PostgreSQL-pgvector-4169E1?logo=postgresql&logoColor=white">
  <img alt="LLM" src="https://img.shields.io/badge/LLM-Claude%20%7C%20Ollama-8A2BE2">
  <img alt="License: MIT" src="https://img.shields.io/badge/License-MIT-yellow.svg">
</p>

## What it does

- **Fit scoring** — compares a job's requirements with your resume, with reasoning and concrete gaps.
- **Scam detection** — flags upfront fees, vague postings, and pressure tactics. It warns; it never hides a job.
- **Daily auto-fetch** — collects listings from ITviec and Remote OK, filters noise, then scores the rest.
- **Cover letters** — drafts from your resume and the fit analysis. You edit and send it.
- **Semantic search** — query your history in plain language, powered by `pgvector`.
- **Pipeline tracking** — approve/reject decisions, statuses, and a dashboard summary in one place.
- **Gmail inbox** *(opt-in, read-only)* — summarizes interview invites, rejections, and follow-ups.

## AI engineering highlights

- **Five focused agents** with versioned prompts, Pydantic output schemas, and a shared agent registry.
- **Provider abstraction** — the same code runs on Claude or local Ollama models.
- **Ensemble matching** — two local models vote; agreement yields a conservative score, disagreement is
  surfaced as `needs_review` instead of a silent guess.
- **Evidence-based scoring** — JD requirements and quotes are verified against the source text, then
  scored by a deterministic weighted rubric.
- **Full observability** — every run stores model, prompt version, latency, token usage, output, and errors.
- **Fail loud, keep the data** — jobs and resumes are saved before any AI call, so failures stay retryable.
- **Honest experiments** — hybrid retrieval and local-model calibration are documented with real numbers,
  including the negative results: [the hybrid-model journey](./docs/hybrid-model-journey.md).

## Architecture

```mermaid
flowchart LR
    UI[Next.js UI] <-->|REST| API[FastAPI]
    API --> SVC[Services] --> REPO[Repositories] --> DB[(PostgreSQL<br/>pgvector)]
    SVC --> REG[Agent registry] --> AG[Agents<br/>match · scam · CV · email · cover letter]
    AG --> LLM[Claude / Ollama / Gmail / job boards]
    SCH[APScheduler] --> Q[(task queue)] --> W[Worker process] --> REPO
```

- **Agents are a library, not a service** — plain Python classes coordinated by application services.
- **Scheduled work never blocks HTTP** — APScheduler only enqueues; a separate worker claims tasks with
  row locks and leases.

## Tech stack

FastAPI · SQLAlchemy (async) · Alembic · PostgreSQL + pgvector · APScheduler · Next.js 14 · TypeScript ·
Tailwind CSS · Claude API · Ollama

## Run locally

Requires Docker, Python, Node.js, and Ollama for local AI features.

```bash
cd career-os/career-os

# 1. Configure
cp infrastructure/.env.example backend/.env

# 2. Database
cd infrastructure && docker compose up -d postgres && cd ..

# 3. Backend (terminal 1)
cd backend
pip install -r requirements.txt
alembic upgrade head
uvicorn app.main:app --reload --port 8000

# 4. Worker (terminal 2) — optional, enables scheduled collection
cd backend && python -m app.worker

# 5. Frontend (terminal 3)
cd frontend
cp .env.local.example .env.local
npm install && npm run dev   # http://localhost:3000
```

Cover-letter drafting needs an Anthropic API key. Local matching needs Ollama with the configured models.

## Project layout

```
career-os/career-os/
├── frontend/         Next.js + Tailwind, typed REST client
├── backend/app/      api · services · agents · repositories · models · schemas
├── backend/evals/    matching, retrieval, and RAG experiments
├── backend/tests/    unit + integration tests
└── infrastructure/   docker-compose + env examples
```

## More

- [Hybrid-model journey — why matching has 3 modes, with real numbers](./docs/hybrid-model-journey.md)
- Backend evaluation reports: `career-os/career-os/backend/evals/`

## License

[MIT](./LICENSE) © 2026 Kemchan
