"""
Example 1: Calculator MCP Server
=================================
A simple calculator that LLMs can use to perform calculations.

Run with: fastmcp run lessons.03_ai_ml.48_calculator_mcp
"""

from fastmcp import FastMCP
from typing import List
import math

# Create MCP server
mcp = FastMCP("Calculator MCP Server 🧮")


# ============================================================================
# BASIC ARITHMETIC TOOLS
# ============================================================================

@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers.

    Args:
        a: First number
        b: Second number

    Returns:
        Sum of a and b
    """
    return a + b


@mcp.tool()
def subtract(a: float, b: float) -> float:
    """Subtract b from a.

    Args:
        a: Number to subtract from
        b: Number to subtract

    Returns:
        Difference (a - b)
    """
    return a - b


@mcp.tool()
def multiply(a: float, b: float) -> float:
    """Multiply two numbers.

    Args:
        a: First number
        b: Second number

    Returns:
        Product of a and b
    """
    return a * b


@mcp.tool()
def divide(a: float, b: float) -> float:
    """Divide a by b.

    Args:
        a: Numerator
        b: Denominator

    Returns:
        Quotient (a / b)

    Raises:
        ValueError: If b is zero
    """
    if b == 0:
        raise ValueError("Cannot divide by zero!")
    return a / b


@mcp.tool()
def power(base: float, exponent: float) -> float:
    """Raise base to the power of exponent.

    Args:
        base: Base number
        exponent: Exponent

    Returns:
        base^exponent
    """
    return base ** exponent


@mcp.tool()
def square_root(n: float) -> float:
    """Calculate square root.

    Args:
        n: Number to find square root of

    Returns:
        Square root of n

    Raises:
        ValueError: If n is negative
    """
    if n < 0:
        raise ValueError("Cannot calculate square root of negative number!")
    return math.sqrt(n)


# ============================================================================
# ADVANCED MATH TOOLS
# ============================================================================

@mcp.tool()
def factorial(n: int) -> int:
    """Calculate factorial of n.

    Args:
        n: Non-negative integer

    Returns:
        n! (factorial of n)

    Raises:
        ValueError: If n is negative
    """
    if n < 0:
        raise ValueError("Factorial not defined for negative numbers!")
    return math.factorial(n)


@mcp.tool()
def percentage(value: float, total: float) -> float:
    """Calculate what percentage value is of total.

    Args:
        value: The value
        total: The total

    Returns:
        Percentage (0-100)
    """
    if total == 0:
        raise ValueError("Total cannot be zero!")
    return (value / total) * 100




@mcp.tool()
def median(numbers: List[float]) -> float:
    """Calculate median of a list of numbers.

    Args:
        numbers: List of numbers

    Returns:
        Median value
    """
    if not numbers:
        raise ValueError("Cannot calculate median of empty list!")

    sorted_numbers = sorted(numbers)
    n = len(sorted_numbers)

    if n % 2 == 0:
        # Even number of elements - average of middle two
        return (sorted_numbers[n//2 - 1] + sorted_numbers[n//2]) / 2
    else:
        # Odd number of elements - middle element
        return sorted_numbers[n//2]


@mcp.tool()
def standard_deviation(numbers: List[float]) -> float:
    """Calculate standard deviation of a list of numbers.

    Args:
        numbers: List of numbers

    Returns:
        Standard deviation
    """
    if not numbers:
        raise ValueError("Cannot calculate standard deviation of empty list!")

    mean = sum(numbers) / len(numbers)
    variance = sum((x - mean) ** 2 for x in numbers) / len(numbers)
    return math.sqrt(variance)


# ============================================================================
# RESOURCES - Calculator Information
# ============================================================================

@mcp.resource("calculator://capabilities")
def get_capabilities() -> str:
    """Get calculator capabilities.

    Returns:
        JSON string describing available operations
    """
    import json
    capabilities = {
        "basic_operations": ["add", "subtract", "multiply", "divide"],
        "advanced_operations": ["power", "square_root", "factorial"],
        "statistics": ["average", "median", "standard_deviation"],
        "utilities": ["percentage"],
        "max_factorial": 170,  # Limit for factorial
        "precision": "double precision floating point"
    }
    return json.dumps(capabilities, indent=2)


@mcp.resource("calculator://constants")
def get_constants() -> str:
    """Get mathematical constants.

    Returns:
        JSON string with mathematical constants
    """
    import json
    constants = {
        "pi": math.pi,
        "e": math.e,
        "tau": math.tau,
        "inf": "infinity",
        "golden_ratio": (1 + math.sqrt(5)) / 2
    }
    return json.dumps(constants, indent=2)


# ============================================================================
# PROMPTS - Calculator Usage
# ============================================================================

@mcp.prompt()
def solve_math_problem(problem: str) -> str:
    """Generate a prompt to solve a math problem.

    Args:
        problem: Description of the math problem

    Returns:
        Formatted prompt for solving the problem
    """
    return f"""Please solve the following math problem using the calculator tools:

Problem: {problem}

Steps:
1. Break down the problem into smaller calculations
2. Use the appropriate calculator tools for each step
3. Show your work
4. Provide the final answer

Available tools: add, subtract, multiply, divide, power, square_root,
                factorial, percentage, average, median, standard_deviation
"""


@mcp.prompt()
def explain_calculation(operation: str, result: float) -> str:
    """Generate a prompt to explain a calculation.

    Args:
        operation: The operation performed
        result: The result obtained

    Returns:
        Formatted prompt for explanation
    """
    return f"""Please explain the following calculation:

Operation: {operation}
Result: {result}

Provide:
1. What this operation does
2. When it's commonly used
3. Any important properties or limitations
4. A real-world example
"""


# ============================================================================
# MAIN - Run the Server
# ============================================================================

if __name__ == "__main__":
    print("="*60)
    print("🧮 CALCULATOR MCP SERVER")
    print("="*60)
    print("\nThis MCP server provides mathematical calculation tools")
    print("that LLMs can use to perform accurate computations.")
    print("\n📋 Available Tools:")
    print("  Basic: add, subtract, multiply, divide")
    print("  Advanced: power, square_root, factorial")
    print("  Statistics: average, median, standard_deviation")
    print("  Utilities: percentage")
    print("\n📚 Resources:")
    print("  calculator://capabilities - List of capabilities")
    print("  calculator://constants - Mathematical constants")
    print("\n💡 Prompts:")
    print("  solve_math_problem - Help solve math problems")
    print("  explain_calculation - Explain calculations")
    print("\n🚀 Run with:")
    print("  fastmcp run lessons.03_ai_ml.48_calculator_mcp")
    print("="*60)

    # Run the server
    mcp.run()

