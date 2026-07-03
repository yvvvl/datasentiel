# ADR 0003: Docker-first Development Workflow

## Status

Accepted

## Context

During Phase 1, several issues appeared because commands were executed from different environments:

- FastAPI was sometimes run locally.
- PostgreSQL was running in Docker.
- Alembic was sometimes run locally.
- Pytest was sometimes run locally.

This caused connection and import problems, especially around the database hostname:

```text
db
```

The hostname `db` only exists inside the Docker Compose network.

## Decision

Use a Docker-first workflow for backend development.

Backend commands should be executed from the `backend/` directory through Docker Compose.

Examples:

```powershell
docker compose up -d --build
docker compose run --rm api alembic upgrade head
docker compose run --rm api python -m pytest -q
docker compose run --rm api ruff check .
```

## Consequences

Positive:

- Consistent Python version.
- Consistent database hostname.
- Consistent dependency environment.
- Fewer local machine setup issues.
- Easier onboarding.

Negative:

- Docker must be running.
- First build can take longer.
- Developers need to remember to run commands from `backend/`.

## Alternatives Considered

### Local-first development

Rejected for Phase 1 because it created repeated environment mismatch issues.

### Hybrid local/Docker workflow

Rejected for now because it increases confusion. It may be revisited once the project is more mature.
