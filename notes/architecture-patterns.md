# Architecture Patterns Worth Remembering

## Errors as data
Don't raise exceptions through the agent loop. Return errors as strings.
The LLM reads the error and self-corrects.

## Registry dispatch
Map tool name strings to functions in a dictionary.
Adding tools becomes O(1) instead of editing branching logic.

## Type hints to schema
Write Python with type hints, framework auto-generates JSON Schema.
Same pattern as FastAPI, Pydantic, FastMCP.
