"""
Module 1, Day 5: Dictionaries & Sets
=====================================

Python vs Java comparison for easier understanding.

Topics:
1. Dictionaries - Key-Value pairs (like HashMap in Java)
2. Dictionary Methods (get, keys, values, items, update, pop)
3. Dictionary Comprehensions
4. Nested Dictionaries
5. Sets - Unordered unique collections (like HashSet in Java)
6. Set Operations (union, intersection, difference)
7. When to use Dictionaries vs Sets

Run this file: python lessons/01_core_python/05_dicts_sets.py
"""

# ============================================================
# 1. DICTIONARIES - Key-Value Pairs
# ============================================================

print("=== 1. Dictionaries - Key-Value Pairs ===")

# Java: HashMap<String, Object> user = new HashMap<>();
# Python: Just use curly braces!

user = {
    "name": "Bharath",
    "age": 25,
    "city": "Bangalore",
    "is_developer": True
}
print(f"user = {user}")

# Access values by key
print(f"user['name'] = {user['name']}")
print(f"user['age'] = {user['age']}")

# Modify values
user["age"] = 26
print(f"After modification: {user}")

# Add new key-value pair
user["email"] = "bharath@bidgely.com"
print(f"After adding email: {user}")

# Get dictionary length
print(f"len(user) = {len(user)}")

# Check if key exists
print(f"'name' in user: {'name' in user}")
print(f"'phone' in user: {'phone' in user}")


# ============================================================
# 2. DICTIONARY METHODS
# ============================================================

print("\n=== 2. Dictionary Methods ===")

person = {"name": "Alice", "age": 30, "city": "NYC"}
print(f"person = {person}")

# get() - Safe way to access (returns None if key doesn't exist)
print(f"person.get('name') = {person.get('name')}")
print(f"person.get('phone') = {person.get('phone')}")  # Returns None
print(f"person.get('phone', 'N/A') = {person.get('phone', 'N/A')}")  # Default value

# keys() - Get all keys
print(f"person.keys() = {person.keys()}")

# values() - Get all values
print(f"person.values() = {person.values()}")

# items() - Get all key-value pairs as tuples
print(f"person.items() = {person.items()}")

# Iterate over dictionary
print("\nIterating over dictionary:")
for key, value in person.items():
    print(f"  {key}: {value}")

# update() - Merge dictionaries
person.update({"email": "alice@example.com", "age": 31})
print(f"After update: {person}")

# pop() - Remove and return value
age = person.pop("age")
print(f"After pop('age'): {person}, popped value: {age}")

# popitem() - Remove and return last inserted key-value pair
# last_item = person.popitem()
# print(f"After popitem(): {person}, popped item: {last_item}")

# clear() - Remove all items
# person.clear()  # Uncomment to test

# setdefault() - Get value or set default if key doesn't exist
person.setdefault("country", "USA")
print(f"After setdefault('country', 'USA'): {person}")


# ============================================================
# 3. DICTIONARY COMPREHENSIONS
# ============================================================

print("\n=== 3. Dictionary Comprehensions ===")

# Create dictionary from lists
keys = ["a", "b", "c"]
values = [1, 2, 3]
dict_from_lists = {k: v for k, v in zip(keys, values)}
print(f"dict_from_lists = {dict_from_lists}")

# Square numbers
squares = {x: x**2 for x in range(1, 6)}
print(f"squares = {squares}")

# Filter dictionary
prices = {"apple": 0.5, "banana": 0.3, "orange": 0.8, "grape": 1.2}
expensive = {k: v for k, v in prices.items() if v > 0.5}
print(f"expensive items = {expensive}")

# Transform values
doubled_prices = {k: v * 2 for k, v in prices.items()}
print(f"doubled_prices = {doubled_prices}")


# ============================================================
# 4. NESTED DICTIONARIES
# ============================================================

print("\n=== 4. Nested Dictionaries ===")

# Dictionary of dictionaries (like JSON)
users = {
    "user1": {
        "name": "Bharath",
        "age": 25,
        "skills": ["Python", "Java", "SQL"]
    },
    "user2": {
        "name": "Alice",
        "age": 30,
        "skills": ["JavaScript", "React", "Node.js"]
    }
}

print(f"users = {users}")

# Access nested data
print(f"user1 name: {users['user1']['name']}")
print(f"user2 first skill: {users['user2']['skills'][0]}")

# Iterate through nested dictionary
for user_id, user_info in users.items():
    print(f"\n{user_id}:")
    print(f"  Name: {user_info['name']}")
    print(f"  Age: {user_info['age']}")
    print(f"  Skills: {', '.join(user_info['skills'])}")


# ============================================================
# 4.1 REAL-WORLD NESTED DICTIONARY EXAMPLES
# ============================================================

print("\n=== 4.1 Real-World Examples ===")

# Example 1: Student Database
print("\n--- Example 1: Student Database ---")
students = {
    "S001": {
        "name": "Bharath",
        "age": 25,
        "city": "Hyderabad",
        "grades": {
            "math": 95,
            "science": 87,
            "english": 92
        }
    },
    "S002": {
        "name": "Priya",
        "age": 23,
        "city": "Bangalore",
        "grades": {
            "math": 88,
            "science": 91,
            "english": 85
        }
    }
}

# Access nested data
print(f"Bharath's math grade: {students['S001']['grades']['math']}")

# Calculate average grade
bharath_grades = students["S001"]["grades"]
average = sum(bharath_grades.values()) / len(bharath_grades)
print(f"Bharath's average: {average:.2f}")

# Iterate through all students
for student_id, details in students.items():
    print(f"\nStudent {student_id}: {details['name']}")
    print(f"  City: {details['city']}")
    print(f"  Grades: {details['grades']}")


# Example 2: E-commerce Shopping Cart
print("\n--- Example 2: Shopping Cart ---")
shopping_cart = {
    "user_id": "U12345",
    "user_name": "Bharath",
    "items": {
        "item_001": {
            "name": "Laptop",
            "price": 50000,
            "quantity": 1
        },
        "item_002": {
            "name": "Mouse",
            "price": 500,
            "quantity": 2
        }
    },
    "shipping_address": {
        "city": "Hyderabad",
        "state": "Telangana",
        "pincode": "500001"
    }
}

# Calculate total price
total = 0
for item_id, item_details in shopping_cart["items"].items():
    item_total = item_details["price"] * item_details["quantity"]
    total += item_total
    print(f"{item_details['name']}: ₹{item_total}")

print(f"Total: ₹{total}")

# Access shipping info
address = shopping_cart["shipping_address"]
print(f"Shipping to: {address['city']}, {address['state']} - {address['pincode']}")


# Example 3: Company Organization
print("\n--- Example 3: Company Organization ---")
company = {
    "Engineering": {
        "manager": "Alice",
        "employees": ["Bob", "Charlie", "David"],
        "budget": 500000
    },
    "Marketing": {
        "manager": "Eve",
        "employees": ["Frank", "Grace"],
        "budget": 300000
    }
}

# Get all managers
print("Department Managers:")
for dept, info in company.items():
    print(f"  {dept}: {info['manager']}")

# Calculate total budget
total_budget = sum(dept["budget"] for dept in company.values())
print(f"Total Company Budget: ₹{total_budget}")


# Example 4: Weather Data
print("\n--- Example 4: Weather Data ---")
weather_data = {
    "Hyderabad": {
        "temperature": 32,
        "humidity": 65,
        "conditions": "Partly Cloudy"
    },
    "Bangalore": {
        "temperature": 28,
        "humidity": 70,
        "conditions": "Cloudy"
    }
}

# Display weather for all cities
for city, data in weather_data.items():
    print(f"{city}: {data['temperature']}°C, {data['conditions']}")

# Find hottest city
hottest_city = max(weather_data.items(), key=lambda x: x[1]["temperature"])
print(f"Hottest City: {hottest_city[0]} at {hottest_city[1]['temperature']}°C")


# Common Operations on Nested Dictionaries
print("\n--- Common Operations ---")

# 1. Adding new nested data
students["S003"] = {
    "name": "Rahul",
    "age": 24,
    "city": "Mumbai",
    "grades": {"math": 78, "science": 82}
}
print(f"Added S003: {students['S003']['name']}")

# 2. Updating nested values
students["S001"]["grades"]["math"] = 98
print(f"Updated Bharath's math grade: {students['S001']['grades']['math']}")

# 3. Safe access with .get()
math_grade = students.get("S001", {}).get("grades", {}).get("math", "Not found")
print(f"Safe access - Math grade: {math_grade}")

# 4. Check if nested key exists
if "S001" in students and "grades" in students["S001"]:
    print("S001 has grades!")


# ============================================================
# 5. SETS - Unordered Unique Collections
# ============================================================

print("\n=== 5. Sets - Unordered Unique Collections ===")

# Java: HashSet<Integer> numbers = new HashSet<>();
# Python: Use curly braces (without key-value pairs) or set()

numbers = {1, 2, 3, 4, 5}
print(f"numbers = {numbers}")

# Sets automatically remove duplicates
duplicates = {1, 2, 2, 3, 3, 3, 4, 5}
print(f"duplicates = {duplicates}")  # {1, 2, 3, 4, 5}

# Create empty set (must use set(), not {})
empty_set = set()  # {} creates an empty dict, not set!
print(f"empty_set = {empty_set}, type = {type(empty_set)}")

# Add elements
numbers.add(6)
print(f"After add(6): {numbers}")

# Remove elements
numbers.remove(3)  # Raises error if element doesn't exist
print(f"After remove(3): {numbers}")

numbers.discard(10)  # Doesn't raise error if element doesn't exist
print(f"After discard(10): {numbers}")

# Check membership (very fast - O(1))
print(f"5 in numbers: {5 in numbers}")

# Convert list to set (remove duplicates)
list_with_dupes = [1, 2, 2, 3, 3, 3, 4, 5]
unique = set(list_with_dupes)
print(f"unique = {unique}")


# ============================================================
# 6. SET OPERATIONS
# ============================================================

print("\n=== 6. Set Operations ===")

set_a = {1, 2, 3, 4, 5}
set_b = {4, 5, 6, 7, 8}

print(f"set_a = {set_a}")
print(f"set_b = {set_b}")

# Union - All elements from both sets
union = set_a | set_b  # or set_a.union(set_b)
print(f"set_a | set_b (union) = {union}")

# Intersection - Common elements
intersection = set_a & set_b  # or set_a.intersection(set_b)
print(f"set_a & set_b (intersection) = {intersection}")

# Difference - Elements in set_a but not in set_b
difference = set_a - set_b  # or set_a.difference(set_b)
print(f"set_a - set_b (difference) = {difference}")

# Symmetric Difference - Elements in either set, but not both
sym_diff = set_a ^ set_b  # or set_a.symmetric_difference(set_b)
print(f"set_a ^ set_b (symmetric difference) = {sym_diff}")

# Subset and Superset
set_c = {1, 2, 3}
print(f"\nset_c = {set_c}")
print(f"set_c.issubset(set_a): {set_c.issubset(set_a)}")  # Is set_c subset of set_a?
print(f"set_a.issuperset(set_c): {set_a.issuperset(set_c)}")  # Is set_a superset of set_c?


# ============================================================
# 7. WHEN TO USE DICTIONARIES VS SETS
# ============================================================

print("\n=== 7. When to Use Dictionaries vs Sets ===")

# Use DICTIONARIES when:
# - You need key-value pairs
# - You need to look up values by keys
# - You need to store structured data

user_scores = {
    "Alice": 95,
    "Bob": 87,
    "Charlie": 92
}
print(f"User scores (dict): {user_scores}")
print(f"Alice's score: {user_scores['Alice']}")

# Use SETS when:
# - You only need unique values (no duplicates)
# - You need fast membership testing
# - You need set operations (union, intersection, etc.)

unique_visitors = {"Alice", "Bob", "Charlie", "Alice", "Bob"}
print(f"\nUnique visitors (set): {unique_visitors}")
print(f"Is Alice a visitor? {'Alice' in unique_visitors}")


# ============================================================
# 8. PRACTICAL EXAMPLES
# ============================================================

print("\n=== 8. Practical Examples ===")

# Example 1: Count word frequency
text = "hello world hello python world"
words = text.split()
word_count = {}
for word in words:
    word_count[word] = word_count.get(word, 0) + 1
print(f"Word count: {word_count}")

# Example 2: Find common elements in lists
list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7, 8]
common = set(list1) & set(list2)
print(f"Common elements: {common}")

# Example 3: Remove duplicates while preserving order (using dict)
items = [1, 2, 2, 3, 1, 4, 3, 5]
unique_ordered = list(dict.fromkeys(items))
print(f"Unique ordered: {unique_ordered}")


# ============================================================
# EXERCISES - Try these yourself!
# ============================================================

print("\n" + "=" * 50)
print("EXERCISES - Uncomment and complete!")
print("=" * 50)

# Exercise 1: Create a dictionary of student grades
students = {"Alice": 85, "Bob": 92, "Charlie": 78}
# Add a new student "David" with grade 88
students["David"] = 88
# Update Bob's grade to 95
students["Bob"] = 95
# Print all students with grades above 80
print([name for name in students if students[name] > 80])

# Exercise 2: Merge two dictionaries
dict1 = {"a": 1, "b": 2}
dict2 = {"c": 3, "d": 4}
merged = dict1 | dict2
print(f"Merged: {merged}")

# Exercise 3: Find unique characters in a string
text = "hello world"
unique_chars = list(set(text))  # Use set
print(f"Unique characters: {unique_chars}")

# Exercise 4: Find students who passed both exams
exam1_passed = {"Alice", "Bob", "Charlie", "David"}
exam2_passed = {"Bob", "Charlie", "Eve", "Frank"}
both_passed = exam1_passed.intersection(exam2_passed)  # Use set intersection
print(f"Passed both: {both_passed}")

# Exercise 5: Invert a dictionary (swap keys and values)
original = {"a": 1, "b": 2, "c": 3}
inverted = {v: k for k,v in original.items()}  # Hint: use dictionary comprehension
print(f"Inverted: {inverted}")

# Exercise 6: Count unique words in a sentence
# sentence = "the quick brown fox jumps over the lazy dog"
# unique_word_count = ?  # Hint: split and use set
# print(f"Unique words: {unique_word_count}")

print("\n✅ Lesson 5 Complete! Try the exercises above.")

