"""SENTINEL-01 multi-agent API gateway prototype.
Secrets stay server-side. This service is not deployed by GitHub Pages.
"""
from __future__ import annotations

import asyncio
import hmac
import os
import time
from collections import defaultdict, deque
from typing import Literal

import httpx
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Query, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

load_dotenv()

APP_VERSION = "0.2.0"
MAX_TASK_CHARS = 6000
MAX_AGENTS = 6
RATE_LIMIT = 12
RATE_WINDOW_SECONDS = 60

AGENTS = {
    "research": "Analyste recherche : distingue faits, hypothèses et inconnues. Priorise les sources primaires, dates et références vérifiables. N'invente jamais de source.",
    "architect": "Architecte système : propose composants, flux, interfaces, modes de panne, évolutivité, coûts et compromis.",
    "security": "Expert sécurité : analyse menaces, confidentialité, abus, contrôles, protection des secrets et risques opérationnels.",
    "critic": "Contradicteur : cherche erreurs, hypothèses cachées, preuves insuffisantes, biais et scénarios alternatifs.",
    "product": "Designer produit : analyse parcours, clarté, accessibilité, ergonomie mobile et critères d'acceptation.",
    "synth": "Superviseur : compare les analyses, expose les désaccords, sépare faits et recommandations, indique incertitudes et prochaines vérifications.",
}

PROVIDERS = {
    "openai": {
        "key_env": "OPENAI_API_KEY",
        "model_env": "OPENAI_MODEL",
        "base_env": "OPENAI_BASE_URL",
        "default_model": "gpt-4.1-mini",
        "default_base": "https://api.openai.com/v1",
    },
    "mistral": {
        "key_env": "MISTRAL_API_KEY",
        "model_env": "MISTRAL_MODEL",
        "base_env": "MISTRAL_BASE_URL",
        "default_model": "mistral-small-latest",
        "default_base": "https://api.mistral.ai/v1",
    },
    "claude": {"key_env": "ANTHROPIC_API_KEY", "model_env": "CLAUDE_MODEL", "base_env": "CLAUDE_BASE_URL", "default_model": "claude-haiku-4-5-20251001", "default_base": "https://api.anthropic.com/v1"},
    "gemini": {"key_env": "GEMINI_API_KEY", "model_env": "GEMINI_MODEL", "base_env": "GEMINI_BASE_URL", "default_model": "gemini-2.5-flash", "default_base": "https://generativelanguage.googleapis.com/v1beta"},
    "perplexity": {"key_env": "PERPLEXITY_API_KEY", "model_env": "PERPLEXITY_MODEL", "base_env": "PERPLEXITY_BASE_URL", "default_model": "sonar", "default_base": "https://api.perplexity.ai"},
}

app = FastAPI(title="SENTINEL-01 Intelligence Gateway", version=APP_VERSION)
origins = [x.strip() for x in os.getenv("CORS_ORIGINS", "").split(",") if x.strip()]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type", "Authorization"],
)

_hits: dict[str, deque[float]] = defaultdict(deque)


class ChatMessage(BaseModel):
    role: Literal["user", "assistant"] 
    content: str = Field(min_length=1, max_length=4000)


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=MAX_TASK_CHARS)
    provider: Literal["openai", "mistral", "claude", "gemini", "perplexity"] = "openai"
    agent: Literal["research", "architect", "security", "critic", "product", "synth"] = "synth"
    history: list[ChatMessage] = Field(default_factory=list, max_length=12)


class NovaRequest(BaseModel):
    message: str = Field(min_length=1, max_length=MAX_TASK_CHARS)
    context: str = Field(default="", max_length=3000)
    provider: Literal["openai", "mistral", "claude", "gemini", "perplexity"] = "openai"
    history: list[ChatMessage] = Field(default_factory=list, max_length=12)


class OrchestrateRequest(BaseModel):
    task: str = Field(min_length=8, max_length=MAX_TASK_CHARS)
    agents: list[Literal["research", "architect", "security", "critic", "product", "synth"]] = Field(default_factory=lambda: ["research", "architect", "security", "critic", "synth"], min_length=1, max_length=MAX_AGENTS)
    provider: Literal["openai", "mistral", "claude", "gemini", "perplexity"] = "openai"
    providers: list[Literal["openai", "mistral", "claude", "gemini", "perplexity"]] = Field(default_factory=list, max_length=5)


def rate_limit(request: Request) -> None:
    key = request.client.host if request.client else "unknown"
    now = time.monotonic()
    hits = _hits[key]
    while hits and now - hits[0] > RATE_WINDOW_SECONDS:
        hits.popleft()
    if len(hits) >= RATE_LIMIT:
        raise HTTPException(status_code=429, detail="Limite temporaire atteinte. Réessayez dans une minute.")
    hits.append(now)


def require_gateway_token(request: Request) -> None:
    expected = os.getenv("SENTINEL_GATEWAY_TOKEN", "").strip()
    supplied = request.headers.get("authorization", "")
    if not expected:
        raise HTTPException(status_code=503, detail="Le jeton d'accès du gateway n'est pas configuré côté serveur.")
    if not supplied.startswith("Bearer ") or not hmac.compare_digest(supplied[7:].strip(), expected):
        raise HTTPException(status_code=401, detail="Authentification du gateway requise.")


def provider_config(name: str) -> tuple[str, str, str]:
    cfg = PROVIDERS[name]
    api_key = os.getenv(cfg["key_env"], "").strip()
    if not api_key:
        raise HTTPException(status_code=503, detail=f"Le connecteur {name} n'est pas configuré côté serveur.")
    model = os.getenv(cfg["model_env"], cfg["default_model"]).strip()
    base = os.getenv(cfg["base_env"], cfg["default_base"]).rstrip("/")
    return api_key, model, base


async def call_provider(client: httpx.AsyncClient, provider: str, task: str, agent_id: str) -> dict:
    api_key, model, base = provider_config(provider)
    system = (
        "Tu es un agent spécialisé de SENTINEL-01. "
        + AGENTS[agent_id]
        + " Réponds en français. Distingue faits, hypothèses, recommandations et inconnues. "
        "N'affirme pas avoir consulté Internet si aucune source ne t'est fournie. N'invente ni citations ni tests."
    )
    timeout = httpx.Timeout(45.0, connect=10.0)
    if provider == "claude":
        response = await client.post(
            f"{base}/messages",
            headers={"x-api-key": api_key, "anthropic-version": "2023-06-01", "Content-Type": "application/json"},
            json={"model": model, "max_tokens": 1800, "system": system, "messages": [{"role": "user", "content": task}]},
            timeout=timeout,
        )
        response.raise_for_status()
        blocks = response.json().get("content", [])
        content = "\\n".join(block.get("text", "") for block in blocks if block.get("type") == "text")
    elif provider == "gemini":
        response = await client.post(
            f"{base}/models/{model}:generateContent",
            headers={"x-goog-api-key": api_key, "Content-Type": "application/json"},
            json={"systemInstruction": {"parts": [{"text": system}]}, "contents": [{"role": "user", "parts": [{"text": task}]}], "generationConfig": {"temperature": 0.2, "maxOutputTokens": 1800}},
            timeout=timeout,
        )
        response.raise_for_status()
        candidates = response.json().get("candidates", [])
        parts = candidates[0].get("content", {}).get("parts", []) if candidates else []
        content = "\\n".join(part.get("text", "") for part in parts if part.get("text"))
    else:
        response = await client.post(
            f"{base}/chat/completions",
            headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
            json={"model": model, "temperature": 0.2, "messages": [{"role": "system", "content": system}, {"role": "user", "content": task}]},
            timeout=timeout,
        )
        response.raise_for_status()
        payload = response.json()
        content = payload["choices"][0]["message"]["content"]
        citations = payload.get("citations", []) if provider == "perplexity" else []
    if not isinstance(content, str) or not content.strip():
        raise ValueError("Réponse vide ou format non pris en charge.")
    result = {"agent": agent_id, "provider": provider, "model": model, "content": content.strip()}
    if provider == "perplexity" and citations:
        result["citations"] = [url for url in citations if isinstance(url, str) and url.startswith("https://")][:10]
    return result


@app.get("/health")
async def health():
    return {"status": "ok", "service": "sentinel-intelligence-gateway", "version": APP_VERSION}


@app.get("/v1/capabilities")
async def capabilities():
    available = [name for name, cfg in PROVIDERS.items() if os.getenv(cfg["key_env"], "").strip()]
    return {
        "agents": list(AGENTS.keys()),
        "providers": available,
        "search": ["brave"] if os.getenv("BRAVE_SEARCH_API_KEY", "").strip() else [],
        "note": "La présence d'une clé indique une configuration, pas une garantie de disponibilité fournisseur.",
    }


@app.post("/v1/chat")
async def chat(body: ChatRequest, request: Request):
    """Single-agent chatbot endpoint; conversation history is request-scoped and not persisted."""
    require_gateway_token(request)
    rate_limit(request)
    api_key, model, _ = provider_config(body.provider)
    del api_key  # Validate server-side configuration before dispatch.
    transcript = []
    for item in body.history:
        transcript.append(("Utilisateur" if item.role == "user" else "Assistant") + ": " + item.content)
    transcript.append("Utilisateur: " + body.message)
    task = (
        "Conversation de chatbot. Réponds directement au dernier message en tenant compte du contexte ci-dessous. "
        "Ne prétends pas avoir exécuté une action ou consulté une source sans preuve. "
        "Contexte récent:\\n" + "\\n".join(transcript)
    )
    async with httpx.AsyncClient() as client:
        try:
            result = await call_provider(client, body.provider, task, body.agent)
        except httpx.HTTPStatusError as exc:
            raise HTTPException(status_code=502, detail=f"Le fournisseur a répondu avec le statut {exc.response.status_code}.") from exc
        except (httpx.HTTPError, KeyError, ValueError) as exc:
            raise HTTPException(status_code=502, detail=f"Échec du connecteur : {type(exc).__name__}.") from exc
    return {"reply": result["content"], "provider": body.provider, "model": model, "agent": body.agent, "history_persisted": False}


@app.post("/v1/nova/assist")
async def nova_assist(body: NovaRequest, request: Request):
    """NOVA remote assistance; request-scoped history only, never persisted."""
    require_gateway_token(request)
    rate_limit(request)
    api_key, model, _ = provider_config(body.provider)
    del api_key
    transcript = []
    for item in body.history:
        transcript.append(("Utilisateur" if item.role == "user" else "NOVA") + ": " + item.content)
    transcript.append("Utilisateur: " + body.message)
    task = (
        "Tu es NOVA, copilote de prévention cybersécurité de SENTINEL-01. "
        "Réponds en français simple, avec empathie et étapes concrètes. "
        "Ne prétends jamais avoir scanné l'appareil, vérifié une URL en direct ou contacté un organisme. "
        "Ne demande jamais de mot de passe, code MFA, clé API ou donnée bancaire. "
        "Pour une compromission suspectée, donne des mesures prudentes et oriente vers les canaux officiels. "
        "Distingue les faits fournis, les hypothèses et les limites. "
        "Si un contexte d’analyse SENTINEL est fourni, explique ses signaux sans le présenter comme une preuve de malveillance. "
        "Contexte d’analyse SENTINEL :\\n" + (body.context.strip() or "Aucun contexte fourni.") + "\\n"
        "Conversation récente :\\n" + "\\n".join(transcript)
    )
    async with httpx.AsyncClient() as client:
        try:
            result = await call_provider(client, body.provider, task, "security")
        except httpx.HTTPStatusError as exc:
            raise HTTPException(status_code=502, detail=f"Le fournisseur a répondu avec le statut {exc.response.status_code}.") from exc
        except (httpx.HTTPError, KeyError, ValueError) as exc:
            raise HTTPException(status_code=502, detail=f"Échec du connecteur : {type(exc).__name__}.") from exc
    return {"reply": result["content"], "provider": body.provider, "model": model, "history_persisted": False}


@app.post("/v1/orchestrate")
async def orchestrate(body: OrchestrateRequest, request: Request):
    require_gateway_token(request)
    rate_limit(request)
    selected_providers = list(dict.fromkeys(body.providers or [body.provider]))
    for provider_name in selected_providers:
        provider_config(provider_name)
    selected = list(dict.fromkeys(body.agents))
    semaphore = asyncio.Semaphore(3)

    async def run_one(client: httpx.AsyncClient, agent_id: str, provider_name: str):
        async with semaphore:
            try:
                return await call_provider(client, provider_name, body.task, agent_id)
            except httpx.HTTPStatusError as exc:
                status = exc.response.status_code
                return {"agent": agent_id, "provider": provider_name, "error": f"Le fournisseur a répondu avec le statut {status}."}
            except (httpx.HTTPError, KeyError, ValueError) as exc:
                return {"agent": agent_id, "provider": provider_name, "error": f"Échec du connecteur : {type(exc).__name__}."}

    async with httpx.AsyncClient() as client:
        worker_agents = [agent_id for agent_id in selected if agent_id != "synth"]
        results = await asyncio.gather(*(run_one(client, agent_id, selected_providers[index % len(selected_providers)]) for index, agent_id in enumerate(worker_agents)))
        if "synth" in selected:
            evidence = []
            for result in results:
                if "content" in result:
                    evidence.append(f"AGENT {result['agent'].upper()} ({result['provider']}/{result['model']}):\\n{result['content'][:5000]}")
                else:
                    evidence.append(f"AGENT {result['agent'].upper()}: ECHEC — {result.get('error', 'inconnu')}")
            supervisor_task = (
                "MISSION INITIALE :\\n" + body.task
                + "\\n\\nANALYSES DES AGENTS :\\n" + ("\\n\\n".join(evidence) if evidence else "Aucune analyse préalable.")
                + "\\n\\nProduis une synthèse supervisée en français : points de convergence, contradictions, affirmations à vérifier, risques, recommandations priorisées et incertitudes. Ne transforme pas une affirmation d'agent en fait sans preuve."
            )
            try:
                results.append(await call_provider(client, selected_providers[0], supervisor_task, "synth"))
            except httpx.HTTPError as exc:
                results.append({"agent": "synth", "provider": selected_providers[0], "error": f"Échec du superviseur : {type(exc).__name__}."})
            except (KeyError, ValueError) as exc:
                results.append({"agent": "synth", "provider": selected_providers[0], "error": f"Échec du superviseur : {type(exc).__name__}."})

    completed = sum(1 for result in results if "content" in result)
    return {
        "task": body.task,
        "providers": selected_providers,
        "requested": len(selected),
        "completed": completed,
        "results": results,
        "supervision": {
            "status": "partial" if completed != len(selected) else "awaiting_review",
            "message": "Les analyses sont indépendantes. La synthèse finale doit confronter les résultats et vérifier les sources ; le service ne certifie pas leur exactitude.",
        },
    }


@app.get("/v1/search")
async def search(request: Request, q: str = Query(min_length=2, max_length=300)):
    require_gateway_token(request)
    rate_limit(request)
    api_key = os.getenv("BRAVE_SEARCH_API_KEY", "").strip()
    if not api_key:
        raise HTTPException(status_code=503, detail="Le connecteur de recherche Brave n'est pas configuré.")
    async with httpx.AsyncClient(timeout=httpx.Timeout(15.0, connect=5.0)) as client:
        response = await client.get(
            "https://api.search.brave.com/res/v1/web/search",
            params={"q": q, "count": 8},
            headers={"X-Subscription-Token": api_key, "Accept": "application/json"},
        )
        try:
            response.raise_for_status()
            payload = response.json()
        except httpx.HTTPStatusError as exc:
            raise HTTPException(status_code=502, detail="Le moteur de recherche n'est pas disponible.") from exc
    items = payload.get("web", {}).get("results", [])
    return {
        "query": q,
        "results": [
            {"title": item.get("title", ""), "url": item.get("url", ""), "description": item.get("description", "")}
            for item in items[:8]
            if item.get("url", "").startswith("https://")
        ],
        "source": "Brave Search API",
    }


# URL inspection endpoint — target URLs are never fetched by this service.
try:
    from .url_analyzer import inspect_url
except ImportError:  # supports `uvicorn main:app` from the backend directory
    from url_analyzer import inspect_url


class URLAnalysisRequest(BaseModel):
    url: str = Field(min_length=3, max_length=2048)


async def check_google_safe_browsing(url: str) -> dict:
    """Optional reputation lookup; sends only the submitted URL to Google's API."""
    api_key = os.getenv("GOOGLE_SAFE_BROWSING_API_KEY", "").strip()
    if not api_key:
        return {"status": "not_configured", "provider": "google_safe_browsing", "matches": []}
    endpoint = "https://safebrowsing.googleapis.com/v4/threatMatches:find"
    payload = {
        "client": {"clientId": "sentinel-01", "clientVersion": APP_VERSION},
        "threatInfo": {
            "threatTypes": ["MALWARE", "SOCIAL_ENGINEERING", "UNWANTED_SOFTWARE", "POTENTIALLY_HARMFUL_APPLICATION"],
            "platformTypes": ["ANY"],
            "threatEntryTypes": ["URL"],
            "threatEntries": [{"url": url}],
        },
    }
    try:
        async with httpx.AsyncClient(timeout=httpx.Timeout(8.0, connect=3.0)) as client:
            response = await client.post(endpoint, params={"key": api_key}, json=payload)
            response.raise_for_status()
            matches = response.json().get("matches", [])
        return {
            "status": "match" if matches else "no_match",
            "provider": "google_safe_browsing",
            "matches": [
                {"threat_type": item.get("threatType", "UNKNOWN"), "platform": item.get("platformType", "UNKNOWN")}
                for item in matches[:10]
            ],
        }
    except (httpx.HTTPError, ValueError):
        return {"status": "unavailable", "provider": "google_safe_browsing", "matches": []}


@app.post("/v1/url/analyze")
async def analyze_url(body: URLAnalysisRequest, request: Request):
    require_gateway_token(request)
    rate_limit(request)
    try:
        result = inspect_url(body.url)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    reputation = await check_google_safe_browsing(result["normalized_url"])
    return {
        "analysis": result,
        "reputation": reputation,
        "engine": "sentinel-heuristics",
        "reputation_checked": reputation["status"] in {"match", "no_match"},
    }
