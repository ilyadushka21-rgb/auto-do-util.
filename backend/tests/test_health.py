from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_returns_ok():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "service": "automotive-api"}


def test_readiness_confirms_postgres_connection():
    response = client.get("/health/ready")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "database": "connected"}


def test_api_root_returns_versioned_api():
    response = client.get("/api/v1")
    assert response.status_code == 200
    assert response.json() == {"message": "Automotive AI Platform API", "version": "v1"}
