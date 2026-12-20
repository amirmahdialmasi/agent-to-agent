"""Application configuration.

Values are read from environment variables (prefix ``ORCH_``) and, optionally,
from a ``.env`` file in the backend working directory. Keeping configuration in
one typed object makes the application easy to test and prevents credentials or
environment-specific values from leaking into the frontend.
"""

import json
from functools import lru_cache
from typing import Annotated

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, NoDecode, SettingsConfigDict

from app import __version__


class Settings(BaseSettings):
    """All runtime settings for the orchestrator backend."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        env_prefix="ORCH_",
        case_sensitive=False,
        extra="ignore",
    )

    # Application metadata
    app_name: str = "AI Coding Orchestrator"
    app_version: str = __version__
    environment: str = "development"
    debug: bool = False

    # HTTP server / API
    api_prefix: str = "/api"
    host: str = "0.0.0.0"
    port: int = 8000
    request_timeout_seconds: float = Field(default=30.0, gt=0)

    # Persistence
    database_url: str = "sqlite+aiosqlite:///./data/orchestrator.db"
    database_echo: bool = False

    # Frontend access (Vite dev server by default)
    # NoDecode keeps a comma-separated env value from being JSON-decoded first.
    cors_origins: Annotated[list[str], NoDecode] = Field(
        default_factory=lambda: [
            "http://localhost:5173",
            "http://127.0.0.1:5173",
        ]
    )

    @field_validator("cors_origins", mode="before")
    @classmethod
    def _parse_cors_origins(cls, value):
        """Accept either JSON arrays or comma-separated origins from the env."""
        if isinstance(value, str):
            stripped = value.strip()
            if stripped.startswith("["):
                try:
                    decoded = json.loads(stripped)
                    if isinstance(decoded, list):
                        return decoded
                except json.JSONDecodeError:
                    pass
            return [origin.strip() for origin in stripped.split(",") if origin.strip()]
        return value

    @field_validator("api_prefix")
    @classmethod
    def _normalise_api_prefix(cls, value: str) -> str:
        """Accept ``api``, ``/api`` or ``/api/`` and store a clean ``/api``."""
        prefix = value.strip()
        if prefix and not prefix.startswith("/"):
            prefix = f"/{prefix}"
        return prefix.rstrip("/")

    @property
    def health_path(self) -> str:
        """Convenience path used by the frontend and smoke tests."""
        return f"{self.api_prefix}/health"


@lru_cache
def get_settings() -> Settings:
    """Return the process-wide settings instance (cached)."""
    return Settings()
