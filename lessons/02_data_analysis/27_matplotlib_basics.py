"""
Lesson 27: Matplotlib Basics
=============================
Learn data visualization with Matplotlib!

Topics:
- Line plots and scatter plots
- Bar charts and histograms
- Pie charts and box plots
- Subplots and layouts
- Customization (colors, labels, legends)
- Saving figures
- Real-world examples
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# Use non-interactive backend for saving figures
import matplotlib
matplotlib.use('Agg')

print("="*60)
print("LESSON 27: MATPLOTLIB BASICS")
print("="*60)
print("\nNote: Figures will be saved to /tmp/ directory")
print("You can view them with an image viewer.\n")

# ============================================================================
# 1. LINE PLOTS
# ============================================================================

print("="*60)
print("1. LINE PLOTS")
print("="*60)

# Simple line plot
x = np.linspace(0, 10, 100)
y = np.sin(x)

plt.figure(figsize=(10, 6))
plt.plot(x, y)
plt.title('Simple Sine Wave')
plt.xlabel('X axis')
plt.ylabel('Y axis')
plt.grid(True)
plt.savefig('/tmp/01_simple_line.png', dpi=150, bbox_inches='tight')
plt.close()
print("✅ Saved: /tmp/01_simple_line.png")

# Multiple lines
plt.figure(figsize=(10, 6))
plt.plot(x, np.sin(x), label='sin(x)', linewidth=2)
plt.plot(x, np.cos(x), label='cos(x)', linewidth=2)
plt.plot(x, np.sin(x) * np.cos(x), label='sin(x)*cos(x)', linewidth=2)
plt.title('Multiple Functions')
plt.xlabel('X')
plt.ylabel('Y')
plt.legend()
plt.grid(True, alpha=0.3)
plt.savefig('/tmp/02_multiple_lines.png', dpi=150, bbox_inches='tight')
plt.close()
print("✅ Saved: /tmp/02_multiple_lines.png")

# Line styles and colors
plt.figure(figsize=(10, 6))
plt.plot(x, np.sin(x), 'r-', label='solid red', linewidth=2)
plt.plot(x, np.sin(x) + 1, 'b--', label='dashed blue', linewidth=2)
plt.plot(x, np.sin(x) + 2, 'g-.', label='dash-dot green', linewidth=2)
plt.plot(x, np.sin(x) + 3, 'm:', label='dotted magenta', linewidth=2)
plt.title('Line Styles and Colors')
plt.xlabel('X')
plt.ylabel('Y')
plt.legend()
plt.grid(True, alpha=0.3)
plt.savefig('/tmp/03_line_styles.png', dpi=150, bbox_inches='tight')
plt.close()
print("✅ Saved: /tmp/03_line_styles.png")


# ============================================================================
# 2. SCATTER PLOTS
# ============================================================================

print("\n" + "="*60)
print("2. SCATTER PLOTS")
print("="*60)

# Simple scatter plot
np.random.seed(42)
x = np.random.randn(100)
y = 2 * x + np.random.randn(100) * 0.5

plt.figure(figsize=(10, 6))
plt.scatter(x, y, alpha=0.6)
plt.title('Simple Scatter Plot')
plt.xlabel('X')
plt.ylabel('Y')
plt.grid(True, alpha=0.3)
plt.savefig('/tmp/04_scatter.png', dpi=150, bbox_inches='tight')
plt.close()
print("✅ Saved: /tmp/04_scatter.png")

# Scatter with colors and sizes
sizes = np.random.randint(20, 200, 100)
colors = np.random.rand(100)

plt.figure(figsize=(10, 6))
scatter = plt.scatter(x, y, s=sizes, c=colors, alpha=0.6, cmap='viridis')
plt.colorbar(scatter, label='Color value')
plt.title('Scatter Plot with Colors and Sizes')
plt.xlabel('X')
plt.ylabel('Y')
plt.grid(True, alpha=0.3)
plt.savefig('/tmp/05_scatter_advanced.png', dpi=150, bbox_inches='tight')
plt.close()
print("✅ Saved: /tmp/05_scatter_advanced.png")


# ============================================================================
# 3. BAR CHARTS
# ============================================================================

print("\n" + "="*60)
print("3. BAR CHARTS")
print("="*60)

# Simple bar chart
categories = ['A', 'B', 'C', 'D', 'E']
values = [23, 45, 56, 78, 32]

plt.figure(figsize=(10, 6))
plt.bar(categories, values, color='steelblue', alpha=0.7)
plt.title('Simple Bar Chart')
plt.xlabel('Category')
plt.ylabel('Value')
plt.grid(True, alpha=0.3, axis='y')
plt.savefig('/tmp/06_bar_chart.png', dpi=150, bbox_inches='tight')
plt.close()
print("✅ Saved: /tmp/06_bar_chart.png")

# Grouped bar chart
x = np.arange(len(categories))
values1 = [23, 45, 56, 78, 32]
values2 = [34, 38, 62, 71, 28]
width = 0.35

plt.figure(figsize=(10, 6))
plt.bar(x - width/2, values1, width, label='Group 1', alpha=0.8)
plt.bar(x + width/2, values2, width, label='Group 2', alpha=0.8)
plt.title('Grouped Bar Chart')
plt.xlabel('Category')
plt.ylabel('Value')
plt.xticks(x, categories)
plt.legend()
plt.grid(True, alpha=0.3, axis='y')
plt.savefig('/tmp/07_grouped_bar.png', dpi=150, bbox_inches='tight')
plt.close()
print("✅ Saved: /tmp/07_grouped_bar.png")


# Horizontal bar chart
plt.figure(figsize=(10, 6))
plt.barh(categories, values, color='coral', alpha=0.7)
plt.title('Horizontal Bar Chart')
plt.xlabel('Value')
plt.ylabel('Category')
plt.grid(True, alpha=0.3, axis='x')
plt.savefig('/tmp/08_horizontal_bar.png', dpi=150, bbox_inches='tight')
plt.close()
print("✅ Saved: /tmp/08_horizontal_bar.png")


# ============================================================================
# 4. HISTOGRAMS
# ============================================================================

print("\n" + "="*60)
print("4. HISTOGRAMS")
print("="*60)

# Simple histogram
data = np.random.randn(1000)

plt.figure(figsize=(10, 6))
plt.hist(data, bins=30, color='skyblue', edgecolor='black', alpha=0.7)
plt.title('Simple Histogram')
plt.xlabel('Value')
plt.ylabel('Frequency')
plt.grid(True, alpha=0.3, axis='y')
plt.savefig('/tmp/09_histogram.png', dpi=150, bbox_inches='tight')
plt.close()
print("✅ Saved: /tmp/09_histogram.png")

# Multiple histograms
data1 = np.random.randn(1000)
data2 = np.random.randn(1000) + 2

plt.figure(figsize=(10, 6))
plt.hist(data1, bins=30, alpha=0.5, label='Data 1', color='blue')
plt.hist(data2, bins=30, alpha=0.5, label='Data 2', color='red')
plt.title('Overlapping Histograms')
plt.xlabel('Value')
plt.ylabel('Frequency')
plt.legend()
plt.grid(True, alpha=0.3, axis='y')
plt.savefig('/tmp/10_histogram_multiple.png', dpi=150, bbox_inches='tight')
plt.close()
print("✅ Saved: /tmp/10_histogram_multiple.png")


# ============================================================================
# 5. PIE CHARTS
# ============================================================================

print("\n" + "="*60)
print("5. PIE CHARTS")
print("="*60)

# Simple pie chart
sizes = [30, 25, 20, 15, 10]
labels = ['A', 'B', 'C', 'D', 'E']
colors = ['#ff9999', '#66b3ff', '#99ff99', '#ffcc99', '#ff99cc']

plt.figure(figsize=(10, 8))
plt.pie(sizes, labels=labels, colors=colors, autopct='%1.1f%%', startangle=90)
plt.title('Simple Pie Chart')
plt.axis('equal')
plt.savefig('/tmp/11_pie_chart.png', dpi=150, bbox_inches='tight')
plt.close()
print("✅ Saved: /tmp/11_pie_chart.png")

# Exploded pie chart
explode = (0.1, 0, 0, 0, 0)  # Explode first slice

plt.figure(figsize=(10, 8))
plt.pie(sizes, explode=explode, labels=labels, colors=colors,
        autopct='%1.1f%%', shadow=True, startangle=90)
plt.title('Exploded Pie Chart')
plt.axis('equal')
plt.savefig('/tmp/12_pie_exploded.png', dpi=150, bbox_inches='tight')
plt.close()
print("✅ Saved: /tmp/12_pie_exploded.png")


# ============================================================================
# 6. BOX PLOTS
# ============================================================================

print("\n" + "="*60)
print("6. BOX PLOTS")
print("="*60)

# Simple box plot
data = [np.random.normal(0, std, 100) for std in range(1, 5)]

plt.figure(figsize=(10, 6))
plt.boxplot(data, labels=['Group 1', 'Group 2', 'Group 3', 'Group 4'])
plt.title('Box Plot')
plt.xlabel('Group')
plt.ylabel('Value')
plt.grid(True, alpha=0.3, axis='y')
plt.savefig('/tmp/13_boxplot.png', dpi=150, bbox_inches='tight')
plt.close()
print("✅ Saved: /tmp/13_boxplot.png")


# ============================================================================
# 7. SUBPLOTS
# ============================================================================

print("\n" + "="*60)
print("7. SUBPLOTS")
print("="*60)

# 2x2 subplots
fig, axes = plt.subplots(2, 2, figsize=(12, 10))

# Subplot 1: Line plot
x = np.linspace(0, 10, 100)
axes[0, 0].plot(x, np.sin(x), 'b-')
axes[0, 0].set_title('Line Plot')
axes[0, 0].set_xlabel('X')
axes[0, 0].set_ylabel('sin(x)')
axes[0, 0].grid(True, alpha=0.3)

# Subplot 2: Scatter plot
x_scatter = np.random.randn(50)
y_scatter = np.random.randn(50)
axes[0, 1].scatter(x_scatter, y_scatter, alpha=0.6)
axes[0, 1].set_title('Scatter Plot')
axes[0, 1].set_xlabel('X')
axes[0, 1].set_ylabel('Y')
axes[0, 1].grid(True, alpha=0.3)

# Subplot 3: Bar chart
categories = ['A', 'B', 'C', 'D']
values = [23, 45, 56, 78]
axes[1, 0].bar(categories, values, color='green', alpha=0.7)
axes[1, 0].set_title('Bar Chart')
axes[1, 0].set_xlabel('Category')
axes[1, 0].set_ylabel('Value')
axes[1, 0].grid(True, alpha=0.3, axis='y')

# Subplot 4: Histogram
data = np.random.randn(1000)
axes[1, 1].hist(data, bins=30, color='orange', alpha=0.7)
axes[1, 1].set_title('Histogram')
axes[1, 1].set_xlabel('Value')
axes[1, 1].set_ylabel('Frequency')
axes[1, 1].grid(True, alpha=0.3, axis='y')

plt.tight_layout()
plt.savefig('/tmp/14_subplots.png', dpi=150, bbox_inches='tight')
plt.close()
print("✅ Saved: /tmp/14_subplots.png")



# ============================================================================
# 8. CUSTOMIZATION
# ============================================================================

print("\n" + "="*60)
print("8. CUSTOMIZATION")
print("="*60)

# Highly customized plot
x = np.linspace(0, 10, 100)
y1 = np.sin(x)
y2 = np.cos(x)

plt.figure(figsize=(12, 7))
plt.plot(x, y1, 'b-', linewidth=2.5, label='sin(x)', marker='o',
         markevery=10, markersize=8)
plt.plot(x, y2, 'r--', linewidth=2.5, label='cos(x)', marker='s',
         markevery=10, markersize=8)

plt.title('Highly Customized Plot', fontsize=18, fontweight='bold', pad=20)
plt.xlabel('X axis', fontsize=14, fontweight='bold')
plt.ylabel('Y axis', fontsize=14, fontweight='bold')
plt.legend(fontsize=12, loc='upper right', framealpha=0.9)
plt.grid(True, alpha=0.3, linestyle='--', linewidth=0.5)
plt.xlim(0, 10)
plt.ylim(-1.5, 1.5)
plt.xticks(fontsize=11)
plt.yticks(fontsize=11)

# Add annotations
plt.annotate('Maximum', xy=(np.pi/2, 1), xytext=(np.pi/2 + 1, 1.3),
            arrowprops=dict(arrowstyle='->', color='black', lw=1.5),
            fontsize=12, fontweight='bold')

plt.savefig('/tmp/15_customized.png', dpi=150, bbox_inches='tight')
plt.close()
print("✅ Saved: /tmp/15_customized.png")


# ============================================================================
# 9. REAL-WORLD EXAMPLE: STOCK PRICE VISUALIZATION
# ============================================================================

print("\n" + "="*60)
print("9. REAL-WORLD EXAMPLE: STOCK PRICES")
print("="*60)

# Generate synthetic stock data
np.random.seed(42)
dates = pd.date_range('2024-01-01', periods=365, freq='D')
price = 100
prices = []

for _ in range(365):
    change = np.random.randn() * 2
    price = max(price + change, 50)  # Don't go below 50
    prices.append(price)

stock_data = pd.DataFrame({
    'Date': dates,
    'Price': prices
})

# Calculate moving averages
stock_data['MA_7'] = stock_data['Price'].rolling(window=7).mean()
stock_data['MA_30'] = stock_data['Price'].rolling(window=30).mean()

# Create comprehensive stock chart
fig, axes = plt.subplots(3, 1, figsize=(14, 12))

# Plot 1: Price with moving averages
axes[0].plot(stock_data['Date'], stock_data['Price'],
            label='Price', linewidth=1.5, alpha=0.7)
axes[0].plot(stock_data['Date'], stock_data['MA_7'],
            label='7-day MA', linewidth=2, linestyle='--')
axes[0].plot(stock_data['Date'], stock_data['MA_30'],
            label='30-day MA', linewidth=2, linestyle='--')
axes[0].set_title('Stock Price with Moving Averages', fontsize=16, fontweight='bold')
axes[0].set_xlabel('Date', fontsize=12)
axes[0].set_ylabel('Price ($)', fontsize=12)
axes[0].legend(fontsize=10)
axes[0].grid(True, alpha=0.3)

# Plot 2: Daily returns
stock_data['Returns'] = stock_data['Price'].pct_change() * 100
axes[1].bar(stock_data['Date'], stock_data['Returns'],
           color=['green' if x > 0 else 'red' for x in stock_data['Returns']],
           alpha=0.6, width=1)
axes[1].set_title('Daily Returns (%)', fontsize=16, fontweight='bold')
axes[1].set_xlabel('Date', fontsize=12)
axes[1].set_ylabel('Return (%)', fontsize=12)
axes[1].axhline(y=0, color='black', linestyle='-', linewidth=0.5)
axes[1].grid(True, alpha=0.3, axis='y')

# Plot 3: Volume (simulated)
stock_data['Volume'] = np.random.randint(1000000, 5000000, 365)
axes[2].bar(stock_data['Date'], stock_data['Volume'],
           color='steelblue', alpha=0.6, width=1)
axes[2].set_title('Trading Volume', fontsize=16, fontweight='bold')
axes[2].set_xlabel('Date', fontsize=12)
axes[2].set_ylabel('Volume', fontsize=12)
axes[2].grid(True, alpha=0.3, axis='y')

plt.tight_layout()
plt.savefig('/tmp/16_stock_analysis.png', dpi=150, bbox_inches='tight')
plt.close()
print("✅ Saved: /tmp/16_stock_analysis.png")

# Summary statistics
print("\nStock Statistics:")
print(f"Starting Price: ${stock_data['Price'].iloc[0]:.2f}")
print(f"Ending Price: ${stock_data['Price'].iloc[-1]:.2f}")
print(f"Total Return: {((stock_data['Price'].iloc[-1] / stock_data['Price'].iloc[0]) - 1) * 100:.2f}%")
print(f"Max Price: ${stock_data['Price'].max():.2f}")
print(f"Min Price: ${stock_data['Price'].min():.2f}")
print(f"Average Daily Return: {stock_data['Returns'].mean():.2f}%")
print(f"Volatility (Std Dev): {stock_data['Returns'].std():.2f}%")


# ============================================================================
# 10. REAL-WORLD EXAMPLE: SALES DASHBOARD
# ============================================================================

print("\n" + "="*60)
print("10. REAL-WORLD EXAMPLE: SALES DASHBOARD")
print("="*60)

# Generate sales data
np.random.seed(42)
sales_data = pd.DataFrame({
    'Product': ['Laptop', 'Phone', 'Tablet', 'Watch', 'Headphones'],
    'Q1': [120, 200, 150, 80, 90],
    'Q2': [135, 220, 160, 95, 100],
    'Q3': [150, 210, 170, 100, 110],
    'Q4': [180, 250, 190, 120, 130]
})

sales_data['Total'] = sales_data[['Q1', 'Q2', 'Q3', 'Q4']].sum(axis=1)

# Create dashboard
fig = plt.figure(figsize=(16, 10))
gs = fig.add_gridspec(3, 3, hspace=0.3, wspace=0.3)

# Plot 1: Total sales by product (bar chart)
ax1 = fig.add_subplot(gs[0, :2])
ax1.bar(sales_data['Product'], sales_data['Total'], color='steelblue', alpha=0.7)
ax1.set_title('Total Sales by Product', fontsize=14, fontweight='bold')
ax1.set_ylabel('Units Sold', fontsize=11)
ax1.grid(True, alpha=0.3, axis='y')

# Plot 2: Market share (pie chart)
ax2 = fig.add_subplot(gs[0, 2])
ax2.pie(sales_data['Total'], labels=sales_data['Product'], autopct='%1.1f%%',
        startangle=90)
ax2.set_title('Market Share', fontsize=14, fontweight='bold')

# Plot 3: Quarterly trend (line plot)
ax3 = fig.add_subplot(gs[1, :])
quarters = ['Q1', 'Q2', 'Q3', 'Q4']
for idx, row in sales_data.iterrows():
    ax3.plot(quarters, [row['Q1'], row['Q2'], row['Q3'], row['Q4']],
            marker='o', linewidth=2, label=row['Product'])
ax3.set_title('Quarterly Sales Trend', fontsize=14, fontweight='bold')
ax3.set_xlabel('Quarter', fontsize=11)
ax3.set_ylabel('Units Sold', fontsize=11)
ax3.legend(fontsize=9)
ax3.grid(True, alpha=0.3)

# Plot 4: Q4 vs Q1 growth (horizontal bar)
ax4 = fig.add_subplot(gs[2, :])
growth = ((sales_data['Q4'] - sales_data['Q1']) / sales_data['Q1'] * 100)
colors = ['green' if x > 0 else 'red' for x in growth]
ax4.barh(sales_data['Product'], growth, color=colors, alpha=0.7)
ax4.set_title('Q4 vs Q1 Growth (%)', fontsize=14, fontweight='bold')
ax4.set_xlabel('Growth (%)', fontsize=11)
ax4.axvline(x=0, color='black', linestyle='-', linewidth=0.5)
ax4.grid(True, alpha=0.3, axis='x')

plt.savefig('/tmp/17_sales_dashboard.png', dpi=150, bbox_inches='tight')
plt.close()
print("✅ Saved: /tmp/17_sales_dashboard.png")

print("\nSales Summary:")
print(sales_data.to_string(index=False))
print(f"\nTotal Units Sold: {sales_data['Total'].sum()}")
print(f"Best Seller: {sales_data.loc[sales_data['Total'].idxmax(), 'Product']}")
print(f"Highest Growth: {sales_data.loc[growth.idxmax(), 'Product']} ({growth.max():.1f}%)")


# ============================================================================
# KEY TAKEAWAYS
# ============================================================================

print("\n" + "="*60)
print("KEY TAKEAWAYS")
print("="*60)
print("""
1. LINE PLOTS:
   - plt.plot(x, y) - basic line plot
   - Multiple lines with labels and legend
   - Line styles: '-', '--', '-.', ':'
   - Colors: 'r', 'g', 'b', 'k', etc.

2. SCATTER PLOTS:
   - plt.scatter(x, y) - scatter plot
   - s= for sizes, c= for colors
   - alpha= for transparency
   - cmap= for color maps

3. BAR CHARTS:
   - plt.bar() - vertical bars
   - plt.barh() - horizontal bars
   - Grouped bars with width offset
   - Good for categorical data

4. HISTOGRAMS:
   - plt.hist(data, bins=30) - distribution
   - bins= controls granularity
   - Overlapping with alpha
   - Shows data distribution

5. PIE CHARTS:
   - plt.pie(sizes, labels=labels)
   - autopct= for percentages
   - explode= to highlight slices
   - Use sparingly (hard to compare)

6. BOX PLOTS:
   - plt.boxplot(data) - show quartiles
   - Shows median, Q1, Q3, outliers
   - Great for comparing distributions

7. SUBPLOTS:
   - fig, axes = plt.subplots(rows, cols)
   - axes[i, j] to access each subplot
   - plt.tight_layout() for spacing
   - Create dashboards!

8. CUSTOMIZATION:
   - title, xlabel, ylabel
   - legend, grid, colors
   - fontsize, linewidth, alpha
   - annotations with arrows

9. SAVING FIGURES:
   - plt.savefig('file.png')
   - dpi= for resolution
   - bbox_inches='tight' to avoid clipping
   - Formats: png, jpg, pdf, svg

10. BEST PRACTICES:
    - Always label axes and add titles
    - Use legends for multiple series
    - Choose appropriate chart types
    - Keep it simple and clear
    - Use colors meaningfully
    - Add grid for readability
""")

print("\n✅ Lesson 27 Complete! You've mastered Matplotlib basics!")
print("\nAll figures saved to /tmp/ directory:")
print("  01_simple_line.png - 17_sales_dashboard.png")
print("\nNext: Lesson 28 - Seaborn (Advanced Visualization)")

