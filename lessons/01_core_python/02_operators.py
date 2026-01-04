"""
Module 1, Day 2: Operators
===========================

Python vs Java comparison for easier understanding.

Topics:
1. Arithmetic Operators (+, -, *, /, //, %, **)
2. Comparison Operators (==, !=, <, >, <=, >=)
3. Logical Operators (and, or, not)
4. Assignment Operators (=, +=, -=, etc.)
5. Identity Operators (is, is not)
6. Membership Operators (in, not in)

Run this file: python lessons/01_core_python/02_operators.py
"""

# ============================================================
# 1. ARITHMETIC OPERATORS
# ============================================================

print("=== 1. Arithmetic Operators ===")

# Basic operators (same as Java)
a = 10
b = 3

print(f"a = {a}, b = {b}")
print(f"a + b = {a + b}")  # Addition
print(f"a - b = {a - b}")  # Subtraction
print(f"a * b = {a * b}")  # Multiplication
print(f"a / b = {a / b}")  # Division (always returns float!)

# Python-specific operators
print(f"a // b = {a // b}")  # Floor division (integer division)
print(f"a % b = {a % b}")    # Modulus (remainder)
print(f"a ** b = {a ** b}")  # Exponentiation (power) - 10^3 = 1000

# Java comparison:
# Java: Math.pow(10, 3)  →  Python: 10 ** 3
# Java: 10 / 3 = 3       →  Python: 10 // 3 = 3 (use // for integer division)


# ============================================================
# 2. COMPARISON OPERATORS
# ============================================================

print("\n=== 2. Comparison Operators ===")

x = 5
y = 10

print(f"x = {x}, y = {y}")
print(f"x == y: {x == y}")  # Equal to
print(f"x != y: {x != y}")  # Not equal to
print(f"x < y: {x < y}")    # Less than
print(f"x > y: {x > y}")    # Greater than
print(f"x <= y: {x <= y}")  # Less than or equal to
print(f"x >= y: {x >= y}")  # Greater than or equal to

# String comparison (lexicographical)
name1 = "Alice"
name2 = "Bob"
print(f"'{name1}' < '{name2}': {name1 < name2}")  # True (A comes before B)


# ============================================================
# 3. LOGICAL OPERATORS
# ============================================================

print("\n=== 3. Logical Operators ===")

# Java: &&, ||, !
# Python: and, or, not

is_student = True
has_id = False

print(f"is_student = {is_student}, has_id = {has_id}")
print(f"is_student and has_id: {is_student and has_id}")  # Both must be True
print(f"is_student or has_id: {is_student or has_id}")    # At least one True
print(f"not is_student: {not is_student}")                # Negation

# Combining conditions
age = 20
has_license = True
print(f"\nage = {age}, has_license = {has_license}")
print(f"Can drive: {age >= 18 and has_license}")


# ============================================================
# 4. ASSIGNMENT OPERATORS
# ============================================================

print("\n=== 4. Assignment Operators ===")

# Basic assignment
count = 10
print(f"count = {count}")

# Compound assignment (same as Java)
count += 5  # count = count + 5
print(f"count += 5: {count}")

count -= 3  # count = count - 3
print(f"count -= 3: {count}")

count *= 2  # count = count * 2
print(f"count *= 2: {count}")

count //= 4  # count = count // 4
print(f"count //= 4: {count}")

# Also available: %=, **=, /=


# ============================================================
# 5. IDENTITY OPERATORS (is, is not)
# ============================================================

print("\n=== 5. Identity Operators ===")

# 'is' checks if two variables point to the SAME object in memory
# '==' checks if two variables have the SAME value

a = [1, 2, 3]
b = [1, 2, 3]
c = a

print(f"a = {a}")
print(f"b = {b}")
print(f"c = {c}")

print(f"a == b: {a == b}")  # True (same values)
print(f"a is b: {a is b}")  # False (different objects in memory)
print(f"a is c: {a is c}")  # True (c points to same object as a)

# Use 'is' for None checks (best practice)
result = None
print(f"\nresult is None: {result is None}")  # ✅ Correct
print(f"result == None: {result == None}")    # ⚠️ Works but not recommended


# ============================================================
# 6. MEMBERSHIP OPERATORS (in, not in)
# ============================================================

print("\n=== 6. Membership Operators ===")

# Check if value exists in a sequence (list, string, tuple, set, dict)

# In lists
numbers = [1, 2, 3, 4, 5]
print(f"numbers = {numbers}")
print(f"3 in numbers: {3 in numbers}")
print(f"10 in numbers: {10 in numbers}")
print(f"10 not in numbers: {10 not in numbers}")

# In strings
message = "Hello World"
print(f"\nmessage = '{message}'")
print(f"'Hello' in message: {'Hello' in message}")
print(f"'Python' in message: {'Python' in message}")

# In dictionaries (checks keys, not values)
user = {"name": "Bharath", "age": 25}
print(f"\nuser = {user}")
print(f"'name' in user: {'name' in user}")
print(f"'email' in user: {'email' in user}")

