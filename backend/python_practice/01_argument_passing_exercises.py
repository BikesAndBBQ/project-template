"""
Python Interview Practice: Function Argument Passing & Mutability
==================================================================

CRITICAL CONCEPT: Python passes arguments by "object reference"
- The reference is passed by value
- Whether changes affect the caller depends on whether the object is mutable

Run this file with: python 01_argument_passing_exercises.py

Fill in the exercises below, then uncomment the test cases to check your work.
"""

# ============================================================================
# EXERCISE 1: Predict the Output
# ============================================================================
# Before running this code, predict what will be printed.
# Write your prediction in comments, then run to verify.


def modify_number(x):
    x = x + 10
    return x


def modify_list(lst):
    lst.append(4)
    return lst


def reassign_list(lst):
    lst = [1, 2, 3, 4]
    return lst


# Prediction exercise - what gets printed?
print("=== EXERCISE 1: Predict the Output ===")
num = 5
result = modify_number(num)
print(f"num after modify_number: {num}")  # YOUR PREDICTION: 5
print(f"result: {result}")  # YOUR PREDICTION: 15

my_list = [1, 2, 3]
result = modify_list(my_list)
print(f"my_list after modify_list: {my_list}")  # YOUR PREDICTION: 1 2 3 4
print(f"result: {result}")  # YOUR PREDICTION: 1 2 3 4

my_list2 = [1, 2, 3]
result = reassign_list(my_list2)
print(f"my_list2 after reassign_list: {my_list2}")  # YOUR PREDICTION: 1 2 3
print(f"result: {result}")  # YOUR PREDICTION: 1 2 3 4

print()

# ============================================================================
# EXERCISE 2: Fix the Bug
# ============================================================================
# This function is supposed to add an item to a user's shopping cart.
# But there's a subtle bug. Find it and fix it!


def add_to_cart(item, cart=None):
    """Add an item to the shopping cart."""

    if cart is None:
        cart = []

    cart.append(item)
    return cart


# Test it:
print("=== EXERCISE 2: Fix the Default Argument Bug ===")
cart1 = add_to_cart("apple")
print(f"Cart 1: {cart1}")

cart2 = add_to_cart("banana")
print(f"Cart 2: {cart2}")  # BUG: This should be ['banana'], but what do you get?

# TODO: Fix the add_to_cart function so each call gets a fresh cart
# HINT: Default mutable arguments are dangerous!

print()

# ============================================================================
# EXERCISE 3: Write a Function That Modifies in Place
# ============================================================================
# Write a function that removes all even numbers from a list IN PLACE
# (The caller's list should be modified)


def remove_evens(numbers):
    """Remove all even numbers from the list in place.

    Args:
        numbers: A list of integers

    Returns:
        None (modifies the list in place)
    """
    numbers[:] = [x for x in numbers if x % 2 != 0]


# Test it:
print("=== EXERCISE 3: Modify In Place ===")
my_numbers = [1, 2, 3, 4, 5, 6, 7, 8]
remove_evens(my_numbers)
print(f"After remove_evens: {my_numbers}")  # Should be [1, 3, 5, 7]

print()

# ============================================================================
# EXERCISE 4: Write a Function That Doesn't Modify the Original
# ============================================================================
# Write a function that returns a NEW list with evens removed
# (The caller's list should NOT be modified)


def get_odds(numbers):
    """Return a new list containing only odd numbers.

    Args:
        numbers: A list of integers

    Returns:
        A new list with only odd numbers
    """
    odds = []

    for x in numbers:
        if x % 2 == 1:
            odds.append(x)

    return odds


# Test it:
print("=== EXERCISE 4: Return New List ===")
original = [1, 2, 3, 4, 5, 6, 7, 8]
odds = get_odds(original)
print(f"Original list: {original}")  # Should be unchanged: [1, 2, 3, 4, 5, 6, 7, 8]
print(f"Odds list: {odds}")  # Should be [1, 3, 5, 7]

print()

# ============================================================================
# EXERCISE 5: Nested Mutability
# ============================================================================
# This one is tricky! What happens with nested mutable objects?


def modify_nested(data):
    """Modify a nested data structure."""
    data["users"].append("Charlie")
    data["count"] = data["count"] + 1
    data = {"users": ["Dave"], "count": 100}  # Reassignment
    return data


print("=== EXERCISE 5: Nested Mutability ===")
my_data = {"users": ["Alice", "Bob"], "count": 10}
result = modify_nested(my_data)

# PREDICT before running:
print(
    f"my_data after modify_nested: {my_data}"
)  # YOUR PREDICTION: {"users": ["Alice", "Bob", "Charlie"], "count": 11}
print(f"result: {result}")  # YOUR PREDICTION: {"users": ["Dave"], "count": 100}

print()

# ============================================================================
# EXERCISE 6: Real-World Scenario
# ============================================================================
# You're building an API endpoint that processes user data.
# Write a function that adds a timestamp to user data WITHOUT modifying
# the original dictionary (important for logging/auditing)

from datetime import datetime


def add_timestamp(user_data):
    """Add a 'processed_at' timestamp to user data.

    Args:
        user_data: Dictionary of user information

    Returns:
        A NEW dictionary with the timestamp added
        (original dict should not be modified)
    """
    stamped_data = user_data.copy()
    stamped_data["processed_at"] = datetime.now()
    return stamped_data


# Test it:
print("=== EXERCISE 6: Real-World Scenario ===")
user = {"name": "Ryan", "email": "ryan@example.com"}
processed_user = add_timestamp(user)

print(f"Original user: {user}")  # Should NOT have 'processed_at'
print(f"Processed user: {processed_user}")  # Should have 'processed_at'

# Verify original wasn't modified:
assert "processed_at" not in user, "ERROR: Original dictionary was modified!"
assert "processed_at" in processed_user, "ERROR: Timestamp not added!"
print("✓ Test passed!")

print()

# ============================================================================
# CHALLENGE EXERCISE: Deep Copy vs Shallow Copy
# ============================================================================
# This is advanced - but important for web development with nested JSON

import copy


def update_user_address(user, new_city):
    """Update a user's city without modifying the original user object.

    Args:
        user: Dictionary with nested 'address' dictionary
        new_city: The new city name

    Returns:
        A NEW user dictionary with updated city
    """
    user_copy = copy.deepcopy(user)
    user_copy["address"]["city"] = new_city
    return user_copy
    pass


# Test it:
print("=== CHALLENGE: Deep Copy ===")
original_user = {"name": "Ryan", "address": {"city": "Boston", "state": "MA"}}

# This should NOT modify original_user:
updated_user = update_user_address(original_user, "New York")

print(
    f"Original user's city: {original_user['address']['city']}"
)  # Should still be 'Boston'
print(f"Updated user's city: {updated_user['address']['city']}")  # Should be 'New York'

# Uncomment to test:
assert original_user["address"]["city"] == "Boston", "ERROR: Original was modified!"
assert updated_user["address"]["city"] == "New York", "ERROR: Update didn't work!"
print("✓ Challenge passed!")

print()
print("=" * 70)
print("When you're done, share your solutions and I'll review them!")
print("=" * 70)
