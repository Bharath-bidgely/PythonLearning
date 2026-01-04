"""
Module 1, Day 7: Loops
======================

Python vs Java comparison for easier understanding.

Topics:
1. for loops (iterating over sequences)
2. range() function
3. while loops
4. break and continue
5. else clause with loops (Python-specific!)
6. Nested loops
7. Loop patterns and best practices

Run this file: python lessons/01_core_python/07_loops.py
"""

# ============================================================
# 1. FOR LOOPS - Iterating Over Sequences
# ============================================================

print("=== 1. for Loops ===")

# Java:
# for (int i = 0; i < 5; i++) {
#     System.out.println(i);
# }

# Python: Much simpler!
# Iterate over a list
fruits = ["apple", "banana", "orange"]
for fruit in fruits:
    print(fruit)

# Iterate over a string
for char in "Python":
    print(char)

# Iterate over a dictionary
user = {"name": "Bharath", "age": 25, "city": "Bangalore"}

# Iterate over keys
for key in user:
    print(f"{key}: {user[key]}")

# Iterate over key-value pairs (better!)
for key, value in user.items():
    print(f"{key}: {value}")

# Iterate over values only
for value in user.values():
    print(value)


# ============================================================
# 2. RANGE() FUNCTION
# ============================================================

print("\n=== 2. range() Function ===")

# range(stop) - 0 to stop-1
for i in range(5):
    print(i, end=" ")  # 0 1 2 3 4
print()

# range(start, stop) - start to stop-1
for i in range(2, 6):
    print(i, end=" ")  # 2 3 4 5
print()

# range(start, stop, step)
for i in range(0, 10, 2):
    print(i, end=" ")  # 0 2 4 6 8
print()

# Reverse range
for i in range(5, 0, -1):
    print(i, end=" ")  # 5 4 3 2 1
print()

# Iterate with index using enumerate()
fruits = ["apple", "banana", "orange"]
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")

# Start enumerate from 1
for index, fruit in enumerate(fruits, start=1):
    print(f"{index}. {fruit}")


# ============================================================
# 3. WHILE LOOPS
# ============================================================

print("\n=== 3. while Loops ===")

# Basic while loop
count = 0
while count < 5:
    print(f"Count: {count}")
    count += 1

# While with condition
password = ""
attempts = 0
max_attempts = 3

while password != "secret" and attempts < max_attempts:
    password = input("Enter password (hint: 'secret'): ") if attempts < max_attempts else "secret"
    attempts += 1
    if password != "secret":
        print(f"Wrong! {max_attempts - attempts} attempts left")

if password == "secret":
    print("Access granted!")
else:
    print("Access denied!")

# Infinite loop (use with caution!)
# while True:
#     user_input = input("Enter 'quit' to exit: ")
#     if user_input == "quit":
#         break
#     print(f"You entered: {user_input}")


# ============================================================
# 4. BREAK AND CONTINUE
# ============================================================

print("\n=== 4. break and continue ===")

# break - Exit the loop immediately
for i in range(10):
    if i == 5:
        break  # Stop when i is 5
    print(i, end=" ")  # 0 1 2 3 4
print()

# continue - Skip to next iteration
for i in range(10):
    if i % 2 == 0:
        continue  # Skip even numbers
    print(i, end=" ")  # 1 3 5 7 9
print()

# Find first even number
numbers = [1, 3, 5, 8, 9, 10]
for num in numbers:
    if num % 2 == 0:
        print(f"First even number: {num}")
        break

# Example 2: Check if all numbers are positive
numbers = [1, 2, 3, 4, -5]

for num in numbers:
    if num < 0:
        print("Found negative number")
        break
else:
    print("All numbers are positive")  # Runs if no break


# ============================================================
# 6. NESTED LOOPS
# ============================================================

print("\n=== 6. Nested Loops ===")

# Multiplication table
for i in range(1, 4):
    for j in range(1, 4):
        print(f"{i} x {j} = {i * j}")
    print()  # Blank line after each row

# Pattern printing
for i in range(1, 6):
    for j in range(i):
        print("*", end="")
    print()  # New line

# Nested loop with break
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

search = 5
found = False

for row in matrix:
    for num in row:
        if num == search:
            print(f"Found {search} in matrix")
            found = True
            break
    if found:
        break


# ============================================================
# 7. LOOP PATTERNS AND BEST PRACTICES
# ============================================================

print("\n=== 7. Loop Patterns ===")

# Pattern 1: Iterate over two lists together with zip()
names = ["Alice", "Bob", "Charlie"]
scores = [85, 92, 78]

for name, score in zip(names, scores):
    print(f"{name}: {score}")

# Pattern 2: Create a list with loop (better: use list comprehension)
# Traditional way
squares = []
for i in range(5):
    squares.append(i ** 2)
print(f"Squares (loop): {squares}")

# Better way: List comprehension
squares = [i ** 2 for i in range(5)]
print(f"Squares (comprehension): {squares}")

# Pattern 3: Sum of numbers
numbers = [1, 2, 3, 4, 5]
total = 0
for num in numbers:
    total += num
print(f"Sum (loop): {total}")

# Better way: Use sum()
total = sum(numbers)
print(f"Sum (built-in): {total}")

# Pattern 4: Filter and transform
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Traditional way
evens_doubled = []
for num in numbers:
    if num % 2 == 0:
        evens_doubled.append(num * 2)
print(f"Evens doubled (loop): {evens_doubled}")

# Better way: List comprehension
evens_doubled = [num * 2 for num in numbers if num % 2 == 0]
print(f"Evens doubled (comprehension): {evens_doubled}")

# Pattern 5: Iterate over multiple items at once
items = [("apple", 0.5), ("banana", 0.3), ("orange", 0.8)]
for name, price in items:
    print(f"{name}: ${price}")


# ============================================================
# EXERCISES - Try these yourself!
# ============================================================

print("\n" + "=" * 50)
print("EXERCISES - Uncomment and complete!")
print("=" * 50)

# Exercise 1: Print numbers from 1 to 10
for i in range(10):
    print(i)

# Exercise 2: Sum of numbers from 1 to 100
total = 0
for i in range(1,101):
    total += i
print(f"Sum: {total}")

# Exercise 3: Print even numbers from 0 to 20
for i in range(0,21):
    if i%2 == 0:
        print(i)

# Exercise 4: Factorial of a number
n = 5
factorial = 1
for i in range(1, n + 1):
    factorial *= i
print(f"{n}! = {factorial}")

# Exercise 5: FizzBuzz (1 to 30)
# for i in range(1, 31):
#     if ?:
#         print("FizzBuzz")
#     elif ?:
#         print("Fizz")
#     elif ?:
#         print("Buzz")
#     else:
#         print(i)

# Exercise 6: Count vowels in a string
# text = "Hello World"
# vowels = "aeiouAEIOU"
# count = 0
# for char in ?:
#     if ?:
#         count += 1
# print(f"Vowel count: {count}")

# Exercise 7: Find the largest number in a list
# numbers = [3, 7, 2, 9, 1, 5]
# largest = numbers[0]
# for num in ?:
#     if ?:
#         largest = num
# print(f"Largest: {largest}")

# Exercise 8: Reverse a string using a loop
# text = "Python"
# reversed_text = ""
# for char in ?:
#     reversed_text = char + reversed_text
# print(f"Reversed: {reversed_text}")

# Exercise 9: Print a multiplication table (1-10) for number 7
# num = 7
# for i in ?:
#     print(f"{num} x {i} = {num * i}")

# Exercise 10: Check if a number is prime
# num = 17
# is_prime = True
# for i in range(2, num):
#     if ?:
#         is_prime = False
#         break
# print(f"{num} is prime: {is_prime}")

print("\n✅ Lesson 7 Complete! Try the exercises above.")

# Skip negative numbers
numbers = [1, -2, 3, -4, 5]
for num in numbers:
    if num < 0:
        continue
    print(num, end=" ")  # 1 3 5
print()


# ============================================================
# 5. ELSE CLAUSE WITH LOOPS (Python-specific!)
# ============================================================

print("\n=== 5. else Clause with Loops ===")

# else clause executes if loop completes normally (no break)

# Example 1: Search for a value
numbers = [1, 2, 3, 4, 5]
search = 6

for num in numbers:
    if num == search:
        print(f"Found {search}!")
        break
else:
    print(f"{search} not found")  # This runs because break didn't execute

