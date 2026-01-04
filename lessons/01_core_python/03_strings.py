"""
Module 1, Day 3: Strings
=========================

Python vs Java comparison for easier understanding.

Topics:
1. String Creation (single, double, triple quotes)
2. String Indexing and Slicing
3. String Methods (upper, lower, strip, replace, split, join)
4. String Formatting (f-strings, format(), %)
5. String Concatenation
6. Escape Characters
7. Raw Strings

Run this file: python lessons/01_core_python/03_strings.py
"""

# ============================================================
# 1. STRING CREATION
# ============================================================

print("=== 1. String Creation ===")

# Single quotes
name = 'Bharath'
print(f"Single quotes: {name}")

# Double quotes (same as single)
company = "Bidgely"
print(f"Double quotes: {company}")

# Triple quotes - for multiline strings
description = """This is a
multiline string.
It preserves line breaks."""
print(f"Triple quotes:\n{description}")

# Java comparison:
# Java: String text = "Hello\nWorld";
# Python: text = """Hello
#                   World"""


# ============================================================
# 2. STRING INDEXING AND SLICING
# ============================================================

print("\n=== 2. String Indexing and Slicing ===")

text = "Python"
print(f"text = '{text}'")

# Indexing (0-based, like Java)
print(f"text[0] = '{text[0]}'")  # First character: 'P'
print(f"text[5] = '{text[5]}'")  # Last character: 'n'
print(f"text[-1] = '{text[-1]}'")  # Negative index: last character 'n'
print(f"text[-2] = '{text[-2]}'")  # Second to last: 'o'

# Slicing [start:end] - end is exclusive!
print(f"text[0:3] = '{text[0:3]}'")  # 'Pyt' (indices 0, 1, 2)
print(f"text[2:5] = '{text[2:5]}'")  # 'tho' (indices 2, 3, 4)
print(f"text[:3] = '{text[:3]}'")    # 'Pyt' (from start to 3)
print(f"text[3:] = '{text[3:]}'")    # 'hon' (from 3 to end)
print(f"text[:] = '{text[:]}'")      # 'Python' (entire string)

# Slicing with step [start:end:step]
print(f"text[::2] = '{text[::2]}'")   # 'Pto' (every 2nd character)
print(f"text[::-1] = '{text[::-1]}'") # 'nohtyP' (reverse string!)


# ============================================================
# 3. STRING METHODS
# ============================================================

print("\n=== 3. String Methods ===")

message = "  Hello World  "
print(f"Original: '{message}'")

# Case conversion
print(f"upper(): '{message.upper()}'")
print(f"lower(): '{message.lower()}'")
print(f"title(): '{message.title()}'")  # Title Case
print(f"capitalize(): '{message.capitalize()}'")  # First letter only

# Whitespace removal
print(f"strip(): '{message.strip()}'")    # Remove leading/trailing spaces
print(f"lstrip(): '{message.lstrip()}'")  # Remove leading spaces
print(f"rstrip(): '{message.rstrip()}'")  # Remove trailing spaces

# Search and replace
text = "Python is awesome. Python is powerful."
print(f"\nOriginal: '{text}'")
print(f"replace('Python', 'Java'): '{text.replace('Python', 'Java')}'")
print(f"count('Python'): {text.count('Python')}")  # Count occurrences
print(f"find('awesome'): {text.find('awesome')}")  # Find index (returns -1 if not found)
print(f"startswith('Python'): {text.startswith('Python')}")
print(f"endswith('powerful.'): {text.endswith('powerful.')}")

# Split and join
csv = "apple,banana,orange"
print(f"\nCSV: '{csv}'")
fruits = csv.split(',')  # Split by comma
print(f"split(','): {fruits}")

joined = ' | '.join(fruits)  # Join with separator
print(f"' | '.join(fruits): '{joined}'")


# ============================================================
# 4. STRING FORMATTING
# ============================================================

print("\n=== 4. String Formatting ===")

name = "Bharath"
age = 25
salary = 75000.50

# Method 1: f-strings (Python 3.6+) - RECOMMENDED! ⭐
print(f"My name is {name} and I am {age} years old.")
print(f"Salary: ${salary:,.2f}")  # Format with comma and 2 decimals

# Method 2: format() method
print("My name is {} and I am {} years old.".format(name, age))
print("My name is {0} and I am {1} years old.".format(name, age))
print("My name is {n} and I am {a} years old.".format(n=name, a=age))

# Method 3: % operator (old style, like C)
print("My name is %s and I am %d years old." % (name, age))

# Java comparison:
# Java: String.format("Name: %s, Age: %d", name, age)
# Python: f"Name: {name}, Age: {age}"  (much simpler!)


# ============================================================
# 5. STRING CONCATENATION
# ============================================================

print("\n=== 5. String Concatenation ===")

first = "Hello"
last = "World"

# Using +
result = first + " " + last
print(f"Using +: '{result}'")

# Using f-strings (better for multiple variables)
result = f"{first} {last}"
print(f"Using f-string: '{result}'")

# Using join (best for lists)
words = ["Python", "is", "awesome"]
sentence = " ".join(words)
print(f"Using join: '{sentence}'")


# ============================================================
# 6. ESCAPE CHARACTERS
# ============================================================

print("\n=== 6. Escape Characters ===")

# Common escape sequences
print("Line 1\nLine 2")  # \n = newline
print("Column1\tColumn2")  # \t = tab
print("He said, \"Hello!\"")  # \" = double quote
print('It\'s a nice day')  # \' = single quote
print("Path: C:\\Users\\Admin")  # \\ = backslash


# ============================================================
# 7. RAW STRINGS
# ============================================================

print("\n=== 7. Raw Strings ===")

# Raw strings (prefix with r) - escape characters are ignored
# Useful for regex patterns and file paths
path = r"C:\Users\Admin\Documents"
print(f"Raw string: {path}")

regex = r"\d+\.\d+"  # Regex for decimal numbers
print(f"Regex pattern: {regex}")


# ============================================================
# 8. STRING IMMUTABILITY
# ============================================================

print("\n=== 8. String Immutability ===")

# Strings are immutable (like in Java)
text = "Hello"
print(f"Original: '{text}'")

# This creates a NEW string, doesn't modify the original
new_text = text.replace('H', 'J')
print(f"After replace: original='{text}', new='{new_text}'")

# This would cause an error:
# text[0] = 'J'  # TypeError: 'str' object does not support item assignment


# ============================================================
# 9. USEFUL STRING CHECKS
# ============================================================

print("\n=== 9. Useful String Checks ===")

# Check string content
print(f"'123'.isdigit(): {'123'.isdigit()}")  # All digits?
print(f"'abc'.isalpha(): {'abc'.isalpha()}")  # All letters?
print(f"'abc123'.isalnum(): {'abc123'.isalnum()}")  # Letters or digits?
print(f"'   '.isspace(): {'   '.isspace()}")  # All whitespace?
print(f"'Hello World'.istitle(): {'Hello World'.istitle()}")  # Title case?


# ============================================================
# EXERCISES - Try these yourself!
# ============================================================

print("\n" + "=" * 50)
print("EXERCISES - Uncomment and complete!")
print("=" * 50)

# Exercise 1: Extract domain from email
email = "bharath@bidgely.com"
domain = email.split('@')[1]  # Extract "bidgely.com" using slicing or split
print(f"Domain: {domain}")

# Exercise 2: Format a product description
product = "laptop"
price = 999.99
description = product.upper() + " - " + F"${price:,.2f}"  # Create: "Product: LAPTOP - Price: $999.99" (uppercase product)
print(description)

# Exercise 3: Count vowels in a string
text = "Python Programming"
vowels = "aeiouAEIOU"
count = sum(1 for char in text if char in vowels)   # Hint: loop through text and check if char in vowels
print(f"Vowel count: {count}")

# Exercise 4: Reverse words in a sentence
sentence = "Hello World Python"
reversed_sentence = ' '.join(sentence.split()[::-1])  # Output: "Python World Hello"
print(reversed_sentence)

# Exercise 5: Check if palindrome
word = "radar"
is_palindrome = word == word[::-1]  # Check if word reads same forwards and backwards
print(f"'{word}' is palindrome: {is_palindrome}")

# Exercise 6: Clean and format user input
user_input = "  BHARATH@BIDGELY.COM  "
cleaned = user_input.strip().lower()  # Remove spaces and convert to lowercase
print(f"Cleaned: {cleaned}")

print("\n✅ Lesson 3 Complete! Try the exercises above.")

# Using join (best for lists)
words = ["Python", "is", "awesome"]
sentence = " ".join(words)
print(f"Using join: '{sentence}'")


# ============================================================
# 6. ESCAPE CHARACTERS
# ============================================================

print("\n=== 6. Escape Characters ===")

# Common escape sequences
print("Line 1\nLine 2")  # \n = newline
print("Column1\tColumn2")  # \t = tab
print("He said, \"Hello!\"")  # \" = double quote
print('It\'s a nice day')  # \' = single quote
print("Path: C:\\Users\\Admin")  # \\ = backslash

