"""Liveness and persistence health endpoints."""

import logging
from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException, Request, status

from app.api.deps import get_database
from app.config import Settings
from app.database.session import Database
from app.schemas.health import DatabaseHealthResponse, HealthResponse, HealthStatus

router = APIRouter(tags=["health"])
logger = logging.getLogger(__name__)


@router.get("/health", response_model=HealthResponse)
async def health(request: Request) -> HealthResponse:
    """Liveness probe: the process is serving requests."""
    settings: Settings = request.app.state.settings
    return HealthResponse(
        status=HealthStatus.OK,
        service=settings.app_name,
        version=settings.app_version,
        timestamp=datetime.now(timezone.utc),
    )


@router.get("/health/database", response_model=DatabaseHealthResponse)
async def database_health(
    database: Database = Depends(get_database),
) -> DatabaseHealthResponse:
    """Readiness probe: verify SQLite connectivity and table creation."""
    try:
        connected = await database.healthcheck()
        tables = await database.list_tables()
    except Exception as exc:  # failures must be reported, never swallowed
        # Log the full cause server-side; never expose internal details such as
        # filesystem paths or connection strings to API clients.
        logger.exception("Database health check failed")
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database health check failed.",
        ) from exc

    if not connected:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database check returned an unexpected result.",
        )

    return DatabaseHealthResponse(
        status=HealthStatus.OK,
        database=database.dialect,
        tables=tables,
        timestamp=datetime.now(timezone.utc),
    )
