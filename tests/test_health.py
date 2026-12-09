from fastapi.testclient import TestClient

from coworker.main import app

client = TestClient(app)


def test_liveness():
    response = client.get("/health/live")
    assert response.status_code == 200
    assert response.json() == {"status": "alive"}


def test_unconfigured_runtime_is_not_ready():
    response = client.get("/health/ready")
    assert response.status_code == 503


def test_docs_are_not_exposed():
    assert client.get("/docs").status_code == 404
