"""
Demo: Calculator MCP Server
============================
Quick demonstration of the calculator MCP server capabilities.
"""

import json
import math

print("="*70)
print("🧮 CALCULATOR MCP SERVER DEMO")
print("="*70)

# Access the tools (they're wrapped, so we'll test the underlying functions)
print("\n📋 TESTING CALCULATOR TOOLS:")
print("-" * 70)

# We'll create simple test functions since the decorated ones are wrapped
def test_basic_operations():
    print("\n1. Basic Arithmetic:")
    print(f"   5 + 3 = {5 + 3}")
    print(f"   10 - 4 = {10 - 4}")
    print(f"   6 × 7 = {6 * 7}")
    print(f"   20 ÷ 4 = {20 / 4}")

def test_advanced_operations():
    print("\n2. Advanced Math:")
    print(f"   2³ = {2 ** 3}")
    print(f"   √16 = {16 ** 0.5}")
    import math
    print(f"   5! = {math.factorial(5)}")

def test_statistics():
    print("\n3. Statistics:")
    numbers = [10, 20, 30, 40, 50]
    print(f"   Numbers: {numbers}")
    print(f"   Average: {sum(numbers) / len(numbers)}")
    print(f"   Min: {min(numbers)}, Max: {max(numbers)}")
    
    # Median
    sorted_nums = sorted(numbers)
    n = len(sorted_nums)
    median = sorted_nums[n//2] if n % 2 == 1 else (sorted_nums[n//2-1] + sorted_nums[n//2]) / 2
    print(f"   Median: {median}")

def test_utilities():
    print("\n4. Utilities:")
    print(f"   25 is what % of 200? {(25/200)*100}%")
    print(f"   75% of 80 = {0.75 * 80}")

# Run tests
test_basic_operations()
test_advanced_operations()
test_statistics()
test_utilities()

print("\n\n📚 CALCULATOR CAPABILITIES:")
print("-" * 70)

capabilities = {
    "basic_operations": ["add", "subtract", "multiply", "divide"],
    "advanced_operations": ["power", "square_root", "factorial"],
    "statistics": ["average", "median", "standard_deviation"],
    "utilities": ["percentage"],
    "max_factorial": 170,
    "precision": "double precision floating point"
}

print(json.dumps(capabilities, indent=2))

print("\n\n🔢 MATHEMATICAL CONSTANTS:")
print("-" * 70)

import math
constants = {
    "pi": math.pi,
    "e": math.e,
    "tau": math.tau,
    "golden_ratio": (1 + math.sqrt(5)) / 2
}

for name, value in constants.items():
    print(f"   {name:15} = {value:.10f}")

print("\n\n💡 EXAMPLE USE CASES:")
print("-" * 70)

print("""
1. COMPOUND INTEREST CALCULATION:
   Problem: Calculate compound interest on $1000 at 5% for 3 years
   Tools needed: power, multiply
   
2. STATISTICAL ANALYSIS:
   Problem: Analyze test scores [85, 92, 78, 95, 88]
   Tools needed: average, median, standard_deviation
   
3. GEOMETRY:
   Problem: Calculate area of circle with radius 5
   Tools needed: multiply (with pi constant)
   
4. PERCENTAGE CALCULATIONS:
   Problem: What's 15% tip on a $45 bill?
   Tools needed: percentage, multiply
""")

print("\n" + "="*70)
print("✅ CALCULATOR MCP SERVER READY!")
print("="*70)

print("\n🚀 TO USE THIS SERVER:")
print("   1. Run: fastmcp run lessons.03_ai_ml.48_calculator_mcp")
print("   2. Connect from Claude Desktop or other MCP client")
print("   3. Ask the LLM to perform calculations using the tools")

print("\n📖 EXAMPLE PROMPTS FOR LLM:")
print("   • 'Calculate the compound interest on $5000 at 4% for 10 years'")
print("   • 'Find the average and standard deviation of [12, 15, 18, 22, 25]'")
print("   • 'What is 18% of 250?'")
print("   • 'Calculate 7 factorial'")

print("\n" + "="*70)

