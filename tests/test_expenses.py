from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200


def test_get_expenses():
    response = client.get("/expenses")
    assert response.status_code == 200


def test_total_expenses():
    response = client.get("/expenses/total")
    assert response.status_code == 200


def test_monthly_summary():
    response = client.get("/summary/monthly?month=2026-08")
    assert response.status_code == 200


def test_delete_nonexistent():
    response = client.delete("/expenses/99999")
    assert response.status_code == 404