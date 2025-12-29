# Claude Code Best Practices

> Tips and strategies for getting the most out of Claude Code on this project.

---

## Understanding How Claude Code Works

Claude Code reads context from your repository to understand your project:

1. **CLAUDE.md** - Primary project context (always read first)
2. **File contents** - Code you reference or ask about
3. **Conversation history** - Previous prompts in the session
4. **Directory structure** - Understanding of project layout

The more context Claude Code has, the better it can follow your patterns.

---

## Setting Up for Success

### Optimize Your CLAUDE.md

The `CLAUDE.md` file at your repo root is crucial. Keep it updated with:

- Current tech stack and versions
- Project structure (directory layout)
- Code conventions (naming, patterns, style)
- Current development phase
- Key architectural decisions

**Update it regularly** as the project evolves.

### Provide Relevant Context

When working on specific features:

```bash
# Good: Focused context
claude "Add validation to ExecutionRepository.create" \
  --files apps/api/src/executions/repository.py \
  --files apps/api/src/executions/schemas.py

# Better: Include related examples
claude "Add validation to ExecutionRepository.create" \
  --files apps/api/src/executions/repository.py \
  --files apps/api/src/agents/repository.py  # Similar pattern to follow
```

---

## Writing Effective Prompts

### Be Specific About Location

```
# ❌ Vague
"Add error handling"

# ✅ Specific
"Add error handling to apps/api/src/executions/service.py
in the create_execution method for database connection failures"
```

### Reference Existing Patterns

```
# ❌ No context
"Create a repository for tool_calls"

# ✅ With pattern reference
"Create ToolCallRepository in apps/api/src/tool_calls/repository.py
following the same pattern as AgentRepository"
```

### Specify Output Format

```
# ❌ Open-ended
"Write tests for the agent service"

# ✅ Structured
"Write pytest tests for AgentService:
- File: tests/unit/test_agent_service.py
- Use fixtures from tests/conftest.py
- Cover: create, get_by_id, list, delete
- Include: happy path, not found, validation error cases"
```

### Ask for Explanation When Needed

```
"Before implementing, explain your approach for handling
concurrent execution updates. I want to understand the
locking strategy you'd use."
```

---

## Conversation Strategies

### Build Incrementally

Start broad, then narrow down:

```
1. "What's the best approach for real-time event streaming?"
2. "Let's go with WebSockets. Design the message format."
3. "Now implement the WebSocket handler in apps/gateway/src/ws.ts"
4. "Add reconnection handling with last_event_id"
```

### Use Multi-Turn for Complex Features

For complex features, have a focused conversation:

```
Turn 1: "I need to add agent versioning. Let's plan this out first."
Turn 2: "That looks good. Create the migration."
Turn 3: "Now the repository methods."
Turn 4: "Now the API endpoints."
Turn 5: "Finally, the tests."
```

### Reset Context When Switching Topics

When changing topics significantly:

```
"Let's switch to a new topic. I want to work on the SDK now.
Forget the API discussion - focus on packages/sdk-python/"
```

---

## Working with Generated Code

### Always Review Output

Claude Code generates good code, but always review:

- Does it follow project conventions?
- Are there security implications?
- Does it handle edge cases you care about?
- Are the tests comprehensive?

### Use the Diff View

When modifying existing files:

```
"Show me what changes you'd make to apps/api/src/main.py
as a diff, so I can review before applying"
```

### Request Explanations

For complex logic:

```
"Add comments explaining the span correlation logic,
especially the trace reconstruction algorithm"
```

---

## Project-Specific Tips

### Database Work

```
# Include the migration context
"Add a column to track retry count. Here's the current schema:
[paste from supabase/migrations/]"

# Reference enums
"Use the execution_status enum (pending, running, completed, failed, cancelled, timeout)"
```

### OpenTelemetry Work

```
# Be explicit about OTel conventions
"Map this to gen_ai semantic conventions:
- gen_ai.system = 'openai'
- gen_ai.request.model = model name from response"
```

### SDK Development

```
# Specify compatibility requirements
"This needs to work with Python 3.9+ and support both
sync and async usage patterns"
```

---

## Common Pitfalls to Avoid

### 1. Too Much at Once

```
# ❌ Too broad
"Build the entire telemetry ingestion system"

# ✅ Focused
"Build the span parser for the telemetry ingestion system"
```

### 2. Missing Context

```
# ❌ No context
"Fix the bug in the repository"

# ✅ With context
"Fix the null agent_id bug in ExecutionRepository.create()
at line 45 of apps/api/src/executions/repository.py"
```

### 3. Not Specifying Conventions

```
# ❌ Ambiguous
"Create a new model"

# ✅ Clear
"Create a Pydantic model for AgentVersion with:
- snake_case field names
- UUID for id, int for version_number
- Optional[dict] for config
- datetime for created_at"
```

### 4. Ignoring Existing Patterns

```
# ❌ Starting fresh
"Write a new way to handle errors"

# ✅ Following patterns
"Add error handling following the pattern in
apps/api/src/core/exceptions.py"
```

---

## Productivity Tips

### 1. Create Prompt Templates

Save common prompts for reuse:

```bash
# ~/.claude/prompts/new-module.md
Create a new module in apps/api/src/{module}/:
- router.py with CRUD endpoints
- service.py with business logic
- repository.py with database access
- schemas.py with Pydantic models
- __init__.py exporting public interface

Follow patterns in apps/api/src/agents/
```

### 2. Use Comments as Prompts

Leave TODO comments for Claude Code:

```python
# TODO: Claude - add retry logic with exponential backoff
async def send_telemetry(data: TelemetryPayload):
    await client.post("/telemetry", json=data)
```

Then: `"Implement the TODO in apps/api/src/telemetry/client.py"`

### 3. Batch Related Changes

Instead of many small prompts:

```
"Make these related changes together:
1. Add 'priority' field to Agent model
2. Update AgentCreate and AgentResponse schemas
3. Add priority to the seed data
4. Update tests to include priority"
```

### 4. Keep a Prompt Journal

Track what works well in a `.claude-notes.md` file:

```markdown
## What Worked Well

- Including both the file to modify AND a reference file
- Asking for explanation before implementation on complex features
- Breaking SDK work into: interface → implementation → tests

## Prompts to Reuse

- "Review for OTel compliance: [code]"
- "Add tests following tests/conftest.py fixtures"
```

---

## When to Use Claude Code

### Great For

- Scaffolding new modules and files
- Implementing features with clear patterns
- Writing tests (especially comprehensive test cases)
- Code review and suggestions
- Debugging with context
- Documentation generation
- Refactoring with behavior preservation

### Consider Alternatives

- Very exploratory/experimental code (might want manual iteration)
- Extremely performance-critical code (need manual optimization)
- Complex system design (better as conversation first)
- Security-critical code (needs expert review regardless)

---

## Checklist: Before Submitting a Prompt

- [ ] Is the task clearly defined?
- [ ] Have I specified the file path(s)?
- [ ] Did I reference existing patterns if applicable?
- [ ] Is the expected output format clear?
- [ ] Have I included constraints (performance, compatibility)?
- [ ] Is the prompt focused enough for one response?
