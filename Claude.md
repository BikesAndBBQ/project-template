# Working with Claude on This Project

## Project Purpose
This is a reusable FastAPI project template. Clone this repo to start new Python/FastAPI projects quickly with professional structure already in place.

## Commit Philosophy
- **You (the developer) handle all commits** - Review every diff carefully before committing
- **Small, atomic commits** - One logical change per commit
- **Never mix bugs with features** - If you notice a bug while working on a feature, note it separately and fix it in a dedicated commit later
- **Test between commits** - Verify things work before moving on

## Commit Message Style
- First line: Short description of change
- Blank line
- Additional details if necessary

Example:
```
Add health check endpoint

Creates /health endpoint that returns 200 with {"status": "healthy"}
```

## Tag/Branch Structure

### Main Branch
- Contains the most basic project-ready checkpoint
- Tag: `project-ready-vN` (where N increments with each snapshot)

### Feature Branches
Each feature is developed on a separate branch and can be merged into main or other branches as needed:

- `feature/testing` → Tags: `testing-v1`, `testing-v2`, etc.
  - pytest setup, test fixtures, example tests

- `feature/database` → Tags: `database-v1`, `database-v2`, etc.
  - PostgreSQL, SQLAlchemy (async), Alembic migrations, Docker Compose

- `feature/crud` → Tags: `crud-v1`, `crud-v2`, etc.
  - Example CRUD endpoints with SQLAlchemy models and Pydantic schemas

- `feature/frontend` → Tags: `frontend-v1`, `frontend-v2`, etc.
  - React + TypeScript, OpenAPI client generation

- `feature/deployment` → Tags: `deployment-v1`, `deployment-v2`, etc.
  - Production configuration, Railway/Render setup

### Learning Materials Branch
- `docs/learning-materials` - Python/FastAPI reference materials
- May be merged to main or kept separate

## Using This Template

1. **Clone this repo:**
   ```bash
   git clone <this-repo> my-new-project
   cd my-new-project
   ```

2. **Check out desired features:**
   ```bash
   # Start with base
   git checkout project-ready-v1

   # Or merge in features you want
   git checkout -b main
   git merge feature/testing
   git merge feature/database
   ```

3. **Customize for your project:**
   - Search for "CHANGEME" and replace with your values
   - Update `src/config.py` with your app name
   - Rename example models/schemas (`Item` → your domain)
   - Update README.md with your project description

4. **Set up development environment:**
   ```bash
   cd backend
   python3 -m venv .venv
   source .venv/bin/activate  # or use 'va' alias
   pip install -r requirements.txt
   ```

5. **Start developing:**
   ```bash
   python main.py  # Starts on port 3000
   # Visit http://localhost:3000/docs for API documentation
   ```

## CHANGEME Checklist

When starting a new project, search for "CHANGEME" and update:

- [ ] `src/config.py` - App name
- [ ] Model/schema names (rename `Item` to your domain)
- [ ] README.md - Project description
- [ ] `.env` file - Environment-specific configuration (never commit this file)
- [ ] Any other placeholder values

## Development Workflow

1. Activate virtual environment: `source backend/.venv/bin/activate`
2. Run server: `python backend/main.py`
3. Run tests: `pytest backend/tests`
4. Access docs: http://localhost:3000/docs
5. Debug: Press F5 in VSCode

## Bug Tracking

When bugs are discovered during feature work:
- Note the bug in a comment or separate file
- DO NOT fix it in the same commit as feature work
- Create a dedicated commit for the bug fix later
- Keep feature commits clean and focused

## Coding Standards

### SQLAlchemy Models
- Use SQLAlchemy 2.0 style with `Mapped[]` type annotations
- Import `Mapped` and `mapped_column` from `sqlalchemy.orm`
- Pattern: `field_name: Mapped[python_type] = mapped_column(...)`
- For simple fields, `mapped_column()` can be omitted: `name: Mapped[str]`
- For configured types, pass as first argument: `mapped_column(DateTime(timezone=True), ...)`

Example:
```python
from datetime import datetime
from sqlalchemy import DateTime, String
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.sql import func

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    email: Mapped[str] = mapped_column(String, unique=True, index=True)
    name: Mapped[str]  # Simple field, mapped_column() omitted
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now()
    )
```
