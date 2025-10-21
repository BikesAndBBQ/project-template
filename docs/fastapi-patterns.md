# FastAPI Patterns and Best Practices

Common patterns you'll use when building REST APIs with FastAPI, with a focus on interview-friendly code.

## Project Structure

### Recommended Layout
```
backend/
├── main.py              # Application entry point
├── src/
│   ├── api/
│   │   └── routes/      # API endpoints by domain
│   │       ├── health.py
│   │       ├── users.py
│   │       └── items.py
│   ├── models/          # SQLAlchemy ORM models
│   │   ├── user.py
│   │   └── item.py
│   ├── schemas/         # Pydantic request/response models
│   │   ├── user.py
│   │   └── item.py
│   ├── database.py      # Database configuration
│   └── config.py        # Application settings
└── tests/
    └── api/
        ├── test_health.py
        └── test_users.py
```

## Request/Response Patterns

### Simple GET Endpoint
```python
from fastapi import APIRouter

router = APIRouter()

@router.get("/health")
async def health_check():
    return {"status": "healthy"}
```

### GET with Path Parameter
```python
@router.get("/users/{user_id}")
async def get_user(user_id: int):
    # FastAPI automatically validates that user_id is an int
    return {"user_id": user_id, "name": "Alice"}
```

### GET with Query Parameters
```python
@router.get("/users")
async def list_users(
    skip: int = 0,
    limit: int = 10,
    search: str | None = None
):
    # /users?skip=10&limit=20&search=alice
    return {
        "skip": skip,
        "limit": limit,
        "search": search
    }
```

### POST with Request Body
```python
from pydantic import BaseModel

class UserCreate(BaseModel):
    name: str
    email: str
    age: int | None = None

@router.post("/users")
async def create_user(user: UserCreate):
    # FastAPI automatically:
    # 1. Parses JSON body
    # 2. Validates against UserCreate schema
    # 3. Returns 422 if validation fails
    return {"id": 1, **user.model_dump()}
```

### Response Models (Best Practice!)
```python
class UserResponse(BaseModel):
    id: int
    name: str
    email: str
    # Note: age is not included in response

@router.post("/users", response_model=UserResponse)
async def create_user(user: UserCreate) -> UserResponse:
    # FastAPI ensures response matches UserResponse schema
    # Even if you return extra fields, only id/name/email are sent
    return UserResponse(id=1, name=user.name, email=user.email)
```

### List Responses
```python
@router.get("/users", response_model=list[UserResponse])
async def list_users() -> list[UserResponse]:
    users = [
        UserResponse(id=1, name="Alice", email="alice@example.com"),
        UserResponse(id=2, name="Bob", email="bob@example.com"),
    ]
    return users
```

## Status Codes

### Setting Status Codes
```python
from fastapi import status

@router.post("/users", status_code=status.HTTP_201_CREATED)
async def create_user(user: UserCreate):
    return {"id": 1, **user.model_dump()}

@router.delete("/users/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(user_id: int):
    # 204 should have no response body
    return None
```

### Common Status Codes
```python
# Success
status.HTTP_200_OK              # GET, PUT, PATCH success
status.HTTP_201_CREATED         # POST success (resource created)
status.HTTP_204_NO_CONTENT      # DELETE success (no body)

# Client Errors
status.HTTP_400_BAD_REQUEST     # Invalid request
status.HTTP_401_UNAUTHORIZED    # Not authenticated
status.HTTP_403_FORBIDDEN       # Authenticated but not authorized
status.HTTP_404_NOT_FOUND       # Resource doesn't exist
status.HTTP_422_UNPROCESSABLE_ENTITY  # Validation error

# Server Errors
status.HTTP_500_INTERNAL_SERVER_ERROR
```

## Error Handling

### Raising HTTP Exceptions
```python
from fastapi import HTTPException, status

@router.get("/users/{user_id}")
async def get_user(user_id: int):
    if user_id not in users:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    return users[user_id]
```

### Custom Error Responses
```python
from fastapi import HTTPException

class UserNotFoundError(HTTPException):
    def __init__(self, user_id: int):
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User {user_id} not found"
        )

@router.get("/users/{user_id}")
async def get_user(user_id: int):
    if user_id not in users:
        raise UserNotFoundError(user_id)
    return users[user_id]
```

### Global Exception Handlers
```python
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

app = FastAPI()

@app.exception_handler(ValueError)
async def value_error_handler(request: Request, exc: ValueError):
    return JSONResponse(
        status_code=400,
        content={"detail": str(exc)}
    )
```

## Pydantic Schema Patterns

### Basic Schema
```python
from pydantic import BaseModel, Field

class UserCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    email: str = Field(..., pattern=r"^[\w\.-]+@[\w\.-]+\.\w+$")
    age: int = Field(..., ge=0, le=150)
```

### Schema Inheritance
```python
class UserBase(BaseModel):
    """Shared fields."""
    name: str
    email: str

class UserCreate(UserBase):
    """For POST requests - requires password."""
    password: str

class UserUpdate(UserBase):
    """For PUT/PATCH - all fields optional."""
    name: str | None = None
    email: str | None = None

class UserResponse(UserBase):
    """For responses - includes id, excludes password."""
    id: int

    class Config:
        from_attributes = True  # Allow ORM models
```

### Nested Schemas
```python
class Address(BaseModel):
    street: str
    city: str
    country: str

class UserCreate(BaseModel):
    name: str
    email: str
    address: Address

# Request body:
# {
#   "name": "Alice",
#   "email": "alice@example.com",
#   "address": {
#     "street": "123 Main St",
#     "city": "NYC",
#     "country": "USA"
#   }
# }
```

### Optional Fields
```python
class UserUpdate(BaseModel):
    name: str | None = None
    email: str | None = None
    age: int | None = None

# All fields are optional
# Can send: {"name": "Alice"}
# Or: {"email": "alice@example.com"}
# Or: {}
```

### Custom Validators
```python
from pydantic import BaseModel, field_validator

class UserCreate(BaseModel):
    username: str
    email: str

    @field_validator('username')
    def username_alphanumeric(cls, v):
        if not v.isalnum():
            raise ValueError('must be alphanumeric')
        return v

    @field_validator('email')
    def email_valid(cls, v):
        if '@' not in v:
            raise ValueError('must be valid email')
        return v.lower()  # Normalize to lowercase
```

## Router Organization

### Creating a Router
```python
# src/api/routes/users.py
from fastapi import APIRouter

router = APIRouter(
    prefix="/users",
    tags=["users"],  # Groups in OpenAPI docs
)

@router.get("/")
async def list_users():
    return []

@router.post("/")
async def create_user():
    return {}
```

### Including Routers in Main App
```python
# main.py
from fastapi import FastAPI
from src.api.routes import health, users

app = FastAPI(title="My API")

app.include_router(health.router)
app.include_router(users.router)

# URLs will be:
# GET /health
# GET /users/
# POST /users/
```

### Nested Routers
```python
# Can also nest routers
api_router = APIRouter(prefix="/api/v1")
api_router.include_router(users.router)
api_router.include_router(items.router)

app.include_router(api_router)

# URLs will be:
# GET /api/v1/users/
# GET /api/v1/items/
```

## Dependency Injection

### Simple Dependency
```python
from fastapi import Depends

def get_current_user(token: str = Header(...)):
    # Validate token, return user
    # This is a simplified example
    if token != "secret":
        raise HTTPException(401, "Invalid token")
    return {"username": "alice"}

@router.get("/me")
async def read_users_me(current_user: dict = Depends(get_current_user)):
    return current_user

# Request must include header: Authorization: secret
```

### Database Dependency
```python
from sqlalchemy.ext.asyncio import AsyncSession
from src.database import get_db

@router.get("/users/{user_id}")
async def get_user(
    user_id: int,
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(
        select(User).where(User.id == user_id)
    )
    user = result.scalar_one_or_none()
    if not user:
        raise HTTPException(404, "User not found")
    return user
```

### Dependency with Parameters
```python
from typing import Annotated

def require_role(role: str):
    """Returns a dependency that checks for specific role."""
    def role_checker(current_user: dict = Depends(get_current_user)):
        if current_user.get("role") != role:
            raise HTTPException(403, "Insufficient permissions")
        return current_user
    return role_checker

@router.delete("/users/{user_id}")
async def delete_user(
    user_id: int,
    admin: dict = Depends(require_role("admin"))
):
    # Only admins can delete users
    return {"deleted": user_id}
```

## Database Patterns (SQLAlchemy Async)

### Model Definition
```python
# src/models/user.py
from sqlalchemy import Column, Integer, String
from src.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False, index=True)
    age = Column(Integer, nullable=True)
```

### CRUD Operations
```python
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

# CREATE
@router.post("/users", response_model=UserResponse)
async def create_user(
    user: UserCreate,
    db: AsyncSession = Depends(get_db)
):
    db_user = User(**user.model_dump())
    db.add(db_user)
    await db.commit()
    await db.refresh(db_user)  # Get the generated ID
    return db_user

# READ (single)
@router.get("/users/{user_id}", response_model=UserResponse)
async def get_user(
    user_id: int,
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(
        select(User).where(User.id == user_id)
    )
    user = result.scalar_one_or_none()
    if not user:
        raise HTTPException(404, "User not found")
    return user

# READ (list)
@router.get("/users", response_model=list[UserResponse])
async def list_users(
    skip: int = 0,
    limit: int = 10,
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(
        select(User).offset(skip).limit(limit)
    )
    users = result.scalars().all()
    return users

# UPDATE
@router.put("/users/{user_id}", response_model=UserResponse)
async def update_user(
    user_id: int,
    user_update: UserUpdate,
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(
        select(User).where(User.id == user_id)
    )
    user = result.scalar_one_or_none()
    if not user:
        raise HTTPException(404, "User not found")

    # Update only provided fields
    for field, value in user_update.model_dump(exclude_unset=True).items():
        setattr(user, field, value)

    await db.commit()
    await db.refresh(user)
    return user

# DELETE
@router.delete("/users/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(
    user_id: int,
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(
        select(User).where(User.id == user_id)
    )
    user = result.scalar_one_or_none()
    if not user:
        raise HTTPException(404, "User not found")

    await db.delete(user)
    await db.commit()
    return None
```

### Filtering and Searching
```python
@router.get("/users", response_model=list[UserResponse])
async def list_users(
    search: str | None = None,
    min_age: int | None = None,
    db: AsyncSession = Depends(get_db)
):
    query = select(User)

    if search:
        query = query.where(User.name.contains(search))

    if min_age is not None:
        query = query.where(User.age >= min_age)

    result = await db.execute(query)
    users = result.scalars().all()
    return users
```

## Configuration Patterns

### Environment-Based Settings
```python
# src/config.py
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    app_name: str = "My API"
    debug: bool = True
    database_url: str = "sqlite+aiosqlite:///./test.db"
    secret_key: str = "change-me-in-production"

    class Config:
        env_file = ".env"

settings = Settings()
```

### Using Settings
```python
# main.py
from src.config import settings

app = FastAPI(
    title=settings.app_name,
    debug=settings.debug
)

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=3000,
        reload=settings.debug
    )
```

## Testing Patterns

### Basic Endpoint Test
```python
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}
```

### Testing POST Endpoints
```python
def test_create_user():
    response = client.post(
        "/users",
        json={
            "name": "Alice",
            "email": "alice@example.com",
            "age": 30
        }
    )
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Alice"
    assert "id" in data
```

### Testing Validation Errors
```python
def test_create_user_invalid_email():
    response = client.post(
        "/users",
        json={
            "name": "Alice",
            "email": "not-an-email",
            "age": 30
        }
    )
    assert response.status_code == 422  # Validation error
```

### Using Fixtures
```python
import pytest

@pytest.fixture
def sample_user():
    return {
        "name": "Alice",
        "email": "alice@example.com",
        "age": 30
    }

def test_create_user(sample_user):
    response = client.post("/users", json=sample_user)
    assert response.status_code == 201
```

## Interview Tips

### Talk Through Your Decisions
```python
# Good interview practice:
@router.post("/users", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def create_user(user: UserCreate):
    """
    Create a new user.

    I'm using:
    - POST for creating resources (REST convention)
    - 201 status code to indicate creation
    - UserCreate schema to validate input
    - UserResponse schema to control output
    - Async for potential I/O operations
    """
    return UserResponse(id=1, name=user.name, email=user.email)
```

### Show Validation Knowledge
```python
class UserCreate(BaseModel):
    # "I'm adding validation to ensure data quality"
    name: str = Field(..., min_length=1, max_length=100)
    email: str  # Could add EmailStr for stricter validation
    age: int = Field(..., ge=0, le=150)  # Greater/less than validation
```

### Demonstrate Error Handling
```python
@router.get("/users/{user_id}")
async def get_user(user_id: int):
    # "I'm checking if the resource exists and returning 404 if not"
    if user_id not in users:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User {user_id} not found"
        )
    return users[user_id]
```

### Explain Your Structure
```python
# "I'm using a router to organize related endpoints"
# "This keeps the code modular and easier to test"
router = APIRouter(prefix="/users", tags=["users"])

# "The prefix means all routes start with /users"
# "The tags group them in the API documentation"
```

## Common Pitfalls to Avoid

### Don't Return ORM Models Directly
```python
# BAD - exposes database details, can leak sensitive data
@router.get("/users/{user_id}")
async def get_user(user_id: int, db: AsyncSession = Depends(get_db)):
    user = await db.get(User, user_id)
    return user  # Don't do this!

# GOOD - use response models
@router.get("/users/{user_id}", response_model=UserResponse)
async def get_user(user_id: int, db: AsyncSession = Depends(get_db)):
    user = await db.get(User, user_id)
    return user  # FastAPI converts using response_model
```

### Don't Mix Business Logic in Routes
```python
# BAD - logic in route
@router.post("/users")
async def create_user(user: UserCreate, db: AsyncSession = Depends(get_db)):
    # Too much logic here!
    if user.age < 18:
        raise HTTPException(400, "Must be 18+")
    db_user = User(**user.model_dump())
    db.add(db_user)
    await db.commit()
    return db_user

# GOOD - extract to service layer (for larger apps)
# services/user_service.py
class UserService:
    async def create_user(self, user: UserCreate, db: AsyncSession):
        if user.age < 18:
            raise ValueError("Must be 18+")
        db_user = User(**user.model_dump())
        db.add(db_user)
        await db.commit()
        return db_user

# routes/users.py
@router.post("/users")
async def create_user(user: UserCreate, db: AsyncSession = Depends(get_db)):
    service = UserService()
    return await service.create_user(user, db)
```

### Remember Async/Await
```python
# If you define as async, you may need await for I/O
@router.get("/users/{user_id}")
async def get_user(user_id: int, db: AsyncSession = Depends(get_db)):
    # WRONG - missing await
    result = db.execute(select(User).where(User.id == user_id))

    # RIGHT
    result = await db.execute(select(User).where(User.id == user_id))
    user = result.scalar_one_or_none()
    return user
```
