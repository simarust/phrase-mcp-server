"""Main MCP server implementation for Phrase Strings."""

import os
from typing import Any
import json

from mcp.server.models import InitializationOptions
import mcp.types as types
from mcp.server import NotificationOptions, Server
import mcp.server.stdio

from .client import PhraseAPIClient


# Initialize the MCP server
server = Server("phrase-mcp-server")

# Global client instance
phrase_client: PhraseAPIClient | None = None


@server.list_tools()
async def handle_list_tools() -> list[types.Tool]:
    """List available tools."""
    return [
        types.Tool(
            name="list_projects",
            description="List all Phrase projects. Returns basic information about each project.",
            inputSchema={
                "type": "object",
                "properties": {
                    "page": {
                        "type": "number",
                        "description": "Page number (default: 1)",
                        "default": 1,
                    },
                    "per_page": {
                        "type": "number",
                        "description": "Results per page (default: 25, max: 100)",
                        "default": 25,
                    },
                },
            },
        ),
        types.Tool(
            name="get_project",
            description="Get detailed information about a specific project by ID.",
            inputSchema={
                "type": "object",
                "properties": {
                    "project_id": {
                        "type": "string",
                        "description": "The project ID",
                    },
                },
                "required": ["project_id"],
            },
        ),
        types.Tool(
            name="create_project",
            description="Create a new Phrase project.",
            inputSchema={
                "type": "object",
                "properties": {
                    "name": {
                        "type": "string",
                        "description": "The project name",
                    },
                    "main_format": {
                        "type": "string",
                        "description": "Main file format (e.g., json, yaml, xliff)",
                    },
                },
                "required": ["name"],
            },
        ),
        types.Tool(
            name="list_keys",
            description="List translation keys for a project. Keys are the identifiers for translatable strings.",
            inputSchema={
                "type": "object",
                "properties": {
                    "project_id": {
                        "type": "string",
                        "description": "The project ID",
                    },
                    "page": {
                        "type": "number",
                        "description": "Page number (default: 1)",
                        "default": 1,
                    },
                    "per_page": {
                        "type": "number",
                        "description": "Results per page (default: 25, max: 100)",
                        "default": 25,
                    },
                    "q": {
                        "type": "string",
                        "description": "Query to filter keys (optional)",
                    },
                },
                "required": ["project_id"],
            },
        ),
        types.Tool(
            name="get_key",
            description="Get detailed information about a specific translation key.",
            inputSchema={
                "type": "object",
                "properties": {
                    "project_id": {
                        "type": "string",
                        "description": "The project ID",
                    },
                    "key_id": {
                        "type": "string",
                        "description": "The key ID",
                    },
                },
                "required": ["project_id", "key_id"],
            },
        ),
        types.Tool(
            name="create_key",
            description="Create a new translation key in a project.",
            inputSchema={
                "type": "object",
                "properties": {
                    "project_id": {
                        "type": "string",
                        "description": "The project ID",
                    },
                    "name": {
                        "type": "string",
                        "description": "The key name/identifier",
                    },
                    "description": {
                        "type": "string",
                        "description": "Optional description for translators",
                    },
                    "tags": {
                        "type": "string",
                        "description": "Comma-separated tags",
                    },
                },
                "required": ["project_id", "name"],
            },
        ),
        types.Tool(
            name="update_key",
            description="Update an existing translation key.",
            inputSchema={
                "type": "object",
                "properties": {
                    "project_id": {
                        "type": "string",
                        "description": "The project ID",
                    },
                    "key_id": {
                        "type": "string",
                        "description": "The key ID",
                    },
                    "name": {
                        "type": "string",
                        "description": "New key name",
                    },
                    "description": {
                        "type": "string",
                        "description": "New description",
                    },
                },
                "required": ["project_id", "key_id"],
            },
        ),
        types.Tool(
            name="delete_key",
            description="Delete a translation key from a project.",
            inputSchema={
                "type": "object",
                "properties": {
                    "project_id": {
                        "type": "string",
                        "description": "The project ID",
                    },
                    "key_id": {
                        "type": "string",
                        "description": "The key ID to delete",
                    },
                },
                "required": ["project_id", "key_id"],
            },
        ),
        types.Tool(
            name="list_translations",
            description="List translations for a project. Optionally filter by locale.",
            inputSchema={
                "type": "object",
                "properties": {
                    "project_id": {
                        "type": "string",
                        "description": "The project ID",
                    },
                    "locale_id": {
                        "type": "string",
                        "description": "Filter by locale ID (optional)",
                    },
                    "page": {
                        "type": "number",
                        "description": "Page number (default: 1)",
                        "default": 1,
                    },
                    "per_page": {
                        "type": "number",
                        "description": "Results per page (default: 25, max: 100)",
                        "default": 25,
                    },
                    "q": {
                        "type": "string",
                        "description": "Query to filter translations (optional)",
                    },
                },
                "required": ["project_id"],
            },
        ),
        types.Tool(
            name="get_translation",
            description="Get a specific translation by ID.",
            inputSchema={
                "type": "object",
                "properties": {
                    "project_id": {
                        "type": "string",
                        "description": "The project ID",
                    },
                    "translation_id": {
                        "type": "string",
                        "description": "The translation ID",
                    },
                },
                "required": ["project_id", "translation_id"],
            },
        ),
        types.Tool(
            name="create_translation",
            description="Create a new translation for a key in a specific locale.",
            inputSchema={
                "type": "object",
                "properties": {
                    "project_id": {
                        "type": "string",
                        "description": "The project ID",
                    },
                    "locale_id": {
                        "type": "string",
                        "description": "The locale ID",
                    },
                    "key_id": {
                        "type": "string",
                        "description": "The key ID",
                    },
                    "content": {
                        "type": "string",
                        "description": "The translated content",
                    },
                },
                "required": ["project_id", "locale_id", "key_id", "content"],
            },
        ),
        types.Tool(
            name="update_translation",
            description="Update an existing translation.",
            inputSchema={
                "type": "object",
                "properties": {
                    "project_id": {
                        "type": "string",
                        "description": "The project ID",
                    },
                    "translation_id": {
                        "type": "string",
                        "description": "The translation ID",
                    },
                    "content": {
                        "type": "string",
                        "description": "The updated translation content",
                    },
                },
                "required": ["project_id", "translation_id", "content"],
            },
        ),
        types.Tool(
            name="list_locales",
            description="List all locales (languages) configured for a project.",
            inputSchema={
                "type": "object",
                "properties": {
                    "project_id": {
                        "type": "string",
                        "description": "The project ID",
                    },
                    "page": {
                        "type": "number",
                        "description": "Page number (default: 1)",
                        "default": 1,
                    },
                    "per_page": {
                        "type": "number",
                        "description": "Results per page (default: 25, max: 100)",
                        "default": 25,
                    },
                },
                "required": ["project_id"],
            },
        ),
        types.Tool(
            name="get_locale",
            description="Get detailed information about a specific locale.",
            inputSchema={
                "type": "object",
                "properties": {
                    "project_id": {
                        "type": "string",
                        "description": "The project ID",
                    },
                    "locale_id": {
                        "type": "string",
                        "description": "The locale ID",
                    },
                },
                "required": ["project_id", "locale_id"],
            },
        ),
        types.Tool(
            name="create_locale",
            description="Create a new locale for a project.",
            inputSchema={
                "type": "object",
                "properties": {
                    "project_id": {
                        "type": "string",
                        "description": "The project ID",
                    },
                    "name": {
                        "type": "string",
                        "description": "Locale name (e.g., 'English', 'German')",
                    },
                    "code": {
                        "type": "string",
                        "description": "Locale code (e.g., 'en', 'de', 'fr')",
                    },
                },
                "required": ["project_id", "name", "code"],
            },
        ),
    ]


@server.call_tool()
async def handle_call_tool(
    name: str, arguments: dict | None
) -> list[types.TextContent | types.ImageContent | types.EmbeddedResource]:
    """Handle tool execution requests."""
    global phrase_client
    
    if not phrase_client:
        phrase_client = PhraseAPIClient()
    
    try:
        if name == "list_projects":
            result = await phrase_client.list_projects(
                page=arguments.get("page", 1),
                per_page=arguments.get("per_page", 25),
            )
        elif name == "get_project":
            result = await phrase_client.get_project(arguments["project_id"])
        elif name == "create_project":
            result = await phrase_client.create_project(**arguments)
        elif name == "list_keys":
            result = await phrase_client.list_keys(
                project_id=arguments["project_id"],
                page=arguments.get("page", 1),
                per_page=arguments.get("per_page", 25),
                q=arguments.get("q"),
            )
        elif name == "get_key":
            result = await phrase_client.get_key(
                arguments["project_id"],
                arguments["key_id"],
            )
        elif name == "create_key":
            result = await phrase_client.create_key(**arguments)
        elif name == "update_key":
            result = await phrase_client.update_key(**arguments)
        elif name == "delete_key":
            await phrase_client.delete_key(
                arguments["project_id"],
                arguments["key_id"],
            )
            result = {"success": True, "message": "Key deleted successfully"}
        elif name == "list_translations":
            result = await phrase_client.list_translations(
                project_id=arguments["project_id"],
                page=arguments.get("page", 1),
                per_page=arguments.get("per_page", 25),
                locale_id=arguments.get("locale_id"),
                q=arguments.get("q"),
            )
        elif name == "get_translation":
            result = await phrase_client.get_translation(
                arguments["project_id"],
                arguments["translation_id"],
            )
        elif name == "create_translation":
            result = await phrase_client.create_translation(**arguments)
        elif name == "update_translation":
            result = await phrase_client.update_translation(**arguments)
        elif name == "list_locales":
            result = await phrase_client.list_locales(
                project_id=arguments["project_id"],
                page=arguments.get("page", 1),
                per_page=arguments.get("per_page", 25),
            )
        elif name == "get_locale":
            result = await phrase_client.get_locale(
                arguments["project_id"],
                arguments["locale_id"],
            )
        elif name == "create_locale":
            result = await phrase_client.create_locale(**arguments)
        else:
            raise ValueError(f"Unknown tool: {name}")
        
        return [
            types.TextContent(
                type="text",
                text=json.dumps(result, indent=2),
            )
        ]
    except Exception as e:
        return [
            types.TextContent(
                type="text",
                text=f"Error: {str(e)}",
            )
        ]


async def main():
    """Run the MCP server."""
    async with mcp.server.stdio.stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream,
            write_stream,
            InitializationOptions(
                server_name="phrase-mcp-server",
                server_version="0.1.0",
                capabilities=server.get_capabilities(
                    notification_options=NotificationOptions(),
                    experimental_capabilities={},
                ),
            ),
        )


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
