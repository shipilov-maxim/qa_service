import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.pool import StaticPool

from src.main import app
from src.api.deps import get_db
from src.models.base import Base

SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base.metadata.create_all(bind=engine)


@pytest.fixture
def db_session():
    session: Session = TestingSessionLocal()
    try:
        yield session
    finally:
        session.close()


@pytest.fixture
def client(db_session):
    def _get_test_db():
        try:
            yield db_session
        finally:
            pass

    app.dependency_overrides[get_db] = _get_test_db
    return TestClient(app)


def test_flow(client):
    r1 = client.post("/questions/", json={"text": "Q1"})
    assert r1.status_code == 201
    qid = r1.json()["id"]

    r2 = client.post(f"/answers/questions/{qid}/", json={"user_id": "u1", "text": "A1"})
    assert r2.status_code == 201

    r3 = client.get(f"/questions/{qid}")

    assert r3.status_code == 200
    assert len(r3.json()["answers"]) == 1

    r4 = client.delete(f"/questions/{qid}")
    assert r4.status_code == 204

    r5 = client.get(f"/questions/{qid}")
    assert r5.status_code == 404
