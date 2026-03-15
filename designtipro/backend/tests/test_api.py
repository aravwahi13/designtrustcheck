import os
import pytest

from app import app
from config import MODEL_PATH
from seed import init_db


@pytest.fixture(scope="module")
def client():
    init_db()
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_index_page(client):
    resp = client.get("/")
    assert resp.status_code == 200


def test_api_analyze(client):
    if not MODEL_PATH.exists():
        pytest.skip("Model not trained yet.")
    payload = {"review_text": "Great quality and fast delivery.", "rating": 5}
    resp = client.post("/api/analyze", json=payload)
    assert resp.status_code == 200
    data = resp.get_json()
    assert "label" in data
    assert "trust_score" in data
