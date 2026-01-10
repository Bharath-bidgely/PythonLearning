"""
Lesson 31: FastAPI Basics
==========================
Learn to build production-ready APIs with FastAPI!

Topics:
- Basic routes and endpoints
- Request/response models with Pydantic
- Path and query parameters
- Request body validation
- Error handling
- API documentation (automatic!)

FastAPI is the foundation for building LLM APIs and AI agent systems.
"""

from fastapi import FastAPI, HTTPException, Query, Path
from pydantic import BaseModel, Field, field_validator
from typing import Optional, List
from enum import Enum

# ============================================================================
# 1. CREATE FASTAPI APP
# ============================================================================

app = FastAPI(
    title="AI/ML Learning API",
    description="Learn FastAPI for building LLM and AI agent APIs",
    version="1.0.0"
)

print("="*60)
print("LESSON 31: FASTAPI BASICS")
print("="*60)
print("\nFastAPI app created!")
print("To run this server:")
print("  uvicorn lessons.03_ai_ml.31_fastapi_basics:app --reload")
print("\nThen visit:")
print("  http://127.0.0.1:8000/docs - Interactive API docs")
print("  http://127.0.0.1:8000/redoc - Alternative docs")
print("="*60)


# ============================================================================
# 2. BASIC ROUTES
# ============================================================================

@app.get("/")
async def root():
    """Root endpoint - health check"""
    return {
        "message": "Welcome to FastAPI Basics!",
        "status": "running",
        "lesson": 31
    }


@app.get("/hello/{name}")
async def hello(name: str):
    """Path parameter example"""
    return {"message": f"Hello, {name}!"}


@app.get("/items")
async def get_items(skip: int = 0, limit: int = 10):
    """Query parameter example"""
    items = [f"Item {i}" for i in range(skip, skip + limit)]
    return {
        "skip": skip,
        "limit": limit,
        "items": items
    }


# ============================================================================
# 3. ENUMS (Define before using in models)
# ============================================================================

class ModelType(str, Enum):
    """Enum for AI model types"""
    GPT4 = "gpt-4"
    GPT35 = "gpt-3.5-turbo"
    CLAUDE = "claude-3-opus"
    LLAMA = "llama-2"


# ============================================================================
# 4. PYDANTIC MODELS (Request/Response Validation)
# ============================================================================

class User(BaseModel):
    """User model with validation"""
    username: str = Field(..., min_length=3, max_length=50)
    email: str = Field(..., pattern=r"^[\w\.-]+@[\w\.-]+\.\w+$")
    age: Optional[int] = Field(None, ge=0, le=150)
    is_active: bool = True

    @field_validator('username')
    @classmethod
    def username_alphanumeric(cls, v):
        if not v.isalnum():
            raise ValueError('Username must be alphanumeric')
        return v


class UserResponse(BaseModel):
    """Response model"""
    id: int
    username: str
    email: str
    message: str


# In-memory database (for demo)
users_db = []
user_id_counter = 1


@app.post("/users", response_model=UserResponse)
async def create_user(user: User):
    """Create a new user with validation"""
    global user_id_counter

    # Check if username exists
    if any(u['username'] == user.username for u in users_db):
        raise HTTPException(status_code=400, detail="Username already exists")

    user_data = user.model_dump()
    user_data['id'] = user_id_counter
    users_db.append(user_data)
    user_id_counter += 1

    return UserResponse(
        id=user_data['id'],
        username=user_data['username'],
        email=user_data['email'],
        message="User created successfully"
    )


@app.get("/users/{user_id}")
async def get_user(user_id: int = Path(..., ge=1)):
    """Get user by ID"""
    user = next((u for u in users_db if u['id'] == user_id), None)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@app.get("/users")
async def list_users(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100)
):
    """List all users with pagination"""
    return {
        "total": len(users_db),
        "skip": skip,
        "limit": limit,
        "users": users_db[skip:skip + limit]
    }





class LLMRequest(BaseModel):
    """Request model for LLM API"""
    prompt: str = Field(..., min_length=1, max_length=5000)
    model: ModelType = ModelType.GPT35
    temperature: float = Field(0.7, ge=0.0, le=2.0)
    max_tokens: int = Field(100, ge=1, le=4000)


class LLMResponse(BaseModel):
    """Response model for LLM API"""
    model: str
    prompt: str
    response: str
    tokens_used: int


@app.post("/llm/generate", response_model=LLMResponse)
async def generate_text(request: LLMRequest):
    """Simulate LLM text generation (mock endpoint)"""
    # This is a mock - in real app, you'd call OpenAI/Anthropic here
    mock_response = f"This is a mock response to: '{request.prompt[:50]}...'"

    return LLMResponse(
        model=request.model.value,
        prompt=request.prompt,
        response=mock_response,
        tokens_used=len(request.prompt.split()) + len(mock_response.split())
    )


# ============================================================================
# 5. ERROR HANDLING
# ============================================================================

@app.get("/divide/{a}/{b}")
async def divide(a: float, b: float):
    """Division with error handling"""
    if b == 0:
        raise HTTPException(
            status_code=400,
            detail="Cannot divide by zero"
        )
    return {"result": a / b}


@app.get("/protected")
async def protected_route(api_key: str = Query(...)):
    """Protected route requiring API key"""
    valid_keys = ["secret123", "test456"]

    if api_key not in valid_keys:
        raise HTTPException(
            status_code=401,
            detail="Invalid API key"
        )

    return {"message": "Access granted!", "data": "Secret information"}


# ============================================================================
# 6. COMPLEX DATA STRUCTURES
# ============================================================================

class Message(BaseModel):
    """Chat message model"""
    role: str = Field(..., pattern="^(user|assistant|system)$")
    content: str


class ChatRequest(BaseModel):
    """Chat completion request"""
    messages: List[Message]
    model: ModelType = ModelType.GPT35
    temperature: float = Field(0.7, ge=0.0, le=2.0)


@app.post("/chat")
async def chat_completion(request: ChatRequest):
    """Mock chat completion endpoint"""
    # In real app, this would call OpenAI/Anthropic
    last_message = request.messages[-1].content

    return {
        "model": request.model.value,
        "message": {
            "role": "assistant",
            "content": f"Mock response to: {last_message}"
        },
        "usage": {
            "prompt_tokens": sum(len(m.content.split()) for m in request.messages),
            "completion_tokens": 10,
            "total_tokens": sum(len(m.content.split()) for m in request.messages) + 10
        }
    }


# ============================================================================
# 7. HEALTH CHECK AND METADATA
# ============================================================================

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "version": "1.0.0",
        "users_count": len(users_db)
    }


@app.get("/stats")
async def get_stats():
    """Get API statistics"""
    return {
        "total_users": len(users_db),
        "active_users": sum(1 for u in users_db if u.get('is_active', True)),
        "available_models": [model.value for model in ModelType]
    }


# ============================================================================
# KEY TAKEAWAYS
# ============================================================================

"""
KEY TAKEAWAYS:

1. BASIC SETUP:
   - from fastapi import FastAPI
   - app = FastAPI()
   - @app.get("/") for routes
   - Automatic API docs at /docs

2. PATH PARAMETERS:
   - @app.get("/items/{item_id}")
   - async def get_item(item_id: int)
   - Type validation automatic!

3. QUERY PARAMETERS:
   - async def get_items(skip: int = 0, limit: int = 10)
   - Optional with defaults
   - Use Query() for validation

4. PYDANTIC MODELS:
   - class User(BaseModel)
   - Field() for validation
   - @validator for custom validation
   - Automatic JSON serialization

5. REQUEST BODY:
   - @app.post("/users")
   - async def create_user(user: User)
   - Automatic validation and parsing

6. RESPONSE MODELS:
   - response_model=UserResponse
   - Ensures response structure
   - Automatic documentation

7. ERROR HANDLING:
   - raise HTTPException(status_code=404)
   - Custom error messages
   - Proper HTTP status codes

8. ENUMS:
   - class ModelType(str, Enum)
   - Restrict values
   - Better validation

9. COMPLEX TYPES:
   - List[Message]
   - Optional[int]
   - Nested models

10. BEST PRACTICES:
    - Use async def for all routes
    - Validate all inputs
    - Use Pydantic models
    - Document with docstrings
    - Proper error handling
    - Type hints everywhere!

RUNNING THE SERVER:
  uvicorn lessons.03_ai_ml.31_fastapi_basics:app --reload

TESTING:
  Visit http://127.0.0.1:8000/docs for interactive API testing!

NEXT STEPS:
  - Lesson 32: FastAPI Advanced (Async, Streaming, WebSockets)
  - Lesson 33: FastAPI for AI (LLM endpoints, RAG, Agents)
"""

if __name__ == "__main__":
    print("\n" + "="*60)
    print("To run this FastAPI server:")
    print("="*60)
    print("\n1. Run the server:")
    print("   uvicorn lessons.03_ai_ml.31_fastapi_basics:app --reload")
    print("\n2. Open your browser:")
    print("   http://127.0.0.1:8000/docs")
    print("\n3. Try these endpoints:")
    print("   GET  /")
    print("   GET  /hello/YourName")
    print("   GET  /items?skip=0&limit=5")
    print("   POST /users")
    print("   POST /llm/generate")
    print("   POST /chat")
    print("\n4. Interactive docs will show you:")
    print("   - All available endpoints")
    print("   - Request/response schemas")
    print("   - Try it out feature!")
    print("\n" + "="*60)
    print("✅ Lesson 31 Complete!")
    print("Next: Lesson 32 - FastAPI Advanced")
    print("="*60)

class ModelType(str, Enum):
    """Enum for AI model types"""
    GPT4 = "gpt-4"
    GPT35 = "gpt-3.5-turbo"
    CLAUDE = "claude-3-opus"
    LLAMA = "llama-2"

