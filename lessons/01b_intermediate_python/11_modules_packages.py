"""
Lesson 11: Modules & Packages
==============================
Learn how to organize code into reusable modules and packages.
"""

# ============================================================================
# 1. IMPORTING BUILT-IN MODULES
# ============================================================================

# Import entire module
import math
print(f"Pi: {math.pi}")
print(f"Square root of 16: {math.sqrt(16)}")

# Import specific functions
from math import sqrt, pi, ceil
print(f"Pi: {pi}")
print(f"Ceiling of 4.3: {ceil(4.3)}")

# Import with alias
import datetime as dt
now = dt.datetime.now()
print(f"Current time: {now}")

# Import all (not recommended!)
# from math import *  # ❌ Avoid this - pollutes namespace


# ============================================================================
# 2. COMMONLY USED BUILT-IN MODULES
# ============================================================================

# os - Operating system interface
import os
print(f"Current directory: {os.getcwd()}")

# sys - System-specific parameters
import sys
print(f"Python version: {sys.version}")

# random - Random number generation
import random
print(f"Random number: {random.randint(1, 100)}")
print(f"Random choice: {random.choice(['apple', 'banana', 'cherry'])}")

# datetime - Date and time
from datetime import datetime, timedelta
today = datetime.now()
tomorrow = today + timedelta(days=1)
print(f"Today: {today.strftime('%Y-%m-%d')}")
print(f"Tomorrow: {tomorrow.strftime('%Y-%m-%d')}")

# collections - Specialized container datatypes
from collections import Counter, defaultdict
words = ['apple', 'banana', 'apple', 'cherry', 'banana', 'apple']
word_count = Counter(words)
print(f"Word count: {word_count}")

# itertools - Iterator functions
from itertools import combinations, permutations
print(f"Combinations: {list(combinations([1, 2, 3], 2))}")


# ============================================================================
# 3. CREATING YOUR OWN MODULE
# ============================================================================

# Create a file called 'my_utils.py' with this content:
"""
# my_utils.py
def greet(name):
    return f"Hello, {name}!"

def add(a, b):
    return a + b

PI = 3.14159
"""

# Then import it:
# import my_utils
# print(my_utils.greet("Bharath"))
# print(my_utils.add(5, 3))


# ============================================================================
# 4. MODULE SEARCH PATH
# ============================================================================

# Python searches for modules in these locations (in order):
# 1. Current directory
# 2. PYTHONPATH environment variable
# 3. Standard library directories
# 4. Site-packages (third-party packages)

print("Module search path:")
for path in sys.path[:3]:
    print(f"  {path}")


# ============================================================================
# 5. THE __name__ VARIABLE
# ============================================================================

# When a module is run directly, __name__ is '__main__'
# When imported, __name__ is the module name

print(f"Current __name__: {__name__}")

# Common pattern in modules:
if __name__ == "__main__":
    # This code only runs when file is executed directly
    # Not when imported as a module
    print("This file is being run directly!")


# ============================================================================
# 6. PACKAGES (Directories of Modules)
# ============================================================================

"""
Package structure:

my_package/
    __init__.py          # Makes it a package
    module1.py
    module2.py
    subpackage/
        __init__.py
        module3.py

Usage:
    import my_package.module1
    from my_package import module2
    from my_package.subpackage import module3
"""


# ============================================================================
# 7. INSTALLING THIRD-PARTY PACKAGES
# ============================================================================

"""
Using pip (Python package manager):

# Install a package
pip install requests

# Install specific version
pip install requests==2.28.0

# Upgrade a package
pip install --upgrade requests

# Uninstall a package
pip uninstall requests

# List installed packages
pip list

# Save dependencies to file
pip freeze > requirements.txt

# Install from requirements file
pip install -r requirements.txt
"""


# ============================================================================
# 8. USEFUL THIRD-PARTY PACKAGES
# ============================================================================

"""
Popular packages by category:

Data Analysis:
- pandas: Data manipulation and analysis
- numpy: Numerical computing
- matplotlib: Data visualization
- seaborn: Statistical visualization

Web Development:
- flask: Lightweight web framework
- django: Full-featured web framework
- requests: HTTP library
- fastapi: Modern API framework

Machine Learning:
- scikit-learn: ML algorithms
- tensorflow: Deep learning
- pytorch: Deep learning
- keras: High-level neural networks

Automation:
- selenium: Web browser automation
- beautifulsoup4: Web scraping
- schedule: Job scheduling
- python-dotenv: Environment variables

Utilities:
- python-dateutil: Date/time utilities
- pillow: Image processing
- openpyxl: Excel files
- pyyaml: YAML parser
"""


# ============================================================================
# 9. VIRTUAL ENVIRONMENTS
# ============================================================================

"""
Virtual environments isolate project dependencies

Create virtual environment:
    python -m venv myenv

Activate:
    # Windows
    myenv\\Scripts\\activate

    # Mac/Linux
    source myenv/bin/activate

Deactivate:
    deactivate

Why use virtual environments?
- Isolate project dependencies
- Avoid version conflicts
- Easy to recreate environment
- Clean project structure
"""


# ============================================================================
# EXERCISES
# ============================================================================

print("\n" + "="*50)
print("EXERCISES")
print("="*50)

# Exercise 1: Use random module to simulate dice roll
import random

def roll_dice():
    """Simulate rolling two dice"""
    die1 = random.randint(1, 6)
    die2 = random.randint(1, 6)
    return die1, die2

d1, d2 = roll_dice()
print(f"✅ Exercise 1: Rolled {d1} and {d2}, total: {d1 + d2}")


# Exercise 2: Use datetime to calculate age
from datetime import datetime

def calculate_age(birth_year):
    """Calculate age from birth year"""
    current_year = datetime.now().year
    return current_year - birth_year

age = calculate_age(1998)
print(f"✅ Exercise 2: Age = {age} years")


# Exercise 3: Use collections.Counter to find most common word
from collections import Counter

text = "python is great python is powerful python is easy"
words = text.split()
word_counts = Counter(words)
most_common = word_counts.most_common(1)[0]
print(f"✅ Exercise 3: Most common word: '{most_common[0]}' ({most_common[1]} times)")


# Exercise 4: Use os module to list Python files
import os

def list_python_files(directory='.'):
    """List all .py files in directory"""
    python_files = [f for f in os.listdir(directory) if f.endswith('.py')]
    return python_files

py_files = list_python_files('.')
print(f"✅ Exercise 4: Found {len(py_files)} Python files")


# Exercise 5: Use math module for calculations
import math

def circle_stats(radius):
    """Calculate circle area and circumference"""
    area = math.pi * radius ** 2
    circumference = 2 * math.pi * radius
    return area, circumference

area, circ = circle_stats(5)
print(f"✅ Exercise 5: Circle (r=5) - Area: {area:.2f}, Circumference: {circ:.2f}")


# Exercise 6: Create a simple utility module (conceptual)
print("\n📝 Exercise 6: Create your own module")
print("Create a file 'calculator.py' with these functions:")
print("""
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

if __name__ == "__main__":
    print("Calculator module")
    print(f"5 + 3 = {add(5, 3)}")
""")
print("\nThen import it: import calculator")


print("\n✅ Lesson 11 Complete! You understand modules and packages!")
print("\n🎉 INTERMEDIATE PYTHON COMPLETE!")
print("Next: OOP (Object-Oriented Programming)")

