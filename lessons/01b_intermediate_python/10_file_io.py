"""
Lesson 10: File I/O (Input/Output)
===================================
Learn how to read from and write to files in Python.
"""

import os
import json
import csv

# ============================================================================
# 1. WRITING TO FILES
# ============================================================================

# Write mode ('w') - Creates new file or overwrites existing
with open('sample.txt', 'w') as f:
    f.write("Hello, World!\n")
    f.write("This is line 2\n")
    f.write("This is line 3\n")

print("✅ File 'sample.txt' created!")


# Append mode ('a') - Adds to end of file
with open('sample.txt', 'a') as f:
    f.write("This line was appended\n")

print("✅ Content appended to 'sample.txt'!")


# ============================================================================
# 2. READING FROM FILES
# ============================================================================

# Read entire file
with open('sample.txt', 'r') as f:
    content = f.read()
    print("File content:")
    print(content)


# Read line by line
with open('sample.txt', 'r') as f:
    for line in f:
        print(f"Line: {line.strip()}")  # strip() removes newline


# Read all lines into a list
with open('sample.txt', 'r') as f:
    lines = f.readlines()
    print(f"Total lines: {len(lines)}")


# ============================================================================
# 3. FILE MODES
# ============================================================================

"""
File Modes:
'r'  - Read (default) - File must exist
'w'  - Write - Creates new or overwrites
'a'  - Append - Adds to end
'x'  - Exclusive create - Fails if file exists
'r+' - Read and write
'b'  - Binary mode (e.g., 'rb', 'wb')
't'  - Text mode (default)
"""


# ============================================================================
# 4. CONTEXT MANAGER (with statement)
# ============================================================================

# ❌ Without context manager (manual close)
f = open('sample.txt', 'r')
content = f.read()
f.close()  # Must remember to close!

# ✅ With context manager (auto-close)
with open('sample.txt', 'r') as f:
    content = f.read()
    # File automatically closed when exiting 'with' block


# ============================================================================
# 5. CHECKING IF FILE EXISTS
# ============================================================================

if os.path.exists('sample.txt'):
    print("✅ File exists!")
else:
    print("❌ File not found!")


# Check if it's a file or directory
if os.path.isfile('sample.txt'):
    print("It's a file")

if os.path.isdir('lessons'):
    print("It's a directory")


# ============================================================================
# 6. WORKING WITH JSON FILES
# ============================================================================

# Write JSON
data = {
    "name": "Bharath",
    "age": 25,
    "city": "Bangalore",
    "skills": ["Python", "Data Analysis", "ML"]
}

with open('data.json', 'w') as f:
    json.dump(data, f, indent=4)  # indent=4 for pretty formatting

print("✅ JSON file created!")


# Read JSON
with open('data.json', 'r') as f:
    loaded_data = json.load(f)
    print(f"Loaded data: {loaded_data}")
    print(f"Name: {loaded_data['name']}")


# ============================================================================
# 7. WORKING WITH CSV FILES
# ============================================================================

# Write CSV
students = [
    ["Name", "Age", "Grade"],
    ["Alice", 20, "A"],
    ["Bob", 22, "B"],
    ["Charlie", 21, "A"]
]

with open('students.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerows(students)

print("✅ CSV file created!")


# Read CSV
with open('students.csv', 'r') as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)


# Read CSV as dictionary
with open('students.csv', 'r') as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(f"{row['Name']} is {row['Age']} years old, grade: {row['Grade']}")


# ============================================================================
# 8. FILE OPERATIONS
# ============================================================================

# Get file size
file_size = os.path.getsize('sample.txt')
print(f"File size: {file_size} bytes")

# Rename file
# os.rename('old_name.txt', 'new_name.txt')

# Delete file
# os.remove('file_to_delete.txt')

# Create directory
if not os.path.exists('temp_folder'):
    os.mkdir('temp_folder')
    print("✅ Directory created!")

# List files in directory
files = os.listdir('.')
print(f"Files in current directory: {files[:5]}")  # Show first 5


# ============================================================================
# 9. WORKING WITH PATHS
# ============================================================================

from pathlib import Path

# Create Path object
file_path = Path('sample.txt')

# Check if exists
if file_path.exists():
    print(f"✅ {file_path} exists")

# Get file info
print(f"File name: {file_path.name}")
print(f"File extension: {file_path.suffix}")
print(f"Parent directory: {file_path.parent}")

# Read file using Path
content = file_path.read_text()
print(f"Content length: {len(content)} characters")

# Write file using Path
new_file = Path('new_file.txt')
new_file.write_text("Hello from Path!")


# ============================================================================
# 10. ERROR HANDLING WITH FILES
# ============================================================================

def safe_read_file(filename):
    """Safely read file with error handling"""
    try:
        with open(filename, 'r') as f:
            return f.read()
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found!")
        return None
    except PermissionError:
        print(f"Error: No permission to read '{filename}'!")
        return None
    except Exception as e:
        print(f"Error reading file: {e}")
        return None

content = safe_read_file('sample.txt')
if content:
    print(f"Read {len(content)} characters")


# ============================================================================
# EXERCISES
# ============================================================================

print("\n" + "="*50)
print("EXERCISES")
print("="*50)

# Exercise 1: Write a list of numbers to a file
numbers = [1, 2, 3, 4, 5]
with open('numbers.txt', 'w') as f:
    for num in numbers:
        f.write(f"{num}\n")
print("✅ Exercise 1: numbers.txt created")


# Exercise 2: Read numbers from file and calculate sum
with open('numbers.txt', 'r') as f:
    total = sum(int(line.strip()) for line in f)
    print(f"✅ Exercise 2: Sum of numbers = {total}")


# Exercise 3: Create a simple log file
def log_message(message):
    """Append message to log file with timestamp"""
    from datetime import datetime
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open('app.log', 'a') as f:
        f.write(f"[{timestamp}] {message}\n")

log_message("Application started")
log_message("User logged in")
log_message("Data processed successfully")
print("✅ Exercise 3: Log file created")


# Exercise 4: Save and load user data as JSON
user_data = {
    "username": "bharath",
    "email": "bharath@bidgely.com",
    "preferences": {
        "theme": "dark",
        "notifications": True
    }
}

# Save
with open('user_config.json', 'w') as f:
    json.dump(user_data, f, indent=2)

# Load
with open('user_config.json', 'r') as f:
    loaded_user = json.load(f)
    print(f"✅ Exercise 4: Loaded user: {loaded_user['username']}")


# Exercise 5: Count lines, words, and characters in a file
def file_stats(filename):
    """Get statistics about a text file"""
    try:
        with open(filename, 'r') as f:
            content = f.read()
            lines = content.split('\n')
            words = content.split()
            chars = len(content)

            print(f"File: {filename}")
            print(f"  Lines: {len(lines)}")
            print(f"  Words: {len(words)}")
            print(f"  Characters: {chars}")
    except FileNotFoundError:
        print(f"File '{filename}' not found!")

file_stats('sample.txt')
print("✅ Exercise 5: File statistics calculated")


print("\n✅ Lesson 10 Complete! You can now work with files!")
print("Next: Lesson 11 - Modules & Packages")

# Cleanup: Remove created files (optional)
os.remove('sample.txt')
os.remove('data.json')
os.remove('students.csv')
os.remove('numbers.txt')
os.remove('app.log')
os.remove('user_config.json')
os.remove('new_file.txt')

