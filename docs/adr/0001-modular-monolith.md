# ADR 0001: Modular Monolith Architecture

## Status

Accepted

## Context

DataSentinel is a portfolio project for data quality analysis and data drift detection.

The system will eventually include project management, CSV dataset versioning, data profiling, quality scoring, drift comparison, anomaly detection, and a dashboard.

At this stage, the project does not need microservices. The priority is to keep the architecture simple, testable, and easy to evolve.

## Decision

Use a modular monolith.

The backend is organized by responsibility:

```text
api/
core/
db/
models/
schemas/
services/
```

Responsibilities:

- `api/`: HTTP endpoints.
- `schemas/`: request and response contracts.
- `services/`: business logic.
- `models/`: database models.
- `db/`: database session and dependencies.
- `core/`: application configuration.

## Consequences

Positive:

- Lower operational complexity.
- Easier local development.
- Easier testing.
- Clear separation of concerns.
- Good foundation for future data analysis features.

Negative:

- All backend features are deployed together.
- Module boundaries must be maintained intentionally.

## Alternatives Considered

### Microservices

Rejected for Phase 1 because they would add unnecessary operational complexity.

### Single-file FastAPI app

Rejected because it would not scale well as dataset profiling, drift detection, and anomaly detection are added.
