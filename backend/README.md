# Backend - FastAPI Application

FastAPI backend application with automatic OpenAPI documentation.

## Setup

### 1. Create Virtual Environment

```bash
python3 -m venv .venv
source .venv/bin/activate  # or let direnv handle it
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Application

Copy `.env.example` to `.env` and replace `CHANGEME` values:

```bash
cp .env.example .env
# Edit .env with your settings
```

### 4. Start Database (Optional - if using database features)

```bash
# From project root
docker-compose up -d
```

### 5. Run Migrations (Optional - if using database features)

```bash
alembic upgrade head
```

## Running the Server

### Development Server

```bash
python main.py
```

The server will start on http://localhost:3000

### API Documentation

Visit http://localhost:3000/docs for interactive Swagger UI documentation.

Visit http://localhost:3000/redoc for ReDoc documentation.

## Development

### VSCode

- **F5**: Start debugging
- **Cmd+Shift+B**: Run server task

### Project Structure

```
backend/
├── main.py              # Application entry point
├── requirements.txt     # Python dependencies
├── .envrc               # direnv auto-activation
├── src/
│   ├── api/
│   │   └── routes/      # API endpoint modules
│   │       └── health.py
│   ├── config.py        # Application settings
│   ├── database.py      # Database setup (database-v1+)
│   ├── models/          # SQLAlchemy models (database-v1+)
│   └── schemas/         # Pydantic schemas (crud-v1+)
└── tests/               # pytest tests (testing-v1+)
```

### Adding New Endpoints

1. Create a new router file in `src/api/routes/`
2. Define your endpoints using FastAPI decorators
3. Include the router in `main.py`

Example:

```python
# src/api/routes/users.py
from fastapi import APIRouter

router = APIRouter(prefix="/users", tags=["users"])

@router.get("/")
async def list_users():
    return []
```

```python
# main.py
from src.api.routes import health, users

app.include_router(health.router)
app.include_router(users.router)
```

### Configuration

Application settings are managed in `src/config.py` using Pydantic Settings.

Environment variables can be set in a `.env` file (not committed to git):

```bash
# .env
APP_NAME="My API"
DEBUG=false
```

## Tools

- **Ruff**: Fast linting and formatting (runs on save in VSCode)
- **Type checking**: Strict mode enabled via Pylance
- **direnv**: Auto-activates venv when entering backend directory

## Database

### Creating Migrations

When you add or modify models, create a migration:

```bash
# Auto-generate migration from model changes
alembic revision --autogenerate -m "add users table"

# Review the generated migration in alembic/versions/
# Then apply it:
alembic upgrade head
```

### Common Migration Commands

```bash
# Create empty migration
alembic revision -m "migration name"

# Apply all pending migrations
alembic upgrade head

# Downgrade one migration
alembic downgrade -1

# Show current version
alembic current

# Show migration history
alembic history
```

### Creating Models

1. Create a new model file in `src/models/`
2. Import it in `src/models/__init__.py` so Alembic can find it
3. Generate and run migration

Example:

```python
# src/models/user.py
from sqlalchemy import Column, Integer, String
from src.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    name = Column(String, nullable=False)
```

```python
# src/models/__init__.py
from src.database import Base
from src.models.user import User  # Add this import

__all__ = ["Base", "User"]
```

Then run:
```bash
alembic revision --autogenerate -m "add users table"
alembic upgrade head
```

## Health Check

The `/health` endpoint returns the API status:

```bash
curl http://localhost:3000/health
# {"status": "healthy"}
```
