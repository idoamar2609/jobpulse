from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

def test_health():
    assert client.get("/health").json() == {"status": "ok"}

def test_shorten_and_stats():
    r = client.post("/shorten", json={"url": "https://example.com/jobs/1"})
    assert r.status_code == 200
    code = r.json()["code"]
    assert client.get(f"/r/{code}").json()["clicks"] == 1
    assert client.get(f"/stats/{code}").json()["clicks"] == 1

def test_not_found():
    assert client.get("/stats/nope").status_code == 404
