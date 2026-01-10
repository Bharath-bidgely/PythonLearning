"""
Lesson 21: NumPy Basics
========================
Learn NumPy - the foundation of data analysis in Python!

NumPy (Numerical Python) is the fundamental package for scientific computing.
It provides powerful N-dimensional array objects and tools for working with them.

WHY NUMPY?
- 50x faster than Python lists for numerical operations
- Memory efficient
- Vectorized operations (no loops needed!)
- Foundation for Pandas, Matplotlib, scikit-learn, etc.
"""

import numpy as np

# ============================================================================
# 1. CREATING ARRAYS
# ============================================================================

print("="*60)
print("1. CREATING ARRAYS")
print("="*60)

# From Python list
arr1 = np.array([1, 2, 3, 4, 5])
print(f"1D Array: {arr1}")
print(f"Type: {type(arr1)}")
print(f"Data type: {arr1.dtype}")

# 2D Array (Matrix)
arr2 = np.array([[1, 2, 3], [4, 5, 6]])
print(f"\n2D Array:\n{arr2}")
print(f"Shape: {arr2.shape}")  # (rows, columns)
print(f"Dimensions: {arr2.ndim}")
print(f"Size (total elements): {arr2.size}")

# 3D Array
arr3 = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])
print(f"\n3D Array:\n{arr3}")
print(f"Shape: {arr3.shape}")  # (depth, rows, columns)


# ============================================================================
# 2. ARRAY CREATION FUNCTIONS
# ============================================================================

print("\n" + "="*60)
print("2. ARRAY CREATION FUNCTIONS")
print("="*60)

# Zeros
zeros = np.zeros((3, 4))  # 3 rows, 4 columns
print(f"Zeros:\n{zeros}")

# Ones
ones = np.ones((2, 3))
print(f"\nOnes:\n{ones}")

# Full (filled with specific value)
fives = np.full((2, 2), 5)
print(f"\nFives:\n{fives}")

# Range (like Python's range)
range_arr = np.arange(0, 10, 2)  # start, stop, step
print(f"\nRange (0 to 10, step 2): {range_arr}")

# Linspace (evenly spaced values)
linspace_arr = np.linspace(0, 1, 5)  # 5 values from 0 to 1
print(f"Linspace (5 values from 0 to 1): {linspace_arr}")

# Identity matrix
identity = np.eye(3)  # 3x3 identity matrix
print(f"\nIdentity Matrix:\n{identity}")

# Random arrays
random_arr = np.random.rand(3, 3)  # Uniform [0, 1)
print(f"\nRandom (uniform):\n{random_arr}")

random_int = np.random.randint(0, 100, size=(3, 3))  # Random integers
print(f"\nRandom integers (0-100):\n{random_int}")

random_normal = np.random.randn(3, 3)  # Normal distribution
print(f"\nRandom (normal distribution):\n{random_normal}")


# ============================================================================
# 3. ARRAY ATTRIBUTES
# ============================================================================

print("\n" + "="*60)
print("3. ARRAY ATTRIBUTES")
print("="*60)

arr = np.array([[1, 2, 3, 4], [5, 6, 7, 8]])

print(f"Array:\n{arr}")
print(f"Shape: {arr.shape}")        # (2, 4)
print(f"Dimensions: {arr.ndim}")    # 2
print(f"Size: {arr.size}")          # 8
print(f"Data type: {arr.dtype}")    # int64
print(f"Item size: {arr.itemsize} bytes")  # 8 bytes per element
print(f"Total bytes: {arr.nbytes}")  # 64 bytes


# ============================================================================
# 4. INDEXING AND SLICING
# ============================================================================

print("\n" + "="*60)
print("4. INDEXING AND SLICING")
print("="*60)

arr = np.array([10, 20, 30, 40, 50])

# Basic indexing
print(f"Array: {arr}")
print(f"First element: {arr[0]}")
print(f"Last element: {arr[-1]}")

# Slicing
print(f"First 3 elements: {arr[:3]}")
print(f"Last 2 elements: {arr[-2:]}")
print(f"Every other element: {arr[::2]}")

# 2D indexing
arr2d = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print(f"\n2D Array:\n{arr2d}")
print(f"Element at [0, 0]: {arr2d[0, 0]}")  # 1
print(f"Element at [1, 2]: {arr2d[1, 2]}")  # 6

# Row slicing
print(f"First row: {arr2d[0]}")
print(f"First row (explicit): {arr2d[0, :]}")

# Column slicing
print(f"First column: {arr2d[:, 0]}")
print(f"Second column: {arr2d[:, 1]}")

# Subarray
print(f"Top-left 2x2:\n{arr2d[:2, :2]}")


# ============================================================================
# 5. BOOLEAN INDEXING (FILTERING)
# ============================================================================

print("\n" + "="*60)
print("5. BOOLEAN INDEXING")
print("="*60)

arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])

# Create boolean mask
mask = arr > 5
print(f"Array: {arr}")
print(f"Mask (arr > 5): {mask}")
print(f"Filtered (arr > 5): {arr[mask]}")

# Direct filtering
print(f"Even numbers: {arr[arr % 2 == 0]}")
print(f"Numbers between 3 and 7: {arr[(arr >= 3) & (arr <= 7)]}")


# ============================================================================
# 6. ARRAY OPERATIONS (VECTORIZED!)
# ============================================================================

print("\n" + "="*60)
print("6. ARRAY OPERATIONS")
print("="*60)

arr1 = np.array([1, 2, 3, 4])
arr2 = np.array([10, 20, 30, 40])

# Element-wise operations (NO LOOPS NEEDED!)
print(f"arr1: {arr1}")
print(f"arr2: {arr2}")
print(f"arr1 + arr2: {arr1 + arr2}")
print(f"arr1 * arr2: {arr1 * arr2}")
print(f"arr2 / arr1: {arr2 / arr1}")
print(f"arr1 ** 2: {arr1 ** 2}")

# Scalar operations
print(f"\narr1 + 10: {arr1 + 10}")
print(f"arr1 * 2: {arr1 * 2}")

# Comparison operations
print(f"\narr1 > 2: {arr1 > 2}")
print(f"arr1 == 3: {arr1 == 3}")


# ============================================================================
# 7. MATHEMATICAL FUNCTIONS
# ============================================================================

print("\n" + "="*60)
print("7. MATHEMATICAL FUNCTIONS")
print("="*60)

arr = np.array([1, 2, 3, 4, 5])

print(f"Array: {arr}")
print(f"Sum: {np.sum(arr)}")
print(f"Mean: {np.mean(arr)}")
print(f"Median: {np.median(arr)}")
print(f"Std Dev: {np.std(arr)}")
print(f"Min: {np.min(arr)}")
print(f"Max: {np.max(arr)}")
print(f"Argmin (index of min): {np.argmin(arr)}")
print(f"Argmax (index of max): {np.argmax(arr)}")

# 2D operations
arr2d = np.array([[1, 2, 3], [4, 5, 6]])
print(f"\n2D Array:\n{arr2d}")
print(f"Sum (all): {np.sum(arr2d)}")
print(f"Sum (axis=0, columns): {np.sum(arr2d, axis=0)}")
print(f"Sum (axis=1, rows): {np.sum(arr2d, axis=1)}")
print(f"Mean (axis=0): {np.mean(arr2d, axis=0)}")


# ============================================================================
# 8. RESHAPING ARRAYS
# ============================================================================

print("\n" + "="*60)
print("8. RESHAPING ARRAYS")
print("="*60)

arr = np.arange(12)  # [0, 1, 2, ..., 11]
print(f"Original: {arr}")

# Reshape to 2D
reshaped = arr.reshape(3, 4)
print(f"\nReshaped (3x4):\n{reshaped}")

# Reshape to 3D
reshaped3d = arr.reshape(2, 2, 3)
print(f"\nReshaped (2x2x3):\n{reshaped3d}")

# Flatten
flattened = reshaped.flatten()
print(f"\nFlattened: {flattened}")

# Transpose
arr2d = np.array([[1, 2, 3], [4, 5, 6]])
print(f"\nOriginal:\n{arr2d}")
print(f"Transposed:\n{arr2d.T}")


# ============================================================================
# 9. STACKING AND SPLITTING
# ============================================================================

print("\n" + "="*60)
print("9. STACKING AND SPLITTING")
print("="*60)

arr1 = np.array([1, 2, 3])
arr2 = np.array([4, 5, 6])

# Vertical stack (rows)
vstacked = np.vstack([arr1, arr2])
print(f"Vertical stack:\n{vstacked}")

# Horizontal stack (columns)
hstacked = np.hstack([arr1, arr2])
print(f"\nHorizontal stack: {hstacked}")

# Split
arr = np.arange(9)
split = np.split(arr, 3)  # Split into 3 equal parts
print(f"\nOriginal: {arr}")
print(f"Split into 3: {split}")


# ============================================================================
# 10. NUMPY vs PYTHON LISTS - SPEED COMPARISON
# ============================================================================

print("\n" + "="*60)
print("10. NUMPY vs PYTHON LISTS - SPEED")
print("="*60)

import time

# Python list
python_list = list(range(1000000))
start = time.time()
result = [x * 2 for x in python_list]
python_time = time.time() - start

# NumPy array
numpy_array = np.arange(1000000)
start = time.time()
result = numpy_array * 2
numpy_time = time.time() - start

print(f"Python list time: {python_time:.4f}s")
print(f"NumPy array time: {numpy_time:.4f}s")
print(f"NumPy is {python_time/numpy_time:.1f}x faster! 🚀")


# ============================================================================
# EXERCISES
# ============================================================================

print("\n" + "="*60)
print("EXERCISES")
print("="*60)

# Exercise 1: Create arrays
print("✅ Exercise 1: Create a 5x5 array of random integers (0-100)")
ex1 = np.random.randint(0, 101, size=(5, 5))
print(ex1)

# Exercise 2: Array operations
print("\n✅ Exercise 2: Find mean, min, max of each row")
print(f"Mean per row: {np.mean(ex1, axis=1)}")
print(f"Min per row: {np.min(ex1, axis=1)}")
print(f"Max per row: {np.max(ex1, axis=1)}")

# Exercise 3: Boolean indexing
print("\n✅ Exercise 3: Find all values > 50")
print(ex1[ex1 > 50])

# Exercise 4: Reshape
print("\n✅ Exercise 4: Create array 1-20, reshape to 4x5")
ex4 = np.arange(1, 21).reshape(4, 5)
print(ex4)

# Exercise 5: Matrix operations
print("\n✅ Exercise 5: Create 3x3 identity matrix and multiply by 5")
ex5 = np.eye(3) * 5
print(ex5)


# ============================================================================
# KEY TAKEAWAYS
# ============================================================================

print("\n" + "="*60)
print("KEY TAKEAWAYS")
print("="*60)
print("""
1. NUMPY ARRAYS:
   - Much faster than Python lists (50x+)
   - Fixed type (all elements same type)
   - Vectorized operations (no loops!)
   - N-dimensional (1D, 2D, 3D, ...)

2. CREATING ARRAYS:
   - np.array() - from list
   - np.zeros(), np.ones(), np.full() - filled arrays
   - np.arange(), np.linspace() - ranges
   - np.random - random arrays

3. INDEXING:
   - arr[0] - single element
   - arr[1:5] - slicing
   - arr[arr > 5] - boolean indexing
   - arr[0, 1] - 2D indexing

4. OPERATIONS:
   - Element-wise: +, -, *, /, **
   - Aggregations: sum, mean, min, max
   - Axis operations: axis=0 (columns), axis=1 (rows)

5. RESHAPING:
   - reshape() - change shape
   - flatten() - to 1D
   - T - transpose
   - vstack(), hstack() - combine arrays

6. WHY NUMPY?
   - Speed (C implementation)
   - Memory efficiency
   - Foundation for data science
   - Required for Pandas, Matplotlib, scikit-learn
""")

print("\n✅ Lesson 21 Complete! You understand NumPy basics!")
print("Next: Lesson 22 - NumPy Advanced (Broadcasting, Linear Algebra)")

