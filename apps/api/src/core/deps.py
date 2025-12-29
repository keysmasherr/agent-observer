"""Dependency injection for FastAPI routes."""

from typing import AsyncGenerator

import asyncpg
from fastapi import Depends, Header, HTTPException

from src.config import Settings, get_settings
from src.core.exceptions import AuthenticationError
from src.database import Database, get_db


async def get_db_connection(
    db: Database = Depends(get_db),
) -> AsyncGenerator[asyncpg.Connection, None]:
    """Get database connection from pool."""
    conn = await db.get_connection()
    try:
        yield conn
    finally:
        await db.release_connection(conn)


async def verify_api_key(
    x_api_key: str = Header(..., alias="X-API-Key"),
    settings: Settings = Depends(get_settings),
) -> str:
    """Verify API key from request header.

    Note: This is a placeholder implementation.
    In production, validate against a database or key management service.
    """
    if not x_api_key:
        raise AuthenticationError(message="API key is required")

    # TODO: Implement proper API key validation
    # For now, just return the key
    return x_api_key


async def get_current_profile_id(
    api_key: str = Depends(verify_api_key),
) -> str:
    """Get current profile ID from authenticated API key.

    Note: This is a placeholder implementation.
    In production, look up the profile associated with the API key.
    """
    # TODO: Implement proper profile lookup from API key
    # For now, return a placeholder UUID
    return "00000000-0000-0000-0000-000000000000"
