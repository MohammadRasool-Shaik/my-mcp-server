# MCP Server Project Structure

This project is organized into modular components for better maintainability and scalability.

## Directory Structure

```
my-mcp-server/
├── tools/                 # All MCP tools
│   ├── __init__.py
│   └── fetch_weather.py   # Individual tool implementation
├── resources/             # All MCP resources (empty - ready for expansion)
│   └── __init__.py
├── prompts/               # All MCP prompts (empty - ready for expansion)
│   └── __init__.py
├── server_blueprint.py    # Server metadata generation and routes
├── mcp_init.py            # MCP initialization and registration
├── server.py              # Main server entry point
└── README.md
```

## Files Description

### `tools/`
- **`fetch_weather.py`**: Individual tool implementation for weather data
- **`__init__.py`**: Exports all tools for easy importing

### `resources/`
- Directory for MCP resources (currently empty)
- Each resource can have its own `.py` file
- Update `__init__.py` to export new resources

### `prompts/`
- Directory for MCP prompts (currently empty)
- Each prompt can have its own `.py` file
- Update `__init__.py` to export new prompts

### `mcp_init.py`
Core initialization module that:
- Imports all tools, resources, and prompts
- Registers them with the FastMCP instance
- Provides `initialize_mcp()` function to set everything up at once

### `server_blueprint.py`
- Generates server metadata and blueprint
- Inspects registered tools, resources, and prompts
- Provides HTTP endpoints for `/info`, `/tools`, `/resources`, `/prompts`, `/blueprint`

### `server.py`
Main entry point that:
- Creates FastMCP instance
- Initializes all components via `mcp_init.py`
- Sets up HTTP routes
- Starts the uvicorn server

## How to Add New Components

### Adding a New Tool

1. Create a file in `tools/` (e.g., `tools/my_tool.py`):
```python
def my_tool(param: str) -> str:
    """Description of my_tool."""
    return f"Result: {param}"
```

2. Update `tools/__init__.py`:
```python
from .my_tool import my_tool
__all__ = ["fetch_weather", "my_tool"]
```

3. Register in `mcp_init.py`:
```python
def register_tools(mcp: FastMCP) -> None:
    @mcp.tool()
    def my_tool_wrapper(param: str) -> str:
        """Description of my_tool."""
        return my_tool(param)
```

### Adding a New Resource

1. Create a file in `resources/` (e.g., `resources/my_resource.py`)
2. Update `resources/__init__.py` to export it
3. Register in `mcp_init.py` within the `register_resources()` function

### Adding a New Prompt

1. Create a file in `prompts/` (e.g., `prompts/my_prompt.py`)
2. Update `prompts/__init__.py` to export it
3. Register in `mcp_init.py` within the `register_prompts()` function

## Running the Server

```bash
uv run server.py
```

The server will:
1. Initialize all tools, resources, and prompts
2. Display the blueprint with all registered components
3. Save the blueprint to `server_blueprint.json`
4. Start the HTTP server on `http://0.0.0.0:8082`

## Benefits of This Structure

✅ **Modularity**: Each tool/resource/prompt is in its own file
✅ **Scalability**: Easy to add new components
✅ **Maintainability**: Clear organization and separation of concerns
✅ **Testability**: Individual components can be tested independently
✅ **Reusability**: Components can be imported and used elsewhere

