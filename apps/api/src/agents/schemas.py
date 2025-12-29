"""Pydantic schemas for agents module."""

from datetime import datetime
from typing import Any, Dict, Optional
from uuid import UUID

from pydantic import BaseModel, Field


class AgentBase(BaseModel):
    """Base schema for agent data."""

    name: str = Field(..., min_length=1, max_length=255, description="Agent name")
    description: Optional[str] = Field(None, max_length=1000, description="Agent description")
    config: Optional[Dict[str, Any]] = Field(default_factory=dict, description="Agent configuration")


class AgentCreate(AgentBase):
    """Schema for creating a new agent."""

    pass


class AgentUpdate(BaseModel):
    """Schema for updating an agent."""

    name: Optional[str] = Field(None, min_length=1, max_length=255)
    description: Optional[str] = Field(None, max_length=1000)
    config: Optional[Dict[str, Any]] = None
    status: Optional[str] = Field(None, pattern="^(active|inactive|deprecated|archived)$")


class Agent(AgentBase):
    """Schema for agent response."""

    id: UUID = Field(..., description="Agent ID")
    profile_id: UUID = Field(..., description="Profile ID")
    status: str = Field(..., description="Agent status")
    created_at: datetime = Field(..., description="Creation timestamp")
    updated_at: datetime = Field(..., description="Last update timestamp")

    model_config = {"from_attributes": True}


class AgentWithStats(Agent):
    """Schema for agent with execution statistics."""

    total_executions: int = Field(default=0, description="Total number of executions")
    completed_executions: int = Field(default=0, description="Number of completed executions")
    failed_executions: int = Field(default=0, description="Number of failed executions")
    avg_duration_seconds: Optional[float] = Field(None, description="Average execution duration")


class AgentList(BaseModel):
    """Schema for paginated agent list."""

    items: list[Agent] = Field(..., description="List of agents")
    total: int = Field(..., description="Total number of agents")
    page: int = Field(..., description="Current page number")
    page_size: int = Field(..., description="Number of items per page")
    has_more: bool = Field(..., description="Whether there are more pages")
