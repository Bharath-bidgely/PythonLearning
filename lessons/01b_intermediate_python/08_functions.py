"""
Lesson 08: Functions & Scope
=============================
Learn how to create reusable code with functions, understand scope, and use advanced function features.
"""

# ============================================================================
# 1. BASIC FUNCTIONS
# ============================================================================

# Simple function with no parameters
def greet():
    print("Hello, World!")

greet()  # Call the function


# Function with parameters
def greet_person(name):
    print(f"Hello, {name}!")

greet_person("Bharath")


# Function with return value
def add(a, b):
    return a + b

result = add(5, 3)
print(f"5 + 3 = {result}")


# Function with multiple return values (returns tuple)
def get_min_max(numbers):
    return min(numbers), max(numbers)

minimum, maximum = get_min_max([1, 5, 3, 9, 2])
print(f"Min: {minimum}, Max: {maximum}")


# ============================================================================
# 2. DEFAULT PARAMETERS
# ============================================================================

def greet_with_title(name, title="Mr."):
    print(f"Hello, {title} {name}!")

greet_with_title("Bharath")              # Uses default title
greet_with_title("Bharath", "Dr.")       # Custom title


# ============================================================================
# 3. KEYWORD ARGUMENTS
# ============================================================================

def create_profile(name, age, city, country="India"):
    print(f"{name}, {age} years old, from {city}, {country}")

# Positional arguments
create_profile("Bharath", 25, "Bangalore")

# Keyword arguments (order doesn't matter)
create_profile(city="Mumbai", name="Raj", age=30, country="India")

# Mix of both
create_profile("Priya", age=28, city="Delhi")


# ============================================================================
# 4. *args - VARIABLE NUMBER OF ARGUMENTS
# ============================================================================

def sum_all(*numbers):
    """Accept any number of arguments"""
    total = 0
    for num in numbers:
        total += num
    return total

print(sum_all(1, 2, 3))           # 6
print(sum_all(1, 2, 3, 4, 5))     # 15
print(sum_all(10))                # 10


# ============================================================================
# 5. **kwargs - VARIABLE KEYWORD ARGUMENTS
# ============================================================================

def print_info(**info):
    """Accept any number of keyword arguments"""
    for key, value in info.items():
        print(f"{key}: {value}")

print_info(name="Bharath", age=25, city="Bangalore")
print_info(company="Bidgely", role="Developer", experience=3)


# ============================================================================
# 6. COMBINING *args AND **kwargs
# ============================================================================

def flexible_function(*args, **kwargs):
    print("Positional arguments:", args)
    print("Keyword arguments:", kwargs)

flexible_function(1, 2, 3, name="Bharath", age=25)


# ============================================================================
# 7. SCOPE - LOCAL vs GLOBAL
# ============================================================================

# Global variable
global_var = "I'm global"

def test_scope():
    # Local variable
    local_var = "I'm local"
    print(global_var)  # Can access global
    print(local_var)   # Can access local

test_scope()
# print(local_var)  # ❌ Error! local_var doesn't exist outside function


# Modifying global variable
counter = 0

def increment():
    global counter  # Declare we want to modify global variable
    counter += 1

increment()
increment()
print(f"Counter: {counter}")  # 2


# ============================================================================
# 8. LAMBDA FUNCTIONS (Anonymous Functions)
# ============================================================================

# Regular function
def square(x):
    return x ** 2

# Lambda equivalent (one-liner)
square_lambda = lambda x: x ** 2

print(square(5))         # 25
print(square_lambda(5))  # 25

# Lambda with multiple parameters
add_lambda = lambda a, b: a + b
print(add_lambda(3, 7))  # 10

# Common use: with sorted(), map(), filter()
numbers = [5, 2, 8, 1, 9]
sorted_numbers = sorted(numbers, key=lambda x: -x)  # Sort descending
print(f"Sorted descending: {sorted_numbers}")


# ============================================================================
# 8B. LAMBDA - REAL-WORLD EXAMPLES (WIDELY USED!)
# ============================================================================

# Example 1: Sort list of dictionaries by a key
employees = [
    {"name": "Alice", "age": 30, "salary": 70000},
    {"name": "Bob", "age": 25, "salary": 50000},
    {"name": "Charlie", "age": 35, "salary": 90000}
]

# Sort by salary (ascending)
sorted_by_salary = sorted(employees, key=lambda emp: emp["salary"])
print("Sorted by salary:", [e["name"] for e in sorted_by_salary])

# Sort by age (descending)
sorted_by_age = sorted(employees, key=lambda emp: -emp["age"])
print("Sorted by age (desc):", [e["name"] for e in sorted_by_age])

# Sort by name (alphabetically)
sorted_by_name = sorted(employees, key=lambda emp: emp["name"])
print("Sorted by name:", [e["name"] for e in sorted_by_name])


# Example 2: Sort list of tuples
students = [("Alice", 85), ("Bob", 92), ("Charlie", 78), ("David", 92)]

# Sort by grade (descending), then by name (ascending) for ties
sorted_students = sorted(students, key=lambda x: (-x[1], x[0]))
print("Students sorted by grade:", sorted_students)


# Example 3: Find min/max with custom key
products = [
    {"name": "Laptop", "price": 1000},
    {"name": "Mouse", "price": 25},
    {"name": "Keyboard", "price": 75}
]

cheapest = min(products, key=lambda p: p["price"])
most_expensive = max(products, key=lambda p: p["price"])
print(f"Cheapest: {cheapest['name']} (${cheapest['price']})")
print(f"Most expensive: {most_expensive['name']} (${most_expensive['price']})")


# Example 4: Lambda with any() and all()
numbers = [2, 4, 6, 8, 10]
has_odd = any(lambda x: x % 2 != 0 for x in numbers)  # Note: generator expression
all_even = all(x % 2 == 0 for x in numbers)
print(f"Has odd number: {has_odd}")
print(f"All even: {all_even}")


# Example 5: Lambda for data transformation
# Convert list of strings to uppercase
names = ["alice", "bob", "charlie"]
upper_names = list(map(lambda name: name.upper(), names))
print(f"Uppercase names: {upper_names}")

# Extract specific fields from dictionaries
emails = list(map(lambda emp: emp["name"] + "@company.com", employees))
print(f"Generated emails: {emails}")


# Example 6: Lambda for filtering complex conditions
# Filter employees with salary > 60000 AND age < 35
high_earners = list(filter(lambda emp: emp["salary"] > 60000 and emp["age"] < 35, employees))
print(f"High earners under 35: {[e['name'] for e in high_earners]}")


# Example 7: Lambda with groupby (advanced)
from itertools import groupby

# Group students by grade range
students_with_grades = [
    {"name": "Alice", "grade": 85},
    {"name": "Bob", "grade": 92},
    {"name": "Charlie", "grade": 78},
    {"name": "David", "grade": 95},
    {"name": "Eve", "grade": 88}
]

# Define grade category
def grade_category(grade):
    if grade >= 90:
        return "A"
    elif grade >= 80:
        return "B"
    else:
        return "C"

# Sort first (groupby requires sorted data)
sorted_students = sorted(students_with_grades, key=lambda s: grade_category(s["grade"]))

# Group by category
for category, group in groupby(sorted_students, key=lambda s: grade_category(s["grade"])):
    students_in_category = list(group)
    print(f"Grade {category}: {[s['name'] for s in students_in_category]}")


# Example 8: Lambda for conditional logic
# Apply discount based on price
prices = [100, 250, 500, 1000]
discounted = list(map(lambda p: p * 0.9 if p > 500 else p * 0.95, prices))
print(f"Original prices: {prices}")
print(f"Discounted prices: {discounted}")


# Example 9: Lambda with enumerate for index-based operations
words = ["apple", "banana", "cherry"]
# Add index to each word
indexed = list(map(lambda item: f"{item[0]}: {item[1]}", enumerate(words)))
print(f"Indexed words: {indexed}")


# Example 10: When NOT to use lambda (readability matters!)
# ❌ BAD: Complex lambda (hard to read)
complex_lambda = lambda x: x ** 2 if x > 0 else -x ** 2 if x < 0 else 0

# ✅ GOOD: Use regular function for complex logic
def complex_function(x):
    if x > 0:
        return x ** 2
    elif x < 0:
        return -x ** 2
    else:
        return 0

print(f"Complex lambda: {complex_lambda(5)}")
print(f"Complex function: {complex_function(5)}")


# ============================================================================
# 9. MAP, FILTER, REDUCE
# ============================================================================

# map() - Apply function to all items
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x ** 2, numbers))
print(f"Squared: {squared}")

# filter() - Keep items that match condition
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print(f"Even numbers: {even_numbers}")

# reduce() - Reduce to single value
from functools import reduce
product = reduce(lambda x, y: x * y, numbers)
print(f"Product: {product}")


# ============================================================================
# 10. DOCSTRINGS - DOCUMENTING FUNCTIONS
# ============================================================================

def calculate_area(length, width):
    """
    Calculate the area of a rectangle.

    Args:
        length (float): The length of the rectangle
        width (float): The width of the rectangle

    Returns:
        float: The area of the rectangle

    Example:
        >>> calculate_area(5, 3)
        15
    """
    return length * width

# Access docstring
print(calculate_area.__doc__)


# ============================================================================
# 11. TYPE HINTS (Python 3.5+)
# ============================================================================

def greet_typed(name: str, age: int) -> str:
    """Function with type hints"""
    return f"Hello {name}, you are {age} years old"

result = greet_typed("Bharath", 25)
print(result)


# ============================================================================
# EXERCISES
# ============================================================================

print("\n" + "="*50)
print("EXERCISES")
print("="*50)

# Exercise 1: Create a function that calculates factorial
def factorial(n):
    """Calculate factorial of n"""
    if n == 0 or n == 1:
        return 1
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

print(f"Factorial of 5: {factorial(5)}")  # 120


# Exercise 2: Create a function that checks if a number is prime
def is_prime(n):
    """Check if n is a prime number"""
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

print(f"Is 17 prime? {is_prime(17)}")  # True
print(f"Is 20 prime? {is_prime(20)}")  # False


# Exercise 3: Create a function with default parameters
def create_email(username, domain="gmail.com"):
    """Create email address"""
    return f"{username}@{domain}"

print(create_email("bharath"))                    # bharath@gmail.com
print(create_email("bharath", "bidgely.com"))     # bharath@bidgely.com


# Exercise 4: Use *args to find the maximum of any number of values
def find_max(*numbers):
    """Find maximum from any number of arguments"""
    if not numbers:
        return None
    return max(numbers)

print(f"Max: {find_max(3, 7, 2, 9, 1)}")  # 9


# Exercise 5: Use lambda with filter to get strings longer than 5 characters
words = ["apple", "banana", "cat", "dog", "elephant"]
long_words = list(filter(lambda word: len(word) > 5, words))
print(f"Long words: {long_words}")  # ['banana', 'elephant']


# Exercise 6: Sort list of tuples by second element (COMMON INTERVIEW QUESTION!)
data = [("Alice", 85), ("Bob", 92), ("Charlie", 78), ("David", 95)]
sorted_data = sorted(data, key=lambda x: x[1], reverse=True)
print(f"✅ Exercise 6: Sorted by score: {sorted_data}")


# Exercise 7: Filter and transform in one go (REAL-WORLD PATTERN!)
# Get uppercase names of employees earning > 60k
employees = [
    {"name": "alice", "salary": 50000},
    {"name": "bob", "salary": 70000},
    {"name": "charlie", "salary": 90000}
]
high_earners = list(map(
    lambda emp: emp["name"].upper(),
    filter(lambda emp: emp["salary"] > 60000, employees)
))
print(f"✅ Exercise 7: High earners: {high_earners}")


# Exercise 8: Sort by multiple criteria (VERY COMMON!)
# Sort by city, then by age within each city
people = [
    {"name": "Alice", "city": "NYC", "age": 30},
    {"name": "Bob", "city": "LA", "age": 25},
    {"name": "Charlie", "city": "NYC", "age": 28},
    {"name": "David", "city": "LA", "age": 35}
]
sorted_people = sorted(people, key=lambda p: (p["city"], p["age"]))
print(f"✅ Exercise 8: Sorted by city, then age:")
for person in sorted_people:
    print(f"  {person['name']}: {person['city']}, {person['age']}")


# Exercise 9: Calculate total using reduce (FUNCTIONAL PROGRAMMING!)
from functools import reduce
cart = [
    {"item": "Laptop", "price": 1000, "qty": 1},
    {"item": "Mouse", "price": 25, "qty": 2},
    {"item": "Keyboard", "price": 75, "qty": 1}
]
total = reduce(lambda acc, item: acc + (item["price"] * item["qty"]), cart, 0)
print(f"✅ Exercise 9: Shopping cart total: ${total}")


# Exercise 10: Find top N items (COMMON DATA ANALYSIS PATTERN!)
scores = [
    {"player": "Alice", "score": 850},
    {"player": "Bob", "score": 920},
    {"player": "Charlie", "score": 780},
    {"player": "David", "score": 950},
    {"player": "Eve", "score": 880}
]
top_3 = sorted(scores, key=lambda x: x["score"], reverse=True)[:3]
print(f"✅ Exercise 10: Top 3 players:")
for i, player in enumerate(top_3, 1):
    print(f"  {i}. {player['player']}: {player['score']}")


# Exercise 11: Group and aggregate (ADVANCED!)
# Calculate average salary by department
employees_dept = [
    {"name": "Alice", "dept": "Engineering", "salary": 90000},
    {"name": "Bob", "dept": "Sales", "salary": 70000},
    {"name": "Charlie", "dept": "Engineering", "salary": 95000},
    {"name": "David", "dept": "Sales", "salary": 75000}
]

from itertools import groupby
sorted_by_dept = sorted(employees_dept, key=lambda e: e["dept"])

print(f"✅ Exercise 11: Average salary by department:")
for dept, group in groupby(sorted_by_dept, key=lambda e: e["dept"]):
    employees_list = list(group)
    avg_salary = sum(e["salary"] for e in employees_list) / len(employees_list)
    print(f"  {dept}: ${avg_salary:,.0f}")


# Exercise 12: Chaining operations (REAL-WORLD DATA PIPELINE!)
# Get names of top 2 earners in Engineering department
result = list(map(
    lambda e: e["name"],
    sorted(
        filter(lambda e: e["dept"] == "Engineering", employees_dept),
        key=lambda e: e["salary"],
        reverse=True
    )[:2]
))
print(f"✅ Exercise 12: Top 2 Engineering earners: {result}")


print("\n" + "="*50)
print("🎯 LAMBDA BEST PRACTICES")
print("="*50)
print("""
✅ DO use lambda for:
  - Simple, one-line operations
  - Sorting with custom keys
  - Map/filter operations
  - Callback functions

❌ DON'T use lambda for:
  - Complex logic (use def instead)
  - Multiple statements (impossible anyway)
  - When you need docstrings
  - When readability suffers

💡 Remember: "Readability counts" - Zen of Python
""")


print("\n✅ Lesson 08 Complete! You now understand functions and scope!")
print("Next: Lesson 09 - Error Handling & Exceptions")

