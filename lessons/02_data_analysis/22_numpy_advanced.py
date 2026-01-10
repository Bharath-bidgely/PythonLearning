"""
Lesson 22: NumPy Advanced
==========================
Master advanced NumPy concepts for data analysis!

Topics:
- Broadcasting
- Linear Algebra
- Advanced indexing
- Universal functions (ufuncs)
- Performance optimization
"""

import numpy as np

# ============================================================================
# 1. BROADCASTING
# ============================================================================

print("="*60)
print("1. BROADCASTING")
print("="*60)

# Broadcasting allows operations on arrays of different shapes
# NumPy automatically "broadcasts" the smaller array

# Example 1: Scalar broadcasting
arr = np.array([1, 2, 3, 4])
print(f"Array: {arr}")
print(f"Array + 10: {arr + 10}")  # 10 is broadcast to [10, 10, 10, 10]

# Example 2: 1D to 2D broadcasting
arr2d = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
arr1d = np.array([10, 20, 30])

print(f"\n2D Array:\n{arr2d}")
print(f"1D Array: {arr1d}")
print(f"2D + 1D (broadcast):\n{arr2d + arr1d}")
# [10, 20, 30] is broadcast to each row

# Example 3: Column broadcasting
col = np.array([[10], [20], [30]])  # Column vector (3x1)
print(f"\nColumn vector:\n{col}")
print(f"2D + Column:\n{arr2d + col}")

# Example 4: Normalize data (common in ML!)
data = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
mean = np.mean(data, axis=0)  # Mean of each column
std = np.std(data, axis=0)    # Std of each column

normalized = (data - mean) / std  # Broadcasting!
print(f"\nOriginal data:\n{data}")
print(f"Mean: {mean}")
print(f"Std: {std}")
print(f"Normalized:\n{normalized}")


# ============================================================================
# 2. LINEAR ALGEBRA
# ============================================================================

print("\n" + "="*60)
print("2. LINEAR ALGEBRA")
print("="*60)

# Matrix multiplication
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

print(f"Matrix A:\n{A}")
print(f"Matrix B:\n{B}")

# Element-wise multiplication
print(f"\nElement-wise (A * B):\n{A * B}")

# Matrix multiplication (dot product)
print(f"\nMatrix multiplication (A @ B):\n{A @ B}")
print(f"Same as np.dot(A, B):\n{np.dot(A, B)}")

# Transpose
print(f"\nTranspose of A:\n{A.T}")

# Determinant
det = np.linalg.det(A)
print(f"\nDeterminant of A: {det}")

# Inverse
inv = np.linalg.inv(A)
print(f"\nInverse of A:\n{inv}")

# Verify: A @ A_inv = Identity
identity = A @ inv
print(f"\nA @ A_inv (should be identity):\n{identity}")

# Eigenvalues and eigenvectors
eigenvalues, eigenvectors = np.linalg.eig(A)
print(f"\nEigenvalues: {eigenvalues}")
print(f"Eigenvectors:\n{eigenvectors}")

# Solve linear equations: Ax = b
# Example: 2x + 3y = 8, 4x + 5y = 14
A = np.array([[2, 3], [4, 5]])
b = np.array([8, 14])
x = np.linalg.solve(A, b)
print(f"\nSolve Ax = b:")
print(f"A:\n{A}")
print(f"b: {b}")
print(f"Solution x: {x}")
print(f"Verify (A @ x): {A @ x}")


# ============================================================================
# 3. ADVANCED INDEXING
# ============================================================================

print("\n" + "="*60)
print("3. ADVANCED INDEXING")
print("="*60)

arr = np.arange(1, 26).reshape(5, 5)
print(f"Array:\n{arr}")

# Fancy indexing (using arrays of indices)
rows = np.array([0, 2, 4])
cols = np.array([1, 3, 4])
print(f"\nFancy indexing [rows={rows}, cols={cols}]:")
print(arr[rows, cols])  # Elements at (0,1), (2,3), (4,4)

# Boolean indexing with multiple conditions
mask = (arr > 10) & (arr < 20)
print(f"\nElements between 10 and 20:")
print(arr[mask])

# np.where (like SQL WHERE clause)
result = np.where(arr > 15, arr, 0)  # If > 15, keep value, else 0
print(f"\nReplace values <= 15 with 0:\n{result}")

# np.argwhere (find indices where condition is True)
indices = np.argwhere(arr > 20)
print(f"\nIndices where arr > 20:\n{indices}")


# ============================================================================
# 4. UNIVERSAL FUNCTIONS (UFUNCS)
# ============================================================================

print("\n" + "="*60)
print("4. UNIVERSAL FUNCTIONS")
print("="*60)

arr = np.array([1, 4, 9, 16, 25])

# Mathematical ufuncs
print(f"Array: {arr}")
print(f"Square root: {np.sqrt(arr)}")
print(f"Exponential: {np.exp(arr[:3])}")  # First 3 (exp grows fast!)
print(f"Logarithm: {np.log(arr)}")
print(f"Sin: {np.sin(arr)}")

# Rounding
arr_float = np.array([1.23, 4.56, 7.89])
print(f"\nFloat array: {arr_float}")
print(f"Round: {np.round(arr_float)}")
print(f"Floor: {np.floor(arr_float)}")
print(f"Ceil: {np.ceil(arr_float)}")

# Absolute value
arr_neg = np.array([-1, -2, 3, -4, 5])
print(f"\nArray with negatives: {arr_neg}")
print(f"Absolute: {np.abs(arr_neg)}")

# Clip (limit values to range)
arr = np.array([1, 5, 10, 15, 20])
clipped = np.clip(arr, 5, 15)  # Min=5, Max=15
print(f"\nOriginal: {arr}")
print(f"Clipped (5-15): {clipped}")


# ============================================================================
# 5. STATISTICAL FUNCTIONS
# ============================================================================

print("\n" + "="*60)
print("5. STATISTICAL FUNCTIONS")
print("="*60)

data = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])

print(f"Data: {data}")
print(f"Mean: {np.mean(data)}")
print(f"Median: {np.median(data)}")
print(f"Std Dev: {np.std(data)}")
print(f"Variance: {np.var(data)}")
print(f"Min: {np.min(data)}")
print(f"Max: {np.max(data)}")
print(f"Range: {np.ptp(data)}")  # Peak to peak (max - min)

# Percentiles
print(f"\n25th percentile: {np.percentile(data, 25)}")
print(f"50th percentile (median): {np.percentile(data, 50)}")
print(f"75th percentile: {np.percentile(data, 75)}")

# Correlation
x = np.array([1, 2, 3, 4, 5])
y = np.array([2, 4, 6, 8, 10])
correlation = np.corrcoef(x, y)
print(f"\nCorrelation matrix:\n{correlation}")


# ============================================================================
# 6. SORTING AND SEARCHING
# ============================================================================

print("\n" + "="*60)
print("6. SORTING AND SEARCHING")
print("="*60)

arr = np.array([3, 1, 4, 1, 5, 9, 2, 6])

# Sort
sorted_arr = np.sort(arr)
print(f"Original: {arr}")
print(f"Sorted: {sorted_arr}")

# Argsort (indices that would sort the array)
indices = np.argsort(arr)
print(f"Argsort indices: {indices}")
print(f"Verify: {arr[indices]}")

# 2D sorting
arr2d = np.array([[3, 1, 4], [1, 5, 9], [2, 6, 5]])
print(f"\n2D Array:\n{arr2d}")
print(f"Sort each row:\n{np.sort(arr2d, axis=1)}")
print(f"Sort each column:\n{np.sort(arr2d, axis=0)}")

# Unique values
arr = np.array([1, 2, 2, 3, 3, 3, 4, 4, 4, 4])
unique = np.unique(arr)
unique_counts = np.unique(arr, return_counts=True)
print(f"\nArray: {arr}")
print(f"Unique: {unique}")
print(f"Unique with counts: {unique_counts}")


# ============================================================================
# 7. ARRAY MANIPULATION
# ============================================================================

print("\n" + "="*60)
print("7. ARRAY MANIPULATION")
print("="*60)

# Append
arr1 = np.array([1, 2, 3])
arr2 = np.array([4, 5, 6])
appended = np.append(arr1, arr2)
print(f"Append: {appended}")

# Insert
inserted = np.insert(arr1, 1, 99)  # Insert 99 at index 1
print(f"Insert 99 at index 1: {inserted}")

# Delete
deleted = np.delete(arr1, 1)  # Delete element at index 1
print(f"Delete index 1: {deleted}")

# Concatenate
concat = np.concatenate([arr1, arr2])
print(f"Concatenate: {concat}")

# Repeat
repeated = np.repeat(arr1, 3)  # Repeat each element 3 times
print(f"Repeat each 3 times: {repeated}")

# Tile
tiled = np.tile(arr1, 3)  # Repeat entire array 3 times
print(f"Tile 3 times: {tiled}")


# ============================================================================
# 8. MEMORY VIEWS AND COPIES
# ============================================================================

print("\n" + "="*60)
print("8. MEMORY VIEWS vs COPIES")
print("="*60)

# View (shares memory)
arr = np.array([1, 2, 3, 4, 5])
view = arr[1:4]  # This is a VIEW
print(f"Original: {arr}")
print(f"View: {view}")

view[0] = 999  # Modify view
print(f"After modifying view:")
print(f"Original: {arr}")  # Original is also modified!
print(f"View: {view}")

# Copy (independent)
arr = np.array([1, 2, 3, 4, 5])
copy = arr[1:4].copy()  # This is a COPY
print(f"\nOriginal: {arr}")
print(f"Copy: {copy}")

copy[0] = 999  # Modify copy
print(f"After modifying copy:")
print(f"Original: {arr}")  # Original is NOT modified
print(f"Copy: {copy}")


# ============================================================================
# 9. PERFORMANCE TIPS
# ============================================================================

print("\n" + "="*60)
print("9. PERFORMANCE TIPS")
print("="*60)

import time

# Tip 1: Use vectorized operations instead of loops
n = 1000000

# ❌ Slow: Python loop
arr = list(range(n))
start = time.time()
result = [x ** 2 for x in arr]
loop_time = time.time() - start

# ✅ Fast: NumPy vectorized
arr = np.arange(n)
start = time.time()
result = arr ** 2
vectorized_time = time.time() - start

print(f"Loop time: {loop_time:.4f}s")
print(f"Vectorized time: {vectorized_time:.4f}s")
print(f"Speedup: {loop_time/vectorized_time:.1f}x")

# Tip 2: Use in-place operations when possible
arr = np.arange(1000000)

# Creates new array
start = time.time()
result = arr * 2
new_array_time = time.time() - start

# In-place (modifies existing)
start = time.time()
arr *= 2
inplace_time = time.time() - start

print(f"\nNew array time: {new_array_time:.4f}s")
print(f"In-place time: {inplace_time:.4f}s")


# ============================================================================
# 10. REAL-WORLD EXAMPLE: IMAGE PROCESSING
# ============================================================================

print("\n" + "="*60)
print("10. REAL-WORLD: IMAGE PROCESSING")
print("="*60)

# Simulate a grayscale image (2D array of pixel values 0-255)
image = np.random.randint(0, 256, size=(100, 100))

print(f"Image shape: {image.shape}")
print(f"Min pixel value: {np.min(image)}")
print(f"Max pixel value: {np.max(image)}")
print(f"Mean brightness: {np.mean(image):.2f}")

# Brighten image
brightened = np.clip(image + 50, 0, 255)
print(f"\nBrightened mean: {np.mean(brightened):.2f}")

# Darken image
darkened = np.clip(image - 50, 0, 255)
print(f"Darkened mean: {np.mean(darkened):.2f}")

# Increase contrast
contrast = np.clip((image - 128) * 1.5 + 128, 0, 255)
print(f"Contrast adjusted std: {np.std(contrast):.2f}")

# Flip image
flipped_horizontal = np.fliplr(image)
flipped_vertical = np.flipud(image)
print(f"\nFlipped horizontal shape: {flipped_horizontal.shape}")
print(f"Flipped vertical shape: {flipped_vertical.shape}")


# ============================================================================
# EXERCISES
# ============================================================================

print("\n" + "="*60)
print("EXERCISES")
print("="*60)

# Exercise 1: Broadcasting
print("✅ Exercise 1: Normalize each column to 0-1 range")
data = np.random.randint(0, 100, size=(5, 3))
print(f"Original:\n{data}")
min_vals = np.min(data, axis=0)
max_vals = np.max(data, axis=0)
normalized = (data - min_vals) / (max_vals - min_vals)
print(f"Normalized:\n{normalized}")

# Exercise 2: Linear algebra
print("\n✅ Exercise 2: Solve system of equations")
# 3x + 2y = 7
# x - y = 1
A = np.array([[3, 2], [1, -1]])
b = np.array([7, 1])
solution = np.linalg.solve(A, b)
print(f"Solution: x={solution[0]}, y={solution[1]}")

# Exercise 3: Statistical analysis
print("\n✅ Exercise 3: Analyze random data")
data = np.random.randn(1000)  # Normal distribution
print(f"Mean: {np.mean(data):.4f}")
print(f"Std: {np.std(data):.4f}")
print(f"25th percentile: {np.percentile(data, 25):.4f}")
print(f"75th percentile: {np.percentile(data, 75):.4f}")

# Exercise 4: Advanced indexing
print("\n✅ Exercise 4: Find outliers (> 2 std from mean)")
mean = np.mean(data)
std = np.std(data)
outliers = data[np.abs(data - mean) > 2 * std]
print(f"Number of outliers: {len(outliers)}")
print(f"Percentage: {len(outliers)/len(data)*100:.2f}%")


# ============================================================================
# KEY TAKEAWAYS
# ============================================================================

print("\n" + "="*60)
print("KEY TAKEAWAYS")
print("="*60)
print("""
1. BROADCASTING:
   - Automatic array shape matching
   - Enables operations on different shapes
   - Critical for data normalization

2. LINEAR ALGEBRA:
   - Matrix multiplication: @ or np.dot()
   - Inverse: np.linalg.inv()
   - Solve equations: np.linalg.solve()
   - Eigenvalues: np.linalg.eig()

3. ADVANCED INDEXING:
   - Fancy indexing: arr[rows, cols]
   - Boolean masks: arr[arr > 5]
   - np.where() for conditional selection
   - np.argwhere() to find indices

4. UFUNCS:
   - Fast element-wise operations
   - sqrt, exp, log, sin, cos, etc.
   - Rounding: round, floor, ceil
   - Clipping: np.clip()

5. STATISTICS:
   - mean, median, std, var
   - percentile, corrcoef
   - min, max, argmin, argmax

6. PERFORMANCE:
   - Use vectorized operations (no loops!)
   - In-place operations when possible
   - Views vs copies (memory efficiency)
   - 50-100x faster than Python loops

7. REAL-WORLD USES:
   - Image processing
   - Machine learning (data normalization)
   - Scientific computing
   - Financial analysis
""")

print("\n✅ Lesson 22 Complete! You've mastered advanced NumPy!")
print("Next: Lesson 23 - Pandas Basics (DataFrames!)")

