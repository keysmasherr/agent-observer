# Session Starters

> Ready-to-use prompts to kick off each development phase of the AI Agent Observability Platform.

---

## Phase 1: Database Foundation

### Session: Seed Data Creation

```
Let's create seed data for the database. I need:

1. 3 test agents:
   - "Query Processor" (active) - handles natural language queries
   - "Document Analyzer" (active) - processes uploaded documents
   - "Legacy Bot" (deprecated) - old chatbot being phased out

2. For each agent, create 5-10 executions:
   - Mix of statuses (completed, failed, running)
   - Realistic timestamps from last 7 days
   - Vary execution durations

3. For each execution, add:
   - 2-5 tool_calls (web_search, database_query, file_read, etc.)
   - 5-15 execution_events following OTel patterns
   - Include token usage in llm_response events

Put this in supabase/seed.sql following the migration schema.
```

### Session: Database Query Validation

```
Write validation queries to test the database schema:

1. Get full execution trace (execution + all events + tool_calls)
2. Calculate average execution time per agent
3. Get token usage statistics by model
4. Find executions with errors
5. Test the dashboard_stats view

Include expected output format as comments.
Save to scripts/validate_schema.sql
```

---

## Phase 2: Core API Development

### Session: Project Scaffolding

```
Set up the FastAPI project structure:

apps/api/
├── src/
│   ├── __init__.py
│   ├── main.py           # FastAPI app with middleware
│   ├── config.py         # Settings with pydantic-settings
│   ├── database.py       # Supabase/asyncpg connection
│   ├── core/
│   │   ├── __init__.py
│   │   ├── exceptions.py # Custom exception classes
│   │   ├── middleware.py # Request logging, error handling
│   │   └── deps.py       # Dependency injection
│   └── agents/           # First module as template
│       ├── __init__.py
│       ├── router.py
│       ├── service.py
│       ├── repository.py
│       └── schemas.py
├── tests/
│   ├── conftest.py       # Shared fixtures
│   └── test_agents.py
├── pyproject.toml
└── Dockerfile

Include basic health check endpoint and database connectivity test.
```

### Session: Agents CRUD

```
Implement complete CRUD for agents:

1. POST /agents
   - Create with name, description, config (optional)
   - Validate name uniqueness
   - Return 201 with created agent

2. GET /agents
   - List all agents with pagination
   - Support filtering by status
   - Return total count

3. GET /agents/{id}
   - Return agent with current stats
   - 404 if not found

4. PUT /agents/{id}
   - Update name, description, config, status
   - Partial updates supported

5. DELETE /agents/{id}
   - Soft delete (set status to archived)
   - Return 204

Include full test coverage in tests/test_agents.py
```

### Session: Executions Module

```
Create the executions module following agents pattern:

1. POST /agents/{agent_id}/executions
   - Start new execution
   - Generate trace_id
   - Set initial status to 'pending'

2. GET /agents/{agent_id}/executions
   - List executions for agent
   - Filter by status, date range
   - Include event count, duration

3. GET /executions/{id}
   - Full execution with events and tool_calls
   - Hierarchical structure for spans

4. PATCH /executions/{id}/status
   - Update execution status
   - Validate status transitions

Include repository, service, schemas, tests.
```

---

## Phase 3: Telemetry Ingestion

### Session: OTLP Parser

```
Create the OpenTelemetry span parser:

apps/api/src/telemetry/
├── __init__.py
├── parser.py      # Parse OTLP JSON format
├── transformer.py # Convert to our schema
└── schemas.py     # Pydantic models for OTel

The parser needs to:
1. Accept OTLP JSON spans (v1 format)
2. Validate required fields
3. Extract gen_ai.* semantic attributes
4. Handle malformed input gracefully

Include example OTLP payloads in the tests.
```

### Session: Ingestion Endpoint

```
Implement telemetry ingestion endpoint:

POST /v1/telemetry/traces
- Accept batch of spans in OTLP JSON
- Parse and validate each span
- Transform to execution_events
- Create/update executions from root spans
- Batch insert for performance
- Return: {"accepted": N, "rejected": M, "errors": [...]}

Requirements:
- Handle 100+ spans per request
- Idempotent (same span_id updates, not duplicates)
- Return partial success (some accepted, some rejected)
```

### Session: Real-Time Streaming

```
Add WebSocket for real-time execution monitoring:

WS /executions/{id}/stream

1. On connect:
   - Validate execution exists
   - Send initial state

2. Stream events:
   - New execution_events as they're ingested
   - Status changes
   - Heartbeat every 30s

3. Handle reconnection:
   - Accept last_event_id query param
   - Send missed events on reconnect

Use FastAPI WebSocket with asyncio.
```

---

## Phase 4: SDK Development

### Session: Python SDK Core

```
Create the Python SDK package:

packages/sdk-python/
├── pyproject.toml
├── src/observability/
│   ├── __init__.py      # Public exports
│   ├── client.py        # ObservabilityClient
│   ├── config.py        # SDK configuration
│   ├── context.py       # Trace context management
│   └── decorators.py    # @observe decorator
└── tests/

ObservabilityClient should:
- Initialize with api_key, endpoint
- Support sync and async methods
- Auto-batch events for efficiency
- Handle retries with backoff
- Flush on program exit
```

### Session: Observe Decorator

```
Implement the @observe decorator:

@observe(name="optional_name")
async def my_function(arg1, arg2):
    ...

Features:
- Capture function name, module
- Record start/end times
- Capture arguments (configurable)
- Capture return value or exception
- Support both sync and async
- Nest correctly (parent-child spans)
- Propagate trace context

Include comprehensive tests for edge cases.
```

### Session: LangChain Integration

```
Create LangChain callback handler:

packages/sdk-python/src/observability/integrations/langchain.py

class ObservabilityCallbackHandler(BaseCallbackHandler):
    
    # Capture LLM calls
    on_llm_start(serialized, prompts, ...)
    on_llm_end(response, ...)
    
    # Capture chain operations
    on_chain_start(serialized, inputs, ...)
    on_chain_end(outputs, ...)
    
    # Capture tool usage
    on_tool_start(serialized, input_str, ...)
    on_tool_end(output, ...)

Map LangChain events to our event_type enum.
Extract token usage from LLM responses.
Include usage example in docstring.
```

---

## Phase 5: Gateway & Frontend

### Session: Node.js Gateway

```
Set up the Node.js API gateway:

apps/gateway/
├── src/
│   ├── index.ts           # Express/Fastify app
│   ├── config.ts          # Environment config
│   ├── middleware/
│   │   ├── auth.ts        # API key validation
│   │   ├── rateLimit.ts   # Rate limiting
│   │   └── logging.ts     # Request logging
│   ├── routes/
│   │   ├── telemetry.ts   # Proxy to Python backend
│   │   └── websocket.ts   # Real-time connections
│   └── utils/
├── tests/
├── package.json
└── tsconfig.json

The gateway should:
- Handle high concurrent connections
- Rate limit per API key
- Proxy requests to Python backend
- Manage WebSocket connections
```

### Session: Dashboard Setup

```
Set up the React dashboard:

dashboard/
├── src/
│   ├── pages/
│   │   ├── index.tsx              # Dashboard home
│   │   ├── agents/[id].tsx        # Agent detail
│   │   └── executions/[id].tsx    # Execution trace
│   ├── components/
│   │   ├── ExecutionTimeline.tsx  # Span visualization
│   │   ├── TokenUsage.tsx         # Usage charts
│   │   └── StatusBadge.tsx        # Status indicators
│   ├── hooks/
│   │   ├── useExecution.ts        # Fetch execution
│   │   └── useRealtime.ts         # WebSocket hook
│   └── lib/
│       └── api.ts                 # API client
├── package.json
├── tailwind.config.js
└── tsconfig.json

Use Next.js, TailwindCSS, Recharts.
Start with the execution trace view.
```

---

## General Session Starters

### Continue Where You Left Off

```
I'm resuming work on [component]. 
My current progress:
- [x] Completed items
- [ ] In progress: [item]
- [ ] Next up: [items]

Let's continue with [specific task].
```

### Review and Plan

```
Review the current state of [module]:
- What's complete and working?
- What's missing or incomplete?
- What's the most important next step?

Then let's implement that next step.
```

### Debug Session

```
I'm debugging an issue with [component].

Symptoms:
- [what's happening]

Expected:
- [what should happen]

I've already tried:
- [attempts]

Help me systematically debug this.
```

### End of Day Summary

```
Summarize today's work:
1. What we implemented
2. What's working
3. What needs attention tomorrow
4. Any TODOs left in code

Save this to docs/progress/[date].md
```

---

## Tips for Using These Starters

1. **Copy and customize** - Use these as templates, fill in specifics
2. **Add context** - Include relevant file paths and current state
3. **Break down if needed** - If a starter seems too large, ask for help breaking it into steps
4. **Follow up** - Use the workflows guide for multi-turn conversations
5. **Track progress** - Keep notes on what's complete and what's next
