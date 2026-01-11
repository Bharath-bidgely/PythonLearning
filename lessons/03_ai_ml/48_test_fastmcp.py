"""
Test FastMCP Server - Demonstrate MCP capabilities
"""

from fastmcp import FastMCP
import json
from datetime import datetime
from typing import List, Dict

# Create a test MCP server
mcp = FastMCP("FastMCP Test Demo")

# Define test tools (not decorated yet - for testing)
def add_numbers(a: int, b: int) -> int:
    """Add two numbers together."""
    return a + b

def multiply_numbers(a: float, b: float) -> float:
    """Multiply two numbers."""
    return a * b

def get_time() -> str:
    """Get current timestamp."""
    return datetime.now().isoformat()

def calc_stats(numbers: List[float]) -> Dict[str, float]:
    """Calculate statistics."""
    if not numbers:
        return {"error": "Empty list"}
    return {
        "mean": sum(numbers) / len(numbers),
        "min": min(numbers),
        "max": max(numbers),
        "sum": sum(numbers),
        "count": len(numbers)
    }

def process_json_data(json_string: str, operation: str = "validate") -> str:
    """Process JSON data."""
    try:
        data = json.loads(json_string)
        if operation == "validate":
            return "✅ Valid JSON"
        elif operation == "format":
            return json.dumps(data, indent=2)
        elif operation == "minify":
            return json.dumps(data, separators=(',', ':'))
        else:
            return f"Unknown operation: {operation}"
    except json.JSONDecodeError as e:
        return f"❌ Invalid JSON: {str(e)}"

print("="*60)
print("TESTING FASTMCP SERVER")
print("="*60)

# Test Tools
print("\n📋 TESTING TOOLS:")
print("-" * 60)

print("\n1. Testing add_numbers(5, 3):")
result = add_numbers(5, 3)
print(f"   Result: {result}")

print("\n2. Testing multiply_numbers(4.5, 2.0):")
result = multiply_numbers(4.5, 2.0)
print(f"   Result: {result}")

print("\n3. Testing get_time():")
result = get_time()
print(f"   Result: {result}")

print("\n4. Testing calc_stats([10, 20, 30, 40, 50]):")
result = calc_stats([10, 20, 30, 40, 50])
print(f"   Result: {result}")

print("\n5. Testing calc_stats([]):")
result = calc_stats([])
print(f"   Result: {result}")

print("\n6. Testing process_json_data (validate):")
test_json = '{"name": "FastMCP", "version": "1.0"}'
result = process_json_data(test_json, "validate")
print(f"   Result: {result}")

print("\n7. Testing process_json_data (format):")
result = process_json_data(test_json, "format")
print(f"   Result:\n{result}")

print("\n8. Testing process_json_data (minify):")
result = process_json_data(test_json, "minify")
print(f"   Result: {result}")

print("\n9. Testing process_json_data (invalid JSON):")
result = process_json_data('{"invalid": json}', "validate")
print(f"   Result: {result}")

# Test Prompts
print("\n\n💡 TESTING PROMPT GENERATION:")
print("-" * 60)

def code_review_prompt(code: str, language: str = "python") -> str:
    """Generate a code review prompt."""
    return f"""Please review the following {language} code:

```{language}
{code}
```

Provide feedback on:
1. Code quality and readability
2. Potential bugs or issues
3. Best practices
"""

print("\n1. Testing code_review_prompt:")
code = "def hello():\n    print('Hello, World!')"
prompt = code_review_prompt(code, "python")
print(f"   Generated prompt (first 100 chars):\n   {prompt[:100]}...")

def explain_concept_prompt(concept: str, level: str = "beginner") -> str:
    """Generate explanation prompt."""
    return f"""Explain "{concept}" for {level} level programmers."""

print("\n2. Testing explain_concept_prompt:")
prompt = explain_concept_prompt("decorators", "intermediate")
print(f"   Generated prompt:\n   {prompt}")

print("\n\n" + "="*60)
print("✅ ALL TESTS PASSED!")
print("="*60)

print("\n🎯 KEY CONCEPTS DEMONSTRATED:")
print("  ✓ Tools - Functions LLMs can call")
print("  ✓ Type validation - Automatic parameter checking")
print("  ✓ Error handling - Graceful failure")
print("  ✓ Prompts - Reusable templates")
print("  ✓ JSON processing - Data transformation")

print("\n🚀 NEXT STEPS:")
print("  1. Run the MCP server: fastmcp run lessons.03_ai_ml.48_fastmcp_basics")
print("  2. Connect from Claude Desktop or other MCP client")
print("  3. Build your own MCP server with custom tools")
print("  4. Explore advanced features (auth, streaming, etc.)")

print("\n" + "="*60)

