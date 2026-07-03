# Changelog

All notable changes to DataSentinel will be documented in this file.

## 0.1.0 - Phase 1 Backend Base

### Added

- FastAPI backend application.
- PostgreSQL database integration.
- SQLAlchemy 2 configuration.
- Alembic migration setup.
- Initial `Project` SQLAlchemy model.
- Project creation endpoint.
- Project listing endpoint.
- Project retrieval endpoint.
- Project update endpoint.
- Project deletion endpoint.
- Healthcheck endpoint.
- Docker Compose setup for API and PostgreSQL.
- PostgreSQL healthcheck in Docker Compose.
- Pytest integration tests.
- Ruff linting and formatting configuration.
- Basic modular monolith backend structure:
  - `api/`
  - `core/`
  - `db/`
  - `models/`
  - `schemas/`
  - `services/`

### Changed

- Standardized backend execution through Docker Compose.
- Moved database access behind reusable dependencies.
- Updated Pydantic schemas to Pydantic v2 style.
- Updated project timestamps to timezone-aware datetime values.

### Fixed

- Import path issues caused by running commands from the wrong directory.
- Docker networking confusion between `db` and `localhost`.
- Alembic configuration issues.
- Ruff linting issues around imports, formatting, and FastAPI dependencies.
