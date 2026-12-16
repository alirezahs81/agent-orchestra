from fastapi.testclient import TestClient

from agent_orchestra.api import app

client = TestClient(app)


def test_health():
    resp = client.get("/health")
    assert resp.status_code == 200
    data = resp.json()
    assert data["status"] == "ok"


def test_run_endpoint():
    resp = client.post(
        "/run",
        json={"goal": "Explain multi-agent systems in one paragraph", "evaluate": True},
    )
    assert resp.status_code == 200
    data = resp.json()
    assert "plan" in data
    assert "research" in data
    assert "critique" in data
    assert "final" in data
    assert "summary" in data
    assert len(data["final"]) > 10
    assert data.get("evaluation") is not None
    assert "score" in data["evaluation"]
    assert "method" in data["evaluation"]


def test_run_with_llm_judge_flag():
    resp = client.post(
        "/run",
        json={
            "goal": "Explain multi-agent systems briefly",
            "evaluate": True,
            "use_llm_judge": True,
        },
    )
    assert resp.status_code == 200
    data = resp.json()
    assert data.get("evaluation") is not None


def test_run_without_evaluation():
    resp = client.post(
        "/run",
        json={"goal": "Explain multi-agent systems briefly", "evaluate": False},
    )
    assert resp.status_code == 200
    data = resp.json()
    assert data.get("evaluation") is None


def test_run_validation():
    resp = client.post("/run", json={"goal": "ab"})  # too short
    assert resp.status_code == 422
