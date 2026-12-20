"""Shared fixtures using an isolated temporary SQLite database."""

from collections.abc import AsyncIterator

import pytest
import pytest_asyncio
from httpx import ASGITransport, AsyncClient

from app.config import Settings
from app.database.session import Database
from app.main import create_app


@pytest.fixture
def test_settings(tmp_path) -> Settings:
    return Settings(
        database_url=f"sqlite+aiosqlite:///{tmp_path / 'orchestrator-test.db'}",
        cors_origins=["http://testserver"],
        environment="test",
    )


@pytest_asyncio.fixture
async def test_database(test_settings: Settings) -> AsyncIterator[Database]:
    database = Database(test_settings)
    await database.init()
    yield database
    await database.close()


@pytest_asyncio.fixture
async def client(
    test_settings: Settings, test_database: Database
) -> AsyncIterator[AsyncClient]:
    app = create_app(settings=test_settings, database=test_database)
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://testserver") as async_client:
        yield async_client
