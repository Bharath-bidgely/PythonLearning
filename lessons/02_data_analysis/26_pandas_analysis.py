"""
Lesson 26: Pandas Analysis
===========================
Advanced data analysis techniques with Pandas!

Topics:
- Exploratory Data Analysis (EDA)
- Descriptive statistics
- Correlation analysis
- Time series analysis
- Window functions (rolling, expanding)
- Reading/writing files (CSV, Excel, JSON)
- Performance optimization
"""

import pandas as pd
import numpy as np
import warnings
warnings.filterwarnings('ignore')

# ============================================================================
# 1. EXPLORATORY DATA ANALYSIS (EDA)
# ============================================================================

print("="*60)
print("1. EXPLORATORY DATA ANALYSIS (EDA)")
print("="*60)

# Create sample sales data
np.random.seed(42)
df = pd.DataFrame({
    'Date': pd.date_range('2024-01-01', periods=100, freq='D'),
    'Product': np.random.choice(['A', 'B', 'C', 'D'], 100),
    'Region': np.random.choice(['North', 'South', 'East', 'West'], 100),
    'Sales': np.random.randint(100, 1000, 100),
    'Quantity': np.random.randint(1, 50, 100),
    'Price': np.random.uniform(10, 100, 100)
})

print("Sample data:")
print(df.head())

# Basic info
print("\n--- Data Info ---")
print(f"Shape: {df.shape}")
print(f"Columns: {df.columns.tolist()}")
print(f"\nData types:\n{df.dtypes}")
print(f"\nMemory usage:\n{df.memory_usage(deep=True)}")

# Statistical summary
print("\n--- Statistical Summary ---")
print(df.describe())

# Value counts
print("\n--- Value Counts ---")
print(f"Product distribution:\n{df['Product'].value_counts()}")
print(f"\nRegion distribution:\n{df['Region'].value_counts()}")

# Unique values
print("\n--- Unique Values ---")
print(f"Unique products: {df['Product'].nunique()}")
print(f"Unique regions: {df['Region'].nunique()}")

# Missing values check
print("\n--- Missing Values ---")
print(df.isnull().sum())


# ============================================================================
# 2. DESCRIPTIVE STATISTICS
# ============================================================================

print("\n" + "="*60)
print("2. DESCRIPTIVE STATISTICS")
print("="*60)

# Basic statistics
print("Sales statistics:")
print(f"Mean: {df['Sales'].mean():.2f}")
print(f"Median: {df['Sales'].median():.2f}")
print(f"Mode: {df['Sales'].mode().values[0]}")
print(f"Std Dev: {df['Sales'].std():.2f}")
print(f"Variance: {df['Sales'].var():.2f}")
print(f"Min: {df['Sales'].min()}")
print(f"Max: {df['Sales'].max()}")
print(f"Range: {df['Sales'].max() - df['Sales'].min()}")

# Percentiles
print("\n--- Percentiles ---")
percentiles = [10, 25, 50, 75, 90, 95, 99]
for p in percentiles:
    value = df['Sales'].quantile(p/100)
    print(f"{p}th percentile: {value:.2f}")

# Skewness and Kurtosis
print("\n--- Distribution Shape ---")
print(f"Skewness: {df['Sales'].skew():.4f}")
print(f"Kurtosis: {df['Sales'].kurtosis():.4f}")

# Group statistics
print("\n--- Statistics by Product ---")
print(df.groupby('Product')['Sales'].agg(['count', 'mean', 'std', 'min', 'max']))

print("\n--- Statistics by Region ---")
print(df.groupby('Region')['Sales'].agg(['count', 'mean', 'median', 'sum']))


# ============================================================================
# 3. CORRELATION ANALYSIS
# ============================================================================

print("\n" + "="*60)
print("3. CORRELATION ANALYSIS")
print("="*60)

# Create numeric dataset
df_numeric = df[['Sales', 'Quantity', 'Price']].copy()
df_numeric['Revenue'] = df_numeric['Sales'] * df_numeric['Price']

print("Numeric data:")
print(df_numeric.head())

# Correlation matrix
print("\n--- Correlation Matrix ---")
corr_matrix = df_numeric.corr()
print(corr_matrix)

# Find highly correlated features
print("\n--- Highly Correlated Pairs (|r| > 0.5) ---")
for i in range(len(corr_matrix.columns)):
    for j in range(i+1, len(corr_matrix.columns)):
        if abs(corr_matrix.iloc[i, j]) > 0.5:
            print(f"{corr_matrix.columns[i]} <-> {corr_matrix.columns[j]}: {corr_matrix.iloc[i, j]:.3f}")

# Covariance
print("\n--- Covariance Matrix ---")
print(df_numeric.cov())


# ============================================================================
# 4. TIME SERIES ANALYSIS
# ============================================================================

print("\n" + "="*60)
print("4. TIME SERIES ANALYSIS")
print("="*60)

# Set date as index
df_ts = df.set_index('Date')

print("Time series data:")
print(df_ts.head())

# Resample to weekly data
print("\n--- Weekly Aggregation ---")
weekly = df_ts['Sales'].resample('W').agg(['sum', 'mean', 'count'])
print(weekly.head(10))

# Date-based filtering
print("\n--- Filter by Date Range ---")
jan_data = df_ts.loc['2024-01']  # All January data
print(f"January sales: {len(jan_data)} records")
print(jan_data['Sales'].describe())


# Shift and lag
print("\n--- Shift and Lag ---")
df_shift = df_ts[['Sales']].head(10).copy()
df_shift['Sales_Lag1'] = df_shift['Sales'].shift(1)  # Previous day
df_shift['Sales_Lead1'] = df_shift['Sales'].shift(-1)  # Next day
df_shift['Sales_Diff'] = df_shift['Sales'].diff()  # Day-over-day change
print(df_shift)

# Cumulative sum
print("\n--- Cumulative Statistics ---")
df_cum = df_ts[['Sales']].head(10).copy()
df_cum['Cumulative_Sum'] = df_cum['Sales'].cumsum()
df_cum['Cumulative_Mean'] = df_cum['Sales'].expanding().mean()
print(df_cum)


# ============================================================================
# 5. WINDOW FUNCTIONS (ROLLING, EXPANDING)
# ============================================================================

print("\n" + "="*60)
print("5. WINDOW FUNCTIONS")
print("="*60)

# Rolling window (moving average)
print("--- Rolling Window (7-day moving average) ---")
df_roll = df_ts[['Sales']].copy()
df_roll['MA_7'] = df_roll['Sales'].rolling(window=7).mean()
df_roll['MA_7_std'] = df_roll['Sales'].rolling(window=7).std()
print(df_roll.head(15))

# Expanding window (cumulative)
print("\n--- Expanding Window ---")
df_expand = df_ts[['Sales']].head(10).copy()
df_expand['Expanding_Mean'] = df_expand['Sales'].expanding().mean()
df_expand['Expanding_Sum'] = df_expand['Sales'].expanding().sum()
df_expand['Expanding_Max'] = df_expand['Sales'].expanding().max()
print(df_expand)

# Rolling with multiple aggregations
print("\n--- Rolling with Multiple Aggregations ---")
rolling_stats = df_ts['Sales'].rolling(window=7).agg(['mean', 'std', 'min', 'max'])
print(rolling_stats.head(15))


# ============================================================================
# 6. READING AND WRITING FILES
# ============================================================================

print("\n" + "="*60)
print("6. READING AND WRITING FILES")
print("="*60)

# Create sample data
sample_df = pd.DataFrame({
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve'],
    'Age': [25, 30, 35, 28, 32],
    'City': ['NYC', 'LA', 'Chicago', 'Houston', 'Phoenix'],
    'Salary': [70000, 80000, 75000, 65000, 90000]
})

print("Sample data to save:")
print(sample_df)

# CSV
print("\n--- CSV Operations ---")
sample_df.to_csv('/tmp/sample.csv', index=False)
print("✅ Saved to CSV")

df_csv = pd.read_csv('/tmp/sample.csv')
print("✅ Read from CSV:")
print(df_csv.head())

# JSON
print("\n--- JSON Operations ---")
sample_df.to_json('/tmp/sample.json', orient='records', indent=2)
print("✅ Saved to JSON")

df_json = pd.read_json('/tmp/sample.json')
print("✅ Read from JSON:")
print(df_json.head())

# Excel (requires openpyxl, skip if not installed)
try:
    print("\n--- Excel Operations ---")
    sample_df.to_excel('/tmp/sample.xlsx', index=False, sheet_name='Data')
    print("✅ Saved to Excel")

    df_excel = pd.read_excel('/tmp/sample.xlsx', sheet_name='Data')
    print("✅ Read from Excel:")
    print(df_excel.head())
except ImportError:
    print("\n--- Excel Operations ---")
    print("⚠️  openpyxl not installed. Install with: pip install openpyxl")

# Read with specific options
print("\n--- Advanced CSV Reading ---")
# Read only specific columns
df_cols = pd.read_csv('/tmp/sample.csv', usecols=['Name', 'Age'])
print("Read specific columns:")
print(df_cols)

# Read with custom dtypes
df_types = pd.read_csv('/tmp/sample.csv', dtype={'Age': int, 'Salary': float})
print("\nWith custom dtypes:")
print(df_types.dtypes)


# ============================================================================
# 7. PERFORMANCE OPTIMIZATION
# ============================================================================

print("\n" + "="*60)
print("7. PERFORMANCE OPTIMIZATION")
print("="*60)

import time

# Create large dataset
large_df = pd.DataFrame({
    'A': np.random.randint(0, 100, 100000),
    'B': np.random.randint(0, 100, 100000),
    'C': np.random.randint(0, 100, 100000)
})

print(f"Large dataset: {large_df.shape}")

# Tip 1: Use vectorized operations
print("\n--- Vectorized vs Loop ---")

# Slow: Loop
start = time.time()
result = []
for val in large_df['A']:
    result.append(val * 2)
loop_time = time.time() - start

# Fast: Vectorized
start = time.time()
result = large_df['A'] * 2
vectorized_time = time.time() - start

print(f"Loop time: {loop_time:.4f}s")
print(f"Vectorized time: {vectorized_time:.4f}s")
print(f"Speedup: {loop_time/vectorized_time:.1f}x")

# Tip 2: Use categorical for repeated strings
print("\n--- Categorical Data Type ---")
df_cat = pd.DataFrame({
    'Category': ['A', 'B', 'C'] * 10000
})

print(f"Object dtype memory: {df_cat.memory_usage(deep=True)['Category'] / 1024:.2f} KB")

df_cat['Category'] = df_cat['Category'].astype('category')
print(f"Category dtype memory: {df_cat.memory_usage(deep=True)['Category'] / 1024:.2f} KB")

# Tip 3: Use query() for filtering
print("\n--- Query vs Boolean Indexing ---")

# Boolean indexing
start = time.time()
result = large_df[(large_df['A'] > 50) & (large_df['B'] < 50)]
bool_time = time.time() - start

# Query
start = time.time()
result = large_df.query('A > 50 and B < 50')
query_time = time.time() - start

print(f"Boolean indexing: {bool_time:.4f}s")
print(f"Query: {query_time:.4f}s")

# Tip 4: Use eval() for complex expressions
print("\n--- Eval for Complex Expressions ---")

start = time.time()
large_df['D'] = large_df['A'] + large_df['B'] * large_df['C']
normal_time = time.time() - start

start = time.time()
large_df['E'] = large_df.eval('A + B * C')
eval_time = time.time() - start

print(f"Normal: {normal_time:.4f}s")
print(f"Eval: {eval_time:.4f}s")



# ============================================================================
# 8. REAL-WORLD EXAMPLE: SALES ANALYSIS
# ============================================================================

print("\n" + "="*60)
print("8. REAL-WORLD SALES ANALYSIS")
print("="*60)

# Create realistic sales data
np.random.seed(42)
dates = pd.date_range('2024-01-01', periods=365, freq='D')
sales_data = pd.DataFrame({
    'Date': dates,
    'Product': np.random.choice(['Laptop', 'Phone', 'Tablet', 'Watch'], 365),
    'Region': np.random.choice(['North', 'South', 'East', 'West'], 365),
    'Sales': np.random.randint(1000, 10000, 365),
    'Units': np.random.randint(1, 100, 365),
    'Cost': np.random.randint(500, 5000, 365)
})

sales_data['Profit'] = sales_data['Sales'] - sales_data['Cost']
sales_data['Profit_Margin'] = (sales_data['Profit'] / sales_data['Sales']) * 100

print("Sales data sample:")
print(sales_data.head())

# Question 1: What are the total sales by product?
print("\n--- Q1: Total Sales by Product ---")
product_sales = sales_data.groupby('Product')['Sales'].sum().sort_values(ascending=False)
print(product_sales)

# Question 2: Which region has the highest profit margin?
print("\n--- Q2: Average Profit Margin by Region ---")
region_margin = sales_data.groupby('Region')['Profit_Margin'].mean().sort_values(ascending=False)
print(region_margin)

# Question 3: What's the monthly trend?
print("\n--- Q3: Monthly Sales Trend ---")
sales_data_ts = sales_data.set_index('Date')
monthly_sales = sales_data_ts['Sales'].resample('M').sum()
print(monthly_sales)

# Question 4: Top 5 best-selling days
print("\n--- Q4: Top 5 Best-Selling Days ---")
top_days = sales_data.nlargest(5, 'Sales')[['Date', 'Product', 'Region', 'Sales']]
print(top_days)

# Question 5: Product performance by region
print("\n--- Q5: Product Performance by Region ---")
pivot = sales_data.pivot_table(
    values='Sales',
    index='Product',
    columns='Region',
    aggfunc='sum'
)
print(pivot)

# Question 6: Moving average (trend analysis)
print("\n--- Q6: 7-Day Moving Average ---")
sales_data_ts_sorted = sales_data.sort_values('Date').set_index('Date')
ma_7 = sales_data_ts_sorted['Sales'].rolling(window=7).mean()
print(ma_7.tail(10))


# ============================================================================
# KEY TAKEAWAYS
# ============================================================================

print("\n" + "="*60)
print("KEY TAKEAWAYS")
print("="*60)
print("""
1. EXPLORATORY DATA ANALYSIS (EDA):
   - df.info() - data overview
   - df.describe() - statistics
   - df.value_counts() - distribution
   - df.nunique() - unique values
   - Always start with EDA!

2. DESCRIPTIVE STATISTICS:
   - mean, median, mode, std, var
   - percentiles: quantile()
   - skewness, kurtosis
   - groupby().agg() - group statistics

3. CORRELATION:
   - df.corr() - correlation matrix
   - df.cov() - covariance matrix
   - Find relationships between variables
   - |r| > 0.7 = strong correlation

4. TIME SERIES:
   - set_index('Date') - time-based index
   - resample() - aggregate by time period
   - shift() - lag/lead values
   - diff() - calculate changes
   - Date slicing: df['2024-01']

5. WINDOW FUNCTIONS:
   - rolling() - moving window
   - expanding() - cumulative window
   - Use for trends, smoothing
   - Common: MA (moving average)

6. FILE I/O:
   - CSV: read_csv(), to_csv()
   - JSON: read_json(), to_json()
   - Excel: read_excel(), to_excel()
   - Options: usecols, dtype, index

7. PERFORMANCE:
   - Use vectorized operations (no loops!)
   - Use categorical for repeated strings
   - query() for complex filtering
   - eval() for complex expressions
   - 10-100x speedup possible!

8. REAL-WORLD ANALYSIS:
   - Start with questions
   - Use groupby, pivot, resample
   - Calculate KPIs (profit margin, etc.)
   - Look for trends and patterns
   - Visualize results (next lesson!)
""")

print("\n✅ Lesson 26 Complete! You've mastered Pandas analysis!")
print("Next: Lesson 27 - Matplotlib Basics (Data Visualization)")

