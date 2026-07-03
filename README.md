# DataSentinel

DataSentinel is a full-stack portfolio project for dataset quality analysis and data drift detection.

The goal of the platform is to allow users to create dataset projects, upload CSV dataset versions, generate data profiles, compute explainable quality scores, compare versions for statistical drift, detect anomalies, and review results in a dashboard.

## Current Status

Current phase:

```text
Phase 1: Backend Base
```

Implemented:

- FastAPI backend.
- PostgreSQL database.
- SQLAlchemy 2 setup.
- Alembic migrations.
- Project model.
- Full Project CRUD.
- Healthcheck endpoint.
- Docker Compose local environment.
- Pytest integration tests.
- Ruff linting and formatting.

Not implemented yet:

- CSV upload.
- Dataset versioning.
- Data profiling.
- Data quality scoring.
- Data drift detection.
- Anomaly detection.
- React frontend.

## Tech Stack

Backend:

- Python 3.12
- FastAPI
- Pydantic
- PostgreSQL
- SQLAlchemy 2
- Alembic
- Pytest
- Ruff

Infrastructure:

- Docker Compose

Frontend:

- React
- TypeScript
- Vite

The frontend will be implemented in later phases.

## Repository Structure

```text
datasentinel/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── db/
│   │   ├── models/
│   │   ├── schemas/
│   │   └── services/
│   ├── alembic/
│   ├── tests/
│   ├── Dockerfile
│   ├── docker-compose.yml
│   ├── pyproject.toml
│   └── requirements.txt
├── docs/
│   └── adr/
├── frontend/
├── CHANGELOG.md
└── README.md
```

## Backend Architecture

The backend follows a modular monolith structure.

```text
API layer
  ↓
Schemas
  ↓
Services
  ↓
SQLAlchemy models
  ↓
PostgreSQL
```

Main modules:

- `api/`: HTTP routes and endpoint definitions.
- `schemas/`: Pydantic request and response contracts.
- `services/`: business logic and database operations.
- `models/`: SQLAlchemy ORM models.
- `db/`: database session, base model, and dependencies.
- `core/`: application configuration.

## Run the Backend

From the repository root:

```powershell
cd backend
docker compose up -d --build
```

The API will be available at:

```text
http://localhost:8000
```

Swagger documentation:

```text
http://localhost:8000/docs
```

## Healthcheck

```http
GET /health
```

Expected response:

```json
{
  "status": "ok"
}
```

## Project API

Base path:

```text
/api/v1/projects
```

Available endpoints:

```text
POST   /api/v1/projects
GET    /api/v1/projects
GET    /api/v1/projects/{project_id}
PUT    /api/v1/projects/{project_id}
DELETE /api/v1/projects/{project_id}
```

## Run Migrations Manually

From `backend/`:

```powershell
docker compose run --rm api alembic upgrade head
```

Check current migration:

```powershell
docker compose run --rm api alembic current
```

Check database tables:

```powershell
docker compose exec db psql -U postgres -d datasentinel -c "\dt"
```

Expected tables:

```text
alembic_version
projects
```

## Run Tests

From `backend/`:

```powershell
docker compose run --rm api python -m pytest -q
```

## Run Linting and Formatting Checks

From `backend/`:

```powershell
docker compose run --rm api ruff check .
docker compose run --rm api ruff format --check .
```

Apply formatting:

```powershell
docker compose run --rm api ruff format .
```

Apply automatic lint fixes:

```powershell
docker compose run --rm api ruff check . --fix
```

## Clean Rebuild From Scratch

This removes local PostgreSQL data.

Use it only when validating the full setup from an empty database.

```powershell
cd backend
docker compose down -v --remove-orphans
docker compose up -d --build
docker compose run --rm api alembic current
docker compose run --rm api python -m pytest -q
docker compose run --rm api ruff check .
docker compose run --rm api ruff format --check .
```

## Development Rules

- Work in small executable phases.
- Keep a modular monolith.
- Keep business logic outside route handlers.
- Use SQLAlchemy migrations with Alembic.
- Use type hints.
- Handle errors explicitly.
- Do not store full CSV files by default.
- Add tests for each feature.

## Phase 1 Completion Criteria

Phase 1 is considered complete when the following checks pass:

```powershell
cd backend
docker compose up -d --build
docker compose run --rm api alembic current
docker compose run --rm api python -m pytest -q
docker compose run --rm api ruff check .
docker compose run --rm api ruff format --check .
```

Expected result:

- API starts correctly.
- PostgreSQL is healthy.
- Alembic is at head.
- Project CRUD works.
- Tests pass.
- Ruff passes.
- Documentation exists.