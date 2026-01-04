"""
Module 1, Day 1: Variables and Data Types
==========================================

Python vs Java comparison for easier understanding.

Topics:
1. Variables (no type declaration needed!)
2. Basic Data Types (int, float, str, bool)
3. Type checking and conversion
4. None (like null in Java)

Run this file: python lessons/01_core_python/01_variables_and_types.py
"""
from tokenize import String

# ============================================================
# 1. VARIABLES - No type declaration needed!
# ============================================================

# Java way:
#   String name = "Bharath";
#   int age = 25;

# Python way - just assign!
name = "Bharath"
age = 25
salary = 75000.50
is_developer = True

print("=== 1. Variables ===")
print(f"Name: {name}")
print(f"Age: {age}")
print(f"Salary: {salary}")
print(f"Is Developer: {is_developer}")


# ============================================================
# 2. BASIC DATA TYPES
# ============================================================

print("\n=== 2. Data Types ===")

# int - Integer (no limit in Python, unlike Java's int/long)
count = 100
big_number = 99999999999999999999  # No overflow!
print(f"count = {count}, type = {type(count)}")

# float - Decimal numbers
price = 19.99
pi = 3.14159
print(f"price = {price}, type = {type(price)}")

# str - Strings (single or double quotes both work)
greeting = "Hello"
message = 'World'
multiline = """This is a
multiline string"""
print(f"greeting = {greeting}, type = {type(greeting)}")

# bool - Boolean (True/False - note the capital T and F!)
is_active = True
is_deleted = False
print(f"is_active = {is_active}, type = {type(is_active)}")


# ============================================================
# 3. TYPE CHECKING - type() and isinstance()
# ============================================================

print("\n=== 3. Type Checking ===")

value = 42

# type() - returns the exact type
print(f"type(42) = {type(value)}")
print(f"type('hello') = {type('hello')}")

# isinstance() - checks if value is of a type (like instanceof in Java)
print(f"isinstance(42, int) = {isinstance(value, int)}")
print(f"isinstance(42, str) = {isinstance(value, str)}")


# ============================================================
# 4. TYPE CONVERSION (Casting)
# ============================================================

print("\n=== 4. Type Conversion ===")

# String to int
num_str = "123"
num_int = int(num_str)
print(f"int('123') = {num_int}")

# Int to string
age = 25
age_str = str(age)
print(f"str(25) = '{age_str}'")

# String to float
price_str = "19.99"
price_float = float(price_str)
print(f"float('19.99') = {price_float}")

# Float to int (truncates, doesn't round!)
decimal = 9.99
whole = int(decimal)
print(f"int(9.99) = {whole}  # Note: truncates, not rounds!")


# ============================================================
# 5. NONE - Python's null
# ============================================================

print("\n=== 5. None (null equivalent) ===")

# Java: String result = null;
# Python:
result = None

print(f"result = {result}")
print(f"result is None: {result is None}")  # Use 'is' not '==' for None

# Common pattern: default value
def get_user(user_id):
    if user_id == 1:
        return "Bharath"
    return None  # User not found

user = get_user(1)
print(f"get_user(1) = {user}")

user = get_user(999)
print(f"get_user(999) = {user}")


# ============================================================
# 6. DYNAMIC TYPING - Variables can change type!
# ============================================================

print("\n=== 6. Dynamic Typing ===")

# In Java, this would be an error:
#   int x = 10;
#   x = "hello";  // Compile error!

# In Python, it's allowed (but not recommended):
x = 10
print(f"x = {x}, type = {type(x)}")

x = "hello"  # Same variable, different type!
print(f"x = {x}, type = {type(x)}")

x = [1, 2, 3]  # Now it's a list!
print(f"x = {x}, type = {type(x)}")


# ============================================================
# EXERCISES - Try these yourself!
# ============================================================

print("\n" + "=" * 50)
print("EXERCISES - Uncomment and complete!")
print("=" * 50)

# Exercise 1: Create variables for a product
product_name = "Amazon"
product_price = 25.2
in_stock = 15
print(f"Product: {product_name}, Price: ${product_price}, In Stock: {in_stock}")

# Exercise 2: Convert and calculate
price_str = "49.99"
quantity_str = "3"
# Convert to numbers and calculate total
total = float(price_str) * int(quantity_str)
print(f"Total: ${total}")

# Exercise 3: Check types
value = "100"
# Check if value is a string, then convert to int
if isinstance(value, str):
    number = int(value)
    print(f"Converted: {number}, type: {type(number)}")

print("\n✅ Lesson 1 Complete! Run the exercises above.")
