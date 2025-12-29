"""Business logic for agents module."""

from typing import List, Optional
from uuid import UUID

import asyncpg

from src.agents.repository import AgentRepository
from src.agents.schemas import Agent, AgentCreate, AgentList, AgentUpdate, AgentWithStats
from src.core.exceptions import NotFoundError


class AgentService:
    """Service for agent business logic."""

    def __init__(self, conn: asyncpg.Connection) -> None:
        """Initialize service with database connection."""
        self.repository = AgentRepository(conn)

    async def create_agent(self, profile_id: UUID, data: AgentCreate) -> Agent:
        """Create a new agent."""
        agent_data = await self.repository.create(profile_id, data)
        return Agent(**agent_data)

    async def get_agent(self, agent_id: UUID, profile_id: UUID, with_stats: bool = False) -> Agent | AgentWithStats:
        """Get agent by ID, optionally with statistics."""
        if with_stats:
            agent_data = await self.repository.get_with_stats(agent_id, profile_id)
            if not agent_data:
                raise NotFoundError(resource="Agent", resource_id=agent_id)
            return AgentWithStats(**agent_data)

        agent_data = await self.repository.get_by_id(agent_id, profile_id)
        if not agent_data:
            raise NotFoundError(resource="Agent", resource_id=agent_id)
        return Agent(**agent_data)

    async def list_agents(
        self,
        profile_id: UUID,
        status: Optional[str] = None,
        page: int = 1,
        page_size: int = 20,
    ) -> AgentList:
        """List agents with pagination."""
        # Validate page parameters
        page = max(1, page)
        page_size = max(1, min(100, page_size))  # Cap at 100 items per page

        items_data, total = await self.repository.list_agents(
            profile_id=profile_id,
            status=status,
            page=page,
            page_size=page_size,
        )

        items = [Agent(**item) for item in items_data]
        has_more = (page * page_size) < total

        return AgentList(
            items=items,
            total=total,
            page=page,
            page_size=page_size,
            has_more=has_more,
        )

    async def update_agent(
        self,
        agent_id: UUID,
        profile_id: UUID,
        data: AgentUpdate,
    ) -> Agent:
        """Update an agent."""
        agent_data = await self.repository.update(agent_id, profile_id, data)
        if not agent_data:
            raise NotFoundError(resource="Agent", resource_id=agent_id)
        return Agent(**agent_data)

    async def delete_agent(self, agent_id: UUID, profile_id: UUID) -> None:
        """Delete an agent (soft delete)."""
        deleted = await self.repository.delete(agent_id, profile_id)
        if not deleted:
            raise NotFoundError(resource="Agent", resource_id=agent_id)
