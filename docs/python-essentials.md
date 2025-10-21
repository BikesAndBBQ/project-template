# Python Essentials for Web Development

A focused crash course on Python fundamentals needed for building REST APIs with FastAPI.

## Data Types and Structures

### Basic Types
```python
# Strings
name = "Alice"
multiline = """
This is a
multiline string
"""

# String methods
name.upper()  # "ALICE"
name.lower()  # "alice"
name.startswith("A")  # True
name.replace("A", "B")  # "Blice"

# Numbers
count = 42
price = 19.99
is_active = True

# None (like null in other languages)
middle_name = None
```

### Lists (Ordered, Mutable)
```python
# Creating
fruits = ["apple", "banana", "cherry"]
numbers = [1, 2, 3, 4, 5]
mixed = [1, "two", 3.0, True]

# Accessing
first = fruits[0]  # "apple"
last = fruits[-1]  # "cherry"
slice = fruits[1:3]  # ["banana", "cherry"]

# Modifying
fruits.append("date")  # Add to end
fruits.insert(1, "apricot")  # Insert at index
fruits.remove("banana")  # Remove by value
popped = fruits.pop()  # Remove and return last item

# Common operations
len(fruits)  # Length
"apple" in fruits  # Membership test
fruits.sort()  # Sort in place
sorted(fruits)  # Return sorted copy
```

### Dictionaries (Key-Value Pairs)
```python
# Creating
user = {
    "name": "Alice",
    "age": 30,
    "email": "alice@example.com"
}

# Accessing
name = user["name"]  # KeyError if not found
age = user.get("age")  # None if not found
age = user.get("age", 0)  # Default value

# Modifying
user["city"] = "NYC"  # Add or update
del user["age"]  # Remove

# Iterating
for key in user:
    print(key, user[key])

for key, value in user.items():
    print(f"{key}: {value}")

# Common operations
user.keys()  # dict_keys(['name', 'email'])
user.values()  # dict_values(['Alice', 'alice@example.com'])
user.items()  # Key-value pairs
```

### Sets (Unordered, Unique)
```python
# Creating
tags = {"python", "fastapi", "web"}
empty_set = set()  # {} creates empty dict!

# Operations
tags.add("rest")
tags.remove("web")
tags.discard("nonexistent")  # No error if missing

# Set operations
a = {1, 2, 3}
b = {2, 3, 4}
a | b  # Union: {1, 2, 3, 4}
a & b  # Intersection: {2, 3}
a - b  # Difference: {1}
```

### Tuples (Ordered, Immutable)
```python
# Creating
point = (10, 20)
single = (42,)  # Note the comma!

# Unpacking
x, y = point
coordinates = (1, 2, 3)
first, *rest = coordinates  # first=1, rest=[2,3]
```

## Functions

### Basic Functions
```python
def greet(name: str) -> str:
    """Return a greeting message."""
    return f"Hello, {name}!"

# Default arguments
def greet(name: str, greeting: str = "Hello") -> str:
    return f"{greeting}, {name}!"

# Multiple return values (returns tuple)
def get_user():
    return "Alice", 30, "alice@example.com"

name, age, email = get_user()
```

### Args and Kwargs
```python
# *args - variable positional arguments
def sum_all(*numbers: int) -> int:
    return sum(numbers)

sum_all(1, 2, 3, 4)  # 10

# **kwargs - variable keyword arguments
def create_user(**kwargs):
    return kwargs

create_user(name="Alice", age=30)  # {"name": "Alice", "age": 30}

# Combined
def full_example(required, *args, optional="default", **kwargs):
    pass
```

### Lambda Functions
```python
# Anonymous functions
square = lambda x: x ** 2
add = lambda x, y: x + y

# Often used with map, filter
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x**2, numbers))
evens = list(filter(lambda x: x % 2 == 0, numbers))
```

### Async Functions
```python
# Async/await (important for FastAPI!)
async def fetch_user(user_id: int) -> dict:
    # Simulated async operation
    return {"id": user_id, "name": "Alice"}

# Calling async functions
# In FastAPI routes, they're called automatically
# Outside, you need to await them
user = await fetch_user(1)
```

## Classes and Objects

### Basic Class
```python
class User:
    """A user in our system."""

    def __init__(self, name: str, email: str):
        """Constructor - called when creating instance."""
        self.name = name
        self.email = email

    def greet(self) -> str:
        """Instance method."""
        return f"Hello, I'm {self.name}"

# Creating instances
user = User("Alice", "alice@example.com")
print(user.name)  # "Alice"
print(user.greet())  # "Hello, I'm Alice"
```

### Class vs Instance Attributes
```python
class User:
    # Class attribute (shared by all instances)
    total_users = 0

    def __init__(self, name: str):
        # Instance attribute (unique to each instance)
        self.name = name
        User.total_users += 1

user1 = User("Alice")
user2 = User("Bob")
print(User.total_users)  # 2
```

### Properties
```python
class User:
    def __init__(self, name: str):
        self._name = name  # "Private" by convention

    @property
    def name(self) -> str:
        """Getter - called like user.name"""
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        """Setter - called like user.name = "Bob" """
        if not value:
            raise ValueError("Name cannot be empty")
        self._name = value

user = User("Alice")
print(user.name)  # Uses getter
user.name = "Bob"  # Uses setter
```

### Inheritance
```python
class Animal:
    def __init__(self, name: str):
        self.name = name

    def speak(self) -> str:
        return "Some sound"

class Dog(Animal):
    def speak(self) -> str:
        """Override parent method."""
        return "Woof!"

    def fetch(self) -> str:
        """New method specific to Dog."""
        return f"{self.name} is fetching!"

dog = Dog("Buddy")
print(dog.speak())  # "Woof!"
print(dog.fetch())  # "Buddy is fetching!"
```

## Decorators

### Understanding Decorators
```python
# A decorator is a function that wraps another function
def uppercase_decorator(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return result.upper()
    return wrapper

@uppercase_decorator
def greet(name: str) -> str:
    return f"hello {name}"

print(greet("alice"))  # "HELLO ALICE"

# Equivalent to:
# greet = uppercase_decorator(greet)
```

### FastAPI Uses Decorators Heavily
```python
from fastapi import APIRouter

router = APIRouter()

# @router.get() is a decorator!
@router.get("/users")
async def list_users():
    return []

# Multiple decorators
@router.post("/users")
@some_other_decorator
async def create_user():
    return {}
```

## List/Dict Comprehensions

### List Comprehensions
```python
# Basic
squares = [x**2 for x in range(10)]

# With condition
evens = [x for x in range(10) if x % 2 == 0]

# With transformation
names = ["alice", "bob", "charlie"]
upper_names = [name.upper() for name in names]

# Nested
matrix = [[i*j for j in range(3)] for i in range(3)]
```

### Dict Comprehensions
```python
# Basic
squares = {x: x**2 for x in range(5)}
# {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}

# From two lists
keys = ["name", "age", "city"]
values = ["Alice", 30, "NYC"]
user = {k: v for k, v in zip(keys, values)}

# With condition
scores = {"alice": 95, "bob": 67, "charlie": 88}
passing = {k: v for k, v in scores.items() if v >= 70}
```

## Error Handling

### Try/Except
```python
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero!")
except ValueError as e:
    print(f"Value error: {e}")
except Exception as e:
    print(f"Unexpected error: {e}")
else:
    print("No errors occurred")
finally:
    print("Always runs, even if error")
```

### Raising Exceptions
```python
def divide(a: int, b: int) -> float:
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

# Custom exceptions
class UserNotFoundError(Exception):
    """Raised when user is not found."""
    pass

def get_user(user_id: int):
    if user_id not in users:
        raise UserNotFoundError(f"User {user_id} not found")
    return users[user_id]
```

### FastAPI Error Handling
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

## Context Managers (with statement)

### Using Context Managers
```python
# File handling (auto-closes file)
with open("data.txt", "r") as f:
    content = f.read()
# File is automatically closed here

# Database sessions
async with AsyncSession() as session:
    result = await session.execute(query)
# Session is automatically closed
```

### Creating Context Managers
```python
from contextlib import contextmanager

@contextmanager
def timer():
    import time
    start = time.time()
    yield
    end = time.time()
    print(f"Took {end - start} seconds")

with timer():
    # Some slow operation
    time.sleep(1)
```

## Modules and Imports

### Importing
```python
# Import entire module
import os
os.path.exists("/some/path")

# Import specific function
from pathlib import Path
p = Path("/some/path")

# Import with alias
import pandas as pd
from fastapi import FastAPI as FastAPIApp

# Import multiple
from fastapi import FastAPI, HTTPException, status

# Relative imports (in packages)
from .database import get_db
from ..models import User
```

### __init__.py
```python
# src/api/routes/__init__.py
# This file makes the directory a package
# Can also expose functions/classes:

from .health import router as health_router
from .users import router as users_router

__all__ = ["health_router", "users_router"]
```

## Common Patterns

### Working with JSON
```python
import json

# Dict to JSON string
user = {"name": "Alice", "age": 30}
json_str = json.dumps(user)

# JSON string to dict
data = json.loads('{"name": "Alice"}')

# Read from file
with open("data.json") as f:
    data = json.load(f)

# Write to file
with open("data.json", "w") as f:
    json.dump(user, f, indent=2)
```

### Iterating
```python
# Enumerate (get index and value)
for i, fruit in enumerate(["apple", "banana"]):
    print(f"{i}: {fruit}")

# Zip (iterate multiple lists)
names = ["Alice", "Bob"]
ages = [30, 25]
for name, age in zip(names, ages):
    print(f"{name} is {age}")

# Dict iteration
for key, value in user.items():
    print(f"{key}: {value}")
```

### Any/All
```python
numbers = [2, 4, 6, 8]
all(x % 2 == 0 for x in numbers)  # True - all even
any(x > 5 for x in numbers)  # True - at least one > 5
```

### Sorting
```python
numbers = [3, 1, 4, 1, 5]
sorted(numbers)  # [1, 1, 3, 4, 5] - returns new list
numbers.sort()  # Sorts in place

# Custom sorting
users = [{"name": "Bob", "age": 30}, {"name": "Alice", "age": 25}]
sorted(users, key=lambda u: u["age"])  # Sort by age
sorted(users, key=lambda u: u["name"], reverse=True)  # Descending
```

## Type Hints (Important for FastAPI!)

### Basic Type Hints
```python
def greet(name: str) -> str:
    return f"Hello {name}"

age: int = 30
prices: list[float] = [19.99, 29.99]
user: dict[str, str | int] = {"name": "Alice", "age": 30}
```

### Optional Types
```python
# Can be None
middle_name: str | None = None

# Function that might return None
def find_user(id: int) -> dict | None:
    if id in users:
        return users[id]
    return None
```

### Type Aliases
```python
UserId = int
UserDict = dict[str, str | int]

def get_user(user_id: UserId) -> UserDict:
    return {"id": user_id, "name": "Alice"}
```

## Async/Await

### Understanding Async
```python
# Regular function - blocks while waiting
def fetch_data():
    time.sleep(2)  # Blocks for 2 seconds
    return "data"

# Async function - can release control while waiting
async def fetch_data_async():
    await asyncio.sleep(2)  # Doesn't block
    return "data"

# In FastAPI, you can mix sync and async
@router.get("/slow")
async def slow_endpoint():
    # This awaits the async operation
    data = await fetch_data_async()
    return {"data": data}
```

### When to Use Async
```python
# Use async when doing I/O operations:
# - Database queries
# - HTTP requests
# - File operations
# - Any operation that waits

# Don't use async for CPU-intensive work:
# - Complex calculations
# - Data processing
# - Image manipulation
```

## Common Gotchas

### Mutable Default Arguments (DON'T DO THIS!)
```python
# WRONG - list is shared between calls!
def add_item(item, items=[]):
    items.append(item)
    return items

# RIGHT - use None and create new list
def add_item(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items
```

### String Formatting
```python
name = "Alice"
age = 30

# F-strings (preferred, Python 3.6+)
f"Hello {name}, you are {age} years old"

# .format() (older)
"Hello {}, you are {} years old".format(name, age)
"Hello {name}, you are {age} years old".format(name=name, age=age)

# % formatting (very old, avoid)
"Hello %s, you are %d years old" % (name, age)
```

### Truthiness
```python
# Falsy values in Python:
# - None
# - False
# - 0, 0.0
# - "", [], {}, set()

# Everything else is truthy

# Common pattern:
users = []
if users:  # Checks if list is not empty
    print("Has users")
```
