"""MCP server exposing a calculator, notes search, and note reading."""
from mcp.server.fastmcp import FastMCP
from pathlib import Path
from pydantic import BaseModel

mcp = FastMCP("Hello World")


class NoteMatch(BaseModel):
    """A single search result: which file matched and a content snippet."""
    filename: str
    snippet: str


@mcp.tool()
def add(a: int, b: int = 10) -> int:
    """Add two numbers together. Second number defaults to 10 if not provided."""
    return a + b


@mcp.tool()
def search_my_notes(query: str) -> list[NoteMatch]:
    """Search through local Markdown notes. Returns matching filenames with content snippets."""
    notes_dir = Path("notes")
    matches: list[NoteMatch] = []
    query_lower = query.lower()
    
    for note_file in notes_dir.glob("*.md"):
        content = note_file.read_text()
        if query_lower in content.lower():
            idx = content.lower().find(query_lower)
            start = max(0, idx - 50)
            end = min(len(content), idx + len(query) + 50)
            snippet = content[start:end].strip()
            
            matches.append(NoteMatch(filename=note_file.name, snippet=snippet))
    
    return matches


@mcp.tool()
def list_my_notes() -> list[str]:
    """List all available note filenames in the local notes directory."""
    notes_dir = Path("notes")
    return [note.name for note in notes_dir.glob("*.md")]

@mcp.tool()
def read_note(filename: str) -> str:
    """Read the full contents of a specific note file."""
    note_path = Path("notes") / filename
    if not note_path.exists():
        return f"Error: Note '{filename}' not found."
    return note_path.read_text()


@mcp.resource("notes://{filename}")
def get_note(filename: str) -> str:
    """Read the contents of a specific note file."""
    note_path = Path("notes") / filename
    
    if not note_path.exists():
        return f"Error: Note '{filename}' not found."
    
    if not note_path.suffix == ".md":
        return f"Error: '{filename}' is not a Markdown file."
    
    return note_path.read_text()

@mcp.prompt()
def reflect_on_day(day_number: int) -> str:
    """Generate a reflection prompt for a specific day of the AI architect journey."""
    return (
        f"Please reflect on Day {day_number} of my AI architect learning journey.\n\n"
        f"Use the search_my_notes tool to find notes related to 'Day {day_number}'. "
        f"Then read the relevant files via the notes:// resource.\n\n"
        f"Summarize:\n"
        f"1. The main concepts I learned\n"
        f"2. The architectural patterns I encountered\n"
        f"3. Any bugs or production lessons I documented\n"
        f"4. What I should remember from this day going forward"
    )


if __name__ == "__main__":
    mcp.run(transport="streamable-http")