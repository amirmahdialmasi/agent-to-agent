"""Configuration tests."""

from app.config import Settings, get_settings


def test_defaults_are_safe():
    settings = Settings()
    assert settings.app_name == "AI Coding Orchestrator"
    assert settings.api_prefix == "/api"
    assert settings.health_path == "/api/health"
    assert settings.database_url.startswith("sqlite+aiosqlite://")
    assert settings.request_timeout_seconds > 0
    assert "http://localhost:5173" in settings.cors_origins


def test_environment_variables_override_defaults(monkeypatch):
    monkeypatch.setenv("ORCH_APP_NAME", "Custom Orchestrator")
    monkeypatch.setenv("ORCH_API_PREFIX", "api/v2/")
    monkeypatch.setenv("ORCH_DEBUG", "true")
    monkeypatch.setenv("ORCH_CORS_ORIGINS", "http://one,http://two")

    settings = Settings()

    assert settings.app_name == "Custom Orchestrator"
    assert settings.api_prefix == "/api/v2"
    assert settings.debug is True
    assert settings.cors_origins == ["http://one", "http://two"]


def test_settings_are_cached():
    get_settings.cache_clear()
    first = get_settings()
    second = get_settings()
    assert first is second
    get_settings.cache_clear()
