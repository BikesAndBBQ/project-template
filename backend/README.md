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

Edit `src/config.py` and replace `CHANGEME` values with your application settings.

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

## Health Check

The `/health` endpoint returns the API status:

```bash
curl http://localhost:3000/health
# {"status": "healthy"}
```
