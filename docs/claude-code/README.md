# Claude Code Development Guide

> Documentation for developing the AI Agent Observability Platform with Claude Code.

## Quick Start

1. **Set up Claude Code** in your project directory
2. **Read CLAUDE.md** at the repo root - this provides project context to Claude
3. **Use Session Starters** to begin your development session
4. **Follow Workflows** for complex features

## Documentation Files

| File | Purpose | When to Use |
|------|---------|-------------|
| **CLAUDE.md** (repo root) | Project context | Always present - Claude reads this automatically |
| **PROMPTS.md** | Prompt examples by phase | Looking for specific prompt patterns |
| **WORKFLOWS.md** | Step-by-step guides | Implementing complex features |
| **BEST_PRACTICES.md** | Tips and strategies | Improving Claude Code effectiveness |
| **QUICK_REFERENCE.md** | Cheat sheet | Quick lookup during development |
| **SESSION_STARTERS.md** | Ready-to-use prompts | Starting a new development session |

## Development Phases

### Phase 1: Database Foundation ✅
- [x] Migration script
- [x] Core tables and enums
- [ ] Seed data
- [ ] Validation queries

### Phase 2: Core API
- [ ] Project scaffolding
- [ ] Agents module (CRUD)
- [ ] Executions module
- [ ] Error handling

### Phase 3: Telemetry
- [ ] OTLP parser
- [ ] Ingestion endpoint
- [ ] Real-time streaming

### Phase 4: SDK
- [ ] Python SDK core
- [ ] @observe decorator
- [ ] LangChain integration

### Phase 5: Frontend
- [ ] Node.js gateway
- [ ] React dashboard
- [ ] Execution visualization

## Recommended Workflow

```
1. Check CLAUDE.md is current
         ↓
2. Pick a Session Starter
         ↓
3. Follow the Workflow
         ↓
4. Use PROMPTS.md for specifics
         ↓
5. Review with BEST_PRACTICES.md
```

## Keeping Docs Updated

As the project evolves:

- **Update CLAUDE.md** when:
  - Tech stack changes
  - New conventions are established
  - Development phase changes
  - Directory structure changes

- **Add to SESSION_STARTERS.md** when:
  - You find a prompt that works well
  - New phases begin

- **Update QUICK_REFERENCE.md** when:
  - New shortcuts are discovered
  - Common patterns emerge

## Contributing

When you discover effective prompts or workflows, add them to the appropriate documentation file so they're available for future sessions.
