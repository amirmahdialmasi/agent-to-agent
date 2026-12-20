# Backend (M1 — Foundation)

FastAPI application that provides the foundation for the AI Coding Orchestrator.

## Scope

This package contains **only M1** functionality:

- FastAPI application factory and lifespan management.
- Centralised configuration via `pydantic-settings`.
- SQLite persistence infrastructure (async SQLAlchemy + `aiosqlite`).
- Health and application information endpoints.
- CORS configuration for the Vite frontend.

OpenCode integration, prompt organisation, planning, execution, debugging and delivery
belong to later milestones and are intentionally **not** implemented here. The `clients`,
`services` and `orchestrator` packages are empty placeholders that establish the module
layout described in the root README.

## Layout

```
app/
  main.py            # create_app() factory + ASGI entry point
  config.py          # Settings / get_settings()
  api/
    deps.py          # request-scoped database dependencies
    routes/          # health.py, info.py
  database/
    base.py          # declarative base
    models.py        # workflow state enum + Workflow table
    session.py       # Database class (engine, sessions, init, health checks)
  schemas/           # Pydantic response models
  clients/           # placeholder (M2)
  services/          # placeholder (M2+)
  orchestrator/      # placeholder (M3+)
tests/               # pytest suite
```

## Running

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload
```

Or from this directory: `.\.venv\Scripts\python.exe app\main.py`.

Configuration is read from environment variables prefixed with `ORCH_` (or a `.env`
file in this directory). See `app/config.py` for all options.

## Tests

```powershell
.\.venv\Scripts\python.exe -m pytest
```
