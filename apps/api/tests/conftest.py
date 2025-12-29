"""Pytest configuration and shared fixtures."""

import asyncio
from typing import AsyncGenerator
from uuid import uuid4

import asyncpg
import pytest
from httpx import AsyncClient

from src.config import get_settings
from src.database import db
from src.main import app


@pytest.fixture(scope="session")
def event_loop():
    """Create event loop for async tests."""
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()


@pytest.fixture(scope="session")
async def test_db() -> AsyncGenerator[None, None]:
    """Set up test database connection."""
    await db.connect()
    yield
    await db.disconnect()


@pytest.fixture
async def db_connection(test_db: None) -> AsyncGenerator[asyncpg.Connection, None]:
    """Provide database connection for tests."""
    conn = await db.get_connection()
    try:
        # Start transaction
        transaction = conn.transaction()
        await transaction.start()
        yield conn
        # Rollback transaction to keep tests isolated
        await transaction.rollback()
    finally:
        await db.release_connection(conn)


@pytest.fixture
async def test_profile_id(db_connection: asyncpg.Connection) -> str:
    """Create a test profile and return its ID."""
    profile_id = uuid4()
    await db_connection.execute(
        """
        INSERT INTO profiles (id, email, full_name)
        VALUES ($1, $2, $3)
        """,
        profile_id,
        "test@example.com",
        "Test User",
    )
    return str(profile_id)


@pytest.fixture
async def client() -> AsyncGenerator[AsyncClient, None]:
    """Provide HTTP client for API tests."""
    async with AsyncClient(app=app, base_url="http://test") as ac:
        yield ac


@pytest.fixture
def api_headers() -> dict:
    """Provide default API headers with auth."""
    return {
        "X-API-Key": "test-api-key",
        "Content-Type": "application/json",
    }
