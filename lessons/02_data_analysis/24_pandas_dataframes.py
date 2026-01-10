"""
Lesson 24: Pandas DataFrames - Advanced Operations
===================================================
Master advanced DataFrame operations for real-world data analysis!

Topics:
- GroupBy operations
- Merging and joining
- Pivot tables
- Time series basics
- Data aggregation
"""

import pandas as pd
import numpy as np

# ============================================================================
# 1. GROUPBY - SPLIT-APPLY-COMBINE
# ============================================================================

print("="*60)
print("1. GROUPBY OPERATIONS")
print("="*60)

# Sample sales data
df = pd.DataFrame({
    'Product': ['A', 'B', 'A', 'B', 'A', 'B', 'A', 'B'],
    'Region': ['East', 'East', 'West', 'West', 'East', 'East', 'West', 'West'],
    'Sales': [100, 150, 200, 120, 180, 160, 140, 190],
    'Quantity': [10, 15, 20, 12, 18, 16, 14, 19]
})

print("Sales data:")
print(df)

# Group by single column
print("\nGroup by Product:")
grouped = df.groupby('Product')
print(grouped['Sales'].sum())

# Group by multiple columns
print("\nGroup by Product and Region:")
grouped = df.groupby(['Product', 'Region'])
print(grouped['Sales'].sum())

# Multiple aggregations
print("\nMultiple aggregations:")
print(df.groupby('Product').agg({
    'Sales': ['sum', 'mean', 'count'],
    'Quantity': ['sum', 'mean']
}))

# Custom aggregation
print("\nCustom aggregation:")
print(df.groupby('Product')['Sales'].agg(['sum', 'mean', 'std', 'min', 'max']))


# ============================================================================
# 2. MERGING AND JOINING
# ============================================================================

print("\n" + "="*60)
print("2. MERGING AND JOINING")
print("="*60)

# Sample data
employees = pd.DataFrame({
    'emp_id': [1, 2, 3, 4],
    'name': ['Alice', 'Bob', 'Charlie', 'David'],
    'dept_id': [10, 20, 10, 30]
})

departments = pd.DataFrame({
    'dept_id': [10, 20, 30],
    'dept_name': ['Sales', 'Engineering', 'HR']
})

print("Employees:")
print(employees)
print("\nDepartments:")
print(departments)

# Inner join (default)
print("\nInner join:")
merged = pd.merge(employees, departments, on='dept_id')
print(merged)

# Left join
print("\nLeft join:")
merged = pd.merge(employees, departments, on='dept_id', how='left')
print(merged)

# Right join
print("\nRight join:")
merged = pd.merge(employees, departments, on='dept_id', how='right')
print(merged)

# Outer join
print("\nOuter join:")
merged = pd.merge(employees, departments, on='dept_id', how='outer')
print(merged)


# ============================================================================
# 3. CONCATENATING DATAFRAMES
# ============================================================================

print("\n" + "="*60)
print("3. CONCATENATING")
print("="*60)

df1 = pd.DataFrame({'A': [1, 2], 'B': [3, 4]})
df2 = pd.DataFrame({'A': [5, 6], 'B': [7, 8]})

print("DataFrame 1:")
print(df1)
print("\nDataFrame 2:")
print(df2)

# Vertical concatenation (stack rows)
print("\nVertical concat:")
result = pd.concat([df1, df2], ignore_index=True)
print(result)

# Horizontal concatenation (stack columns)
print("\nHorizontal concat:")
result = pd.concat([df1, df2], axis=1)
print(result)


# ============================================================================
# 4. PIVOT TABLES
# ============================================================================

print("\n" + "="*60)
print("4. PIVOT TABLES")
print("="*60)

# Sample data
df = pd.DataFrame({
    'Date': ['2024-01-01', '2024-01-01', '2024-01-02', '2024-01-02'],
    'Product': ['A', 'B', 'A', 'B'],
    'Region': ['East', 'East', 'West', 'West'],
    'Sales': [100, 150, 200, 120]
})

print("Sales data:")
print(df)

# Create pivot table
print("\nPivot table (Product vs Region):")
pivot = df.pivot_table(
    values='Sales',
    index='Product',
    columns='Region',
    aggfunc='sum'
)
print(pivot)

# Pivot with multiple aggregations
print("\nPivot with multiple aggregations:")
pivot = df.pivot_table(
    values='Sales',
    index='Product',
    columns='Region',
    aggfunc=['sum', 'mean']
)
print(pivot)


# ============================================================================
# 5. RESHAPING DATA
# ============================================================================

print("\n" + "="*60)
print("5. RESHAPING DATA")
print("="*60)

# Melt (wide to long format)
df_wide = pd.DataFrame({
    'Name': ['Alice', 'Bob'],
    'Math': [85, 90],
    'English': [88, 92]
})

print("Wide format:")
print(df_wide)

df_long = pd.melt(df_wide, id_vars=['Name'], var_name='Subject', value_name='Score')
print("\nLong format (melted):")
print(df_long)

# Pivot (long to wide format)
df_wide_again = df_long.pivot(index='Name', columns='Subject', values='Score')
print("\nWide format again (pivoted):")
print(df_wide_again)


# ============================================================================
# 6. STRING OPERATIONS
# ============================================================================

print("\n" + "="*60)
print("6. STRING OPERATIONS")
print("="*60)

df = pd.DataFrame({
    'Name': ['alice smith', 'BOB JONES', 'Charlie Brown'],
    'Email': ['alice@example.com', 'bob@test.com', 'charlie@demo.com']
})

print("Original:")
print(df)

# String methods
df['Name_Upper'] = df['Name'].str.upper()
df['Name_Title'] = df['Name'].str.title()
df['Email_Domain'] = df['Email'].str.split('@').str[1]

print("\nWith string operations:")
print(df)

# String contains
print("\nNames containing 'smith':")
print(df[df['Name'].str.contains('smith', case=False)])


# ============================================================================
# 7. DATE AND TIME
# ============================================================================

print("\n" + "="*60)
print("7. DATE AND TIME")
print("="*60)

# Create date range
dates = pd.date_range('2024-01-01', periods=5, freq='D')
df = pd.DataFrame({
    'Date': dates,
    'Sales': [100, 150, 200, 180, 220]
})

print("DataFrame with dates:")
print(df)

# Extract date components
df['Year'] = df['Date'].dt.year
df['Month'] = df['Date'].dt.month
df['Day'] = df['Date'].dt.day
df['DayOfWeek'] = df['Date'].dt.day_name()

print("\nWith date components:")
print(df)

# Set date as index
df_indexed = df.set_index('Date')
print("\nDate as index:")
print(df_indexed)


# ============================================================================
# 8. APPLY AND MAP
# ============================================================================

print("\n" + "="*60)
print("8. APPLY AND MAP")
print("="*60)

df = pd.DataFrame({
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Age': [25, 30, 35],
    'Salary': [70000, 80000, 75000]
})

# Apply function to column
df['Age_Group'] = df['Age'].apply(lambda x: 'Young' if x < 30 else 'Senior')
print("Applied lambda to Age:")
print(df)

# Map with dictionary
salary_map = {70000: 'Low', 80000: 'High', 75000: 'Medium'}
df['Salary_Level'] = df['Salary'].map(salary_map)
print("\nMapped Salary:")
print(df)

# Apply to entire row
df['Total_Score'] = df.apply(lambda row: row['Age'] + row['Salary']/1000, axis=1)
print("\nApplied to entire row:")
print(df)


# ============================================================================
# EXERCISES
# ============================================================================

print("\n" + "="*60)
print("EXERCISES")
print("="*60)

# Exercise 1: GroupBy
print("✅ Exercise 1: Sales by region")
sales = pd.DataFrame({
    'Region': ['East', 'West', 'East', 'West', 'East'],
    'Product': ['A', 'A', 'B', 'B', 'A'],
    'Sales': [100, 150, 200, 180, 120]
})
print(sales.groupby('Region')['Sales'].sum())

# Exercise 2: Merge
print("\n✅ Exercise 2: Merge customer and orders")
customers = pd.DataFrame({
    'customer_id': [1, 2, 3],
    'name': ['Alice', 'Bob', 'Charlie']
})
orders = pd.DataFrame({
    'order_id': [101, 102, 103],
    'customer_id': [1, 2, 1],
    'amount': [100, 200, 150]
})
merged = pd.merge(customers, orders, on='customer_id')
print(merged)

# Exercise 3: Pivot table
print("\n✅ Exercise 3: Pivot table")
data = pd.DataFrame({
    'Month': ['Jan', 'Jan', 'Feb', 'Feb'],
    'Product': ['A', 'B', 'A', 'B'],
    'Sales': [100, 150, 200, 180]
})
pivot = data.pivot_table(values='Sales', index='Month', columns='Product')
print(pivot)


# ============================================================================
# KEY TAKEAWAYS
# ============================================================================

print("\n" + "="*60)
print("KEY TAKEAWAYS")
print("="*60)
print("""
1. GROUPBY:
   - df.groupby('column') - group data
   - .agg() - multiple aggregations
   - Split-Apply-Combine pattern

2. MERGING:
   - pd.merge() - SQL-like joins
   - how='inner', 'left', 'right', 'outer'
   - on='column' - join key

3. CONCATENATING:
   - pd.concat() - stack DataFrames
   - axis=0 (vertical), axis=1 (horizontal)
   - ignore_index=True - reset index

4. PIVOT TABLES:
   - pivot_table() - reshape data
   - index, columns, values, aggfunc
   - Like Excel pivot tables

5. RESHAPING:
   - melt() - wide to long
   - pivot() - long to wide
   - stack(), unstack()

6. STRING OPERATIONS:
   - .str.upper(), .str.lower()
   - .str.contains(), .str.split()
   - .str.replace()

7. DATE/TIME:
   - pd.date_range() - create dates
   - .dt.year, .dt.month, .dt.day
   - .dt.day_name(), .dt.week

8. APPLY/MAP:
   - .apply() - apply function
   - .map() - map values
   - axis=0 (columns), axis=1 (rows)
""")

print("\n✅ Lesson 24 Complete! You've mastered advanced DataFrames!")
print("Next: Lesson 25 - Data Cleaning")

