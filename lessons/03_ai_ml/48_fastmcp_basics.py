"""
Lesson 48: FastMCP Basics - Model Context Protocol
===================================================
Learn to build MCP servers that LLMs can interact with!

Topics:
- What is MCP (Model Context Protocol)?
- Creating FastMCP servers
- Tools - Functions LLMs can call
- Resources - Data LLMs can access
- Prompts - Reusable LLM templates
- Context injection
- Running and testing MCP servers

FastMCP is the FastAPI of MCP - simple, Pythonic, production-ready!
"""

from fastmcp import FastMCP
import json
from datetime import datetime
from typing import List, Dict

# ============================================================================
# 1. CREATE FASTMCP SERVER
# ============================================================================

print("="*60)
print("LESSON 48: FASTMCP BASICS")
print("="*60)
print("\nFastMCP - The Model Context Protocol Framework")
print("Build servers that LLMs can interact with!")
print("="*60)

# Create MCP server (like FastAPI app)
mcp = FastMCP("Learning MCP 🚀")

# ============================================================================
# 2. TOOLS - Functions LLMs Can Call
# ============================================================================

@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers together.

    Args:
        a: First number
        b: Second number

    Returns:
        The sum of a and b
    """
    return a + b


@mcp.tool()
def multiply(a: float, b: float) -> float:
    """Multiply two numbers.

    Args:
        a: First number
        b: Second number

    Returns:
        The product of a and b
    """
    return a * b


@mcp.tool()
def get_current_time() -> str:
    """Get the current date and time.

    Returns:
        Current timestamp in ISO format
    """
    return datetime.now().isoformat()


@mcp.tool()
def calculate_stats(numbers: List[float]) -> Dict[str, float]:
    """Calculate statistics for a list of numbers.

    Args:
        numbers: List of numbers to analyze

    Returns:
        Dictionary with mean, min, max, and sum
    """
    if not numbers:
        return {"error": "Empty list provided"}

    return {
        "mean": sum(numbers) / len(numbers),
        "min": min(numbers),
        "max": max(numbers),
        "sum": sum(numbers),
        "count": len(numbers)
    }


@mcp.tool()
def search_python_docs(query: str) -> str:
    """Search Python documentation (mock implementation).

    Args:
        query: Search query

    Returns:
        Mock search results
    """
    # In real implementation, this would search actual docs
    mock_results = {
        "list": "Lists are mutable sequences, typically used to store collections of homogeneous items.",
        "dict": "Dictionaries are mutable mappings from keys to values.",
        "function": "Functions are defined using the 'def' keyword.",
        "class": "Classes provide a means of bundling data and functionality together."
    }

    result = mock_results.get(query.lower(), f"No results found for '{query}'")
    return f"Python Docs: {result}"


# ============================================================================
# 3. RESOURCES - Data LLMs Can Access
# ============================================================================

@mcp.resource("config://app")
def get_app_config() -> str:
    """Get application configuration.

    Resources are like GET endpoints - they provide data to LLMs.
    """
    config = {
        "app_name": "FastMCP Learning",
        "version": "1.0.0",
        "environment": "development",
        "features": ["tools", "resources", "prompts"]
    }
    return json.dumps(config, indent=2)


@mcp.resource("data://users")
def get_users_data() -> str:
    """Get user data (mock).

    Returns:
        JSON string of user data
    """
    users = [
        {"id": 1, "name": "Alice", "role": "admin"},
        {"id": 2, "name": "Bob", "role": "user"},
        {"id": 3, "name": "Charlie", "role": "user"}
    ]
    return json.dumps(users, indent=2)


@mcp.resource("stats://system")
def get_system_stats() -> str:
    """Get system statistics.

    Returns:
        JSON string of system stats
    """
    stats = {
        "timestamp": datetime.now().isoformat(),
        "tools_count": 5,
        "resources_count": 3,
        "status": "healthy"
    }
    return json.dumps(stats, indent=2)


# ============================================================================
# 4. PROMPTS - Reusable LLM Templates
# ============================================================================

@mcp.prompt()
def code_review_prompt(code: str, language: str = "python") -> str:
    """Generate a code review prompt.

    Args:
        code: The code to review
        language: Programming language (default: python)

    Returns:
        Formatted prompt for code review
    """
    return f"""Please review the following {language} code:

```{language}
{code}
```

Provide feedback on:
1. Code quality and readability
2. Potential bugs or issues
3. Performance considerations
4. Best practices
5. Suggestions for improvement
"""


@mcp.prompt()
def explain_concept_prompt(concept: str, level: str = "beginner") -> str:
    """Generate a prompt to explain a programming concept.

    Args:
        concept: The concept to explain
        level: Difficulty level (beginner, intermediate, advanced)

    Returns:
        Formatted prompt for explanation
    """
    return f"""Explain the concept of "{concept}" in programming.

Target audience: {level} level
Please include:
- Clear definition
- Real-world analogy
- Simple code example
- Common use cases
- Common pitfalls to avoid

Keep the explanation appropriate for a {level} programmer.
"""


@mcp.prompt()
def debug_help_prompt(error_message: str, code_snippet: str = "") -> str:
    """Generate a debugging help prompt.

    Args:
        error_message: The error message
        code_snippet: Optional code that caused the error

    Returns:
        Formatted debugging prompt
    """
    prompt = f"""I'm encountering the following error:

Error: {error_message}
"""

    if code_snippet:
        prompt += f"""
Code that caused the error:
```python
{code_snippet}
```
"""

    prompt += """
Please help me:
1. Understand what this error means
2. Identify the root cause
3. Provide a solution
4. Suggest how to prevent this in the future
"""

    return prompt


# ============================================================================
# 5. CONTEXT INJECTION - Access MCP Context
# ============================================================================

from fastmcp import Context

@mcp.tool()
async def get_server_info(ctx: Context) -> Dict[str, str]:
    """Get information about the MCP server.

    The Context object is automatically injected by FastMCP.
    It provides access to server metadata and capabilities.

    Args:
        ctx: FastMCP context (automatically injected)

    Returns:
        Server information
    """
    return {
        "server_name": "Learning MCP",
        "mcp_version": "1.0",
        "capabilities": "tools, resources, prompts",
        "status": "running"
    }


# ============================================================================
# 6. ADVANCED TOOLS - File Operations (Mock)
# ============================================================================

@mcp.tool()
def list_files(directory: str = ".") -> List[str]:
    """List files in a directory (mock implementation).

    Args:
        directory: Directory path (default: current directory)

    Returns:
        List of filenames
    """
    # Mock implementation - in real app, use os.listdir()
    mock_files = [
        "main.py",
        "config.json",
        "README.md",
        "requirements.txt",
        "data.csv"
    ]
    return mock_files


@mcp.tool()
def read_file_content(filename: str) -> str:
    """Read file content (mock implementation).

    Args:
        filename: Name of the file to read

    Returns:
        File content
    """
    # Mock implementation
    mock_contents = {
        "config.json": '{"app": "FastMCP", "version": "1.0"}',
        "README.md": "# FastMCP Learning\n\nLearn to build MCP servers!",
        "requirements.txt": "fastmcp>=2.0\npydantic>=2.0"
    }

    content = mock_contents.get(filename, f"File '{filename}' not found")
    return content


# ============================================================================
# 7. DATA PROCESSING TOOLS
# ============================================================================

@mcp.tool()
def process_json(json_string: str, operation: str = "validate") -> str:
    """Process JSON data.

    Args:
        json_string: JSON string to process
        operation: Operation to perform (validate, format, minify)

    Returns:
        Processed result
    """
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




# ============================================================================
# 8. RUNNING THE MCP SERVER
# ============================================================================

if __name__ == "__main__":
    print("\n" + "="*60)
    print("FastMCP Server Ready!")
    print("="*60)
    print("\n📋 Available Tools:")
    print("  - add(a, b) - Add two numbers")
    print("  - multiply(a, b) - Multiply two numbers")
    print("  - get_current_time() - Get current timestamp")
    print("  - calculate_stats(numbers) - Calculate statistics")
    print("  - search_python_docs(query) - Search Python docs")
    print("  - list_files(directory) - List files")
    print("  - read_file_content(filename) - Read file")
    print("  - process_json(json_string, operation) - Process JSON")
    print("  - get_server_info() - Get server info")

    print("\n📚 Available Resources:")
    print("  - config://app - Application configuration")
    print("  - data://users - User data")
    print("  - stats://system - System statistics")

    print("\n💡 Available Prompts:")
    print("  - code_review_prompt(code, language)")
    print("  - explain_concept_prompt(concept, level)")
    print("  - debug_help_prompt(error_message, code_snippet)")

    print("\n🚀 To run this MCP server:")
    print("  fastmcp run lessons.03_ai_ml.48_fastmcp_basics")
    print("\n🔗 Or use it programmatically:")
    print("  from fastmcp import Client")
    print("  async with Client('path/to/server') as client:")
    print("      result = await client.call_tool('add', {'a': 5, 'b': 3})")

    print("\n" + "="*60)
    print("✅ Lesson 48 Complete!")
    print("="*60)

    # Run the server
    mcp.run()


# ============================================================================
# KEY TAKEAWAYS
# ============================================================================

"""
KEY TAKEAWAYS:

1. WHAT IS MCP?
   - Model Context Protocol - standard for LLM-tool interaction
   - Like "USB-C for AI" - universal connection standard
   - Enables LLMs to access tools, data, and prompts
   - FastMCP makes it easy to build MCP servers

2. TOOLS (@mcp.tool()):
   - Functions that LLMs can call
   - Like POST endpoints in REST APIs
   - Perform actions, calculations, operations
   - Type hints provide automatic validation
   - Docstrings become tool descriptions

3. RESOURCES (@mcp.resource()):
   - Data that LLMs can access
   - Like GET endpoints in REST APIs
   - Provide information to LLMs
   - Use URI schemes (config://, data://, etc.)
   - Return strings (usually JSON)

4. PROMPTS (@mcp.prompt()):
   - Reusable templates for LLM interactions
   - Generate formatted prompts dynamically
   - Include parameters for customization
   - Help maintain consistency

5. CONTEXT INJECTION:
   - Context object automatically injected
   - Access server metadata
   - Get request information
   - Use async def for async tools

6. DECORATOR PATTERN:
   - @mcp.tool() - Register a tool
   - @mcp.resource(uri) - Register a resource
   - @mcp.prompt() - Register a prompt
   - Just like FastAPI decorators!

7. TYPE SAFETY:
   - Use type hints for parameters
   - FastMCP validates automatically
   - Pydantic models supported
   - Better error messages

8. RUNNING THE SERVER:
   - fastmcp run module.path
   - Or use mcp.run() in __main__
   - Automatic CLI generation
   - Built-in testing tools

9. CLIENT USAGE:
   - from fastmcp import Client
   - async with Client(server_path) as client
   - await client.call_tool(name, args)
   - await client.get_resource(uri)

10. BEST PRACTICES:
    - Clear, descriptive docstrings
    - Type hints for all parameters
    - Return JSON for complex data
    - Use meaningful URI schemes
    - Handle errors gracefully
    - Keep tools focused and simple

COMPARISON WITH FASTAPI:

FastAPI                    FastMCP
--------                   -------
@app.get("/")             @mcp.resource("uri")
@app.post("/")            @mcp.tool()
Request/Response          Tool Call/Result
HTTP endpoints            MCP protocol
Web browsers              LLMs as clients
REST API                  MCP Server

REAL-WORLD USE CASES:

1. Database Access:
   - Tools to query databases
   - Resources for schema info
   - Prompts for SQL generation

2. File System:
   - Tools to read/write files
   - Resources for directory listings
   - Prompts for file operations

3. API Integration:
   - Tools to call external APIs
   - Resources for API documentation
   - Prompts for API usage

4. Code Analysis:
   - Tools to analyze code
   - Resources for code metrics
   - Prompts for code review

5. Data Processing:
   - Tools to transform data
   - Resources for data schemas
   - Prompts for data queries

NEXT STEPS:
  - Build a real MCP server with database access
  - Integrate with Claude Desktop or other MCP clients
  - Create multi-tool workflows
  - Add authentication and authorization
  - Deploy to production

RESOURCES:
  - FastMCP Docs: https://gofastmcp.com
  - MCP Spec: https://modelcontextprotocol.io
  - FastMCP GitHub: https://github.com/jlowin/fastmcp
  - MCP Python SDK: https://github.com/modelcontextprotocol/python-sdk
"""
