# FastAPI Project Template

A professional, production-ready FastAPI project template with optional database, testing, and deployment configurations.

## Features

- ✅ FastAPI with automatic OpenAPI documentation
- ✅ Structured project layout (src/, tests/, proper imports)
- ✅ VSCode debug configuration and tasks
- ✅ Health check endpoint
- ✅ Ruff for formatting and linting
- ✅ Strict type checking enabled
- ✅ direnv for automatic venv activation
- 🔧 Optional: pytest with async support (testing-v1)
- 🔧 Optional: PostgreSQL + SQLAlchemy + Alembic (database-v1)
- 🔧 Optional: Docker & Docker Compose (database-v1)
- 🔧 Optional: Example CRUD operations (crud-v1)
- 🔧 Optional: React frontend (frontend-v1)
- 🔧 Optional: Deployment configuration (deployment-v1)

## Quick Start

### 1. Clone and Setup

```bash
git clone <this-repo> my-project
cd my-project

# Choose your starting point
git checkout project-ready-v1  # Minimal FastAPI
# OR
git checkout -b main project-ready-v1
git merge testing-v1 database-v1  # Merge additional features
```

### 2. Install Dependencies

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate  # or let direnv handle it
pip install -r requirements.txt
```

### 3. Customize

Search for "CHANGEME" throughout the codebase and replace with your values:
- App name in [backend/src/config.py](backend/src/config.py)
- Model/schema names (e.g., rename `Item` to your domain entity)

### 4. Run

```bash
python main.py
```

Visit http://localhost:3000/docs for interactive API documentation.

## Available Tags

### project-ready-v1
Minimal FastAPI project suitable for rapid development:
- FastAPI app on port 3000
- Health check endpoint
- VSCode debug configuration
- Clean, professional structure
- Ruff formatting and linting
- Strict type checking

### testing-v1
Adds testing capabilities:
- pytest with async support
- Test fixtures and example tests
- VSCode test integration

### database-v1
Adds database support:
- PostgreSQL with Docker Compose
- SQLAlchemy (async) ORM
- Alembic migrations
- Database session management

### crud-v1
Adds example CRUD operations:
- SQLAlchemy models
- Pydantic schemas
- Complete CRUD endpoints
- Tests for CRUD operations

## Project Structure

```
.
├── backend/
│   ├── main.py              # Application entry point
│   ├── requirements.txt     # Python dependencies
│   ├── .envrc               # direnv configuration
│   ├── src/
│   │   ├── api/
│   │   │   └── routes/      # API endpoints
│   │   ├── models/          # SQLAlchemy models (database-v1+)
│   │   ├── schemas/         # Pydantic schemas (crud-v1+)
│   │   ├── config.py        # Configuration
│   │   └── database.py      # DB setup (database-v1+)
│   ├── tests/               # pytest tests (testing-v1+)
│   ├── alembic/             # Migrations (database-v1+)
│   └── Dockerfile           # Container (database-v1+)
├── docs/                    # Learning materials (optional)
├── .vscode/                 # VSCode configuration
├── docker-compose.yml       # Local services (database-v1+)
└── README.md
```

## Development

### Running the Server

```bash
cd backend
python main.py
```

Or use VSCode: **Cmd+Shift+B** (Run Build Task)

### Debugging

Press **F5** in VSCode to start debugging with breakpoints.

### Running Tests

```bash
pytest backend/tests
```

(Requires testing-v1 or later)

### VSCode Tasks

- **Cmd+Shift+B**: Run FastAPI server
- **F5**: Start debugging

### direnv Setup

If you have direnv installed and configured:

```bash
cd backend
direnv allow
```

Your venv will automatically activate when you enter the backend directory.

## Customization Guide

See [Claude.md](./Claude.md) for complete customization instructions and CHANGEME checklist.

## Requirements

- Python 3.11+
- pip for package management
- (Optional) direnv for auto-activation
- (Optional) Docker for database (database-v1+)

## License

MIT (or your preferred license)
