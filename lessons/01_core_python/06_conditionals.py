"""
Module 1, Day 6: Conditionals
==============================

Python vs Java comparison for easier understanding.

Topics:
1. if, elif, else statements
2. Comparison operators in conditions
3. Logical operators (and, or, not)
4. Nested conditionals
5. Ternary operator (conditional expressions)
6. Truthy and Falsy values
7. Match-Case (Python 3.10+) - like switch in Java

Run this file: python lessons/01_core_python/06_conditionals.py
"""

# ============================================================
# 1. IF, ELIF, ELSE STATEMENTS
# ============================================================

print("=== 1. if, elif, else Statements ===")

# Java:
# if (age >= 18) {
#     System.out.println("Adult");
# } else {
#     System.out.println("Minor");
# }

# Python: No parentheses needed, no curly braces, use indentation!
age = 25

if age >= 18:
    print("Adult")
else:
    print("Minor")

# Multiple conditions with elif (else if)
score = 85

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"

print(f"Score: {score}, Grade: {grade}")


# ============================================================
# 2. COMPARISON OPERATORS IN CONDITIONS
# ============================================================

print("\n=== 2. Comparison Operators ===")

x = 10
y = 20

# Basic comparisons
if x < y:
    print(f"{x} is less than {y}")

if x != y:
    print(f"{x} is not equal to {y}")

# Chained comparisons (Python feature!)
age = 25
if 18 <= age < 65:
    print(f"Age {age} is working age (18-64)")

# Java would need: if (age >= 18 && age < 65)
# Python: Much cleaner!


# ============================================================
# 3. LOGICAL OPERATORS (and, or, not)
# ============================================================

print("\n=== 3. Logical Operators ===")

# Java: &&, ||, !
# Python: and, or, not

age = 22
has_license = True

# AND - Both conditions must be True
if age >= 18 and has_license:
    print("Can drive")

# OR - At least one condition must be True
is_weekend = False
is_holiday = True

if is_weekend or is_holiday:
    print("No work today!")

# NOT - Negation
is_raining = False

if not is_raining:
    print("Go for a walk")

# Combining multiple conditions
temperature = 25
is_sunny = True

if temperature > 20 and is_sunny and not is_raining:
    print("Perfect day for outdoor activities!")


# ============================================================
# 4. NESTED CONDITIONALS
# ============================================================

print("\n=== 4. Nested Conditionals ===")

age = 25
has_ticket = True
has_id = True

if age >= 18:
    if has_ticket:
        if has_id:
            print("Entry allowed")
        else:
            print("Need ID")
    else:
        print("Need ticket")
else:
    print("Too young")

# Better way: Flatten with 'and'
if age >= 18 and has_ticket and has_id:
    print("Entry allowed (flattened)")
elif age < 18:
    print("Too young")
elif not has_ticket:
    print("Need ticket")
else:
    print("Need ID")





# ============================================================
# 7. MATCH-CASE (Python 3.10+) - Like switch in Java
# ============================================================

print("\n=== 7. Match-Case (Python 3.10+) ===")

# Java switch:
# switch(day) {
#     case "Monday":
#         System.out.println("Start of week");
#         break;
#     case "Friday":
#         System.out.println("End of week");
#         break;
#     default:
#         System.out.println("Midweek");
# }

# Python match-case (Python 3.10+)
day = "Monday"

match day:
    case "Monday":
        print("Start of week")
    case "Friday":
        print("End of week")
    case "Saturday" | "Sunday":  # Multiple patterns
        print("Weekend!")
    case _:  # Default case (like 'default' in Java)
        print("Midweek")

# Match with numbers
status_code = 200

match status_code:
    case 200:
        print("OK")
    case 404:
        print("Not Found")
    case 500:
        print("Server Error")
    case _:
        print("Unknown status")

# Match with patterns (advanced)
point = (0, 0)

match point:
    case (0, 0):
        print("Origin")
    case (0, y):
        print(f"On Y-axis at {y}")
    case (x, 0):
        print(f"On X-axis at {x}")
    case (x, y):
        print(f"Point at ({x}, {y})")


# ============================================================
# 8. COMMON PATTERNS AND BEST PRACTICES
# ============================================================

print("\n=== 8. Common Patterns ===")

# Pattern 1: Check if value is in a collection
fruit = "apple"
valid_fruits = ["apple", "banana", "orange"]

if fruit in valid_fruits:
    print(f"{fruit} is valid")

# Pattern 2: Check multiple conditions with any() or all()
scores = [85, 90, 78, 92]

if all(score >= 60 for score in scores):
    print("All students passed")

if any(score >= 90 for score in scores):
    print("At least one student got A")

# Pattern 3: Default values with or
user_input = ""
name = user_input or "Guest"  # If user_input is empty, use "Guest"
print(f"Welcome, {name}")

# Pattern 4: Guard clauses (early return)
def process_order(items, payment):
    if not items:
        print("Error: No items")
        return

    if not payment:
        print("Error: No payment")
        return

    print("Processing order...")

process_order([], None)
process_order(["item1"], "paid")


# ============================================================
# EXERCISES - Try these yourself!
# ============================================================

print("\n" + "=" * 50)
print("EXERCISES - Uncomment and complete!")
print("=" * 50)

# Exercise 1: Check if a number is positive, negative, or zero
num = -5
if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")

# Exercise 2: Check if a year is a leap year
year = 2024
# Leap year if: divisible by 4 AND (not divisible by 100 OR divisible by 400)
is_leap = year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)
print(f"{year} is leap year: {is_leap}")

# Exercise 3: Grade calculator with multiple conditions
score = 75
attendance = 85  # percentage
# Grade A: score >= 90 and attendance >= 80
# Grade B: score >= 80 and attendance >= 75
# Grade C: score >= 70 and attendance >= 70
# Otherwise: Fail
grade = "A" if score >= 90 and attendance >= 80 else "B" if score >= 80 and attendance >= 75 else "C" if score >= 70 and attendance >= 70 else "Fail"
print(f"Grade: {grade}")

# Exercise 4: Validate email (simple check)
email = "bharath@bidgely.com"
# Valid if: contains '@' AND contains '.' AND length > 5
is_valid = '@' in email and '.' in email and len(email) > 5
print(f"Email valid: {is_valid}")

# Exercise 5: Determine ticket price based on age
age = 25
# Child (< 12): $5
# Student (12-17): $8
# Adult (18-64): $12
# Senior (65+): $8
price = 5 if age < 12 else 8 if age < 18 else 12 if age < 65 else 8
print(f"Ticket price: ${price}")

# Exercise 6: Check if a string is a palindrome (case-insensitive)
word = "Radar"
is_palindrome = word.lower() == word.lower()[::-1]  # Hint: word.lower() == word.lower()[::-1]
print(f"'{word}' is palindrome: {is_palindrome}")

# Exercise 7: FizzBuzz for a single number
num = 15
# If divisible by 3 and 5: "FizzBuzz"
# If divisible by 3: "Fizz"
# If divisible by 5: "Buzz"
# Otherwise: the number itself
def is_fizzbuzz_or_buzz(num):
    result_inside_def = "FizzBuzz" if num % 3 == 0 and num % 5 == 0 else "Fizz" if num % 3 == 0 else "Buzz" if num % 5 == 0 else num
    return result_inside_def

result = is_fizzbuzz_or_buzz(num)
print(result)

print("\n✅ Lesson 6 Complete! Try the exercises above.")

