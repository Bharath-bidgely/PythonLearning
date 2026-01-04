"""
Lesson 17: Generators & Iterators
==================================
Learn how to create memory-efficient iterators using generators.
"""

# ============================================================================
# 1. ITERATORS vs LISTS
# ============================================================================

# List - stores all values in memory
numbers_list = [x ** 2 for x in range(1000000)]  # Uses lots of memory!

# Generator - computes values on-demand
numbers_gen = (x ** 2 for x in range(1000000))   # Uses minimal memory!

print(f"List type: {type(numbers_list)}")
print(f"Generator type: {type(numbers_gen)}")


# ============================================================================
# 2. GENERATOR FUNCTIONS (using yield)
# ============================================================================

def count_up_to(n):
    """Generator function using yield"""
    count = 1
    while count <= n:
        yield count  # Pause here and return value
        count += 1


# Create generator
counter = count_up_to(5)

# Iterate through values
for num in counter:
    print(num)


# ============================================================================
# 3. GENERATOR vs REGULAR FUNCTION
# ============================================================================

# Regular function - returns all at once
def get_squares_list(n):
    result = []
    for i in range(n):
        result.append(i ** 2)
    return result


# Generator function - yields one at a time
def get_squares_gen(n):
    for i in range(n):
        yield i ** 2


# Compare
squares_list = get_squares_list(5)
squares_gen = get_squares_gen(5)

print(f"List: {squares_list}")
print(f"Generator: {squares_gen}")
print(f"Generator values: {list(squares_gen)}")


# ============================================================================
# 4. FIBONACCI GENERATOR
# ============================================================================

def fibonacci(n):
    """Generate first n Fibonacci numbers"""
    a, b = 0, 1
    count = 0
    while count < n:
        yield a
        a, b = b, a + b
        count += 1


print("Fibonacci numbers:")
for num in fibonacci(10):
    print(num, end=" ")
print()


# ============================================================================
# 5. INFINITE GENERATORS
# ============================================================================

def infinite_sequence():
    """Generate infinite sequence"""
    num = 0
    while True:
        yield num
        num += 1


# Use with caution! Need to break manually
gen = infinite_sequence()
for i in range(5):
    print(next(gen), end=" ")
print()


# ============================================================================
# 6. GENERATOR EXPRESSIONS
# ============================================================================

# List comprehension
squares_list = [x ** 2 for x in range(10)]

# Generator expression (use parentheses)
squares_gen = (x ** 2 for x in range(10))

print(f"Sum using generator: {sum(squares_gen)}")


# ============================================================================
# 7. FILE READING WITH GENERATORS (MEMORY EFFICIENT!)
# ============================================================================

def read_large_file(file_path):
    """Read file line by line (memory efficient)"""
    with open(file_path, 'r') as file:
        for line in file:
            yield line.strip()


# Create sample file
with open('sample.txt', 'w') as f:
    for i in range(5):
        f.write(f"Line {i+1}\n")

# Read using generator
print("\nReading file:")
for line in read_large_file('sample.txt'):
    print(line)


# ============================================================================
# 8. GENERATOR PIPELINE (CHAINING)
# ============================================================================

def read_numbers(file_path):
    """Read numbers from file"""
    with open(file_path, 'r') as f:
        for line in f:
            yield int(line.strip())


def square_numbers(numbers):
    """Square each number"""
    for num in numbers:
        yield num ** 2


def filter_even(numbers):
    """Filter even numbers"""
    for num in numbers:
        if num % 2 == 0:
            yield num


# Create sample file with numbers
with open('numbers.txt', 'w') as f:
    for i in range(1, 11):
        f.write(f"{i}\n")

# Chain generators
pipeline = filter_even(square_numbers(read_numbers('numbers.txt')))
print("\nPipeline result (even squares):")
print(list(pipeline))


# ============================================================================
# 9. send() METHOD - TWO-WAY COMMUNICATION
# ============================================================================

def echo_generator():
    """Generator that receives values"""
    while True:
        received = yield
        print(f"Received: {received}")


gen = echo_generator()
next(gen)  # Prime the generator
gen.send("Hello")
gen.send("World")


# ============================================================================
# 10. CUSTOM ITERATOR CLASS
# ============================================================================

class Countdown:
    """Custom iterator"""
    def __init__(self, start):
        self.current = start
    
    def __iter__(self):
        return self
    
    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        self.current -= 1
        return self.current + 1


print("\nCountdown:")
for num in Countdown(5):
    print(num, end=" ")
print()


# ============================================================================
# 11. itertools MODULE (POWERFUL GENERATORS!)
# ============================================================================

from itertools import count, cycle, repeat, chain, islice, combinations, permutations

# Infinite iterators
print("\nitertools examples:")
print("count(10, 2):", list(islice(count(10, 2), 5)))  # 10, 12, 14, 16, 18

# cycle - repeat sequence infinitely
colors = cycle(['red', 'green', 'blue'])
print("cycle:", [next(colors) for _ in range(6)])

# repeat - repeat value
print("repeat:", list(repeat('A', 3)))

# chain - combine iterables
print("chain:", list(chain([1, 2], [3, 4], [5, 6])))

# combinations and permutations
print("combinations:", list(combinations([1, 2, 3], 2)))
print("permutations:", list(permutations([1, 2, 3], 2)))


# ============================================================================
# EXERCISES
# ============================================================================

print("\n" + "="*50)
print("EXERCISES")
print("="*50)

# Exercise 1: Create a range generator
def my_range(start, stop, step=1):
    """Custom range generator"""
    current = start
    while current < stop:
        yield current
        current += step


print("✅ Exercise 1: Custom range")
print(list(my_range(0, 10, 2)))


# Exercise 2: Prime number generator
def primes(n):
    """Generate first n prime numbers"""
    def is_prime(num):
        if num < 2:
            return False
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                return False
        return True

    count = 0
    num = 2
    while count < n:
        if is_prime(num):
            yield num
            count += 1
        num += 1


print("✅ Exercise 2: First 10 primes")
print(list(primes(10)))


# Exercise 3: Batch generator
def batch(iterable, batch_size):
    """Split iterable into batches"""
    batch = []
    for item in iterable:
        batch.append(item)
        if len(batch) == batch_size:
            yield batch
            batch = []
    if batch:  # Yield remaining items
        yield batch


print("✅ Exercise 3: Batching")
data = range(10)
for batch_items in batch(data, 3):
    print(batch_items)


# Exercise 4: Moving average generator
def moving_average(numbers, window_size):
    """Calculate moving average"""
    window = []
    for num in numbers:
        window.append(num)
        if len(window) > window_size:
            window.pop(0)
        if len(window) == window_size:
            yield sum(window) / window_size


print("✅ Exercise 4: Moving average")
data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(list(moving_average(data, 3)))


print("\n✅ Lesson 17 Complete! You understand generators!")
print("Next: Lesson 18 - Multithreading")

