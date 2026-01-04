"""
Lesson 18: Multithreading & Multiprocessing
============================================
Learn concurrent and parallel programming in Python.

IMPORTANT CONCEPTS:
- Threading: Concurrent execution (good for I/O-bound tasks)
- Multiprocessing: Parallel execution (good for CPU-bound tasks)
- GIL (Global Interpreter Lock): Python limitation for threading
"""

import threading
import multiprocessing
import time
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor

# ============================================================================
# 1. BASIC THREADING
# ============================================================================

def print_numbers():
    """Simple function to run in thread"""
    for i in range(5):
        print(f"Number: {i}")
        time.sleep(0.5)


def print_letters():
    """Another function to run in thread"""
    for letter in ['A', 'B', 'C', 'D', 'E']:
        print(f"Letter: {letter}")
        time.sleep(0.5)


# Sequential execution (slow)
print("Sequential execution:")
start = time.time()
print_numbers()
print_letters()
print(f"Time: {time.time() - start:.2f}s\n")


# Concurrent execution with threads (faster)
print("Concurrent execution:")
start = time.time()

thread1 = threading.Thread(target=print_numbers)
thread2 = threading.Thread(target=print_letters)

thread1.start()
thread2.start()

thread1.join()  # Wait for thread1 to complete
thread2.join()  # Wait for thread2 to complete

print(f"Time: {time.time() - start:.2f}s\n")


# ============================================================================
# 2. THREAD WITH ARGUMENTS
# ============================================================================

def worker(name, delay):
    """Worker function with arguments"""
    print(f"{name} starting...")
    time.sleep(delay)
    print(f"{name} finished!")


threads = []
for i in range(3):
    t = threading.Thread(target=worker, args=(f"Worker-{i}", i))
    threads.append(t)
    t.start()

for t in threads:
    t.join()


# ============================================================================
# 3. THREAD SAFETY - THE PROBLEM
# ============================================================================

# ❌ NOT thread-safe
counter = 0

def increment_unsafe():
    global counter
    for _ in range(100000):
        counter += 1  # Race condition!


threads = [threading.Thread(target=increment_unsafe) for _ in range(5)]
for t in threads:
    t.start()
for t in threads:
    t.join()

print(f"Unsafe counter (should be 500000): {counter}")  # Often wrong!


# ============================================================================
# 4. THREAD SAFETY - THE SOLUTION (LOCKS)
# ============================================================================

# ✅ Thread-safe with Lock
counter_safe = 0
lock = threading.Lock()

def increment_safe():
    global counter_safe
    for _ in range(100000):
        with lock:  # Acquire lock
            counter_safe += 1  # Critical section
        # Lock automatically released


threads = [threading.Thread(target=increment_safe) for _ in range(5)]
for t in threads:
    t.start()
for t in threads:
    t.join()

print(f"Safe counter (should be 500000): {counter_safe}")  # Always correct!


# ============================================================================
# 5. THREAD POOL EXECUTOR (EASIER!)
# ============================================================================

def download_file(file_id):
    """Simulate file download"""
    print(f"Downloading file {file_id}...")
    time.sleep(1)  # Simulate I/O operation
    return f"File {file_id} downloaded"


# Using ThreadPoolExecutor
print("\nUsing ThreadPoolExecutor:")
start = time.time()

with ThreadPoolExecutor(max_workers=3) as executor:
    file_ids = range(1, 6)
    results = executor.map(download_file, file_ids)
    
    for result in results:
        print(result)

print(f"Time: {time.time() - start:.2f}s")


# ============================================================================
# 6. MULTIPROCESSING (TRUE PARALLELISM!)
# ============================================================================

def cpu_intensive_task(n):
    """CPU-bound task"""
    total = 0
    for i in range(n):
        total += i ** 2
    return total


# Sequential (slow for CPU-bound)
print("\nSequential CPU-bound:")
start = time.time()
results = [cpu_intensive_task(1000000) for _ in range(4)]
print(f"Time: {time.time() - start:.2f}s")


# Parallel with multiprocessing (faster!)
print("\nParallel CPU-bound:")
start = time.time()

with ProcessPoolExecutor(max_workers=4) as executor:
    results = list(executor.map(cpu_intensive_task, [1000000] * 4))

print(f"Time: {time.time() - start:.2f}s")


# ============================================================================
# 7. WHEN TO USE WHAT?
# ============================================================================

"""
THREADING (concurrent, not parallel):
✅ I/O-bound tasks (file operations, network requests, database queries)
✅ Tasks that wait a lot (API calls, web scraping)
❌ CPU-bound tasks (limited by GIL)

MULTIPROCESSING (true parallelism):
✅ CPU-bound tasks (calculations, data processing, image processing)
✅ Tasks that need true parallelism
❌ I/O-bound tasks (overhead not worth it)
❌ Sharing data between processes (complex)

ASYNCIO (covered in next lesson):
✅ I/O-bound tasks with many concurrent operations
✅ Network programming, web servers
"""


# ============================================================================
# 8. THREAD-SAFE QUEUE
# ============================================================================

from queue import Queue

def producer(queue, items):
    """Produce items and put in queue"""
    for item in items:
        print(f"Producing {item}")
        queue.put(item)
        time.sleep(0.1)
    queue.put(None)  # Signal completion


def consumer(queue, name):
    """Consume items from queue"""
    while True:
        item = queue.get()
        if item is None:
            break
        print(f"{name} consuming {item}")
        time.sleep(0.2)
        queue.task_done()


# Producer-Consumer pattern
q = Queue()

producer_thread = threading.Thread(target=producer, args=(q, range(5)))
consumer_thread1 = threading.Thread(target=consumer, args=(q, "Consumer-1"))
consumer_thread2 = threading.Thread(target=consumer, args=(q, "Consumer-2"))

producer_thread.start()
consumer_thread1.start()
consumer_thread2.start()

producer_thread.join()
q.put(None)  # Signal for second consumer
consumer_thread1.join()
consumer_thread2.join()


# ============================================================================
# 9. DAEMON THREADS
# ============================================================================

def background_task():
    """Background task that runs forever"""
    while True:
        print("Background task running...")
        time.sleep(2)


# Daemon thread - exits when main program exits
daemon = threading.Thread(target=background_task, daemon=True)
daemon.start()

print("Main program running...")
time.sleep(5)
print("Main program exiting (daemon will stop automatically)")


# ============================================================================
# 10. REAL-WORLD EXAMPLE: WEB SCRAPER
# ============================================================================

def fetch_url(url):
    """Simulate fetching URL"""
    print(f"Fetching {url}...")
    time.sleep(1)  # Simulate network delay
    return f"Content from {url}"


urls = [
    "https://example.com/page1",
    "https://example.com/page2",
    "https://example.com/page3",
    "https://example.com/page4",
    "https://example.com/page5"
]

print("\nWeb scraping with threads:")
start = time.time()

with ThreadPoolExecutor(max_workers=3) as executor:
    results = executor.map(fetch_url, urls)
    for result in results:
        print(result)

print(f"Time: {time.time() - start:.2f}s")


# ============================================================================
# EXERCISES
# ============================================================================

print("\n" + "="*50)
print("EXERCISES")
print("="*50)

# Exercise 1: Parallel file processing
def process_file(filename):
    """Simulate file processing"""
    print(f"Processing {filename}...")
    time.sleep(0.5)
    return f"{filename} processed"


files = [f"file{i}.txt" for i in range(5)]

print("✅ Exercise 1: Parallel file processing")
with ThreadPoolExecutor(max_workers=3) as executor:
    results = executor.map(process_file, files)
    for result in results:
        print(result)


# Exercise 2: Thread-safe counter class
class ThreadSafeCounter:
    def __init__(self):
        self._value = 0
        self._lock = threading.Lock()

    def increment(self):
        with self._lock:
            self._value += 1

    def get_value(self):
        with self._lock:
            return self._value


counter = ThreadSafeCounter()

def increment_counter():
    for _ in range(10000):
        counter.increment()


threads = [threading.Thread(target=increment_counter) for _ in range(5)]
for t in threads:
    t.start()
for t in threads:
    t.join()

print(f"✅ Exercise 2: Thread-safe counter: {counter.get_value()}")


# Exercise 3: Parallel data processing
def process_data(data):
    """CPU-intensive data processing"""
    return sum(x ** 2 for x in data)


datasets = [range(100000) for _ in range(4)]

print("✅ Exercise 3: Parallel data processing")
start = time.time()

with ProcessPoolExecutor(max_workers=4) as executor:
    results = list(executor.map(process_data, datasets))
    print(f"Results: {results}")

print(f"Time: {time.time() - start:.2f}s")


# ============================================================================
# KEY TAKEAWAYS
# ============================================================================

print("\n" + "="*50)
print("KEY TAKEAWAYS")
print("="*50)
print("""
1. THREADING vs MULTIPROCESSING:
   - Threading: I/O-bound tasks (network, files)
   - Multiprocessing: CPU-bound tasks (calculations)

2. THREAD SAFETY:
   - Always use locks for shared mutable state
   - Use thread-safe data structures (Queue)
   - Avoid race conditions

3. GIL (Global Interpreter Lock):
   - Python threads can't run in parallel for CPU tasks
   - Use multiprocessing for true parallelism

4. BEST PRACTICES:
   - Use ThreadPoolExecutor/ProcessPoolExecutor
   - Avoid manual thread management when possible
   - Use context managers (with statement)
   - Consider asyncio for I/O-bound tasks (next lesson)

5. COMMON PATTERNS:
   - Producer-Consumer (Queue)
   - Thread Pool (ThreadPoolExecutor)
   - Process Pool (ProcessPoolExecutor)
   - Daemon threads for background tasks
""")

print("\n✅ Lesson 18 Complete! You understand multithreading!")
print("Next: Lesson 19 - Async/Await (Asyncio)")

