"""FastAPI application factory and ASGI entry point."""

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import health, info
from app.config import Settings, get_settings
from app.database.session import Database, get_database


def create_app(
    settings: Settings | None = None,
    database: Database | None = None,
) -> FastAPI:
    """Build a configured FastAPI application.

    Dependencies are injected explicitly so tests can supply a temporary SQLite
    database without mutating global state.
    """
    settings = settings or get_settings()
    database = database or get_database()

    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncIterator[None]:
        # Start: create tables if they do not exist yet.
        await database.init()
        yield
        # Shutdown: release the connection pool.
        await database.close()

    app = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        description=(
            "Foundation API for the AI Coding Orchestrator. "
            "OpenCode integration is introduced in M2."
        ),
        debug=settings.debug,
        lifespan=lifespan,
    )

    # Made available to request dependencies and health routes.
    app.state.settings = settings
    app.state.database = database

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(health.router, prefix=settings.api_prefix)
    app.include_router(info.router, prefix=settings.api_prefix)
    return app


app = create_app()


if __name__ == "__main__":
    import uvicorn

    current = get_settings()
    uvicorn.run(
        "app.main:app",
        host=current.host,
        port=current.port,
        reload=current.debug,
    )
