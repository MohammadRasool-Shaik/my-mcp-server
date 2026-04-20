Install Python

## install and upgrade pip to install tools 
python.exe -m pip install --upgrade pip

## install uv or poetry to manage dependencies
pip install uv

## initialize project using uv, it will create all necessary files for project 
uv init

## Add MCP dependency with cli-tools as dependency
uv add "mcp[cli]"

## To run MCP server with uv
uv run server.py

## The best way to test while using uv is through the inspector, Using the MCP CLI (Recommended): If you have installed mcp[cli], run:

uv run mcp dev server.py


set UV_LINK_MODE=copy

## Integration with IDEs

### VSCode
1. Ensure you have the GitHub Copilot Chat extension installed.
2. Open the workspace in VSCode.
3. The `.vscode/mcp.json` file configures the MCP server for both SSE and stdio transports.
4. For SSE: Start the server with `uv run server.py`.
5. For stdio: The IDE will run `server_stdio.py` automatically.
6. In Copilot Chat, you should be able to use tools like `fetch_weather` from either server.

### IntelliJ IDEA
IntelliJ IDEA's GitHub Copilot plugin may not fully support MCP servers yet. As an alternative, you can use VSCode for testing MCP integrations, or check for updates to the plugin.

## Testing
To test the server manually, use the MCP CLI:
uv run mcp dev server.py
(Note: This may work for stdio transport; for SSE, manual testing requires a client that supports SSE.)
