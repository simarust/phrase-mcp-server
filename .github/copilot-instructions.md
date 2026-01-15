# GitHub Copilot Instructions

This project is a Python MCP (Model Context Protocol) server for Phrase Strings translation platform.

## Project Context

- **Language**: Python 3.10+
- **Package Manager**: uv
- **Framework**: MCP SDK
- **Purpose**: Provide AI assistants with tools to interact with Phrase Strings API

## Code Style Guidelines

- Use type hints throughout
- Follow async/await patterns for I/O operations
- Use descriptive variable and function names
- Add docstrings to all public functions and classes
- Keep functions focused on a single responsibility

## Project Structure

- `src/phrase_mcp_server/server.py` - Main MCP server with tool handlers
- `src/phrase_mcp_server/client.py` - Phrase API client wrapper
- Tools follow the pattern: list, get, create, update, delete

## Common Patterns

When adding new tools:
1. Add the tool definition in `handle_list_tools()`
2. Add the handler case in `handle_call_tool()`
3. Add the corresponding method in `PhraseAPIClient` if needed
4. Update README with the new tool

## Testing

- Use pytest for testing
- Test files should mirror the source structure
- Mock API calls using httpx-mock or similar
