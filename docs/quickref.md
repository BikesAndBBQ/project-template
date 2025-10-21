# Quick Reference Guide

A fast reference for Python, FastAPI, and common patterns you'll use during development.

## Python Basics

### Type Hints
```python
# Basic types
name: str = "Alice"
age: int = 30
is_active: bool = True
price: float = 19.99

# Collections
names: list[str] = ["Alice", "Bob"]
scores: dict[str, int] = {"Alice": 95, "Bob": 87}
unique_ids: set[int] = {1, 2, 3}

# Optional (can be None)
middle_name: str | None = None
user_id: int | None = 42

# Function signatures
def greet(name: str, age: int = 18) -> str:
    return f"Hello {name}, age {age}"

# Async functions
async def fetch_data(url: str) -> dict[str, str]:
    return {"result": "data"}
```

### List Comprehensions
```python
# Basic
squares = [x**2 for x in range(10)]

# With condition
evens = [x for x in range(10) if x % 2 == 0]

# Dict comprehension
square_dict = {x: x**2 for x in range(5)}
```

### F-Strings
```python
name = "Alice"
age = 30

# Basic
greeting = f"Hello {name}"

# With expressions
info = f"{name} is {age} years old"

# Multi-line
message = f"""
Name: {name}
Age: {age}
"""
```

## FastAPI Patterns

### Creating a Router
```python
from fastapi import APIRouter

router = APIRouter(prefix="/users", tags=["users"])

@router.get("/")
async def list_users():
    return []
```

### Path Parameters
```python
@router.get("/{user_id}")
async def get_user(user_id: int):
    return {"user_id": user_id}
```

### Query Parameters
```python
@router.get("/")
async def list_users(skip: int = 0, limit: int = 10):
    return {"skip": skip, "limit": limit}
```

### Request Body with Pydantic
```python
from pydantic import BaseModel

class UserCreate(BaseModel):
    name: str
    email: str
    age: int | None = None

@router.post("/")
async def create_user(user: UserCreate):
    return user
```

### Response Model
```python
class UserResponse(BaseModel):
    id: int
    name: str
    email: str

@router.get("/{user_id}", response_model=UserResponse)
async def get_user(user_id: int):
    return UserResponse(id=user_id, name="Alice", email="alice@example.com")
```

### Status Codes
```python
from fastapi import status

@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_user(user: UserCreate):
    return user

@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(user_id: int):
    return None
```

### Error Handling
```python
from fastapi import HTTPException, status

@router.get("/{user_id}")
async def get_user(user_id: int):
    if user_id not in users:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    return users[user_id]
```

### Dependency Injection
```python
from fastapi import Depends

def get_current_user(token: str = Header(...)):
    # Validate token and return user
    return {"user": "alice"}

@router.get("/me")
async def read_users_me(current_user: dict = Depends(get_current_user)):
    return current_user
```

## pytest Basics

### Simple Test
```python
def test_addition():
    assert 2 + 2 == 4
```

### Testing FastAPI Endpoints
```python
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}

def test_create_user():
    response = client.post(
        "/users/",
        json={"name": "Alice", "email": "alice@example.com"}
    )
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Alice"
```

### Async Tests
```python
import pytest

@pytest.mark.asyncio
async def test_async_function():
    result = await some_async_function()
    assert result == expected_value
```

### Fixtures
```python
import pytest

@pytest.fixture
def sample_user():
    return {"name": "Alice", "email": "alice@example.com"}

def test_user_creation(sample_user):
    assert sample_user["name"] == "Alice"
```

## Common Commands

### Virtual Environment
```bash
# Create
python3 -m venv .venv

# Activate (macOS/Linux)
source .venv/bin/activate

# Deactivate
deactivate

# Install dependencies
pip install -r requirements.txt

# Freeze dependencies
pip freeze > requirements.txt
```

### Running the Server
```bash
# Development (auto-reload)
DEBUG=true python main.py

# Production
DEBUG=false python main.py

# Direct uvicorn
uvicorn main:app --reload --port 3000
```

### pytest
```bash
# Run all tests
pytest

# Run specific test file
pytest tests/test_health.py

# Run with verbose output
pytest -v

# Run with coverage
pytest --cov=src

# Run specific test function
pytest tests/test_health.py::test_health_check
```

### Ruff
```bash
# Format code
ruff format .

# Check for issues
ruff check .

# Auto-fix issues
ruff check --fix .
```

## Pydantic Validation

### Field Validation
```python
from pydantic import BaseModel, Field, EmailStr

class User(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    email: EmailStr
    age: int = Field(..., ge=0, le=150)
    is_active: bool = True
```

### Custom Validators
```python
from pydantic import BaseModel, field_validator

class User(BaseModel):
    username: str

    @field_validator('username')
    def username_alphanumeric(cls, v):
        assert v.isalnum(), 'must be alphanumeric'
        return v
```

### Config
```python
class User(BaseModel):
    id: int
    name: str

    class Config:
        from_attributes = True  # Allow ORM models
```

## SQLAlchemy Async Patterns

### Model Definition
```python
from sqlalchemy import Column, Integer, String
from src.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
```

### Database Session
```python
from sqlalchemy.ext.asyncio import AsyncSession
from src.database import get_db
from fastapi import Depends

@router.get("/users")
async def list_users(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(User))
    users = result.scalars().all()
    return users
```

### CRUD Operations
```python
from sqlalchemy import select

# Create
new_user = User(name="Alice", email="alice@example.com")
db.add(new_user)
await db.commit()
await db.refresh(new_user)

# Read
result = await db.execute(select(User).where(User.id == user_id))
user = result.scalar_one_or_none()

# Update
user.name = "Alice Updated"
await db.commit()

# Delete
await db.delete(user)
await db.commit()
```

## Environment Variables

### Reading from .env
```python
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    app_name: str = "My API"
    debug: bool = True
    database_url: str

    class Config:
        env_file = ".env"

settings = Settings()
```

### .env File Example
```bash
APP_NAME="My Production API"
DEBUG=false
DATABASE_URL="postgresql+asyncpg://user:pass@localhost:5432/db"
```

## HTTP Status Codes

### Common Codes
```python
200  # OK - Success
201  # Created - Resource created successfully
204  # No Content - Success with no response body
400  # Bad Request - Invalid request
401  # Unauthorized - Authentication required
403  # Forbidden - Authenticated but not authorized
404  # Not Found - Resource doesn't exist
422  # Unprocessable Entity - Validation error
500  # Internal Server Error - Server error
```

### Using in FastAPI
```python
from fastapi import status

@router.post("/", status_code=status.HTTP_201_CREATED)
@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
@router.get("/{id}", status_code=status.HTTP_200_OK)
```
