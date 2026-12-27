# MCP server in Python

A small [Model Context Protocol](https://modelcontextprotocol.io) server built with FastMCP and served over streamable HTTP. At startup it generates a "blueprint" that lists every tool, resource, prompt and route it has registered.

**Status:** learning project. The weather tool is a stub that returns a fixed answer.

## What it demonstrates

- **Clean registration:** tools live in their own package and are registered in one place, `mcp_init.py`.
- **Self-description:** `server_blueprint.py` inspects the running server, prints a summary and saves it to `server_blueprint.json`.
- **HTTP transport:** the server runs as a web app under Uvicorn instead of only over stdio.

```mermaid
flowchart LR
    C[MCP client] -->|streamable HTTP, port 8082| S[server.py]
    S --> I[mcp_init.py]
    I --> T[tools/]
    S --> B[server_blueprint.py]
```

## Run it

Needs Python 3.13 or later and [uv](https://docs.astral.sh/uv/).

```bash
uv sync
uv run server.py
```

To try the tools in the MCP Inspector:

```bash
uv run mcp dev server.py
```

## Add a tool

1. Create a function in `tools/` with type hints and a docstring.
2. Export it from `tools/__init__.py`.
3. Register it in `register_tools` in `mcp_init.py`.

## Next steps

- [ ] Call a real weather API, with timeouts and error handling
- [ ] Add one resource and one prompt
- [ ] Listen on `127.0.0.1` by default and add authentication before exposing it
- [ ] Replace private FastMCP attributes such as `_tool_manager` with public methods
- [ ] Add tests and a CI build
