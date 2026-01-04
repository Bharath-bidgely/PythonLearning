"""
Lesson 19: Async/Await (Asyncio)
=================================
Learn asynchronous programming for efficient I/O-bound operations.

ASYNC vs THREADING vs MULTIPROCESSING:
- Async: Single-threaded concurrency (cooperative multitasking)
- Threading: Multi-threaded concurrency (preemptive multitasking)
- Multiprocessing: True parallelism (multiple processes)
"""

import asyncio
import time

# ============================================================================
# 1. BASIC ASYNC FUNCTION
# ============================================================================

async def say_hello():
    """Async function (coroutine)"""
    print("Hello")
    await asyncio.sleep(1)  # Non-blocking sleep
    print("World")


# Run async function
print("Running async function:")
asyncio.run(say_hello())


# ============================================================================
# 2. MULTIPLE ASYNC TASKS
# ============================================================================

async def task1():
    print("Task 1 starting...")
    await asyncio.sleep(2)
    print("Task 1 complete!")
    return "Result 1"


async def task2():
    print("Task 2 starting...")
    await asyncio.sleep(1)
    print("Task 2 complete!")
    return "Result 2"


async def main():
    """Run multiple tasks concurrently"""
    # Sequential (slow)
    print("\nSequential execution:")
    start = time.time()
    await task1()
    await task2()
    print(f"Time: {time.time() - start:.2f}s")
    
    # Concurrent (fast!)
    print("\nConcurrent execution:")
    start = time.time()
    results = await asyncio.gather(task1(), task2())
    print(f"Results: {results}")
    print(f"Time: {time.time() - start:.2f}s")


asyncio.run(main())


# ============================================================================
# 3. ASYNC WITH REAL I/O (SIMULATED)
# ============================================================================

async def fetch_data(url, delay):
    """Simulate fetching data from URL"""
    print(f"Fetching {url}...")
    await asyncio.sleep(delay)  # Simulate network delay
    return f"Data from {url}"


async def fetch_all():
    """Fetch multiple URLs concurrently"""
    urls = [
        ("https://api.example.com/users", 1),
        ("https://api.example.com/posts", 2),
        ("https://api.example.com/comments", 1.5)
    ]
    
    tasks = [fetch_data(url, delay) for url, delay in urls]
    results = await asyncio.gather(*tasks)
    
    for result in results:
        print(result)


print("\nFetching multiple URLs:")
start = time.time()
asyncio.run(fetch_all())
print(f"Total time: {time.time() - start:.2f}s")


# ============================================================================
# 4. ASYNC CONTEXT MANAGERS
# ============================================================================

class AsyncDatabase:
    """Async context manager"""
    
    async def __aenter__(self):
        print("Connecting to database...")
        await asyncio.sleep(0.5)
        print("Connected!")
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        print("Closing database connection...")
        await asyncio.sleep(0.5)
        print("Closed!")
    
    async def query(self, sql):
        print(f"Executing: {sql}")
        await asyncio.sleep(0.5)
        return "Query result"


async def use_database():
    async with AsyncDatabase() as db:
        result = await db.query("SELECT * FROM users")
        print(result)


asyncio.run(use_database())


# ============================================================================
# 5. ASYNC GENERATORS
# ============================================================================

async def async_range(n):
    """Async generator"""
    for i in range(n):
        await asyncio.sleep(0.1)
        yield i


async def consume_async_generator():
    async for num in async_range(5):
        print(f"Got: {num}")


asyncio.run(consume_async_generator())


# ============================================================================
# 6. TASK CREATION AND MANAGEMENT
# ============================================================================

async def background_task(name, delay):
    """Background task"""
    print(f"{name} starting...")
    await asyncio.sleep(delay)
    print(f"{name} complete!")
    return f"{name} result"


async def task_management():
    # Create tasks
    task1 = asyncio.create_task(background_task("Task-1", 2))
    task2 = asyncio.create_task(background_task("Task-2", 1))
    
    # Do other work while tasks run
    print("Doing other work...")
    await asyncio.sleep(0.5)
    
    # Wait for tasks
    result1 = await task1
    result2 = await task2
    
    print(f"Results: {result1}, {result2}")


asyncio.run(task_management())


# ============================================================================
# 7. TIMEOUTS AND CANCELLATION
# ============================================================================

async def slow_operation():
    """Operation that might take too long"""
    print("Starting slow operation...")
    await asyncio.sleep(5)
    return "Done!"


async def with_timeout():
    try:
        # Set timeout of 2 seconds
        result = await asyncio.wait_for(slow_operation(), timeout=2.0)
        print(result)
    except asyncio.TimeoutError:
        print("Operation timed out!")


asyncio.run(with_timeout())


# ============================================================================
# 8. ERROR HANDLING IN ASYNC
# ============================================================================

async def failing_task():
    """Task that raises an error"""
    await asyncio.sleep(1)
    raise ValueError("Something went wrong!")


async def error_handling():
    try:
        await failing_task()
    except ValueError as e:
        print(f"Caught error: {e}")


asyncio.run(error_handling())


# ============================================================================
# 9. ASYNC VS THREADING VS MULTIPROCESSING
# ============================================================================

"""
COMPARISON:

ASYNC (asyncio):
✅ Single-threaded, event loop
✅ Best for I/O-bound tasks with MANY concurrent operations
✅ Low overhead, very efficient
✅ Cooperative multitasking (explicit await points)
❌ Requires async/await syntax
❌ Not for CPU-bound tasks

THREADING:
✅ Multi-threaded, OS-managed
✅ Good for I/O-bound tasks with FEW concurrent operations
✅ Works with existing synchronous code
❌ Higher overhead than async
❌ GIL limits CPU-bound performance
❌ Race conditions possible

MULTIPROCESSING:
✅ True parallelism (multiple processes)
✅ Best for CPU-bound tasks
✅ Bypasses GIL
❌ High overhead (process creation)
❌ Complex data sharing
❌ Not for I/O-bound tasks
"""


# ============================================================================
# EXERCISES
# ============================================================================

print("\n" + "="*50)
print("EXERCISES")
print("="*50)

# Exercise 1: Concurrent API calls
async def call_api(api_name, delay):
    """Simulate API call"""
    print(f"Calling {api_name}...")
    await asyncio.sleep(delay)
    return f"{api_name} response"


async def exercise1():
    """Call multiple APIs concurrently"""
    apis = [
        ("UserAPI", 1),
        ("ProductAPI", 1.5),
        ("OrderAPI", 0.5)
    ]

    tasks = [call_api(name, delay) for name, delay in apis]
    results = await asyncio.gather(*tasks)

    print("✅ Exercise 1: API responses:")
    for result in results:
        print(f"  {result}")


asyncio.run(exercise1())


# Exercise 2: Async retry mechanism
async def unreliable_operation(attempt_num):
    """Operation that fails sometimes"""
    await asyncio.sleep(0.5)
    if attempt_num < 2:
        raise Exception("Operation failed")
    return "Success!"


async def retry_async(func, max_retries=3):
    """Retry async function"""
    for attempt in range(max_retries):
        try:
            result = await func(attempt)
            print(f"✅ Exercise 2: {result} (attempt {attempt + 1})")
            return result
        except Exception as e:
            print(f"Attempt {attempt + 1} failed: {e}")
            if attempt == max_retries - 1:
                raise
            await asyncio.sleep(1)


asyncio.run(retry_async(unreliable_operation))


# Exercise 3: Async producer-consumer
async def producer(queue, items):
    """Produce items asynchronously"""
    for item in items:
        print(f"Producing {item}")
        await queue.put(item)
        await asyncio.sleep(0.1)
    await queue.put(None)  # Signal completion


async def consumer(queue, name):
    """Consume items asynchronously"""
    while True:
        item = await queue.get()
        if item is None:
            break
        print(f"{name} consuming {item}")
        await asyncio.sleep(0.2)


async def exercise3():
    """Async producer-consumer pattern"""
    queue = asyncio.Queue()

    await asyncio.gather(
        producer(queue, range(5)),
        consumer(queue, "Consumer-1")
    )

    print("✅ Exercise 3: Producer-consumer complete")


asyncio.run(exercise3())


# ============================================================================
# KEY TAKEAWAYS
# ============================================================================

print("\n" + "="*50)
print("KEY TAKEAWAYS")
print("="*50)
print("""
1. WHEN TO USE ASYNC:
   ✅ Many concurrent I/O operations (web scraping, API calls)
   ✅ Network programming, web servers
   ✅ Database queries with many connections
   ❌ CPU-bound tasks (use multiprocessing)
   ❌ Simple scripts (overhead not worth it)

2. KEY CONCEPTS:
   - async def: Define coroutine
   - await: Suspend execution, allow other tasks to run
   - asyncio.gather(): Run multiple coroutines concurrently
   - asyncio.create_task(): Schedule coroutine as task
   - asyncio.run(): Run main coroutine

3. BEST PRACTICES:
   - Use asyncio.gather() for concurrent execution
   - Handle timeouts with asyncio.wait_for()
   - Use async context managers for resources
   - Always await async functions
   - Don't mix blocking and async code

4. COMMON PATTERNS:
   - Concurrent API calls
   - Async producer-consumer
   - Retry with exponential backoff
   - Rate limiting
   - Connection pooling

5. DEBUGGING:
   - Use asyncio.run(debug=True) for debugging
   - Check for blocking operations
   - Use asyncio.create_task() to track tasks
   - Handle exceptions properly
""")

print("\n✅ Lesson 19 Complete! You understand async/await!")
print("Next: Lesson 20 - Testing (unittest, pytest)")

