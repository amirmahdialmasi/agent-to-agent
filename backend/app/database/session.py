"""Async SQLAlchemy engine/session management for SQLite."""

from functools import lru_cache
from pathlib import Path

from sqlalchemy import inspect, text
from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

from app.config import Settings, get_settings
from app.database.base import Base
from app.database import models  # noqa: F401 - import models so metadata is populated


class Database:
    """Owns the engine and provides lifecycle/health operations."""

    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self._ensure_parent_directory(settings.database_url)
        self.engine: AsyncEngine = create_async_engine(
            settings.database_url,
            echo=settings.database_echo,
        )
        self.session_factory = async_sessionmaker(
            bind=self.engine,
            expire_on_commit=False,
            autoflush=False,
        )

    @staticmethod
    def _ensure_parent_directory(url: str) -> None:
        """Create the parent folder of a file-backed SQLite database."""
        if not url.startswith("sqlite"):
            return
        raw_path = url.split(":///", 1)[-1].split("?", 1)[0]
        if not raw_path or raw_path == ":memory:":
            return
        parent = Path(raw_path).expanduser().parent
        if str(parent) not in ("", "."):
            parent.mkdir(parents=True, exist_ok=True)

    @property
    def dialect(self) -> str:
        return self.engine.dialect.name

    async def init(self) -> None:
        """Create all declared tables if they do not exist yet."""
        async with self.engine.begin() as connection:
            await connection.run_sync(Base.metadata.create_all)

    async def close(self) -> None:
        """Dispose of pooled connections on shutdown."""
        await self.engine.dispose()

    async def healthcheck(self) -> bool:
        """Return True when a trivial query can be executed."""
        async with self.session_factory() as session:
            result = await session.execute(text("SELECT 1"))
            return result.scalar_one() == 1

    async def list_tables(self) -> list[str]:
        """List tables currently present in the database."""
        async with self.engine.connect() as connection:
            names = await connection.run_sync(
                lambda sync_conn: inspect(sync_conn).get_table_names()
            )
        return sorted(names)


@lru_cache
def get_database() -> Database:
    """Return the process-wide database holder (cached)."""
    return Database(get_settings())
