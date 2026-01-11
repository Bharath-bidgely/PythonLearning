# Lesson 48: FastMCP Basics - Model Context Protocol

## 🎯 Overview

Learn to build **MCP (Model Context Protocol)** servers using **FastMCP** - the framework that enables LLMs to interact with external tools, data, and services!

## 📚 What is MCP?

**Model Context Protocol (MCP)** is like "USB-C for AI" - a universal standard that allows Large Language Models (LLMs) to:
- Call external functions (Tools)
- Access data sources (Resources)
- Use reusable templates (Prompts)

**FastMCP** is to MCP what **FastAPI** is to web APIs - a modern, Pythonic framework that makes building MCP servers simple and enjoyable!

## 🗂️ Files in This Lesson

### 1. **48_fastmcp_basics.py** - Core Concepts
The main lesson file covering:
- ✅ Creating FastMCP servers
- ✅ Defining Tools (functions LLMs can call)
- ✅ Creating Resources (data LLMs can access)
- ✅ Building Prompts (reusable templates)
- ✅ Context injection
- ✅ Type safety and validation

### 2. **48_test_fastmcp.py** - Testing & Demos
Demonstrates how to:
- Test MCP tools programmatically
- Validate JSON processing
- Generate prompts dynamically
- Handle errors gracefully

### 3. **48_calculator_mcp.py** - Calculator Server 🧮
A complete MCP server providing:
- **Basic operations**: add, subtract, multiply, divide
- **Advanced math**: power, square_root, factorial
- **Statistics**: average, median, standard_deviation
- **Resources**: Mathematical constants, capabilities
- **Prompts**: Math problem solving, calculation explanations

**Run with:**
```bash
fastmcp run lessons.03_ai_ml.48_calculator_mcp
```

### 4. **48_notes_mcp.py** - Notes Server 📝
A note-taking MCP server with:
- **CRUD operations**: create, read, update, delete notes
- **Search**: Full-text search and tag filtering
- **Resources**: Notes statistics, all notes view
- **Prompts**: Summarization, organization, note creation

**Run with:**
```bash
fastmcp run lessons.03_ai_ml.48_notes_mcp
```

## 🚀 Quick Start

### Installation
```bash
pip install fastmcp
```

### Create Your First MCP Server
```python
from fastmcp import FastMCP

mcp = FastMCP("My First MCP Server")

@mcp.tool()
def greet(name: str) -> str:
    """Greet someone by name."""
    return f"Hello, {name}!"

if __name__ == "__main__":
    mcp.run()
```

### Run the Server
```bash
fastmcp run my_server
```

## 📖 Key Concepts

### 1. **Tools** - Functions LLMs Can Call
```python
@mcp.tool()
def calculate(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b
```
- Like POST endpoints in REST APIs
- Perform actions and computations
- Type hints provide automatic validation
- Docstrings become tool descriptions

### 2. **Resources** - Data LLMs Can Access
```python
@mcp.resource("config://app")
def get_config() -> str:
    """Get application configuration."""
    return json.dumps({"version": "1.0"})
```
- Like GET endpoints in REST APIs
- Provide information to LLMs
- Use URI schemes for organization
- Return strings (usually JSON)

### 3. **Prompts** - Reusable Templates
```python
@mcp.prompt()
def code_review(code: str) -> str:
    """Generate code review prompt."""
    return f"Please review: {code}"
```
- Generate formatted prompts dynamically
- Include parameters for customization
- Help maintain consistency

### 4. **Context Injection**
```python
from fastmcp import Context

@mcp.tool()
async def get_info(ctx: Context) -> dict:
    """Access server context."""
    return {"server": "info"}
```
- Context automatically injected
- Access server metadata
- Use `async def` for async operations

## 🎓 Learning Path

1. **Start with**: `48_fastmcp_basics.py` - Learn core concepts
2. **Test with**: `48_test_fastmcp.py` - See tools in action
3. **Study**: `48_calculator_mcp.py` - Complete example
4. **Build**: `48_notes_mcp.py` - Practical application
5. **Create**: Your own MCP server!

## 💡 Real-World Use Cases

### 1. **Database Access**
- Tools to query databases
- Resources for schema information
- Prompts for SQL generation

### 2. **File System Operations**
- Tools to read/write files
- Resources for directory listings
- Prompts for file management

### 3. **API Integration**
- Tools to call external APIs
- Resources for API documentation
- Prompts for API usage

### 4. **Code Analysis**
- Tools to analyze code
- Resources for code metrics
- Prompts for code review

### 5. **Data Processing**
- Tools to transform data
- Resources for data schemas
- Prompts for data queries

## 🔧 Best Practices

1. **Clear Docstrings** - They become tool descriptions
2. **Type Hints** - Enable automatic validation
3. **Error Handling** - Raise meaningful exceptions
4. **JSON for Complex Data** - Use JSON for structured returns
5. **Meaningful URIs** - Use descriptive resource schemes
6. **Focused Tools** - Keep tools simple and single-purpose

## 📊 Comparison: FastAPI vs FastMCP

| FastAPI | FastMCP |
|---------|---------|
| `@app.get("/")` | `@mcp.resource("uri")` |
| `@app.post("/")` | `@mcp.tool()` |
| HTTP endpoints | MCP protocol |
| Web browsers | LLMs as clients |
| REST API | MCP Server |

## 🌐 Resources

- **FastMCP Docs**: https://gofastmcp.com
- **MCP Specification**: https://modelcontextprotocol.io
- **FastMCP GitHub**: https://github.com/jlowin/fastmcp
- **MCP Python SDK**: https://github.com/modelcontextprotocol/python-sdk

## ✅ What You'll Learn

- ✅ Understanding MCP protocol
- ✅ Building MCP servers with FastMCP
- ✅ Creating tools for LLMs
- ✅ Exposing resources
- ✅ Generating prompts
- ✅ Type safety and validation
- ✅ Error handling
- ✅ Real-world applications

## 🎯 Next Steps

1. Run the example servers
2. Connect from Claude Desktop or other MCP clients
3. Build your own MCP server
4. Explore advanced features (auth, streaming, etc.)
5. Deploy to production

---

**Happy MCP Building! 🚀**

