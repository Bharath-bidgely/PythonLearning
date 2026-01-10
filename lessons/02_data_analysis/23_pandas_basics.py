"""
Lesson 23: Pandas Basics
=========================
Learn Pandas - the most powerful data manipulation library in Python!

Pandas is built on NumPy and provides:
- DataFrame: 2D labeled data structure (like Excel/SQL table)
- Series: 1D labeled array
- Powerful data manipulation tools
- Easy data import/export (CSV, Excel, SQL, JSON)

WHY PANDAS?
- Industry standard for data analysis
- Handles missing data elegantly
- Powerful grouping and aggregation
- Time series functionality
- Integrates with NumPy, Matplotlib, scikit-learn
"""

import pandas as pd
import numpy as np

# ============================================================================
# 1. SERIES - 1D LABELED ARRAY
# ============================================================================

print("="*60)
print("1. PANDAS SERIES")
print("="*60)

# Create Series from list
s1 = pd.Series([10, 20, 30, 40, 50])
print("Series from list:")
print(s1)
print(f"\nValues: {s1.values}")
print(f"Index: {s1.index}")

# Create Series with custom index
s2 = pd.Series([10, 20, 30, 40, 50], index=['a', 'b', 'c', 'd', 'e'])
print("\nSeries with custom index:")
print(s2)

# Create Series from dictionary
data = {'apple': 3, 'banana': 5, 'cherry': 2}
s3 = pd.Series(data)
print("\nSeries from dictionary:")
print(s3)

# Accessing elements
print(f"\nAccess by label: s2['b'] = {s2['b']}")
print(f"Access by position: s2[1] = {s2[1]}")
print(f"Slice: s2['b':'d'] =\n{s2['b':'d']}")

# Series operations
print(f"\nSeries * 2:\n{s2 * 2}")
print(f"Series > 25:\n{s2 > 25}")
print(f"Filtered (> 25):\n{s2[s2 > 25]}")


# ============================================================================
# 2. DATAFRAME - 2D LABELED DATA STRUCTURE
# ============================================================================

print("\n" + "="*60)
print("2. PANDAS DATAFRAME")
print("="*60)

# Create DataFrame from dictionary
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve'],
    'Age': [25, 30, 35, 28, 32],
    'City': ['NYC', 'LA', 'Chicago', 'Houston', 'Phoenix'],
    'Salary': [70000, 80000, 75000, 65000, 90000]
}

df = pd.DataFrame(data)
print("DataFrame:")
print(df)

# DataFrame attributes
print(f"\nShape: {df.shape}")  # (rows, columns)
print(f"Columns: {df.columns.tolist()}")
print(f"Index: {df.index.tolist()}")
print(f"Data types:\n{df.dtypes}")

# Basic info
print("\nDataFrame info:")
df.info()

# Statistical summary
print("\nStatistical summary:")
print(df.describe())


# ============================================================================
# 3. CREATING DATAFRAMES
# ============================================================================

print("\n" + "="*60)
print("3. CREATING DATAFRAMES")
print("="*60)

# From list of lists
data = [
    ['Alice', 25, 'NYC'],
    ['Bob', 30, 'LA'],
    ['Charlie', 35, 'Chicago']
]
df1 = pd.DataFrame(data, columns=['Name', 'Age', 'City'])
print("From list of lists:")
print(df1)

# From list of dictionaries
data = [
    {'Name': 'Alice', 'Age': 25, 'City': 'NYC'},
    {'Name': 'Bob', 'Age': 30, 'City': 'LA'},
    {'Name': 'Charlie', 'Age': 35, 'City': 'Chicago'}
]
df2 = pd.DataFrame(data)
print("\nFrom list of dictionaries:")
print(df2)

# From NumPy array
arr = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
df3 = pd.DataFrame(arr, columns=['A', 'B', 'C'])
print("\nFrom NumPy array:")
print(df3)

# Empty DataFrame
df_empty = pd.DataFrame()
print("\nEmpty DataFrame:")
print(df_empty)


# ============================================================================
# 4. SELECTING DATA
# ============================================================================

print("\n" + "="*60)
print("4. SELECTING DATA")
print("="*60)

df = pd.DataFrame({
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve'],
    'Age': [25, 30, 35, 28, 32],
    'City': ['NYC', 'LA', 'Chicago', 'Houston', 'Phoenix'],
    'Salary': [70000, 80000, 75000, 65000, 90000]
})

# Select single column (returns Series)
print("Select 'Name' column:")
print(df['Name'])
print(f"Type: {type(df['Name'])}")

# Select multiple columns (returns DataFrame)
print("\nSelect multiple columns:")
print(df[['Name', 'Age']])

# Select rows by index
print("\nFirst 3 rows:")
print(df.head(3))

print("\nLast 2 rows:")
print(df.tail(2))

# Select specific rows
print("\nRows 1-3:")
print(df[1:4])


# ============================================================================
# 5. LOC AND ILOC - POWERFUL INDEXING
# ============================================================================

print("\n" + "="*60)
print("5. LOC AND ILOC")
print("="*60)

# loc - label-based indexing
print("loc[0] - Select row by label:")
print(df.loc[0])

print("\nloc[0:2] - Select rows 0 to 2:")
print(df.loc[0:2])

print("\nloc[0:2, 'Name':'Age'] - Select rows and columns:")
print(df.loc[0:2, 'Name':'Age'])

print("\nloc[:, 'Name'] - Select all rows, 'Name' column:")
print(df.loc[:, 'Name'])

# iloc - integer position-based indexing
print("\niloc[0] - Select first row:")
print(df.iloc[0])

print("\niloc[0:3, 0:2] - First 3 rows, first 2 columns:")
print(df.iloc[0:3, 0:2])

print("\niloc[:, 1] - All rows, second column:")
print(df.iloc[:, 1])


# ============================================================================
# 6. FILTERING DATA (BOOLEAN INDEXING)
# ============================================================================

print("\n" + "="*60)
print("6. FILTERING DATA")
print("="*60)

# Single condition
print("People older than 30:")
print(df[df['Age'] > 30])

# Multiple conditions (AND)
print("\nAge > 28 AND Salary > 70000:")
print(df[(df['Age'] > 28) & (df['Salary'] > 70000)])

# Multiple conditions (OR)
print("\nAge < 28 OR Salary > 80000:")
print(df[(df['Age'] < 28) | (df['Salary'] > 80000)])

# isin() - check if value in list
print("\nPeople from NYC or LA:")
print(df[df['City'].isin(['NYC', 'LA'])])

# String methods
print("\nNames starting with 'A':")
print(df[df['Name'].str.startswith('A')])


# ============================================================================
# 7. ADDING AND MODIFYING DATA
# ============================================================================

print("\n" + "="*60)
print("7. ADDING AND MODIFYING DATA")
print("="*60)

df = pd.DataFrame({
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Age': [25, 30, 35],
    'Salary': [70000, 80000, 75000]
})

# Add new column
df['Bonus'] = df['Salary'] * 0.1
print("Added 'Bonus' column:")
print(df)

# Add column with constant value
df['Department'] = 'Engineering'
print("\nAdded 'Department' column:")
print(df)

# Modify existing column
df['Salary'] = df['Salary'] * 1.05  # 5% raise
print("\nSalary increased by 5%:")
print(df)

# Add new row
new_row = {'Name': 'David', 'Age': 28, 'Salary': 65000, 'Bonus': 6500, 'Department': 'Sales'}
df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
print("\nAdded new row:")
print(df)

# Delete column
df_copy = df.copy()
df_copy = df_copy.drop('Bonus', axis=1)  # axis=1 for columns
print("\nDeleted 'Bonus' column:")
print(df_copy)

# Delete row
df_copy = df.drop(0, axis=0)  # axis=0 for rows
print("\nDeleted first row:")
print(df_copy)


# ============================================================================
# 8. HANDLING MISSING DATA
# ============================================================================

print("\n" + "="*60)
print("8. HANDLING MISSING DATA")
print("="*60)

# Create DataFrame with missing values
df = pd.DataFrame({
    'A': [1, 2, np.nan, 4, 5],
    'B': [np.nan, 2, 3, np.nan, 5],
    'C': [1, 2, 3, 4, 5]
})

print("DataFrame with missing values:")
print(df)

# Check for missing values
print("\nIs null?")
print(df.isnull())

print("\nCount of missing values per column:")
print(df.isnull().sum())

# Drop rows with any missing values
print("\nDrop rows with any NaN:")
print(df.dropna())

# Drop columns with any missing values
print("\nDrop columns with any NaN:")
print(df.dropna(axis=1))

# Fill missing values
print("\nFill NaN with 0:")
print(df.fillna(0))

print("\nFill NaN with column mean:")
print(df.fillna(df.mean()))

# Forward fill (use previous value)
print("\nForward fill:")
print(df.fillna(method='ffill'))


# ============================================================================
# 9. BASIC OPERATIONS
# ============================================================================

print("\n" + "="*60)
print("9. BASIC OPERATIONS")
print("="*60)

df = pd.DataFrame({
    'A': [1, 2, 3, 4, 5],
    'B': [10, 20, 30, 40, 50],
    'C': [100, 200, 300, 400, 500]
})

print("DataFrame:")
print(df)

# Column-wise operations
print(f"\nSum of each column:\n{df.sum()}")
print(f"\nMean of each column:\n{df.mean()}")
print(f"\nMax of each column:\n{df.max()}")

# Row-wise operations
print(f"\nSum of each row:\n{df.sum(axis=1)}")

# Apply function to column
df['A_squared'] = df['A'].apply(lambda x: x ** 2)
print("\nApplied lambda to column 'A':")
print(df)

# Apply function to entire DataFrame
df_doubled = df.apply(lambda x: x * 2)
print("\nDoubled all values:")
print(df_doubled)


# ============================================================================
# 10. SORTING
# ============================================================================

print("\n" + "="*60)
print("10. SORTING")
print("="*60)

df = pd.DataFrame({
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve'],
    'Age': [25, 30, 35, 28, 32],
    'Salary': [70000, 80000, 75000, 65000, 90000]
})

# Sort by single column
print("Sort by Age:")
print(df.sort_values('Age'))

# Sort descending
print("\nSort by Salary (descending):")
print(df.sort_values('Salary', ascending=False))

# Sort by multiple columns
print("\nSort by Age, then Salary:")
print(df.sort_values(['Age', 'Salary']))

# Sort by index
df_sorted = df.sort_index()
print("\nSort by index:")
print(df_sorted)


# ============================================================================
# EXERCISES
# ============================================================================

print("\n" + "="*60)
print("EXERCISES")
print("="*60)

# Exercise 1: Create DataFrame
print("✅ Exercise 1: Create student DataFrame")
students = pd.DataFrame({
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve'],
    'Math': [85, 92, 78, 88, 95],
    'English': [88, 85, 92, 78, 90],
    'Science': [90, 88, 85, 92, 87]
})
print(students)

# Exercise 2: Add average column
print("\n✅ Exercise 2: Add 'Average' column")
students['Average'] = students[['Math', 'English', 'Science']].mean(axis=1)
print(students)

# Exercise 3: Filter students
print("\n✅ Exercise 3: Students with average > 88")
print(students[students['Average'] > 88])

# Exercise 4: Sort by average
print("\n✅ Exercise 4: Sort by average (descending)")
print(students.sort_values('Average', ascending=False))

# Exercise 5: Find top student
print("\n✅ Exercise 5: Top student")
top_student = students.loc[students['Average'].idxmax()]
print(f"Top student: {top_student['Name']} with average {top_student['Average']:.2f}")


# ============================================================================
# KEY TAKEAWAYS
# ============================================================================

print("\n" + "="*60)
print("KEY TAKEAWAYS")
print("="*60)
print("""
1. PANDAS BASICS:
   - Series: 1D labeled array
   - DataFrame: 2D labeled table (like Excel)
   - Built on NumPy, much more powerful

2. CREATING DATAFRAMES:
   - From dict: pd.DataFrame(dict)
   - From list: pd.DataFrame(list, columns=...)
   - From NumPy: pd.DataFrame(array)
   - From CSV: pd.read_csv() (next lesson!)

3. SELECTING DATA:
   - df['column'] - single column (Series)
   - df[['col1', 'col2']] - multiple columns (DataFrame)
   - df.loc[] - label-based indexing
   - df.iloc[] - position-based indexing

4. FILTERING:
   - df[df['Age'] > 30] - boolean indexing
   - df[(condition1) & (condition2)] - AND
   - df[(condition1) | (condition2)] - OR
   - df[df['City'].isin(['NYC', 'LA'])] - isin

5. MODIFYING DATA:
   - df['new_col'] = values - add column
   - df.drop('col', axis=1) - delete column
   - df.drop(0, axis=0) - delete row
   - df.fillna() - handle missing values

6. OPERATIONS:
   - df.sum(), df.mean(), df.max() - aggregations
   - df.apply(func) - apply function
   - df.sort_values() - sorting
   - df.describe() - statistics

7. MISSING DATA:
   - df.isnull() - check for NaN
   - df.dropna() - remove NaN
   - df.fillna() - fill NaN
   - df.fillna(method='ffill') - forward fill
""")

print("\n✅ Lesson 23 Complete! You understand Pandas basics!")
print("Next: Lesson 24 - Pandas DataFrames (Advanced Operations)")

