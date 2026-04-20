from mcp.server.fastmcp import FastMCP
import uvicorn
from mcp_init import initialize_mcp
from server_blueprint import initialize_server_blueprint, add_blueprint_routes

# Initialize MCP server
mcp = FastMCP("My Server")
initialize_mcp(mcp)

if __name__ == "__main__":
    # Using HTTP with streaming transport mode
    app = mcp.streamable_http_app()

    # Add blueprint-related HTTP routes
    add_blueprint_routes(app, mcp)

    # Initialize and display server blueprint on startup (after routes are added)
    initialize_server_blueprint(mcp, app=app, save_to_file=True, print_info=True)

    uvicorn.run(app, host="0.0.0.0", port=8082)
