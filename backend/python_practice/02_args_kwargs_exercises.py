"""
Python Interview Practice: *args, **kwargs, and Unpacking
==========================================================

CRITICAL CONCEPTS:
- *args: Capture variable positional arguments as a tuple
- **kwargs: Capture variable keyword arguments as a dict
- * in call: Unpack sequence into positional arguments
- ** in call: Unpack dict into keyword arguments
- / and *: Force positional-only and keyword-only arguments

Run this file with: python 02_args_kwargs_exercises.py

Complete each exercise, then run to verify. The script will stop at the first
failure or continue to the next exercise if you pass.
"""

import sys

# ============================================================================
# EXERCISE 1: Predict *args Behavior
# ============================================================================
print("=== EXERCISE 1: Understanding *args ===")


def concat(*args):
    """Concatenate all arguments into a single string."""
    return " ".join(str(arg) for arg in args)


# Make your predictions by filling in the expected values:
PREDICTION_1A = "Hello World"  # TODO: What does concat("Hello", "World") return?
PREDICTION_1B = "A B C D"  # TODO: What does concat("A", "B", "C", "D") return?
PREDICTION_1C = ""  # TODO: What does concat() return? (no arguments)

# Tests - these will verify your predictions
result_1a = concat("Hello", "World")
assert result_1a == PREDICTION_1A, f"Expected '{PREDICTION_1A}', got '{result_1a}'"

result_1b = concat("A", "B", "C", "D")
assert result_1b == PREDICTION_1B, f"Expected '{PREDICTION_1B}', got '{result_1b}'"

result_1c = concat()
assert result_1c == PREDICTION_1C, f"Expected '{PREDICTION_1C}', got '{result_1c}'"

print("✓ Exercise 1 passed!")
print()

# ============================================================================
# EXERCISE 2: Predict **kwargs Behavior
# ============================================================================
print("=== EXERCISE 2: Understanding **kwargs ===")


def build_query_string(**kwargs):
    """Build a URL query string from keyword arguments.

    Example: build_query_string(name="Ryan", age=30) -> "name=Ryan&age=30"
    """
    pairs = [f"{key}={value}" for key, value in kwargs.items()]
    return "&".join(pairs)


# Make your predictions:
PREDICTION_2A = (
    "search=python&limit=10"  # TODO: build_query_string(search="python", limit=10)
)
PREDICTION_2B = "name=Ryan"  # TODO: build_query_string(name="Ryan")
PREDICTION_2C = ""  # TODO: build_query_string() (no arguments)

# Tests
result_2a = build_query_string(search="python", limit=10)
assert result_2a == PREDICTION_2A, f"Expected '{PREDICTION_2A}', got '{result_2a}'"

result_2b = build_query_string(name="Ryan")
assert result_2b == PREDICTION_2B, f"Expected '{PREDICTION_2B}', got '{result_2b}'"

result_2c = build_query_string()
assert result_2c == PREDICTION_2C, f"Expected '{PREDICTION_2C}', got '{result_2c}'"

print("✓ Exercise 2 passed!")
print()

# ============================================================================
# EXERCISE 3: Combining Regular Args with *args
# ============================================================================
print("=== EXERCISE 3: Mixing Regular Args and *args ===")


def create_message(prefix, *items):
    """Create a message with a prefix followed by items.

    Example: create_message("TODO:", "Buy milk", "Call mom")
             -> "TODO: Buy milk, Call mom"
    """
    if len(items) == 0:
        return prefix
    else:
        return prefix + " " + ", ".join(items)


# Tests
result_3a = create_message("TODO:", "Buy milk", "Call mom")
assert result_3a == "TODO: Buy milk, Call mom", f"Got: {result_3a}"

result_3b = create_message("Groceries:", "Eggs", "Bread", "Cheese")
assert result_3b == "Groceries: Eggs, Bread, Cheese", f"Got: {result_3b}"

result_3c = create_message("Empty:")
assert result_3c == "Empty:", f"Got: {result_3c}"

print("✓ Exercise 3 passed!")
print()

# ============================================================================
# EXERCISE 4: Unpacking Lists with *
# ============================================================================
print("=== EXERCISE 4: Unpacking with * Operator ===")


def add_three_numbers(a, b, c):
    """Add three numbers together."""
    return a + b + c


# You have a list of numbers. How do you pass them to add_three_numbers?
numbers = [10, 20, 30]

# TODO: Fill in the blank to unpack the list
# HINT: You need to use * when calling the function
result_4 = add_three_numbers(*numbers)  # TODO: Replace ___ with the correct code

assert result_4 == 60, f"Expected 60, got {result_4}"

print("✓ Exercise 4 passed!")
print()

# ============================================================================
# EXERCISE 5: Unpacking Dicts with **
# ============================================================================
print("=== EXERCISE 5: Unpacking Dicts with ** ===")


def create_user(name, email, age):
    """Create a user dictionary."""
    return {"name": name, "email": email, "age": age, "active": True}


# You have user data in a dict. How do you pass it to create_user?
user_data = {"name": "Ryan", "email": "ryan@example.com", "age": 30}

# TODO: Fill in the blank to unpack the dict
result_5 = create_user(**user_data)  # TODO: Replace ___ with the correct code

assert result_5["name"] == "Ryan", f"Got: {result_5}"
assert result_5["email"] == "ryan@example.com", f"Got: {result_5}"
assert result_5["age"] == 30, f"Got: {result_5}"
assert result_5["active"] == True, f"Got: {result_5}"

print("✓ Exercise 5 passed!")
print()

# ============================================================================
# EXERCISE 6: Real-World - Flexible Logger
# ============================================================================
print("=== EXERCISE 6: Build a Flexible Logger ===")


def log_event(level, message, **metadata):
    """Log an event with optional metadata.

    Args:
        level: Log level (INFO, ERROR, etc.)
        message: The log message
        **metadata: Any additional key-value pairs to log

    Returns:
        A formatted log string

    Example:
        log_event("INFO", "User logged in", user_id=123, ip="192.168.1.1")
        -> "INFO: User logged in | user_id=123 ip=192.168.1.1"
    """
    # Format: "LEVEL: message | key1=val1 key2=val2 ..."
    # If no metadata, just: "LEVEL: message"
    if not metadata:
        return f"{level}: {message}"

    metatext = " ".join(f"{k}={v}" for k, v in metadata.items())
    return f"{level}: {message} | {metatext}"


# Tests
result_6a = log_event("INFO", "Server started")
assert result_6a == "INFO: Server started", f"Got: {result_6a}"

result_6b = log_event("ERROR", "Failed to connect", host="localhost", port=5432)
# Note: dict order is preserved in Python 3.7+, but to be safe we'll check both parts
assert "ERROR: Failed to connect |" in result_6b, f"Got: {result_6b}"
assert "host=localhost" in result_6b, f"Got: {result_6b}"
assert "port=5432" in result_6b, f"Got: {result_6b}"

print("✓ Exercise 6 passed!")
print()

# ============================================================================
# EXERCISE 7: Real-World - API Wrapper
# ============================================================================
print("=== EXERCISE 7: API Request Wrapper ===")


def api_request(method, endpoint, **params):
    """Simulate an API request.

    Args:
        method: HTTP method (GET, POST, etc.)
        endpoint: API endpoint path
        **params: Query parameters or body data

    Returns:
        A string representing the request

    Example:
        api_request("GET", "/users", limit=10, active=True)
        -> "GET /users?limit=10&active=True"
    """
    request = f"{method} {endpoint}"

    if params:
        request = request + f'?{ "&".join(f"{k}={v}" for k, v in params.items())}'

    return request


# Tests
result_7a = api_request("GET", "/health")
assert result_7a == "GET /health", f"Got: {result_7a}"

result_7b = api_request("GET", "/users", limit=10, offset=0)
assert "GET /users?" in result_7b, f"Got: {result_7b}"
assert "limit=10" in result_7b, f"Got: {result_7b}"
assert "offset=0" in result_7b, f"Got: {result_7b}"

print("✓ Exercise 7 passed!")
print()

# ============================================================================
# EXERCISE 8: Forwarding Arguments
# ============================================================================
print("=== EXERCISE 8: Forwarding Arguments ===")


def original_function(name, age, city, country):
    """Original function that takes specific parameters."""
    return f"{name} ({age}) lives in {city}, {country}"


def wrapper_function(*args, **kwargs):
    """A wrapper that forwards all arguments to original_function.

    This pattern is common in decorators and middleware.
    """
    return original_function(*args, **kwargs)
    pass


# Tests
result_8a = wrapper_function("Ryan", 30, "Boston", "USA")
assert result_8a == "Ryan (30) lives in Boston, USA", f"Got: {result_8a}"

result_8b = wrapper_function(name="Alice", age=25, city="NYC", country="USA")
assert result_8b == "Alice (25) lives in NYC, USA", f"Got: {result_8b}"

result_8c = wrapper_function("Bob", 35, city="London", country="UK")
assert result_8c == "Bob (35) lives in London, UK", f"Got: {result_8c}"

print("✓ Exercise 8 passed!")
print()

# ============================================================================
# CHALLENGE: Positional-Only and Keyword-Only Arguments
# ============================================================================
print("=== CHALLENGE: / and * Separators ===")


def create_account(username, /, *, email, password, admin=False):
    """Create an account with enforced argument types.

    Args:
        username: Positional-only (must NOT use username=...)
        email: Keyword-only (must use email=...)
        password: Keyword-only (must use password=...)
        admin: Keyword-only with default

    Returns:
        A dict representing the account
    """
    return {"username": username, "email": email, "password": password, "admin": admin}


# Tests
# This should work (username positional, others keyword):
result_c1 = create_account("ryan", email="ryan@example.com", password="secret123")
assert result_c1["username"] == "ryan", f"Got: {result_c1}"
assert result_c1["email"] == "ryan@example.com", f"Got: {result_c1}"
assert result_c1["password"] == "secret123", f"Got: {result_c1}"
assert result_c1["admin"] == False, f"Got: {result_c1}"

result_c2 = create_account(
    "alice", email="alice@example.com", password="pass", admin=True
)
assert result_c2["admin"] == True, f"Got: {result_c2}"

# This should FAIL (trying to use username as keyword):
try:
    create_account(username="bob", email="bob@example.com", password="pass")
    assert False, "Should have raised TypeError for username as keyword argument!"
except TypeError:
    pass  # Expected!

# This should FAIL (trying to use email as positional):
try:
    create_account("bob", "bob@example.com", "pass")
    assert False, "Should have raised TypeError for email as positional argument!"
except TypeError:
    pass  # Expected!

print("✓ Challenge passed!")
print()

# ============================================================================
# Completion
# ============================================================================
print("=" * 70)
print("🎉 ALL EXERCISES PASSED! 🎉")
print("=" * 70)
print()
print("Key Takeaways:")
print("- *args captures variable positional arguments (as tuple)")
print("- **kwargs captures variable keyword arguments (as dict)")
print("- * unpacks sequences when calling functions")
print("- ** unpacks dicts when calling functions")
print("- / forces positional-only, * forces keyword-only")
print()
print("You're ready to use these in your FastAPI interview!")
print("=" * 70)
