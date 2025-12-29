# CLAUDE.md - AI Agent Observability Platform

> This file provides context and instructions for Claude Code when working on this project.

## Project Overview

This is an **enterprise AI agent observability platform** focused on providing governance, visibility, and repeatability for AI agents. The strategic positioning emphasizes infrastructure and observability rather than being another agent builder—addressing the market need where teams already have agents but lack proper monitoring and observability tools.

### Core Value Proposition

- **For native agents**: Full lifecycle management within the platform
- **For external agents**: First-class observability through API, SDK, and OpenTelemetry integration
- **Success metric**: Industry-standard compliant system showcasing sophisticated platform engineering

## Tech Stack

### Backend (Primary Processing)
- **Python 3.11+** with FastAPI
- OpenTelemetry SDK integration
- Async patterns for high-throughput telemetry ingestion

### API Gateway & Real-Time
- **Node.js/TypeScript** with Express or Fastify
- WebSocket support for real-time dashboards
- High-concurrency API endpoints

### Database
- **PostgreSQL** (via Supabase) - Primary data store
- **ClickHouse** (planned) - Analytics/log processing layer
- Row-level security policies enabled

### Frontend (Planned)
- React/Next.js dashboard
- Real-time visualization components

## Database Schema

Five core tables with OpenTelemetry semantic convention alignment:

```
profiles          - User/org management
agents            - Agent definitions and metadata
executions        - Execution traces (parent-level)
tool_calls        - Individual tool invocations within executions
execution_events  - Granular event stream (OpenTelemetry spans)
```

Key enums aligned with OTel GenAI conventions:
- `agent_status`: active, inactive, deprecated, archived
- `execution_status`: pending, running, completed, failed, cancelled, timeout
- `event_type`: span_start, span_end, llm_request, llm_response, tool_call, tool_result, error, custom

## Project Structure

```
/
├── CLAUDE.md                 # This file
├── apps/
│   ├── api/                  # Python FastAPI backend
│   │   ├── src/
│   │   │   ├── agents/       # Agent management
│   │   │   ├── executions/   # Execution tracking
│   │   │   ├── telemetry/    # OpenTelemetry ingestion
│   │   │   └── core/         # Shared utilities
│   │   └── tests/
│   └── gateway/              # Node.js API gateway
│       ├── src/
│       └── tests/
├── packages/
│   ├── sdk-python/           # Python SDK for external agents
│   └── sdk-typescript/       # TypeScript SDK for external agents
├── dashboard/                # React frontend (planned)
├── docs/
│   └── claude-code/          # Claude Code guidance
├── supabase/
│   └── migrations/           # Database migrations
└── docker/                   # Container configurations
```

## Development Commands

```bash
# Backend API (Python)
cd apps/api
poetry install
poetry run uvicorn src.main:app --reload

# Gateway (Node.js)
cd apps/gateway
npm install
npm run dev

# Database
supabase db push                    # Apply migrations
supabase db reset                   # Reset and reseed

# Testing
poetry run pytest                   # Python tests
npm test                            # Node.js tests
```

## Code Conventions

### Python (FastAPI)

```python
# Use async/await for all database and external calls
async def get_execution(execution_id: UUID) -> Execution:
    ...

# Pydantic models for all API boundaries
class ExecutionCreate(BaseModel):
    agent_id: UUID
    input_data: dict
    
# Repository pattern for data access
class ExecutionRepository:
    async def create(self, data: ExecutionCreate) -> Execution:
        ...
```

### TypeScript (Gateway)

```typescript
// Explicit typing, no `any`
interface TelemetryEvent {
  traceId: string;
  spanId: string;
  eventType: EventType;
  timestamp: Date;
}

// Functional patterns preferred
const processEvents = (events: TelemetryEvent[]): ProcessedBatch => {
  ...
};
```

### SQL Conventions

- Use snake_case for all identifiers
- Always include `created_at` and `updated_at` timestamps
- Use UUIDs for primary keys (uuid_generate_v4())
- Prefix indexes: `idx_`, unique constraints: `uq_`

## OpenTelemetry Alignment

Follow OTel GenAI semantic conventions for all telemetry:

```python
# Span naming convention
"gen_ai.{operation}"  # e.g., gen_ai.completion, gen_ai.chat

# Required attributes
"gen_ai.system"           # e.g., "openai", "anthropic"
"gen_ai.request.model"    # e.g., "gpt-4", "claude-3"
"gen_ai.usage.input_tokens"
"gen_ai.usage.output_tokens"
```

## Current Development Phase

**Phase: Database & Core API Implementation**

Completed:
- [x] Database migration script with 5 core tables
- [x] Row-level security policies
- [x] Helper functions and dashboard views
- [x] Index strategies

In Progress:
- [ ] Seed data creation
- [ ] Core API endpoints (CRUD for agents, executions)

Next:
- [ ] Telemetry ingestion endpoints
- [ ] SDK development
- [ ] Real-time dashboard

## Key Decision Context

1. **Why PostgreSQL over NoSQL?** Relational access patterns for execution traces require strong consistency and complex joins for hierarchical data relationships.

2. **Why hybrid Python + Node.js?** Python for OpenTelemetry ecosystem and ML tooling; Node.js for high-concurrency real-time features.

3. **Why observability-first?** Market differentiation—teams have agents, they need visibility. Runtime is optional, observability is core.

## Testing Requirements

- Unit tests for all business logic
- Integration tests for API endpoints
- Use factories/fixtures for test data
- Minimum 80% coverage for core modules

## When Working on This Project

1. **Always** check existing patterns in the codebase before implementing new features
2. **Follow** the established directory structure and naming conventions
3. **Use** the existing database schema types—don't create new tables without discussion
4. **Reference** OpenTelemetry semantic conventions for any telemetry-related work
5. **Write** tests alongside implementation, not after

## Quick Reference: Database Enums

```sql
-- Copy these exactly when working with the database
CREATE TYPE agent_status AS ENUM ('active', 'inactive', 'deprecated', 'archived');
CREATE TYPE execution_status AS ENUM ('pending', 'running', 'completed', 'failed', 'cancelled', 'timeout');
CREATE TYPE event_type AS ENUM ('span_start', 'span_end', 'llm_request', 'llm_response', 'tool_call', 'tool_result', 'error', 'custom');
```
