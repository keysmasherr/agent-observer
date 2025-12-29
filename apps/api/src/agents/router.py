"""API routes for agents module."""

from typing import Optional
from uuid import UUID

import asyncpg
from fastapi import APIRouter, Depends, Query, status

from src.agents.schemas import Agent, AgentCreate, AgentList, AgentUpdate, AgentWithStats
from src.agents.service import AgentService
from src.core.deps import get_current_profile_id, get_db_connection

router = APIRouter(prefix="/agents", tags=["agents"])


@router.post(
    "",
    response_model=Agent,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new agent",
)
async def create_agent(
    data: AgentCreate,
    profile_id: UUID = Depends(get_current_profile_id),
    conn: asyncpg.Connection = Depends(get_db_connection),
) -> Agent:
    """Create a new agent with the provided data."""
    service = AgentService(conn)
    return await service.create_agent(profile_id, data)


@router.get(
    "",
    response_model=AgentList,
    summary="List all agents",
)
async def list_agents(
    status_filter: Optional[str] = Query(
        None,
        alias="status",
        pattern="^(active|inactive|deprecated|archived)$",
        description="Filter by agent status",
    ),
    page: int = Query(1, ge=1, description="Page number"),
    page_size: int = Query(20, ge=1, le=100, description="Items per page"),
    profile_id: UUID = Depends(get_current_profile_id),
    conn: asyncpg.Connection = Depends(get_db_connection),
) -> AgentList:
    """List all agents with pagination and optional status filtering."""
    service = AgentService(conn)
    return await service.list_agents(
        profile_id=profile_id,
        status=status_filter,
        page=page,
        page_size=page_size,
    )


@router.get(
    "/{agent_id}",
    response_model=Agent | AgentWithStats,
    summary="Get agent by ID",
)
async def get_agent(
    agent_id: UUID,
    with_stats: bool = Query(False, description="Include execution statistics"),
    profile_id: UUID = Depends(get_current_profile_id),
    conn: asyncpg.Connection = Depends(get_db_connection),
) -> Agent | AgentWithStats:
    """Get a specific agent by ID, optionally with execution statistics."""
    service = AgentService(conn)
    return await service.get_agent(agent_id, profile_id, with_stats=with_stats)


@router.put(
    "/{agent_id}",
    response_model=Agent,
    summary="Update agent",
)
async def update_agent(
    agent_id: UUID,
    data: AgentUpdate,
    profile_id: UUID = Depends(get_current_profile_id),
    conn: asyncpg.Connection = Depends(get_db_connection),
) -> Agent:
    """Update an existing agent. Supports partial updates."""
    service = AgentService(conn)
    return await service.update_agent(agent_id, profile_id, data)


@router.delete(
    "/{agent_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete agent",
)
async def delete_agent(
    agent_id: UUID,
    profile_id: UUID = Depends(get_current_profile_id),
    conn: asyncpg.Connection = Depends(get_db_connection),
) -> None:
    """Delete an agent (soft delete - sets status to archived)."""
    service = AgentService(conn)
    await service.delete_agent(agent_id, profile_id)
