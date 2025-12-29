# Claude Code Quick Reference

> Cheat sheet for common Claude Code patterns and prompts.

---

## 🚀 Starting Commands

```bash
# Initialize Claude Code in your project
claude init

# Start interactive session
claude chat

# Run a single prompt
claude "your prompt here"

# Include specific files for context
claude --files path/to/file.py "your prompt"

# Include directory
claude --files src/ "your prompt"
```

---

## 📝 Prompt Templates

### Create New File

```
Create [path/to/file.ext] with:
- [requirement 1]
- [requirement 2]
Follow the pattern in [reference/file.ext]
```

### Modify Existing Code

```
In [path/to/file.ext], modify [function/class] to:
- [change 1]
- [change 2]
Keep [existing behavior] unchanged.
```

### Add Tests

```
Write tests for [module] in [test/path]:
- Happy path for [operation]
- Edge cases: [list]
- Error cases: [list]
Use fixtures from [conftest location]
```

### Debug

```
Bug: [description]
Location: [file:line]
Error: [message]
Expected: [behavior]
Actual: [behavior]
```

### Review

```
Review [file/code] for:
□ Project conventions
□ Error handling
□ Performance
□ Security
□ Test coverage
```

---

## 🏗️ Project-Specific Shortcuts

### Database

| Task | Prompt Start |
|------|-------------|
| New migration | "Create migration in supabase/migrations/ that..." |
| Query optimization | "Optimize this query: [query]. EXPLAIN output: [output]" |
| Add column | "Add [column] to [table], update affected views/functions" |
| Seed data | "Add realistic seed data to supabase/seed.sql for..." |

### API (FastAPI)

| Task | Prompt Start |
|------|-------------|
| New endpoint | "Add [METHOD] /[path] endpoint in apps/api/src/[module]/router.py" |
| New module | "Create [module] module following apps/api/src/agents/ pattern" |
| Schema | "Create Pydantic schemas in apps/api/src/[module]/schemas.py for..." |
| Repository | "Add [methods] to [Module]Repository in apps/api/src/[module]/repository.py" |

### SDK

| Task | Prompt Start |
|------|-------------|
| Client method | "Add [method] to ObservabilityClient with..." |
| Decorator | "Update @observe decorator to also capture..." |
| Integration | "Create [Framework] integration following LangChain pattern" |

### Testing

| Task | Prompt Start |
|------|-------------|
| Unit tests | "Write unit tests for [module] in tests/unit/test_[module].py" |
| Integration | "Write integration tests for [endpoint] in tests/integration/" |
| Fixtures | "Add fixtures to tests/conftest.py for [entity]" |
| Coverage | "What test cases am I missing for [feature]?" |

---

## 🔧 Common Patterns

### Error Handling Pattern

```
Add error handling to [function]:
- Catch [specific exceptions]
- Log with context
- Return [appropriate response]
Follow apps/api/src/core/exceptions.py patterns
```

### Async Pattern

```
Convert [function] to async:
- Use asyncpg/aiohttp/etc.
- Handle connection pooling
- Add proper timeout handling
```

### Validation Pattern

```
Add validation to [endpoint/function]:
- Validate [field constraints]
- Return 400 with details on failure
- Use Pydantic validators if in schema
```

### Pagination Pattern

```
Add pagination to [endpoint]:
- Query params: limit (max 100), offset or cursor
- Response: items[], total, next_cursor
- Follow existing list endpoints pattern
```

---

## ⚡ Power User Tips

### Combining Multiple Files

```bash
claude --files src/models.py --files src/service.py --files tests/test_service.py \
  "Add validation to service.create() and update tests"
```

### Chain of Thought

```
Think through this step by step:
1. First, analyze [current state]
2. Then, identify [issues/opportunities]
3. Finally, propose [solution]

[Your actual question]
```

### Diff Preview

```
Show me the changes as a diff before applying.
Only show the diff, don't apply yet.
```

### Minimal Changes

```
Make the minimum changes necessary to [goal].
Don't refactor unrelated code.
```

---

## 📊 Project Status Reference

### Database Tables

```
profiles          → User management
agents            → Agent definitions
executions        → Execution traces
tool_calls        → Tool invocations
execution_events  → Event stream (OTel spans)
```

### Enums

```sql
agent_status:     active | inactive | deprecated | archived
execution_status: pending | running | completed | failed | cancelled | timeout
event_type:       span_start | span_end | llm_request | llm_response | tool_call | tool_result | error | custom
```

### Key Paths

```
Backend API:   apps/api/src/
Gateway:       apps/gateway/src/
Python SDK:    packages/sdk-python/src/
TS SDK:        packages/sdk-typescript/src/
Migrations:    supabase/migrations/
Tests:         apps/api/tests/, tests/
```

---

## 🚨 Common Mistakes

| Mistake | Fix |
|---------|-----|
| "Make it better" | Specify what "better" means |
| No file path | Always include path |
| Too much scope | Break into smaller tasks |
| No pattern reference | Reference existing similar code |
| Forgetting async | Specify sync/async requirement |
| Missing error cases | List error scenarios explicitly |

---

## ✅ Pre-Prompt Checklist

Before submitting a prompt:

- [ ] Clear task definition
- [ ] File path(s) specified
- [ ] Pattern/reference included
- [ ] Output format specified
- [ ] Constraints mentioned
- [ ] Focused scope (one task)

---

## 🔗 Related Docs

- `CLAUDE.md` - Project context (repo root)
- `docs/claude-code/PROMPTS.md` - Detailed prompt examples
- `docs/claude-code/WORKFLOWS.md` - Step-by-step workflows
- `docs/claude-code/BEST_PRACTICES.md` - Tips and strategies
