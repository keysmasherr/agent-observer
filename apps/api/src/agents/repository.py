"""Repository for agent data access."""

from typing import List, Optional
from uuid import UUID

import asyncpg

from src.agents.schemas import AgentCreate, AgentUpdate
from src.core.exceptions import DatabaseError, NotFoundError


class AgentRepository:
    """Repository for agent database operations."""

    def __init__(self, conn: asyncpg.Connection) -> None:
        """Initialize repository with database connection."""
        self.conn = conn

    async def create(self, profile_id: UUID, data: AgentCreate) -> dict:
        """Create a new agent."""
        try:
            query = """
                INSERT INTO agents (profile_id, name, description, config, status)
                VALUES ($1, $2, $3, $4, 'active')
                RETURNING id, profile_id, name, description, config, status, created_at, updated_at
            """
            row = await self.conn.fetchrow(
                query,
                profile_id,
                data.name,
                data.description,
                data.config or {},
            )
            return dict(row) if row else {}
        except asyncpg.UniqueViolationError:
            raise DatabaseError(
                message=f"Agent with name '{data.name}' already exists",
                details={"field": "name", "value": data.name},
            )
        except Exception as e:
            raise DatabaseError(message=f"Failed to create agent: {str(e)}")

    async def get_by_id(self, agent_id: UUID, profile_id: UUID) -> Optional[dict]:
        """Get agent by ID."""
        query = """
            SELECT id, profile_id, name, description, config, status, created_at, updated_at
            FROM agents
            WHERE id = $1 AND profile_id = $2
        """
        row = await self.conn.fetchrow(query, agent_id, profile_id)
        return dict(row) if row else None

    async def list_agents(
        self,
        profile_id: UUID,
        status: Optional[str] = None,
        page: int = 1,
        page_size: int = 20,
    ) -> tuple[List[dict], int]:
        """List agents with pagination and optional status filter."""
        offset = (page - 1) * page_size

        # Build query with optional status filter
        where_clause = "WHERE profile_id = $1"
        params: list = [profile_id]

        if status:
            where_clause += " AND status = $2"
            params.append(status)

        # Get total count
        count_query = f"SELECT COUNT(*) FROM agents {where_clause}"
        total = await self.conn.fetchval(count_query, *params)

        # Get paginated results
        list_query = f"""
            SELECT id, profile_id, name, description, config, status, created_at, updated_at
            FROM agents
            {where_clause}
            ORDER BY created_at DESC
            LIMIT ${len(params) + 1} OFFSET ${len(params) + 2}
        """
        params.extend([page_size, offset])

        rows = await self.conn.fetch(list_query, *params)
        items = [dict(row) for row in rows]

        return items, total

    async def update(
        self,
        agent_id: UUID,
        profile_id: UUID,
        data: AgentUpdate,
    ) -> Optional[dict]:
        """Update an agent."""
        # Build dynamic update query
        updates = []
        params = []
        param_count = 1

        if data.name is not None:
            updates.append(f"name = ${param_count}")
            params.append(data.name)
            param_count += 1

        if data.description is not None:
            updates.append(f"description = ${param_count}")
            params.append(data.description)
            param_count += 1

        if data.config is not None:
            updates.append(f"config = ${param_count}")
            params.append(data.config)
            param_count += 1

        if data.status is not None:
            updates.append(f"status = ${param_count}")
            params.append(data.status)
            param_count += 1

        if not updates:
            # No updates provided, just return current state
            return await self.get_by_id(agent_id, profile_id)

        updates.append("updated_at = NOW()")

        query = f"""
            UPDATE agents
            SET {', '.join(updates)}
            WHERE id = ${param_count} AND profile_id = ${param_count + 1}
            RETURNING id, profile_id, name, description, config, status, created_at, updated_at
        """
        params.extend([agent_id, profile_id])

        try:
            row = await self.conn.fetchrow(query, *params)
            return dict(row) if row else None
        except asyncpg.UniqueViolationError:
            raise DatabaseError(
                message=f"Agent with name '{data.name}' already exists",
                details={"field": "name", "value": data.name},
            )
        except Exception as e:
            raise DatabaseError(message=f"Failed to update agent: {str(e)}")

    async def delete(self, agent_id: UUID, profile_id: UUID) -> bool:
        """Soft delete an agent (set status to archived)."""
        query = """
            UPDATE agents
            SET status = 'archived', updated_at = NOW()
            WHERE id = $1 AND profile_id = $2
            RETURNING id
        """
        row = await self.conn.fetchrow(query, agent_id, profile_id)
        return row is not None

    async def get_with_stats(self, agent_id: UUID, profile_id: UUID) -> Optional[dict]:
        """Get agent with execution statistics."""
        query = """
            SELECT
                a.id,
                a.profile_id,
                a.name,
                a.description,
                a.config,
                a.status,
                a.created_at,
                a.updated_at,
                COUNT(e.id) as total_executions,
                COUNT(e.id) FILTER (WHERE e.status = 'completed') as completed_executions,
                COUNT(e.id) FILTER (WHERE e.status = 'failed') as failed_executions,
                AVG(EXTRACT(EPOCH FROM (e.ended_at - e.started_at))) as avg_duration_seconds
            FROM agents a
            LEFT JOIN executions e ON e.agent_id = a.id
            WHERE a.id = $1 AND a.profile_id = $2
            GROUP BY a.id
        """
        row = await self.conn.fetchrow(query, agent_id, profile_id)
        return dict(row) if row else None
