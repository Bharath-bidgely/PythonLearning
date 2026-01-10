"""
Lesson 25: Data Cleaning
=========================
Master data cleaning techniques for real-world messy datasets!

Topics:
- Handling duplicates
- Data type conversion
- Outlier detection and removal
- Data normalization and standardization
- Encoding categorical variables
- Feature engineering
- Data validation
"""

import pandas as pd
import numpy as np

# ============================================================================
# 1. HANDLING DUPLICATES
# ============================================================================

print("="*60)
print("1. HANDLING DUPLICATES")
print("="*60)

# Create data with duplicates
df = pd.DataFrame({
    'Name': ['Alice', 'Bob', 'Alice', 'Charlie', 'Bob', 'David'],
    'Age': [25, 30, 25, 35, 30, 28],
    'City': ['NYC', 'LA', 'NYC', 'Chicago', 'LA', 'Houston']
})

print("Original data:")
print(df)

# Check for duplicates
print(f"\nDuplicate rows: {df.duplicated().sum()}")
print("\nDuplicate rows (boolean mask):")
print(df.duplicated())

# Show duplicate rows
print("\nActual duplicate rows:")
print(df[df.duplicated(keep=False)])

# Remove duplicates
df_no_dup = df.drop_duplicates()
print("\nAfter removing duplicates:")
print(df_no_dup)

# Remove duplicates based on specific columns
df_no_dup_name = df.drop_duplicates(subset=['Name'], keep='first')
print("\nRemove duplicates based on 'Name' (keep first):")
print(df_no_dup_name)


# ============================================================================
# 2. DATA TYPE CONVERSION
# ============================================================================

print("\n" + "="*60)
print("2. DATA TYPE CONVERSION")
print("="*60)

# Create data with wrong types
df = pd.DataFrame({
    'ID': ['1', '2', '3', '4', '5'],
    'Price': ['100.50', '200.75', '150.00', '300.25', '175.50'],
    'Quantity': ['10', '20', '15', '25', '18'],
    'Date': ['2024-01-01', '2024-01-02', '2024-01-03', '2024-01-04', '2024-01-05']
})

print("Original data types:")
print(df.dtypes)
print("\nOriginal data:")
print(df)

# Convert to appropriate types
df['ID'] = df['ID'].astype(int)
df['Price'] = df['Price'].astype(float)
df['Quantity'] = df['Quantity'].astype(int)
df['Date'] = pd.to_datetime(df['Date'])

print("\nAfter conversion:")
print(df.dtypes)
print("\nConverted data:")
print(df)

# Handle conversion errors
df_bad = pd.DataFrame({
    'Numbers': ['1', '2', 'three', '4', '5']
})

print("\nData with errors:")
print(df_bad)

# Convert with error handling
df_bad['Numbers'] = pd.to_numeric(df_bad['Numbers'], errors='coerce')
print("\nAfter conversion (errors='coerce'):")
print(df_bad)


# ============================================================================
# 3. HANDLING MISSING VALUES (ADVANCED)
# ============================================================================

print("\n" + "="*60)
print("3. HANDLING MISSING VALUES")
print("="*60)

# Create data with missing values
df = pd.DataFrame({
    'A': [1, 2, np.nan, 4, 5, np.nan, 7],
    'B': [10, np.nan, 30, np.nan, 50, 60, 70],
    'C': ['X', 'Y', 'Z', 'X', np.nan, 'Y', 'Z'],
    'D': [100, 200, 300, 400, 500, 600, 700]
})

print("Data with missing values:")
print(df)

# Missing value statistics
print("\nMissing value count:")
print(df.isnull().sum())
print("\nMissing value percentage:")
print(df.isnull().sum() / len(df) * 100)

# Different filling strategies
print("\nFill with mean (numeric columns):")
df_filled = df.copy()
df_filled['A'] = df_filled['A'].fillna(df_filled['A'].mean())
df_filled['B'] = df_filled['B'].fillna(df_filled['B'].median())
print(df_filled)

# Forward fill and backward fill
print("\nForward fill:")
print(df.ffill())

print("\nBackward fill:")
print(df.bfill())

# Interpolate (for numeric data)
print("\nInterpolate:")
df_interp = df.copy()
df_interp['A'] = df_interp['A'].interpolate()
df_interp['B'] = df_interp['B'].interpolate()
print(df_interp)


# ============================================================================
# 4. OUTLIER DETECTION
# ============================================================================

print("\n" + "="*60)
print("4. OUTLIER DETECTION")
print("="*60)

# Create data with outliers
np.random.seed(42)
data = np.random.normal(100, 15, 100)  # Normal distribution
data = np.append(data, [200, 250, 300])  # Add outliers

df = pd.DataFrame({'Values': data})

print("Data statistics:")
print(df.describe())

# Method 1: IQR (Interquartile Range)
Q1 = df['Values'].quantile(0.25)
Q3 = df['Values'].quantile(0.75)
IQR = Q3 - Q1

lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

print(f"\nIQR Method:")
print(f"Q1: {Q1:.2f}, Q3: {Q3:.2f}, IQR: {IQR:.2f}")
print(f"Lower bound: {lower_bound:.2f}, Upper bound: {upper_bound:.2f}")

outliers_iqr = df[(df['Values'] < lower_bound) | (df['Values'] > upper_bound)]
print(f"Outliers found: {len(outliers_iqr)}")
print(outliers_iqr.head())

# Method 2: Z-score
mean = df['Values'].mean()
std = df['Values'].std()
df['Z_Score'] = (df['Values'] - mean) / std

outliers_zscore = df[np.abs(df['Z_Score']) > 3]
print(f"\nZ-Score Method (|z| > 3):")
print(f"Outliers found: {len(outliers_zscore)}")
print(outliers_zscore)

# Remove outliers
df_no_outliers = df[(df['Values'] >= lower_bound) & (df['Values'] <= upper_bound)]
print(f"\nAfter removing outliers: {len(df_no_outliers)} rows (was {len(df)})")


# ============================================================================
# 5. NORMALIZATION AND STANDARDIZATION
# ============================================================================

print("\n" + "="*60)
print("5. NORMALIZATION AND STANDARDIZATION")
print("="*60)

# Create sample data
df = pd.DataFrame({
    'Age': [25, 30, 35, 40, 45],
    'Salary': [50000, 60000, 75000, 90000, 100000],
    'Experience': [2, 5, 8, 12, 15]
})

print("Original data:")
print(df)
print("\nOriginal statistics:")
print(df.describe())

# Min-Max Normalization (0 to 1)
df_normalized = df.copy()
for col in df.columns:
    min_val = df[col].min()
    max_val = df[col].max()
    df_normalized[col] = (df[col] - min_val) / (max_val - min_val)

print("\nMin-Max Normalized (0-1):")
print(df_normalized)

# Standardization (Z-score normalization)
df_standardized = df.copy()
for col in df.columns:
    mean = df[col].mean()
    std = df[col].std()
    df_standardized[col] = (df[col] - mean) / std

print("\nStandardized (Z-score):")
print(df_standardized)
print("\nStandardized statistics:")
print(df_standardized.describe())


# ============================================================================
# 6. ENCODING CATEGORICAL VARIABLES
# ============================================================================

print("\n" + "="*60)
print("6. ENCODING CATEGORICAL VARIABLES")
print("="*60)

# Create data with categorical variables
df = pd.DataFrame({
    'Name': ['Alice', 'Bob', 'Charlie', 'David'],
    'City': ['NYC', 'LA', 'Chicago', 'NYC'],
    'Education': ['Bachelor', 'Master', 'PhD', 'Bachelor'],
    'Salary': [70000, 80000, 90000, 75000]
})

print("Original data:")
print(df)

# Label Encoding (for ordinal data)
education_map = {'Bachelor': 1, 'Master': 2, 'PhD': 3}
df['Education_Encoded'] = df['Education'].map(education_map)

print("\nLabel Encoding (Education):")
print(df[['Education', 'Education_Encoded']])

# One-Hot Encoding (for nominal data)
df_encoded = pd.get_dummies(df, columns=['City'], prefix='City')
print("\nOne-Hot Encoding (City):")
print(df_encoded)

# Alternative: get_dummies with drop_first (avoid multicollinearity)
df_encoded2 = pd.get_dummies(df, columns=['City'], prefix='City', drop_first=True)
print("\nOne-Hot Encoding with drop_first:")
print(df_encoded2)



# ============================================================================
# 7. FEATURE ENGINEERING
# ============================================================================

print("\n" + "="*60)
print("7. FEATURE ENGINEERING")
print("="*60)

# Create sample data
df = pd.DataFrame({
    'Date': pd.date_range('2024-01-01', periods=5),
    'Sales': [100, 150, 200, 180, 220],
    'Quantity': [10, 15, 20, 18, 22],
    'Price': [10, 10, 10, 10, 10]
})

print("Original data:")
print(df)

# Create new features
df['Revenue'] = df['Sales'] * df['Price']
df['Avg_Price_Per_Unit'] = df['Sales'] / df['Quantity']
df['Year'] = df['Date'].dt.year
df['Month'] = df['Date'].dt.month
df['DayOfWeek'] = df['Date'].dt.dayofweek
df['IsWeekend'] = df['DayOfWeek'].isin([5, 6]).astype(int)

print("\nWith engineered features:")
print(df)

# Binning (creating categories from continuous data)
df['Sales_Category'] = pd.cut(df['Sales'],
                               bins=[0, 150, 200, 300],
                               labels=['Low', 'Medium', 'High'])

print("\nWith binned feature:")
print(df[['Sales', 'Sales_Category']])


# ============================================================================
# 8. DATA VALIDATION
# ============================================================================

print("\n" + "="*60)
print("8. DATA VALIDATION")
print("="*60)

# Create data with validation issues
df = pd.DataFrame({
    'Age': [25, 30, -5, 150, 35],
    'Email': ['alice@test.com', 'bob@test', 'charlie@test.com', 'invalid', 'eve@test.com'],
    'Salary': [50000, 60000, -10000, 75000, 80000],
    'Phone': ['123-456-7890', '987-654-3210', '555-1234', '123', '999-888-7777']
})

print("Data with validation issues:")
print(df)

# Validate Age (should be 0-120)
invalid_age = df[(df['Age'] < 0) | (df['Age'] > 120)]
print(f"\nInvalid ages: {len(invalid_age)}")
print(invalid_age)

# Validate Email (simple check)
df['Valid_Email'] = df['Email'].str.contains('@.*\.', regex=True, na=False)
print("\nEmail validation:")
print(df[['Email', 'Valid_Email']])

# Validate Salary (should be positive)
invalid_salary = df[df['Salary'] < 0]
print(f"\nInvalid salaries: {len(invalid_salary)}")
print(invalid_salary)

# Clean invalid data
df_clean = df.copy()
df_clean.loc[df_clean['Age'] < 0, 'Age'] = np.nan
df_clean.loc[df_clean['Age'] > 120, 'Age'] = np.nan
df_clean.loc[df_clean['Salary'] < 0, 'Salary'] = np.nan

print("\nCleaned data:")
print(df_clean)


# ============================================================================
# 9. REAL-WORLD EXAMPLE: COMPLETE CLEANING PIPELINE
# ============================================================================

print("\n" + "="*60)
print("9. COMPLETE CLEANING PIPELINE")
print("="*60)

# Create messy real-world data
np.random.seed(42)
df = pd.DataFrame({
    'customer_id': ['C001', 'C002', 'C001', 'C003', 'C004', 'C002', 'C005'],
    'age': ['25', '30', '25', 'unknown', '35', '30', '28'],
    'income': ['50000', '60000', '50000', '75000', '200000', '60000', '55000'],
    'city': ['NYC', 'LA', 'NYC', 'Chicago', 'NYC', 'LA', 'Houston'],
    'purchase_date': ['2024-01-01', '2024-01-02', '2024-01-01', '2024-01-03', '2024-01-04', '2024-01-02', '2024-01-05'],
    'amount': ['100.50', '200.75', '100.50', 'invalid', '150.00', '200.75', '175.50']
})

print("Original messy data:")
print(df)
print(f"\nShape: {df.shape}")

# Step 1: Remove duplicates
print("\n--- Step 1: Remove duplicates ---")
df_clean = df.drop_duplicates()
print(f"After removing duplicates: {df_clean.shape}")

# Step 2: Handle data types
print("\n--- Step 2: Convert data types ---")
df_clean['age'] = pd.to_numeric(df_clean['age'], errors='coerce')
df_clean['income'] = pd.to_numeric(df_clean['income'], errors='coerce')
df_clean['amount'] = pd.to_numeric(df_clean['amount'], errors='coerce')
df_clean['purchase_date'] = pd.to_datetime(df_clean['purchase_date'])
print(df_clean.dtypes)

# Step 3: Handle missing values
print("\n--- Step 3: Handle missing values ---")
print(f"Missing values:\n{df_clean.isnull().sum()}")
df_clean['age'] = df_clean['age'].fillna(df_clean['age'].median())
df_clean['amount'] = df_clean['amount'].fillna(df_clean['amount'].mean())
print(f"After filling:\n{df_clean.isnull().sum()}")

# Step 4: Handle outliers
print("\n--- Step 4: Handle outliers ---")
Q1 = df_clean['income'].quantile(0.25)
Q3 = df_clean['income'].quantile(0.75)
IQR = Q3 - Q1
lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR
print(f"Income outliers: {len(df_clean[(df_clean['income'] < lower) | (df_clean['income'] > upper)])}")
df_clean = df_clean[(df_clean['income'] >= lower) & (df_clean['income'] <= upper)]

# Step 5: Feature engineering
print("\n--- Step 5: Feature engineering ---")
df_clean['month'] = df_clean['purchase_date'].dt.month
df_clean['day_of_week'] = df_clean['purchase_date'].dt.day_name()

# Step 6: Encode categorical variables
print("\n--- Step 6: Encode categorical ---")
df_clean = pd.get_dummies(df_clean, columns=['city'], prefix='city', drop_first=True)

print("\nFinal cleaned data:")
print(df_clean)
print(f"\nFinal shape: {df_clean.shape}")
print(f"\nData types:\n{df_clean.dtypes}")


# ============================================================================
# KEY TAKEAWAYS
# ============================================================================

print("\n" + "="*60)
print("KEY TAKEAWAYS")
print("="*60)
print("""
1. DUPLICATES:
   - df.duplicated() - check for duplicates
   - df.drop_duplicates() - remove duplicates
   - subset=['col'] - check specific columns

2. DATA TYPES:
   - df.astype() - convert types
   - pd.to_numeric() - convert to numbers
   - pd.to_datetime() - convert to dates
   - errors='coerce' - handle conversion errors

3. MISSING VALUES:
   - df.isnull() - check for missing
   - df.fillna() - fill missing values
   - df.ffill(), df.bfill() - forward/backward fill
   - df.interpolate() - interpolate values

4. OUTLIERS:
   - IQR method: Q1 - 1.5*IQR, Q3 + 1.5*IQR
   - Z-score method: |z| > 3
   - Remove or cap outliers

5. NORMALIZATION:
   - Min-Max: (x - min) / (max - min)
   - Standardization: (x - mean) / std
   - Use for ML models

6. ENCODING:
   - Label encoding: map to numbers
   - One-hot encoding: pd.get_dummies()
   - drop_first=True - avoid multicollinearity

7. FEATURE ENGINEERING:
   - Create new features from existing
   - Extract date components
   - Binning continuous variables
   - Domain knowledge is key

8. VALIDATION:
   - Check ranges (age, salary)
   - Validate formats (email, phone)
   - Clean invalid data
   - Document assumptions

9. PIPELINE:
   - Remove duplicates
   - Convert data types
   - Handle missing values
   - Remove outliers
   - Engineer features
   - Encode categorical
   - Validate results
""")

print("\n✅ Lesson 25 Complete! You've mastered data cleaning!")
print("Next: Lesson 26 - Pandas Analysis")


