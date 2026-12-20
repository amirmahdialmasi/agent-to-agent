"""Request-scoped dependencies shared by API routes."""

from collections.abc import AsyncIterator

from fastapi import Request
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.session import Database


async def get_database(request: Request) -> Database:
    """Return the database holder attached to the running application."""
    return request.app.state.database


async def get_db_session(request: Request) -> AsyncIterator[AsyncSession]:
    """Yield a session that is always closed, even when a route raises."""
    database: Database = request.app.state.database
    async with database.session_factory() as session:
        yield session
