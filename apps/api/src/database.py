"""Database connection and session management."""

import asyncpg
from asyncpg import Pool
from supabase import Client, create_client
from typing import Optional

from src.config import get_settings


class Database:
    """Database connection manager."""

    def __init__(self) -> None:
        """Initialize database manager."""
        self.settings = get_settings()
        self.pool: Optional[Pool] = None
        self.supabase: Optional[Client] = None

    async def connect(self) -> None:
        """Establish database connection pool."""
        self.pool = await asyncpg.create_pool(
            self.settings.database_url,
            min_size=5,
            max_size=20,
            command_timeout=60,
        )

        # Initialize Supabase client for auth and storage
        self.supabase = create_client(
            self.settings.supabase_url,
            self.settings.supabase_key,
        )

    async def disconnect(self) -> None:
        """Close database connection pool."""
        if self.pool:
            await self.pool.close()
            self.pool = None

    async def health_check(self) -> bool:
        """Check database connectivity."""
        if not self.pool:
            return False
        try:
            async with self.pool.acquire() as conn:
                await conn.fetchval("SELECT 1")
            return True
        except Exception:
            return False

    async def get_connection(self) -> asyncpg.Connection:
        """Get a database connection from the pool."""
        if not self.pool:
            raise RuntimeError("Database pool not initialized")
        return await self.pool.acquire()

    async def release_connection(self, conn: asyncpg.Connection) -> None:
        """Release a database connection back to the pool."""
        if self.pool:
            await self.pool.release(conn)


# Global database instance
db = Database()


async def get_db() -> Database:
    """Dependency injection for database instance."""
    return db
