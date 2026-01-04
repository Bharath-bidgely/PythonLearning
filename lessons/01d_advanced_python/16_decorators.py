"""
Lesson 16: Decorators
======================
Learn how to modify or enhance functions and classes using decorators.
"""

import time
import functools

# ============================================================================
# 1. FUNCTION BASICS (Review)
# ============================================================================

# Functions are first-class objects in Python
def greet(name):
    return f"Hello, {name}!"

# Assign function to variable
say_hello = greet
print(say_hello("Bharath"))

# Pass function as argument
def execute_function(func, arg):
    return func(arg)

print(execute_function(greet, "Alice"))


# ============================================================================
# 2. SIMPLE DECORATOR
# ============================================================================

def my_decorator(func):
    """A decorator is a function that takes a function and returns a new function"""
    def wrapper():
        print("Before function call")
        func()
        print("After function call")
    return wrapper


def say_hello():
    print("Hello!")

# Manual decoration
decorated_hello = my_decorator(say_hello)
decorated_hello()


# Using @ syntax (syntactic sugar)
@my_decorator
def say_goodbye():
    print("Goodbye!")

say_goodbye()  # Automatically decorated


# ============================================================================
# 3. DECORATOR WITH ARGUMENTS
# ============================================================================

def decorator_with_args(func):
    def wrapper(*args, **kwargs):
        print(f"Arguments: {args}, {kwargs}")
        result = func(*args, **kwargs)
        print(f"Result: {result}")
        return result
    return wrapper


@decorator_with_args
def add(a, b):
    return a + b


@decorator_with_args
def greet_person(name, greeting="Hello"):
    return f"{greeting}, {name}!"


add(5, 3)
greet_person("Bharath", greeting="Hi")


# ============================================================================
# 4. TIMING DECORATOR (VERY USEFUL!)
# ============================================================================

def timer(func):
    """Measure execution time of a function"""
    @functools.wraps(func)  # Preserve original function metadata
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"{func.__name__} took {end_time - start_time:.4f} seconds")
        return result
    return wrapper


@timer
def slow_function():
    time.sleep(1)
    return "Done!"


@timer
def calculate_sum(n):
    return sum(range(n))


slow_function()
calculate_sum(1000000)


# ============================================================================
# 5. LOGGING DECORATOR
# ============================================================================

def log_calls(func):
    """Log function calls"""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__} with args={args}, kwargs={kwargs}")
        result = func(*args, **kwargs)
        print(f"{func.__name__} returned {result}")
        return result
    return wrapper


@log_calls
def multiply(a, b):
    return a * b


multiply(5, 3)


# ============================================================================
# 6. DECORATOR WITH PARAMETERS
# ============================================================================

def repeat(times):
    """Decorator that repeats function execution"""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            results = []
            for _ in range(times):
                result = func(*args, **kwargs)
                results.append(result)
            return results
        return wrapper
    return decorator


@repeat(times=3)
def say_hi():
    print("Hi!")
    return "Hi"


results = say_hi()
print(f"Results: {results}")


# ============================================================================
# 7. AUTHENTICATION DECORATOR (REAL-WORLD EXAMPLE)
# ============================================================================

# Simulated user session
current_user = {"username": "bharath", "role": "admin"}


def require_auth(func):
    """Check if user is authenticated"""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        if current_user is None:
            return "Error: Not authenticated"
        return func(*args, **kwargs)
    return wrapper


def require_role(role):
    """Check if user has required role"""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            if current_user.get("role") != role:
                return f"Error: Requires {role} role"
            return func(*args, **kwargs)
        return wrapper
    return decorator


@require_auth
def view_profile():
    return f"Profile of {current_user['username']}"


@require_auth
@require_role("admin")
def delete_user(user_id):
    return f"Deleted user {user_id}"


print(view_profile())
print(delete_user(123))


# ============================================================================
# 8. CACHING DECORATOR (MEMOIZATION)
# ============================================================================

def cache(func):
    """Cache function results"""
    cached_results = {}
    
    @functools.wraps(func)
    def wrapper(*args):
        if args in cached_results:
            print(f"Cache hit for {args}")
            return cached_results[args]
        print(f"Cache miss for {args}")
        result = func(*args)
        cached_results[args] = result
        return result
    return wrapper


@cache
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n-1) + fibonacci(n-2)


print(fibonacci(10))
print(fibonacci(10))  # Second call uses cache


# Python's built-in cache decorator (Python 3.9+)
from functools import lru_cache

@lru_cache(maxsize=128)
def fibonacci_cached(n):
    if n < 2:
        return n
    return fibonacci_cached(n-1) + fibonacci_cached(n-2)


# ============================================================================
# 9. CLASS DECORATORS
# ============================================================================

def singleton(cls):
    """Make a class a singleton"""
    instances = {}

    @functools.wraps(cls)
    def get_instance(*args, **kwargs):
        if cls not in instances:
            instances[cls] = cls(*args, **kwargs)
        return instances[cls]
    return get_instance


@singleton
class Database:
    def __init__(self):
        print("Creating database connection...")
        self.connection = "Connected"


db1 = Database()
db2 = Database()
print(f"Same instance? {db1 is db2}")  # True


# ============================================================================
# 10. PROPERTY DECORATOR (Built-in)
# ============================================================================

class Temperature:
    def __init__(self, celsius=0):
        self._celsius = celsius

    @property
    def celsius(self):
        """Getter"""
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        """Setter"""
        if value < -273.15:
            raise ValueError("Temperature below absolute zero!")
        self._celsius = value

    @property
    def fahrenheit(self):
        """Computed property"""
        return (self._celsius * 9/5) + 32


temp = Temperature(25)
print(f"Temperature: {temp.celsius}°C = {temp.fahrenheit}°F")
temp.celsius = 30
print(f"Updated: {temp.celsius}°C = {temp.fahrenheit}°F")


# ============================================================================
# 11. STACKING DECORATORS
# ============================================================================

@timer
@log_calls
@cache
def expensive_calculation(n):
    """Multiple decorators applied"""
    time.sleep(0.1)
    return sum(range(n))


expensive_calculation(100)
expensive_calculation(100)  # Cached, faster


# ============================================================================
# 12. REAL-WORLD DECORATORS
# ============================================================================

# Retry decorator
def retry(max_attempts=3, delay=1):
    """Retry function on failure"""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == max_attempts - 1:
                        raise
                    print(f"Attempt {attempt + 1} failed: {e}. Retrying...")
                    time.sleep(delay)
        return wrapper
    return decorator


# Validation decorator
def validate_types(**type_checks):
    """Validate function argument types"""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            # Get function signature
            import inspect
            sig = inspect.signature(func)
            bound_args = sig.bind(*args, **kwargs)

            # Check types
            for param_name, expected_type in type_checks.items():
                if param_name in bound_args.arguments:
                    value = bound_args.arguments[param_name]
                    if not isinstance(value, expected_type):
                        raise TypeError(
                            f"{param_name} must be {expected_type.__name__}, "
                            f"got {type(value).__name__}"
                        )

            return func(*args, **kwargs)
        return wrapper
    return decorator


@validate_types(name=str, age=int)
def create_user(name, age):
    return f"User: {name}, Age: {age}"


print(create_user("Bharath", 25))
# print(create_user("Bharath", "25"))  # ❌ TypeError


# ============================================================================
# EXERCISES
# ============================================================================

print("\n" + "="*50)
print("EXERCISES")
print("="*50)

# Exercise 1: Create a debug decorator
def debug(func):
    """Print function name and arguments"""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        args_repr = [repr(a) for a in args]
        kwargs_repr = [f"{k}={v!r}" for k, v in kwargs.items()]
        signature = ", ".join(args_repr + kwargs_repr)
        print(f"Calling {func.__name__}({signature})")
        result = func(*args, **kwargs)
        print(f"{func.__name__} returned {result!r}")
        return result
    return wrapper


@debug
def add_numbers(a, b):
    return a + b


print("✅ Exercise 1:")
add_numbers(5, 3)


# Exercise 2: Create a rate limiter decorator
def rate_limit(max_calls, time_window):
    """Limit function calls per time window"""
    import time
    calls = []

    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            now = time.time()
            # Remove old calls outside time window
            calls[:] = [call_time for call_time in calls if now - call_time < time_window]

            if len(calls) >= max_calls:
                return f"Rate limit exceeded. Try again later."

            calls.append(now)
            return func(*args, **kwargs)
        return wrapper
    return decorator


@rate_limit(max_calls=3, time_window=5)
def api_call():
    return "API response"


print("\n✅ Exercise 2: Rate limiting")
for i in range(5):
    print(f"Call {i+1}: {api_call()}")


# Exercise 3: Create a deprecation warning decorator
import warnings

def deprecated(replacement=None):
    """Mark function as deprecated"""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            message = f"{func.__name__} is deprecated"
            if replacement:
                message += f". Use {replacement} instead"
            warnings.warn(message, DeprecationWarning, stacklevel=2)
            return func(*args, **kwargs)
        return wrapper
    return decorator


@deprecated(replacement="new_function")
def old_function():
    return "This is old"


print("\n✅ Exercise 3:")
old_function()


print("\n✅ Lesson 16 Complete! You understand decorators!")
print("Next: Lesson 17 - Generators & Iterators")

