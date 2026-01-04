"""
Module 1, Day 4: Lists & Tuples
================================

Python vs Java comparison for easier understanding.

Topics:
1. Lists - Mutable sequences (like ArrayList in Java)
2. List Methods (append, insert, remove, pop, sort, reverse)
3. List Slicing and Indexing
4. List Comprehensions
5. Tuples - Immutable sequences
6. Tuple Packing and Unpacking
7. When to use Lists vs Tuples

Run this file: python lessons/01_core_python/04_lists_tuples.py
"""

# ============================================================
# 1. LISTS - Mutable Sequences
# ============================================================

print("=== 1. Lists - Mutable Sequences ===")

# Java: ArrayList<String> fruits = new ArrayList<>();
# Python: Just use square brackets!

fruits = ["apple", "banana", "orange"]
print(f"fruits = {fruits}")

# Lists can hold different types (unlike Java generics)
mixed = [1, "hello", 3.14, True, None]
print(f"mixed = {mixed}")

# Access elements (0-based indexing, like Java)
print(f"fruits[0] = {fruits[0]}")  # First element
print(f"fruits[-1] = {fruits[-1]}")  # Last element (negative indexing!)

# Modify elements (lists are mutable)
fruits[1] = "blueberry"
print(f"After modification: {fruits}")

# Get list length
print(f"len(fruits) = {len(fruits)}")


# ============================================================
# 2. LIST METHODS
# ============================================================

print("\n=== 2. List Methods ===")

numbers = [1, 2, 3]
print(f"Original: {numbers}")

# append() - Add to end (like ArrayList.add())
numbers.append(4)
print(f"After append(4): {numbers}")

# insert() - Add at specific index
numbers.insert(0, 0)  # Insert 0 at index 0
print(f"After insert(0, 0): {numbers}")

# extend() - Add multiple elements
numbers.extend([5, 6, 7])
print(f"After extend([5, 6, 7]): {numbers}")

# remove() - Remove first occurrence of value
numbers.remove(3)
print(f"After remove(3): {numbers}")

# pop() - Remove and return element at index (default: last)
last = numbers.pop()
print(f"After pop(): {numbers}, popped value: {last}")

first = numbers.pop(0)
print(f"After pop(0): {numbers}, popped value: {first}")

# clear() - Remove all elements
# numbers.clear()  # Uncomment to test

# Other useful methods
items = [3, 1, 4, 1, 5, 9, 2, 6]
print(f"\nitems = {items}")
print(f"items.count(1) = {items.count(1)}")  # Count occurrences
print(f"items.index(4) = {items.index(4)}")  # Find index of first occurrence

# sort() - Sort in place (modifies original list)
items.sort()
print(f"After sort(): {items}")

# reverse() - Reverse in place
items.reverse()
print(f"After reverse(): {items}")

# sorted() - Returns new sorted list (doesn't modify original)
original = [3, 1, 4, 1, 5]
sorted_list = sorted(original)
print(f"\noriginal = {original}, sorted(original) = {sorted_list}")


# ============================================================
# 3. LIST SLICING
# ============================================================

print("\n=== 3. List Slicing ===")

numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(f"numbers = {numbers}")

# Slicing [start:end:step]
print(f"numbers[2:5] = {numbers[2:5]}")  # Elements at index 2, 3, 4
print(f"numbers[:5] = {numbers[:5]}")    # First 5 elements
print(f"numbers[5:] = {numbers[5:]}")    # From index 5 to end
print(f"numbers[::2] = {numbers[::2]}")  # Every 2nd element
print(f"numbers[::-1] = {numbers[::-1]}")  # Reverse list

# Slice assignment (modify multiple elements)
numbers[2:5] = [20, 30, 40]
print(f"After numbers[2:5] = [20, 30, 40]: {numbers}")


# ============================================================
# 4. LIST COMPREHENSIONS - Powerful Python Feature!
# ============================================================

print("\n=== 4. List Comprehensions ===")

# Java way:
# List<Integer> squares = new ArrayList<>();
# for (int i = 0; i < 10; i++) {
#     squares.add(i * i);
# }

# Python way - List comprehension (one line!)
squares = [x ** 2 for x in range(10)]
print(f"squares = {squares}")

# With condition (filter)
evens = [x for x in range(10) if x % 2 == 0]
print(f"evens = {evens}")

# Transform strings
fruits = ["apple", "banana", "orange"]
uppercase = [fruit.upper() for fruit in fruits]
print(f"uppercase = {uppercase}")

# Nested comprehension
matrix = [[i * j for j in range(3)] for i in range(3)]
print(f"matrix = {matrix}")



# ============================================================
# 6. TUPLE PACKING AND UNPACKING
# ============================================================

print("\n=== 6. Tuple Packing and Unpacking ===")

# Packing - Create tuple without parentheses
person = "Bharath", 25, "Developer"  # Tuple packing
print(f"person = {person}")

# Unpacking - Extract values into variables
name, age, job = person
print(f"name = {name}, age = {age}, job = {job}")

# Swap values (elegant Python way!)
a = 10
b = 20
print(f"Before swap: a = {a}, b = {b}")
a, b = b, a  # Swap using tuple unpacking!
print(f"After swap: a = {a}, b = {b}")

# Unpacking with * (rest operator)
numbers = [1, 2, 3, 4, 5]
first, second, *rest = numbers
print(f"first = {first}, second = {second}, rest = {rest}")

first, *middle, last = numbers
print(f"first = {first}, middle = {middle}, last = {last}")


# ============================================================
# 7. WHEN TO USE LISTS VS TUPLES
# ============================================================

print("\n=== 7. When to Use Lists vs Tuples ===")

# Use LISTS when:
# - Data might change (add/remove/modify elements)
# - You need methods like append, remove, sort
shopping_cart = ["apple", "banana"]
shopping_cart.append("orange")  # Can modify
print(f"Shopping cart (list): {shopping_cart}")

# Use TUPLES when:
# - Data should NOT change (immutable)
# - Representing fixed structure (like coordinates, RGB colors)
# - Using as dictionary keys (lists can't be keys!)
# - Slightly faster and use less memory than lists

rgb_color = (255, 128, 0)  # RGB values shouldn't change
print(f"RGB color (tuple): {rgb_color}")

# Tuples as dictionary keys
locations = {
    (0, 0): "Origin",
    (10, 20): "Point A",
    (30, 40): "Point B"
}
print(f"locations = {locations}")


# ============================================================
# 8. COMMON LIST OPERATIONS
# ============================================================

print("\n=== 8. Common List Operations ===")

# Concatenation
list1 = [1, 2, 3]
list2 = [4, 5, 6]
combined = list1 + list2
print(f"list1 + list2 = {combined}")

# Repetition
repeated = [0] * 5
print(f"[0] * 5 = {repeated}")

# Membership check
fruits = ["apple", "banana", "orange"]
print(f"'apple' in fruits: {'apple' in fruits}")
print(f"'grape' in fruits: {'grape' in fruits}")

# Min, max, sum (for numeric lists)
numbers = [3, 1, 4, 1, 5, 9, 2, 6]
print(f"numbers = {numbers}")
print(f"min(numbers) = {min(numbers)}")
print(f"max(numbers) = {max(numbers)}")
print(f"sum(numbers) = {sum(numbers)}")

# Copy a list (important!)
original = [1, 2, 3]
shallow_copy = original.copy()  # or original[:]
deep_reference = original  # This is NOT a copy!

original.append(4)
print(f"\noriginal = {original}")
print(f"shallow_copy = {shallow_copy}")  # Unchanged
print(f"deep_reference = {deep_reference}")  # Changed! (same object)


# ============================================================
# EXERCISES - Try these yourself!
# ============================================================

print("\n" + "=" * 50)
print("EXERCISES - Uncomment and complete!")
print("=" * 50)

# Exercise 1: Create a list of even numbers from 0 to 20 using list comprehension
evens = [x for x in range(21) if x % 2 == 0]
# evens = [x for x in range(0,21,2)]
print(f"Evens: {evens}")

# Exercise 2: Remove duplicates from a list
numbers = [1, 2, 2, 3, 4, 4, 5]
unique = list(set(numbers))  # Hint: convert to set, then back to list
print(f"Unique: {unique}")

# Exercise 3: Find the second largest number in a list
numbers = [10, 5, 8, 12, 3, 7]
second_largest = sorted(numbers)[-2]  # Hint: sort the list
print(f"Second largest: {second_largest}")

# Exercise 4: Flatten a nested list
nested = [[1, 2], [3, 4], [5, 6]]
flat =  [item for sublist in nested for item in sublist] # Hint: use list comprehension with nested loop
print(f"Flattened: {flat}")

# Exercise 5: Split a list into two halves
numbers = [1, 2, 3, 4, 5, 6, 7, 8]
mid = len(numbers) // 2
first_half = numbers[:mid]
second_half = numbers[mid:]
print(f"First half: {first_half}, Second half: {second_half}")

# Exercise 6: Create a tuple of (name, age, city) and unpack it
person = ('Bharath', 25, 'hyderabad')
name, age, city = person
print(f"Name: {name}, Age: {age}, City: {city}")

print("\n✅ Lesson 4 Complete! Try the exercises above.")

