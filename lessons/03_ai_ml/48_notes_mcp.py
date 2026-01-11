"""
Example 2: Notes MCP Server
============================
A simple note-taking system that LLMs can use to store and retrieve notes.

Run with: fastmcp run lessons.03_ai_ml.48_notes_mcp
"""

from fastmcp import FastMCP
from typing import List, Dict, Optional
from datetime import datetime
import json

# Create MCP server
mcp = FastMCP("Notes MCP Server 📝")

# In-memory storage (in production, use a database)
notes_storage: Dict[str, Dict] = {}
note_id_counter = 1


# ============================================================================
# NOTE MANAGEMENT TOOLS
# ============================================================================

@mcp.tool()
def create_note(title: str, content: str, tags: Optional[List[str]] = None) -> Dict[str, any]:
    """Create a new note.

    Args:
        title: Note title
        content: Note content
        tags: Optional list of tags

    Returns:
        Created note with ID and metadata
    """
    global note_id_counter

    note_id = f"note_{note_id_counter}"
    note_id_counter += 1

    note = {
        "id": note_id,
        "title": title,
        "content": content,
        "tags": tags or [],
        "created_at": datetime.now().isoformat(),
        "updated_at": datetime.now().isoformat()
    }

    notes_storage[note_id] = note
    return note


@mcp.tool()
def get_note(note_id: str) -> Dict[str, any]:
    """Get a note by ID.

    Args:
        note_id: ID of the note to retrieve

    Returns:
        Note data

    Raises:
        ValueError: If note not found
    """
    if note_id not in notes_storage:
        raise ValueError(f"Note '{note_id}' not found!")

    return notes_storage[note_id]


@mcp.tool()
def list_notes() -> List[Dict[str, any]]:
    """List all notes.

    Returns:
        List of all notes
    """
    return list(notes_storage.values())


@mcp.tool()
def update_note(note_id: str, title: Optional[str] = None,
                content: Optional[str] = None,
                tags: Optional[List[str]] = None) -> Dict[str, any]:
    """Update an existing note.

    Args:
        note_id: ID of the note to update
        title: New title (optional)
        content: New content (optional)
        tags: New tags (optional)

    Returns:
        Updated note

    Raises:
        ValueError: If note not found
    """
    if note_id not in notes_storage:
        raise ValueError(f"Note '{note_id}' not found!")

    note = notes_storage[note_id]

    if title is not None:
        note["title"] = title
    if content is not None:
        note["content"] = content
    if tags is not None:
        note["tags"] = tags

    note["updated_at"] = datetime.now().isoformat()

    return note


@mcp.tool()
def delete_note(note_id: str) -> str:
    """Delete a note.

    Args:
        note_id: ID of the note to delete

    Returns:
        Success message

    Raises:
        ValueError: If note not found
    """
    if note_id not in notes_storage:
        raise ValueError(f"Note '{note_id}' not found!")

    del notes_storage[note_id]
    return f"Note '{note_id}' deleted successfully"


@mcp.tool()
def search_notes(query: str) -> List[Dict[str, any]]:
    """Search notes by title or content.

    Args:
        query: Search query

    Returns:
        List of matching notes
    """
    query_lower = query.lower()
    results = []

    for note in notes_storage.values():
        if (query_lower in note["title"].lower() or
            query_lower in note["content"].lower()):
            results.append(note)

    return results


@mcp.tool()
def filter_notes_by_tag(tag: str) -> List[Dict[str, any]]:
    """Filter notes by tag.

    Args:
        tag: Tag to filter by

    Returns:
        List of notes with the specified tag
    """
    results = []

    for note in notes_storage.values():
        if tag in note["tags"]:
            results.append(note)

    return results


# ============================================================================
# RESOURCES - Notes Information
# ============================================================================

@mcp.resource("notes://stats")
def get_notes_stats() -> str:
    """Get statistics about notes.

    Returns:
        JSON string with notes statistics
    """
    total_notes = len(notes_storage)

    # Count tags
    all_tags = []
    for note in notes_storage.values():
        all_tags.extend(note["tags"])

    unique_tags = set(all_tags)

    stats = {
        "total_notes": total_notes,
        "total_tags": len(unique_tags),
        "unique_tags": sorted(list(unique_tags)),
        "last_updated": max(
            (note["updated_at"] for note in notes_storage.values()),
            default="N/A"
        )
    }

    return json.dumps(stats, indent=2)


@mcp.resource("notes://all")
def get_all_notes_resource() -> str:
    """Get all notes as a resource.

    Returns:
        JSON string with all notes
    """
    return json.dumps(list(notes_storage.values()), indent=2)


# ============================================================================
# PROMPTS - Note-Taking Assistance
# ============================================================================

@mcp.prompt()
def summarize_notes(tag: Optional[str] = None) -> str:
    """Generate a prompt to summarize notes.

    Args:
        tag: Optional tag to filter notes

    Returns:
        Formatted prompt for summarization
    """
    filter_text = f" with tag '{tag}'" if tag else ""

    return f"""Please summarize all notes{filter_text}.

For each note, provide:
1. Title
2. Key points from the content
3. Tags

Then provide an overall summary of common themes and important information.

Use the list_notes() or filter_notes_by_tag() tool to get the notes.
"""


@mcp.prompt()
def organize_notes() -> str:
    """Generate a prompt to organize notes.

    Returns:
        Formatted prompt for organization
    """
    return """Please help organize the notes by:

1. Reviewing all existing notes
2. Suggesting better tags for each note
3. Identifying duplicate or related notes
4. Recommending a categorization scheme

Use the list_notes() tool to get all notes, then suggest updates using update_note().
"""


@mcp.prompt()
def create_note_from_text(text: str) -> str:
    """Generate a prompt to create a note from text.

    Args:
        text: Text to create note from

    Returns:
        Formatted prompt for note creation
    """
    return f"""Please create a well-structured note from the following text:

{text}

Extract:
1. A clear, concise title
2. Organized content (use bullet points or sections if appropriate)
3. Relevant tags (3-5 tags)

Then use the create_note() tool to save it.
"""


# ============================================================================
# MAIN - Run the Server
# ============================================================================

if __name__ == "__main__":
    print("="*60)
    print("📝 NOTES MCP SERVER")
    print("="*60)
    print("\nThis MCP server provides note-taking capabilities")
    print("that LLMs can use to store and retrieve information.")

    # Create some sample notes
    create_note(
        "FastMCP Learning",
        "FastMCP is a framework for building MCP servers. It's like FastAPI but for AI tools.",
        ["fastmcp", "learning", "ai"]
    )

    create_note(
        "Python Tips",
        "Use type hints for better code quality. They help with IDE autocomplete and catch bugs early.",
        ["python", "tips", "best-practices"]
    )

    create_note(
        "MCP Protocol",
        "Model Context Protocol enables LLMs to interact with external tools and data sources.",
        ["mcp", "ai", "protocol"]
    )

    print("\n📋 Available Tools:")
    print("  - create_note(title, content, tags)")
    print("  - get_note(note_id)")
    print("  - list_notes()")
    print("  - update_note(note_id, title, content, tags)")
    print("  - delete_note(note_id)")
    print("  - search_notes(query)")
    print("  - filter_notes_by_tag(tag)")

    print("\n📚 Resources:")
    print("  - notes://stats - Notes statistics")
    print("  - notes://all - All notes")

    print("\n💡 Prompts:")
    print("  - summarize_notes(tag) - Summarize notes")
    print("  - organize_notes() - Help organize notes")
    print("  - create_note_from_text(text) - Create note from text")

    print(f"\n✅ Sample notes created: {len(notes_storage)} notes")

    print("\n🚀 Run with:")
    print("  fastmcp run lessons.03_ai_ml.48_notes_mcp")
    print("="*60)

    # Run the server
    mcp.run()

