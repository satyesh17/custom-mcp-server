"""MCP server exposing a calculator, notes search, and (soon) more."""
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


if __name__ == "__main__":
    mcp.run()