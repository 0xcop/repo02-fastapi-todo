from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

def test_root():
    r = client.get("/")
    assert r.status_code==200 and r.json()["ok"] is True

def test_create_and_read():
    r = client.post("/todos", json={"text":"hello"})
    assert r.status_code==200
    todo_id = r.json()["id"]
    r2 = client.get(f"/todos/{todo_id}")
    assert r2.status_code==200 and r2.json()["text"] == "hello"
