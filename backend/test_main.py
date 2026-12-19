import asyncio

from fastapi.testclient import TestClient

import main


def test_health():
    client = TestClient(main.app)
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_orchestration_requires_token(monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "test-key")
    monkeypatch.delenv("SENTINEL_GATEWAY_TOKEN", raising=False)
    client = TestClient(main.app)
    response = client.post("/v1/orchestrate", json={"task": "Analyse cette architecture de sécurité"})
    assert response.status_code == 503


def test_orchestration_rejects_wrong_token(monkeypatch):
    monkeypatch.setenv("SENTINEL_GATEWAY_TOKEN", "expected")
    client = TestClient(main.app)
    response = client.post(
        "/v1/orchestrate",
        headers={"Authorization": "Bearer wrong"},
        json={"task": "Analyse cette architecture de sécurité"},
    )
    assert response.status_code == 401


def test_orchestration_runs_selected_agents(monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "test-key")
    monkeypatch.setenv("SENTINEL_GATEWAY_TOKEN", "expected")
    main._hits.clear()

    async def fake_call_provider(client, provider, task, agent_id):
        return {"agent": agent_id, "provider": provider, "model": "test-model", "content": "Analyse simulée."}

    monkeypatch.setattr(main, "call_provider", fake_call_provider)
    client = TestClient(main.app)
    response = client.post(
        "/v1/orchestrate",
        headers={"Authorization": "Bearer expected"},
        json={"task": "Analyse cette architecture de sécurité", "agents": ["research", "critic"]},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["requested"] == 2
    assert data["completed"] == 2
    assert [item["agent"] for item in data["results"]] == ["research", "critic"]


def test_orchestration_rejects_too_short_task(monkeypatch):
    monkeypatch.setenv("SENTINEL_GATEWAY_TOKEN", "expected")
    client = TestClient(main.app)
    response = client.post(
        "/v1/orchestrate",
        headers={"Authorization": "Bearer expected"},
        json={"task": "court"},
    )
    assert response.status_code == 422


def test_search_requires_token(monkeypatch):
    monkeypatch.delenv("SENTINEL_GATEWAY_TOKEN", raising=False)
    client = TestClient(main.app)
    response = client.get("/v1/search", params={"q": "cybersecurity"})
    assert response.status_code == 503


def test_supervisor_receives_worker_analyses(monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "test-key")
    monkeypatch.setenv("SENTINEL_GATEWAY_TOKEN", "expected")
    main._hits.clear()
    observed = {}

    async def fake_call_provider(client, provider, task, agent_id):
        observed[agent_id] = task
        return {"agent": agent_id, "provider": provider, "model": "test-model", "content": "Analyse " + agent_id}

    monkeypatch.setattr(main, "call_provider", fake_call_provider)
    client = TestClient(main.app)
    response = client.post(
        "/v1/orchestrate",
        headers={"Authorization": "Bearer expected"},
        json={"task": "Analyse cette architecture de sécurité", "agents": ["research", "security", "synth"]},
    )
    assert response.status_code == 200
    assert "Analyse research" in observed["synth"]
    assert "Analyse security" in observed["synth"]
    assert response.json()["completed"] == 3


def test_multi_provider_distribution(monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "openai-test")
    monkeypatch.setenv("MISTRAL_API_KEY", "mistral-test")
    monkeypatch.setenv("SENTINEL_GATEWAY_TOKEN", "expected")
    main._hits.clear()
    observed = []

    async def fake_call_provider(client, provider, task, agent_id):
        observed.append((agent_id, provider))
        return {"agent": agent_id, "provider": provider, "model": "test-model", "content": "Analyse " + agent_id}

    monkeypatch.setattr(main, "call_provider", fake_call_provider)
    client = TestClient(main.app)
    response = client.post(
        "/v1/orchestrate",
        headers={"Authorization": "Bearer expected"},
        json={"task": "Compare cette architecture technique", "agents": ["research", "security", "critic", "synth"], "providers": ["openai", "mistral"]},
    )
    assert response.status_code == 200
    assert ("research", "openai") in observed
    assert ("security", "mistral") in observed
    assert ("critic", "openai") in observed
    assert ("synth", "openai") in observed

def test_claude_adapter_protocol(monkeypatch):
    monkeypatch.setenv("ANTHROPIC_API_KEY", "claude-test")
    captured = {}
    class FakeResponse:
        def raise_for_status(self): pass
        def json(self): return {"content": [{"type": "text", "text": "Réponse Claude"}]}
    class FakeClient:
        async def post(self, url, **kwargs):
            captured.update(url=url, **kwargs)
            return FakeResponse()
    result = asyncio.run(main.call_provider(FakeClient(), "claude", "mission", "research"))
    assert captured["url"].endswith("/messages")
    assert captured["headers"]["anthropic-version"] == "2023-06-01"
    assert result["content"] == "Réponse Claude"

def test_gemini_adapter_protocol(monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "gemini-test")
    captured = {}
    class FakeResponse:
        def raise_for_status(self): pass
        def json(self): return {"candidates": [{"content": {"parts": [{"text": "Réponse Gemini"}]}}]}
    class FakeClient:
        async def post(self, url, **kwargs):
            captured.update(url=url, **kwargs)
            return FakeResponse()
    result = asyncio.run(main.call_provider(FakeClient(), "gemini", "mission", "research"))
    assert captured["url"].endswith(":generateContent")
    assert captured["headers"]["x-goog-api-key"] == "gemini-test"
    assert result["content"] == "Réponse Gemini"

def test_perplexity_adapter_protocol(monkeypatch):
    monkeypatch.setenv("PERPLEXITY_API_KEY", "pplx-test")
    captured = {}
    class FakeResponse:
        def raise_for_status(self): pass
        def json(self): return {"choices": [{"message": {"content": "Réponse Perplexity"}}]}
    class FakeClient:
        async def post(self, url, **kwargs):
            captured.update(url=url, **kwargs)
            return FakeResponse()
    result = asyncio.run(main.call_provider(FakeClient(), "perplexity", "mission", "research"))
    assert captured["url"].endswith("/chat/completions")
    assert result["content"] == "Réponse Perplexity"
