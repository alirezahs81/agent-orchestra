import pytest
from fastapi.testclient import TestClient

from agent_orchestra.api import app

client = TestClient(app)


def test_health():
    resp = client.get("/health")
    assert resp.status_code == 200
    data = resp.json()
    assert data["status"] == "ok"


@pytest.mark.asyncio
async def test_run_endpoint():
    resp = client.post("/run", json={"goal": "Explain multi-agent systems in one paragraph"})
    assert resp.status_code == 200
    data = resp.json()
    assert "plan" in data
    assert "research" in data
    assert "critique" in data
    assert "final" in data
    assert len(data["final"]) > 10


def test_run_validation():
    resp = client.post("/run", json={"goal": "ab"})  # too short
    assert resp.status_code == 422
