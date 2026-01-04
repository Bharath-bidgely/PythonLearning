"""
Lesson 09: Error Handling & Exceptions
=======================================
Learn how to handle errors gracefully and create robust Python programs.
"""

# ============================================================================
# 1. BASIC TRY-EXCEPT
# ============================================================================

# Without error handling (program crashes)
# result = 10 / 0  # ❌ ZeroDivisionError

# With error handling
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Error: Cannot divide by zero!")
    result = None

print(f"Result: {result}")


# ============================================================================
# 2. CATCHING SPECIFIC EXCEPTIONS
# ============================================================================

def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("Error: Division by zero!")
        return None
    except TypeError:
        print("Error: Invalid types for division!")
        return None

print(safe_divide(10, 2))      # 5.0
print(safe_divide(10, 0))      # Error message, returns None
print(safe_divide(10, "2"))    # Error message, returns None


# ============================================================================
# 3. CATCHING MULTIPLE EXCEPTIONS
# ============================================================================

def process_number(value):
    try:
        num = int(value)
        result = 100 / num
        return result
    except (ValueError, TypeError):
        print(f"Error: '{value}' is not a valid number!")
        return None
    except ZeroDivisionError:
        print("Error: Cannot divide by zero!")
        return None

print(process_number("10"))    # 10.0
print(process_number("abc"))   # Error: not a valid number
print(process_number("0"))     # Error: division by zero


# ============================================================================
# 4. CATCHING ALL EXCEPTIONS (Use Carefully!)
# ============================================================================

def risky_operation(data):
    try:
        # Some risky code
        return data[0] / data[1]
    except Exception as e:
        print(f"An error occurred: {type(e).__name__}: {e}")
        return None

print(risky_operation([10, 2]))     # 5.0
print(risky_operation([10, 0]))     # ZeroDivisionError
print(risky_operation("hello"))     # TypeError


# ============================================================================
# 5. TRY-EXCEPT-ELSE
# ============================================================================

def read_file_safe(filename):
    try:
        with open(filename, 'r') as f:
            content = f.read()
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found!")
        content = None
    else:
        # Runs only if NO exception occurred
        print(f"Successfully read {len(content)} characters")
    
    return content

# This will fail (file doesn't exist)
read_file_safe("nonexistent.txt")


# ============================================================================
# 6. TRY-EXCEPT-FINALLY
# ============================================================================

def process_data(data):
    try:
        print("Processing data...")
        result = data / 2
        return result
    except TypeError:
        print("Error: Invalid data type!")
        return None
    finally:
        # ALWAYS runs, even if exception occurs
        print("Cleanup: Process complete")

print(process_data(10))      # Works fine
print(process_data("abc"))   # Error, but finally still runs


# ============================================================================
# 7. RAISING EXCEPTIONS
# ============================================================================

def validate_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative!")
    if age > 150:
        raise ValueError("Age seems unrealistic!")
    return True

try:
    validate_age(25)    # OK
    validate_age(-5)    # Raises ValueError
except ValueError as e:
    print(f"Validation error: {e}")


# ============================================================================
# 8. CUSTOM EXCEPTIONS
# ============================================================================

class InsufficientFundsError(Exception):
    """Custom exception for banking operations"""
    pass

class BankAccount:
    def __init__(self, balance):
        self.balance = balance
    
    def withdraw(self, amount):
        if amount > self.balance:
            raise InsufficientFundsError(
                f"Cannot withdraw ${amount}. Balance: ${self.balance}"
            )
        self.balance -= amount
        return self.balance

account = BankAccount(100)
try:
    account.withdraw(50)   # OK
    print(f"Balance: ${account.balance}")
    account.withdraw(100)  # Raises InsufficientFundsError
except InsufficientFundsError as e:
    print(f"Transaction failed: {e}")


# ============================================================================
# 9. EXCEPTION CHAINING
# ============================================================================

def process_user_input(value):
    try:
        number = int(value)
    except ValueError as e:
        raise TypeError("Invalid input format") from e

try:
    process_user_input("abc")
except TypeError as e:
    print(f"Error: {e}")
    print(f"Caused by: {e.__cause__}")


# ============================================================================
# 10. COMMON BUILT-IN EXCEPTIONS
# ============================================================================

"""
Common Python Exceptions:

1. ValueError - Invalid value (e.g., int("abc"))
2. TypeError - Wrong type (e.g., "hello" + 5)
3. KeyError - Key not in dictionary
4. IndexError - Index out of range
5. FileNotFoundError - File doesn't exist
6. ZeroDivisionError - Division by zero
7. AttributeError - Attribute doesn't exist
8. ImportError - Module not found
9. NameError - Variable not defined
10. RuntimeError - Generic runtime error
"""


# ============================================================================
# EXERCISES
# ============================================================================

print("\n" + "="*50)
print("EXERCISES")
print("="*50)

# Exercise 1: Safe integer conversion
def safe_int(value):
    """Convert value to int, return None if fails"""
    try:
        return int(value)
    except (ValueError, TypeError):
        return None

print(f"safe_int('123'): {safe_int('123')}")    # 123
print(f"safe_int('abc'): {safe_int('abc')}")    # None


# Exercise 2: Safe list access
def safe_get(lst, index, default=None):
    """Get item from list, return default if index invalid"""
    try:
        return lst[index]
    except IndexError:
        return default

my_list = [1, 2, 3]
print(f"safe_get([1,2,3], 1): {safe_get(my_list, 1)}")      # 2
print(f"safe_get([1,2,3], 10): {safe_get(my_list, 10)}")    # None


# Exercise 3: Safe dictionary access
def safe_dict_get(d, key):
    """Get value from dict, handle KeyError"""
    try:
        return d[key]
    except KeyError:
        print(f"Key '{key}' not found!")
        return None

data = {"name": "Bharath", "age": 25}
print(f"Name: {safe_dict_get(data, 'name')}")      # Bharath
print(f"City: {safe_dict_get(data, 'city')}")      # None (with error message)


# Exercise 4: Validate email
def validate_email(email):
    """Validate email format, raise exception if invalid"""
    if '@' not in email:
        raise ValueError("Email must contain @")
    if '.' not in email.split('@')[1]:
        raise ValueError("Email domain must contain .")
    return True

try:
    validate_email("bharath@bidgely.com")  # OK
    print("Email is valid!")
    validate_email("invalid-email")         # Raises ValueError
except ValueError as e:
    print(f"Invalid email: {e}")


# Exercise 5: Custom exception for age validation
class InvalidAgeError(Exception):
    """Raised when age is invalid"""
    pass

def register_user(name, age):
    """Register user with age validation"""
    if age < 18:
        raise InvalidAgeError("Must be 18 or older to register")
    if age > 120:
        raise InvalidAgeError("Age seems invalid")
    print(f"User {name} registered successfully!")

try:
    register_user("Bharath", 25)   # OK
    register_user("Child", 15)     # Raises InvalidAgeError
except InvalidAgeError as e:
    print(f"Registration failed: {e}")


print("\n✅ Lesson 09 Complete! You can now handle errors like a pro!")
print("Next: Lesson 10 - File I/O")

