# ADR 0002: Synchronous SQLAlchemy

## Status

Accepted

## Context

The first backend phase requires stable CRUD operations, PostgreSQL integration, Alembic migrations, and integration tests.

FastAPI supports both synchronous and asynchronous database access. However, asynchronous SQLAlchemy adds extra complexity around sessions, migrations, testing, and debugging.

## Decision

Use synchronous SQLAlchemy 2 for Phase 1.

The backend uses:

- SQLAlchemy 2 ORM models.
- Synchronous database sessions.
- Alembic migrations.
- PostgreSQL as the database engine.

## Consequences

Positive:

- Simpler database session management.
- Easier Alembic integration.
- Easier debugging.
- Easier integration testing.
- Good fit for the current CRUD-focused phase.

Negative:

- Request handlers are not fully async end-to-end.
- If the platform later requires high concurrency for database-heavy operations, this decision may need to be revisited.

## Alternatives Considered

### Async SQLAlchemy

Rejected for Phase 1 because it adds complexity without a current performance requirement.

### Raw SQL

Rejected because ORM models and migrations provide better maintainability for this project.
