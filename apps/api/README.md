# Agent Observer API

FastAPI backend for the AI Agent Observability Platform.

## Setup

### Prerequisites

- Python 3.11+
- Poetry
- PostgreSQL (or Supabase account)

### Installation

```bash
# Install dependencies
poetry install

# Copy environment template
cp .env.example .env

# Edit .env with your configuration
```

### Configuration

Edit `.env` file with your settings:

```env
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_KEY=your-anon-key
DATABASE_URL=postgresql://user:password@localhost:5432/agent_observer
SECRET_KEY=your-secret-key
```

## Development

### Run the API

```bash
# Development mode with auto-reload
poetry run uvicorn src.main:app --reload --port 8000

# Or using the configured settings
poetry run uvicorn src.main:app --reload
```

The API will be available at:
- API: http://localhost:8000
- Interactive docs: http://localhost:8000/docs
- Alternative docs: http://localhost:8000/redoc

### Run Tests

```bash
# Run all tests
poetry run pytest

# Run with coverage
poetry run pytest --cov=src --cov-report=html

# Run specific test file
poetry run pytest tests/test_agents.py

# Run with verbose output
poetry run pytest -v
```

### Code Quality

```bash
# Format code with Black
poetry run black src tests

# Lint with Ruff
poetry run ruff check src tests

# Type check with mypy
poetry run mypy src
```

## Project Structure

```
apps/api/
├── src/
│   ├── __init__.py
│   ├── main.py           # FastAPI app entry point
│   ├── config.py         # Configuration settings
│   ├── database.py       # Database connection
│   ├── core/
│   │   ├── exceptions.py # Custom exceptions
│   │   ├── middleware.py # Request middleware
│   │   └── deps.py       # Dependency injection
│   └── agents/           # Agents module
│       ├── router.py     # API routes
│       ├── service.py    # Business logic
│       ├── repository.py # Data access
│       └── schemas.py    # Pydantic models
├── tests/
│   ├── conftest.py       # Test fixtures
│   └── test_agents.py    # Agent tests
├── pyproject.toml
└── Dockerfile
```

## API Endpoints

### Health Checks

- `GET /health` - Basic health check
- `GET /health/db` - Database connectivity check

### Agents

- `POST /api/v1/agents` - Create a new agent
- `GET /api/v1/agents` - List all agents (paginated)
- `GET /api/v1/agents/{id}` - Get agent by ID
- `PUT /api/v1/agents/{id}` - Update agent
- `DELETE /api/v1/agents/{id}` - Delete agent (soft delete)

See the interactive documentation at `/docs` for detailed API specifications.

## Docker

### Build Image

```bash
docker build -t agent-observer-api .
```

### Run Container

```bash
docker run -p 8000:8000 \
  -e DATABASE_URL=your-db-url \
  -e SUPABASE_URL=your-supabase-url \
  -e SUPABASE_KEY=your-supabase-key \
  -e SECRET_KEY=your-secret \
  agent-observer-api
```

## Development Patterns

### Adding a New Module

Follow the agents module pattern:

1. Create module directory: `src/module_name/`
2. Add `schemas.py` - Pydantic models for request/response
3. Add `repository.py` - Database operations
4. Add `service.py` - Business logic
5. Add `router.py` - API endpoints
6. Add tests in `tests/test_module_name.py`
7. Register router in `main.py`

### Database Operations

Always use the repository pattern:

```python
# In repository.py
class MyRepository:
    def __init__(self, conn: asyncpg.Connection) -> None:
        self.conn = conn

    async def create(self, data: CreateSchema) -> dict:
        query = "INSERT INTO table ..."
        row = await self.conn.fetchrow(query, ...)
        return dict(row)
```

### Testing

Use the provided fixtures:

```python
@pytest.mark.asyncio
async def test_something(db_connection, test_profile_id):
    service = MyService(db_connection)
    result = await service.do_something()
    assert result is not None
```

## Troubleshooting

### Database Connection Issues

```bash
# Test database connectivity
psql -h localhost -U postgres -d agent_observer

# Check if Supabase is accessible
curl https://your-project.supabase.co/rest/v1/
```

### Import Errors

```bash
# Ensure you're in the project root
cd apps/api

# Reinstall dependencies
poetry install
```

### Test Failures

```bash
# Clear pytest cache
rm -rf .pytest_cache

# Run with verbose output
poetry run pytest -vv
```

## Contributing

1. Follow the existing code patterns
2. Write tests for new features
3. Run code quality checks before committing
4. Update documentation as needed

## Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Pydantic Documentation](https://docs.pydantic.dev/)
- [asyncpg Documentation](https://magicstack.github.io/asyncpg/)
