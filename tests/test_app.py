import os
import tempfile
import pytest
from app import app, init_db

@pytest.fixture()
def client(monkeypatch):
    fd, path = tempfile.mkstemp()
    os.close(fd)
    monkeypatch.setenv("DB_PATH", path)
    import app as module
    module.DB_PATH = path
    init_db()
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client
    os.unlink(path)

def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json["status"] == "healthy"

def test_create_and_list_issue(client):
    payload = {"student":"Asha","location":"Library","description":"Dustbin is full"}
    response = client.post("/api/issues", json=payload)
    assert response.status_code == 201
    assert response.json["status"] == "Pending"
    assert len(client.get("/api/issues").json) == 1

def test_validation_rejects_empty_fields(client):
    response = client.post("/api/issues", json={"student":"", "location":"Block A", "description":"Issue"})
    assert response.status_code == 400

def test_update_status(client):
    created = client.post("/api/issues", json={"student":"Asha","location":"Library","description":"Light not working"})
    issue_id = created.json["id"]
    response = client.patch(f"/api/issues/{issue_id}", json={"status":"Resolved"})
    assert response.status_code == 200
    assert response.json["status"] == "Resolved"

def test_invalid_status(client):
    created = client.post("/api/issues", json={"student":"Asha","location":"Library","description":"Leak"})
    response = client.patch(f"/api/issues/{created.json['id']}", json={"status":"Done"})
    assert response.status_code == 400

def test_metrics_endpoint(client):
    response = client.get("/metrics")
    assert response.status_code == 200
    assert b"campuspulse_http_requests_total" in response.data
