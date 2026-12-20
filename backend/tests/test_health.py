"""Endpoint tests for liveness, readiness, info and CORS."""

from datetime import datetime

from httpx import AsyncClient

from app.database.session import Database


async def test_health_endpoint(client: AsyncClient):
    response = await client.get("/api/health")

    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"
    assert data["service"] == "AI Coding Orchestrator"
    assert data["version"]
    assert datetime.fromisoformat(data["timestamp"])


async def test_database_health_endpoint(client: AsyncClient):
    response = await client.get("/api/health/database")

    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"
    assert data["database"] == "sqlite"
    assert "workflows" in data["tables"]


async def test_database_failure_does_not_leak_internal_details(
    client: AsyncClient, test_database: Database, monkeypatch
):
    """A broken database must return 503 without exposing internal details."""

    async def failing_check():
        raise RuntimeError("secret path /srv/private/db.sqlite?token=abc123")

    monkeypatch.setattr(test_database, "healthcheck", failing_check)

    response = await client.get("/api/health/database")

    assert response.status_code == 503
    assert "secret path" not in response.text
    assert "/srv/private" not in response.text
    assert "token=abc123" not in response.text


async def test_info_endpoint(client: AsyncClient):
    response = await client.get("/api/info")

    assert response.status_code == 200
    data = response.json()
    assert data["milestone"] == "M1"
    assert data["api_prefix"] == "/api"
    assert "health" in data["capabilities"]
    assert "opencode" not in data["capabilities"]


async def test_unknown_route_is_not_fabricated(client: AsyncClient):
    """M1 must not expose OpenCode/session endpoints."""
    assert (await client.get("/api/sessions")).status_code == 404
    assert (await client.get("/api/models")).status_code == 404


async def test_cors_allows_configured_frontend(client: AsyncClient):
    response = await client.options(
        "/api/health",
        headers={
            "Origin": "http://testserver",
            "Access-Control-Request-Method": "GET",
        },
    )
    assert response.status_code == 200
    assert response.headers["access-control-allow-origin"] == "http://testserver"
