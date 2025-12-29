"""Tests for agents module."""

from uuid import UUID, uuid4

import pytest
from httpx import AsyncClient

from src.agents.schemas import Agent, AgentCreate, AgentList, AgentUpdate
from src.agents.service import AgentService


class TestAgentService:
    """Test AgentService business logic."""

    @pytest.mark.asyncio
    async def test_create_agent(self, db_connection, test_profile_id):
        """Test creating a new agent."""
        service = AgentService(db_connection)
        data = AgentCreate(
            name="Test Agent",
            description="A test agent",
            config={"key": "value"},
        )

        agent = await service.create_agent(UUID(test_profile_id), data)

        assert isinstance(agent, Agent)
        assert agent.name == "Test Agent"
        assert agent.description == "A test agent"
        assert agent.config == {"key": "value"}
        assert agent.status == "active"
        assert agent.profile_id == UUID(test_profile_id)

    @pytest.mark.asyncio
    async def test_get_agent(self, db_connection, test_profile_id):
        """Test getting an agent by ID."""
        service = AgentService(db_connection)

        # Create agent
        created = await service.create_agent(
            UUID(test_profile_id),
            AgentCreate(name="Get Test Agent", description="Test"),
        )

        # Get agent
        agent = await service.get_agent(created.id, UUID(test_profile_id))

        assert agent.id == created.id
        assert agent.name == "Get Test Agent"

    @pytest.mark.asyncio
    async def test_list_agents(self, db_connection, test_profile_id):
        """Test listing agents with pagination."""
        service = AgentService(db_connection)

        # Create multiple agents
        for i in range(5):
            await service.create_agent(
                UUID(test_profile_id),
                AgentCreate(name=f"Agent {i}", description=f"Test agent {i}"),
            )

        # List agents
        result = await service.list_agents(UUID(test_profile_id), page=1, page_size=3)

        assert isinstance(result, AgentList)
        assert len(result.items) == 3
        assert result.total == 5
        assert result.has_more is True

    @pytest.mark.asyncio
    async def test_update_agent(self, db_connection, test_profile_id):
        """Test updating an agent."""
        service = AgentService(db_connection)

        # Create agent
        created = await service.create_agent(
            UUID(test_profile_id),
            AgentCreate(name="Original Name", description="Original"),
        )

        # Update agent
        updated = await service.update_agent(
            created.id,
            UUID(test_profile_id),
            AgentUpdate(name="Updated Name", status="inactive"),
        )

        assert updated.id == created.id
        assert updated.name == "Updated Name"
        assert updated.status == "inactive"
        assert updated.description == "Original"  # Unchanged

    @pytest.mark.asyncio
    async def test_delete_agent(self, db_connection, test_profile_id):
        """Test deleting an agent (soft delete)."""
        service = AgentService(db_connection)

        # Create agent
        created = await service.create_agent(
            UUID(test_profile_id),
            AgentCreate(name="To Delete", description="Test"),
        )

        # Delete agent
        await service.delete_agent(created.id, UUID(test_profile_id))

        # Verify it's archived
        agent = await service.get_agent(created.id, UUID(test_profile_id))
        assert agent.status == "archived"


class TestAgentAPI:
    """Test Agent API endpoints."""

    @pytest.mark.asyncio
    async def test_create_agent_endpoint(self, client: AsyncClient, api_headers):
        """Test POST /api/v1/agents endpoint."""
        response = await client.post(
            "/api/v1/agents",
            json={
                "name": "API Test Agent",
                "description": "Created via API",
                "config": {"test": true},
            },
            headers=api_headers,
        )

        assert response.status_code == 201
        data = response.json()
        assert data["name"] == "API Test Agent"
        assert "id" in data
        assert data["status"] == "active"

    @pytest.mark.asyncio
    async def test_list_agents_endpoint(self, client: AsyncClient, api_headers):
        """Test GET /api/v1/agents endpoint."""
        response = await client.get("/api/v1/agents", headers=api_headers)

        assert response.status_code == 200
        data = response.json()
        assert "items" in data
        assert "total" in data
        assert "page" in data
        assert isinstance(data["items"], list)

    @pytest.mark.asyncio
    async def test_get_agent_endpoint(self, client: AsyncClient, api_headers):
        """Test GET /api/v1/agents/{id} endpoint."""
        # Create agent first
        create_response = await client.post(
            "/api/v1/agents",
            json={"name": "Get Endpoint Test", "description": "Test"},
            headers=api_headers,
        )
        agent_id = create_response.json()["id"]

        # Get agent
        response = await client.get(f"/api/v1/agents/{agent_id}", headers=api_headers)

        assert response.status_code == 200
        data = response.json()
        assert data["id"] == agent_id
        assert data["name"] == "Get Endpoint Test"

    @pytest.mark.asyncio
    async def test_update_agent_endpoint(self, client: AsyncClient, api_headers):
        """Test PUT /api/v1/agents/{id} endpoint."""
        # Create agent first
        create_response = await client.post(
            "/api/v1/agents",
            json={"name": "Update Test", "description": "Original"},
            headers=api_headers,
        )
        agent_id = create_response.json()["id"]

        # Update agent
        response = await client.put(
            f"/api/v1/agents/{agent_id}",
            json={"name": "Updated via API", "status": "inactive"},
            headers=api_headers,
        )

        assert response.status_code == 200
        data = response.json()
        assert data["name"] == "Updated via API"
        assert data["status"] == "inactive"

    @pytest.mark.asyncio
    async def test_delete_agent_endpoint(self, client: AsyncClient, api_headers):
        """Test DELETE /api/v1/agents/{id} endpoint."""
        # Create agent first
        create_response = await client.post(
            "/api/v1/agents",
            json={"name": "Delete Test", "description": "To be deleted"},
            headers=api_headers,
        )
        agent_id = create_response.json()["id"]

        # Delete agent
        response = await client.delete(
            f"/api/v1/agents/{agent_id}",
            headers=api_headers,
        )

        assert response.status_code == 204

    @pytest.mark.asyncio
    async def test_get_nonexistent_agent(self, client: AsyncClient, api_headers):
        """Test getting a non-existent agent returns 404."""
        fake_id = str(uuid4())
        response = await client.get(f"/api/v1/agents/{fake_id}", headers=api_headers)

        assert response.status_code == 404
        data = response.json()
        assert "error" in data
