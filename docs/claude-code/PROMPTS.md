# Claude Code Prompts Guide

> A curated collection of prompts for developing the AI Agent Observability Platform with Claude Code.

## How to Use This Guide

1. **Context is key**: Claude Code reads `CLAUDE.md` automatically, so your prompts can be focused
2. **Be specific**: Include file paths, function names, or schema details when relevant
3. **Iterate**: Start broad, then refine with follow-up prompts
4. **Verify**: Always review generated code against project conventions

---

## Phase 1: Database & Seed Data

### Creating Seed Data

```
Create seed data for the database with realistic test scenarios:
- 3 agents with different statuses (active, inactive, deprecated)
- 5-10 executions per agent with varying statuses
- Realistic tool_calls and execution_events for each execution
- Use the existing enums from the migration

Put the seed SQL in supabase/seed.sql
```

### Querying and Validating Schema

```
Write SQL queries to validate the database schema is working correctly:
- Query to get an agent with all its executions
- Query to get a full execution trace with all events and tool calls
- Query to test the dashboard views we created
- Include expected output comments
```

### Adding New Database Columns

```
I need to add [field_name] to the [table_name] table.
- Generate the migration SQL
- Update any affected views or functions
- Show me what indexes might be needed
- What API changes would this require?
```

---

## Phase 2: Core API Development

### Scaffolding a New Module

```
Create the agents module for the FastAPI backend:
- apps/api/src/agents/router.py - API routes
- apps/api/src/agents/service.py - Business logic
- apps/api/src/agents/repository.py - Database access
- apps/api/src/agents/schemas.py - Pydantic models
- apps/api/src/agents/__init__.py

Follow the patterns in CLAUDE.md. Use async/await throughout.
Include CRUD operations: create, get, list, update, delete.
```

### Implementing a Specific Endpoint

```
Implement the POST /agents endpoint:
- Accept AgentCreate schema with: name, description, config (optional dict)
- Validate name is unique per organization
- Return the created agent with 201 status
- Handle validation errors with proper error responses
- Write the corresponding test in tests/test_agents.py
```

### Database Repository Pattern

```
Create the ExecutionRepository class:
- Use asyncpg or supabase-py for database access
- Implement: create, get_by_id, list_by_agent, update_status
- Include proper error handling for not found cases
- Support pagination for list operations
- Add type hints for all methods
```

### API Error Handling

```
Set up centralized error handling for the FastAPI app:
- Custom exception classes: NotFoundError, ValidationError, AuthError
- Exception handlers that return consistent error responses
- Include request_id in error responses for tracing
- Log errors appropriately
```

---

## Phase 3: Telemetry Ingestion

### OpenTelemetry Ingestion Endpoint

```
Create the telemetry ingestion endpoint at POST /v1/telemetry:
- Accept OTLP JSON format for spans
- Parse and validate against our execution_events schema
- Map OTel attributes to our event_type enum
- Batch insert for performance
- Return accepted/rejected counts
```

### Span Processing Logic

```
Implement the span processor that:
- Extracts trace_id and span_id from incoming spans
- Creates/updates execution records based on root spans
- Links tool_calls to their parent execution
- Calculates and stores token usage from gen_ai attributes
- Handles out-of-order span arrival
```

### Real-Time Event Streaming

```
Add WebSocket endpoint for real-time execution monitoring:
- Endpoint: WS /executions/{execution_id}/stream
- Stream execution_events as they're ingested
- Support reconnection with last_event_id
- Include heartbeat for connection health
```

---

## Phase 4: SDK Development

### Python SDK Core

```
Create the Python SDK package structure:
- packages/sdk-python/src/observability/__init__.py
- packages/sdk-python/src/observability/client.py
- packages/sdk-python/src/observability/decorators.py
- packages/sdk-python/src/observability/context.py

The SDK should:
- Wrap agent functions with @observe decorator
- Automatically capture LLM calls
- Send telemetry to our API endpoint
- Support async functions
```

### SDK Decorator Implementation

```
Implement the @observe decorator for the Python SDK:
- Capture function name, arguments, return value
- Generate span_id and link to parent trace
- Measure execution duration
- Handle exceptions gracefully
- Work with both sync and async functions

Example usage:
@observe(name="process_query")
async def process_query(query: str) -> str:
    ...
```

### LangChain Integration

```
Create a LangChain callback handler for automatic observability:
- Extend BaseCallbackHandler
- Capture: on_llm_start, on_llm_end, on_tool_start, on_tool_end
- Map LangChain events to our event_type enum
- Include token counting from LLM responses
- Provide example usage with a simple chain
```

---

## Phase 5: Dashboard & Visualization

### Dashboard Component Structure

```
Set up the React dashboard with:
- dashboard/src/pages/executions/[id].tsx - Execution detail
- dashboard/src/components/ExecutionTimeline.tsx - Span visualization
- dashboard/src/components/TokenUsageChart.tsx - Usage metrics
- dashboard/src/hooks/useExecution.ts - Data fetching

Use TailwindCSS and Recharts for styling/charts.
```

### Real-Time Updates

```
Add real-time updates to the execution detail page:
- Connect to WebSocket endpoint on mount
- Append new events to the timeline
- Update status badge in real-time
- Show "live" indicator when streaming
- Handle disconnection/reconnection gracefully
```

---

## Common Development Tasks

### Adding a New Feature End-to-End

```
I want to add [feature_name]. Walk me through:
1. What database changes are needed?
2. What API endpoints should I create?
3. What SDK changes are required?
4. What tests should I write?

Be specific to our project structure and patterns.
```

### Debugging and Fixing Issues

```
I'm seeing this error: [error message]

Context:
- File: [file path]
- What I was trying to do: [action]
- Relevant code: [paste code]

Help me understand and fix this issue.
```

### Code Review Prompts

```
Review this code for:
- Adherence to project conventions in CLAUDE.md
- Potential performance issues
- Missing error handling
- Test coverage gaps
- Security concerns

[paste code or file path]
```

### Refactoring

```
Refactor [file/module] to:
- Extract common logic into [shared location]
- Improve type safety
- Add missing error handling
- Follow the repository pattern we use elsewhere

Preserve existing behavior and ensure tests still pass.
```

---

## Testing Prompts

### Unit Tests

```
Write unit tests for [module/function]:
- Test happy path
- Test edge cases: [list specific cases]
- Test error conditions
- Use pytest fixtures for setup
- Mock external dependencies
```

### Integration Tests

```
Write integration tests for the [endpoint] API:
- Test full request/response cycle
- Use test database with seed data
- Verify database state after operations
- Test authentication/authorization
- Clean up test data after
```

### Test Data Factories

```
Create test data factories for:
- Agent (with various statuses)
- Execution (with nested tool_calls and events)
- User/Profile

Use factory-boy or similar patterns.
Support: factory.create(), factory.build(), factory.batch()
```

---

## Documentation Prompts

### API Documentation

```
Generate OpenAPI documentation comments for [router/module]:
- Include operation summaries and descriptions
- Document request/response schemas
- Add example values
- List possible error responses
```

### README for a Module

```
Write a README.md for the [module] explaining:
- What it does and why
- How to use it (with code examples)
- Configuration options
- How to run tests
- Common issues and solutions
```

---

## Quick Reference: Prompt Patterns

| Goal | Prompt Pattern |
|------|----------------|
| Create new file | "Create [file path] with [specific requirements]" |
| Modify existing | "In [file path], modify [function/class] to [change]" |
| Explain code | "Explain how [file/function] works, especially [aspect]" |
| Debug | "This error occurs: [error]. Context: [details]. How to fix?" |
| Architecture | "How should I structure [feature] given our patterns?" |
| Review | "Review [code] for [specific concerns]" |
| Test | "Write tests for [module] covering [scenarios]" |

---

## Tips for Effective Prompts

1. **Reference existing files**: "Follow the pattern in apps/api/src/agents/router.py"
2. **Be explicit about conventions**: "Use snake_case for SQL, camelCase for TypeScript"
3. **Specify output location**: "Put the migration in supabase/migrations/[timestamp]_[name].sql"
4. **Include constraints**: "This must handle 1000+ events per second"
5. **Ask for explanations**: "Explain your approach before implementing"
