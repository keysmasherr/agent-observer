# Agent Observer

> Enterprise AI Agent Observability Platform - Governance, Visibility, and Repeatability for AI Agents

## Overview

Agent Observer is an **enterprise-grade observability platform** designed specifically for AI agents. While many solutions focus on building agents, we address the critical gap in the market: teams already have agents but lack proper monitoring, governance, and observability tools.

### The Problem We Solve

As AI agents become mission-critical infrastructure, organizations face:
- **Lack of visibility** into agent behavior and performance
- **No governance** over agent actions and compliance
- **Inability to reproduce** and debug agent executions
- **Fragmented tooling** across different agent frameworks

### Our Solution

Agent Observer provides a unified platform for:
- **Native agents**: Full lifecycle management within the platform
- **External agents**: First-class observability through API, SDK, and OpenTelemetry integration
- **Any framework**: Framework-agnostic integration with industry standards

## Key Features

### 🔍 Complete Observability
- Real-time execution tracking and monitoring
- Detailed trace analysis with parent-child relationships
- Tool call instrumentation and performance metrics
- OpenTelemetry-compliant event streaming

### 🛡️ Governance & Compliance
- Agent lifecycle management (active, inactive, deprecated, archived)
- Execution status tracking (pending, running, completed, failed, cancelled, timeout)
- Audit trails for all agent actions
- Row-level security and access control

### 🔄 Repeatability & Debugging
- Complete execution history with input/output snapshots
- Event-level granularity for debugging
- Token usage and cost tracking
- Error tracing and root cause analysis

### 🔌 Framework Agnostic
- OpenTelemetry semantic conventions alignment
- Python and TypeScript SDKs
- REST API for any language
- Support for LangChain, AutoGPT, CrewAI, and custom agents

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     Agent Observer Platform                  │
├─────────────────────────────────────────────────────────────┤
│                                                               │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │   Dashboard   │  │  API Gateway │  │  Backend API │      │
│  │  (React/Next) │◄─┤  (Node.js)   │◄─┤   (Python)   │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
│         │                  │                  │              │
│         └──────────────────┴──────────────────┘              │
│                            │                                 │
│                            ▼                                 │
│                 ┌─────────────────────┐                      │
│                 │   PostgreSQL DB     │                      │
│                 │   (Supabase)        │                      │
│                 └─────────────────────┘                      │
│                                                               │
└─────────────────────────────────────────────────────────────┘
                            ▲
                            │
        ┌───────────────────┼───────────────────┐
        │                   │                   │
   ┌────────┐          ┌────────┐         ┌────────┐
   │ Python │          │   SDK  │         │  OTel  │
   │  SDK   │          │   TS   │         │Collector│
   └────────┘          └────────┘         └────────┘
        │                   │                   │
   ┌────────┐          ┌────────┐         ┌────────┐
   │ Your   │          │ Your   │         │ Any    │
   │ Agent  │          │ Agent  │         │ Agent  │
   └────────┘          └────────┘         └────────┘
```

## Tech Stack

### Backend
- **Python 3.11+** with FastAPI for high-performance async API
- **OpenTelemetry SDK** for industry-standard telemetry
- **PostgreSQL** (Supabase) for reliable data storage
- **ClickHouse** (planned) for analytics and log processing

### Gateway & Real-Time
- **Node.js/TypeScript** with Express or Fastify
- **WebSocket** support for real-time dashboards
- High-concurrency API endpoints

### Frontend (Planned)
- **React/Next.js** for modern UI/UX
- Real-time visualization components
- Interactive trace exploration

### SDKs
- **Python SDK** for Python-based agents
- **TypeScript SDK** for Node.js agents
- OpenTelemetry-compliant instrumentation

## Database Schema

Five core tables designed for efficient querying and OpenTelemetry alignment:

```sql
profiles          -- User/organization management
agents            -- Agent definitions and metadata
executions        -- Execution traces (parent-level)
tool_calls        -- Individual tool invocations
execution_events  -- Granular event stream (OTel spans)
```

### Status Types

```sql
-- Agent lifecycle states
agent_status: active | inactive | deprecated | archived

-- Execution states
execution_status: pending | running | completed | failed | cancelled | timeout

-- Event types aligned with OpenTelemetry
event_type: span_start | span_end | llm_request | llm_response |
            tool_call | tool_result | error | custom
```

## Quick Start

### Prerequisites

- Python 3.11+
- Node.js 18+
- PostgreSQL (or Supabase account)
- Docker (optional)

### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/agent-observer.git
cd agent-observer

# Setup Python backend
cd apps/api
poetry install
poetry run uvicorn src.main:app --reload

# Setup Node.js gateway (in another terminal)
cd apps/gateway
npm install
npm run dev

# Setup database
supabase db push
```

### Basic Usage

#### Python SDK Example

```python
from agent_observer import AgentObserver

# Initialize the observer
observer = AgentObserver(api_key="your_api_key")

# Register your agent
agent = observer.register_agent(
    name="Customer Support Agent",
    description="Handles customer inquiries",
    metadata={"version": "1.0.0"}
)

# Track an execution
with observer.track_execution(agent_id=agent.id, input_data={"query": "Help me"}) as execution:
    # Your agent logic here
    response = your_agent.run(input_data)

    # Log tool calls
    execution.log_tool_call(
        tool_name="search_knowledge_base",
        input_data={"query": "help"},
        output_data={"results": [...]}
    )

    execution.complete(output_data=response)
```

#### TypeScript SDK Example

```typescript
import { AgentObserver } from '@agent-observer/sdk';

// Initialize the observer
const observer = new AgentObserver({ apiKey: 'your_api_key' });

// Register your agent
const agent = await observer.registerAgent({
  name: 'Email Assistant',
  description: 'Drafts and sends emails',
  metadata: { version: '1.0.0' }
});

// Track an execution
const execution = await observer.startExecution({
  agentId: agent.id,
  inputData: { task: 'Draft email' }
});

try {
  // Your agent logic
  const result = await yourAgent.run(inputData);

  await execution.complete({ outputData: result });
} catch (error) {
  await execution.fail({ error: error.message });
}
```

## Development

### Project Structure

```
/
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
│   ├── sdk-python/           # Python SDK
│   └── sdk-typescript/       # TypeScript SDK
├── dashboard/                # React frontend
├── supabase/
│   └── migrations/           # Database migrations
└── docker/                   # Container configs
```

### Development Commands

```bash
# Backend API
cd apps/api
poetry install
poetry run uvicorn src.main:app --reload --port 8000

# Gateway
cd apps/gateway
npm install
npm run dev

# Database
supabase db push          # Apply migrations
supabase db reset         # Reset and reseed
supabase start            # Start local instance

# Testing
poetry run pytest         # Python tests
npm test                  # Node.js tests

# Docker
docker-compose up         # Start all services
```

### Running Tests

```bash
# Python backend tests
cd apps/api
poetry run pytest -v

# Gateway tests
cd apps/gateway
npm test

# Integration tests
npm run test:integration
```

## OpenTelemetry Integration

Agent Observer fully supports OpenTelemetry semantic conventions for GenAI:

```python
# Automatic span creation
"gen_ai.completion"       # Completion operations
"gen_ai.chat"            # Chat operations

# Required attributes
"gen_ai.system"          # e.g., "openai", "anthropic"
"gen_ai.request.model"   # e.g., "gpt-4", "claude-3"
"gen_ai.usage.input_tokens"
"gen_ai.usage.output_tokens"
```

## Roadmap

### Phase 1: Core Infrastructure (Current)
- [x] Database schema and migrations
- [x] Folder structure
- [ ] Core API endpoints (CRUD)
- [ ] Basic authentication

### Phase 2: SDK Development
- [ ] Python SDK with OTel integration
- [ ] TypeScript SDK
- [ ] API documentation

### Phase 3: Real-Time Features
- [ ] WebSocket support
- [ ] Real-time dashboard
- [ ] Live execution monitoring

### Phase 4: Analytics & ML
- [ ] ClickHouse integration
- [ ] Performance analytics
- [ ] Cost optimization insights
- [ ] Anomaly detection

### Phase 5: Enterprise Features
- [ ] Multi-tenancy
- [ ] RBAC and advanced permissions
- [ ] Compliance reporting
- [ ] SLA monitoring

## Contributing

We welcome contributions! Please see our [Contributing Guide](CONTRIBUTING.md) for details.

### Development Guidelines

1. Follow existing code patterns and conventions
2. Write tests for all new features
3. Update documentation as needed
4. Use type hints (Python) and TypeScript types
5. Follow OpenTelemetry semantic conventions

## Documentation

- [CLAUDE.md](CLAUDE.md) - Project context for AI assistants
- [API Documentation](docs/api/) - REST API reference
- [SDK Documentation](docs/sdk/) - Python and TypeScript SDK guides
- [Architecture Guide](docs/architecture/) - System design and decisions

## License

[MIT License](LICENSE)

## Support

- **Issues**: [GitHub Issues](https://github.com/yourusername/agent-observer/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yourusername/agent-observer/discussions)
- **Email**: support@agent-observer.dev

## Acknowledgments

Built with:
- [FastAPI](https://fastapi.tiangolo.com/)
- [OpenTelemetry](https://opentelemetry.io/)
- [Supabase](https://supabase.com/)
- [React](https://react.dev/)

---

**Agent Observer** - Making AI agents observable, governable, and reliable.
