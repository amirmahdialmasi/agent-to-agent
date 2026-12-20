"""Application metadata endpoint used by the frontend dashboard."""

from fastapi import APIRouter, Request

from app.config import Settings
from app.schemas.info import InfoResponse

router = APIRouter(tags=["info"])


@router.get("/info", response_model=InfoResponse)
async def info(request: Request) -> InfoResponse:
    """Describe the running backend and the capabilities available in M1."""
    settings: Settings = request.app.state.settings
    return InfoResponse(
        service=settings.app_name,
        version=settings.app_version,
        environment=settings.environment,
        api_prefix=settings.api_prefix,
        milestone="M1",
        capabilities=["health", "database", "info"],
    )
