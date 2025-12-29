# Claude Code Workflows

> Step-by-step workflows for common development tasks using Claude Code.

---

## Workflow 1: Adding a New API Feature

This workflow walks through adding a complete new feature from database to API.

### Step 1: Plan the Feature

Start with a planning prompt:

```
I want to add agent versioning:
- Agents can have multiple versions
- Each version has its own config
- Executions are linked to specific versions
- We need to track which version is "active"

What database changes, API changes, and SDK changes are needed?
Give me a detailed plan before we implement.
```

### Step 2: Database Migration

Once you have a plan:

```
Create the database migration for agent versioning:
- agent_versions table with: id, agent_id, version_number, config, created_at
- Add version_id to executions table
- Add current_version_id to agents table
- Include indexes and foreign keys
- Put in supabase/migrations/[timestamp]_add_agent_versions.sql
```

### Step 3: Update Schemas

```
Update the Pydantic schemas in apps/api/src/agents/schemas.py:
- Add AgentVersion, AgentVersionCreate, AgentVersionResponse
- Update Agent schema to include current_version
- Add list response schema with pagination
```

### Step 4: Implement Repository

```
Add version methods to AgentRepository:
- create_version(agent_id, config) -> AgentVersion
- get_versions(agent_id) -> List[AgentVersion]
- set_current_version(agent_id, version_id)
- get_current_version(agent_id) -> AgentVersion
```

### Step 5: Add API Endpoints

```
Add version endpoints to agents router:
- POST /agents/{id}/versions - Create new version
- GET /agents/{id}/versions - List all versions
- PUT /agents/{id}/versions/{version_id}/activate - Set as current
- Follow existing error handling patterns
```

### Step 6: Write Tests

```
Write tests for agent versioning:
- Test creating versions
- Test version number auto-increment
- Test setting current version
- Test execution links to version
- Include edge cases: invalid agent_id, setting non-existent version
```

### Step 7: Update SDK

```
Update the Python SDK to support versioning:
- client.create_agent_version(agent_id, config)
- client.list_agent_versions(agent_id)
- client.set_current_version(agent_id, version_id)
- Update agent execution to include version info
```

---

## Workflow 2: Fixing a Bug

Systematic approach to debugging with Claude Code.

### Step 1: Reproduce and Describe

```
Bug: Executions are sometimes created with null agent_id

How to reproduce:
1. Call POST /executions with valid payload
2. Sometimes agent_id is null in database

Error logs:
[paste relevant logs]

Code context:
[paste relevant code or file paths]

Help me understand why this is happening.
```

### Step 2: Investigate

```
Check the execution creation flow:
- Show me ExecutionRepository.create()
- Show me the API route handler
- Show me the schema validation

Are there any async race conditions?
```

### Step 3: Implement Fix

```
Implement the fix for the null agent_id bug:
- Add validation at [specific layer]
- Handle the edge case where [condition]
- Add logging to help catch this in future

Keep changes minimal and focused.
```

### Step 4: Add Regression Test

```
Write a regression test for the null agent_id bug:
- Test rapid concurrent execution creation
- Verify agent_id is never null
- Add to tests/test_executions.py
```

### Step 5: Verify Fix

```
Review my changes:
- [list files changed]
- [paste diff or key changes]

Does this properly fix the issue without side effects?
```

---

## Workflow 3: Implementing OpenTelemetry Integration

Specific workflow for the OTel ingestion feature.

### Step 1: Understand OTel Format

```
Show me the OTLP JSON format for:
- Trace spans
- GenAI semantic conventions
- Token usage attributes

I need to understand the input format before building the ingestion endpoint.
```

### Step 2: Design Mapping

```
Create a mapping document:
- OTel span → execution_events record
- OTel trace_id → execution.trace_id
- OTel attributes → our custom fields
- gen_ai.* attributes → token_usage, model, etc.

Show the mapping as a table.
```

### Step 3: Build Parser

```
Create the OTel span parser:
- apps/api/src/telemetry/parser.py
- OTelSpan dataclass matching the input format
- parse_otlp_spans(payload: dict) -> List[OTelSpan]
- validate_span(span: OTelSpan) -> bool
- Include error handling for malformed spans
```

### Step 4: Build Transformer

```
Create the transformer that maps OTel to our schema:
- apps/api/src/telemetry/transformer.py
- transform_span_to_event(span: OTelSpan) -> ExecutionEventCreate
- handle_root_span(span) -> ExecutionCreate
- extract_token_usage(attributes) -> TokenUsage
```

### Step 5: Build Ingestion Endpoint

```
Create the telemetry ingestion endpoint:
- POST /v1/telemetry/traces
- Accept batch of spans in OTLP JSON format
- Use transformer to convert to our format
- Batch insert using repository
- Return: {"accepted": N, "rejected": M, "errors": [...]}
```

### Step 6: Load Test

```
Create a load test script:
- Generate realistic OTel spans
- Send 100-1000 spans per second
- Measure latency and throughput
- Identify bottlenecks

Use locust or similar tool.
```

---

## Workflow 4: Building SDK Features

### Step 1: Define the Interface

```
Design the public interface for the Python SDK:
- What methods should the client expose?
- What configuration options are needed?
- How should errors be handled?
- How does async work?

Show me example usage code first, then we'll implement.
```

### Step 2: Core Client

```
Implement the ObservabilityClient class:
- packages/sdk-python/src/observability/client.py
- __init__(api_key, endpoint, options)
- async def track_execution(execution_data)
- async def track_event(execution_id, event_data)
- Handle retries with exponential backoff
- Support batch sending
```

### Step 3: Decorator

```
Implement the @observe decorator:
- Automatically wrap function calls
- Capture timing, inputs, outputs
- Handle async and sync functions
- Support custom span names
- Propagate context correctly
```

### Step 4: Framework Integrations

```
Create LangChain integration:
- packages/sdk-python/src/observability/integrations/langchain.py
- Extend BaseCallbackHandler
- Map LangChain events to our event types
- Capture chain metadata
- Include usage example in docstring
```

### Step 5: SDK Tests

```
Write tests for the SDK:
- Unit tests for client methods
- Integration tests against mock server
- Test decorator with various function types
- Test error handling and retries
- Test batch sending logic
```

---

## Workflow 5: Code Review Session

Use Claude Code to review code before committing.

### Step 1: Overall Review

```
Review these changes for PR:
[list files or paste git diff]

Check for:
- Adherence to project conventions
- Potential bugs or edge cases
- Performance issues
- Missing tests
- Security concerns
```

### Step 2: Specific Concerns

```
Look specifically at [file/function]:
- Is the error handling complete?
- Are there any race conditions?
- Is the query efficient?
- Should anything be cached?
```

### Step 3: Test Coverage

```
What test cases am I missing for [feature]?
- Consider edge cases
- Consider failure modes
- Consider integration scenarios
```

### Step 4: Documentation

```
What documentation should I add for [feature]?
- API documentation
- Code comments for complex logic
- README updates
- Architecture decision records
```

---

## Workflow 6: Performance Optimization

### Step 1: Identify Bottleneck

```
This query is slow:
[paste query]

Execution plan:
[paste EXPLAIN ANALYZE output]

Help me optimize it.
```

### Step 2: Implement Optimization

```
Implement the optimization:
- Add index on [columns]
- Rewrite query to [approach]
- Add caching for [data]

Show me the before/after and expected improvement.
```

### Step 3: Verify Improvement

```
Create a benchmark to verify the optimization:
- Measure query time before and after
- Test with realistic data volume
- Check index usage
```

---

## Quick Reference: Workflow Patterns

| Situation | Start With |
|-----------|------------|
| New feature | Planning prompt → get full scope first |
| Bug fix | Reproduce → investigate → minimal fix |
| Performance | Identify bottleneck → targeted optimization |
| Refactoring | Define goal → preserve behavior → tests green |
| Integration | Understand external format → design mapping → implement |

---

## Tips for Effective Workflows

1. **Plan before coding**: Start with architecture/design prompts
2. **Small increments**: Break large features into focused steps
3. **Test early**: Write tests alongside implementation
4. **Review often**: Use Claude Code for code review before commits
5. **Document decisions**: Ask for ADRs for significant choices
