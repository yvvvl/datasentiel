from collections.abc import Generator

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import delete
from sqlalchemy.orm import Session

from app.db.session import SessionLocal
from app.main import app
from app.models.project import Project


@pytest.fixture(autouse=True)
def clean_projects() -> Generator[None, None, None]:
    with SessionLocal() as db:
        db.execute(delete(Project))
        db.commit()

    yield

    with SessionLocal() as db:
        db.execute(delete(Project))
        db.commit()


@pytest.fixture
def client() -> TestClient:
    return TestClient(app)


@pytest.fixture
def db_session() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
