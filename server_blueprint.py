"""
Server Blueprint Generator - Generates and manages server metadata
"""
import json
from datetime import datetime
# Default blueprint routes
DEFAULT_ROUTES = [
    {"path": "/info", "methods": ["GET"]},
    {"path": "/tools", "methods": ["GET"]},
    {"path": "/resources", "methods": ["GET"]},
    {"path": "/prompts", "methods": ["GET"]},
    {"path": "/blueprint", "methods": ["GET"]}
]
def _extract_tools(mcp):
    """Extract tools from MCP instance."""
    tools = []
    if hasattr(mcp, '_tool_manager') and hasattr(mcp._tool_manager, '_tools'):
        for tool_name, tool_obj in mcp._tool_manager._tools.items():
            tools.append({
                "name": tool_name,
                "description": tool_obj.description or "No description provided"
            })
    return tools
def _extract_resources(mcp):
    """Extract resources from MCP instance."""
    resources = []
    if hasattr(mcp, '_resource_manager') and hasattr(mcp._resource_manager, '_resources'):
        for resource_name in mcp._resource_manager._resources:
            resources.append({"name": resource_name})
    return resources
def _extract_prompts(mcp):
    """Extract prompts from MCP instance."""
    prompts = []
    if hasattr(mcp, '_prompt_manager') and hasattr(mcp._prompt_manager, '_prompts'):
        for prompt_name in mcp._prompt_manager._prompts:
            prompts.append({"name": prompt_name})
    return prompts
def _extract_routes_from_app(app):
    """Extract routes from Starlette app instance."""
    routes = []
    if not app or not hasattr(app, 'routes'):
        return routes
    try:
        for route in app.routes:
            if hasattr(route, 'path') and hasattr(route, 'methods'):
                routes.append({
                    "path": route.path,
                    "methods": list(route.methods) if route.methods else ["GET"]
                })
    except Exception:
        pass
    return routes
def _format_section(items):
    """Format a section with total count and list."""
    return {"total": len(items), "list": items}
def generate_blueprint(mcp, app=None):
    """
    Generate complete server blueprint with all registered tools, resources, and prompts.
    Args:
        mcp: FastMCP instance
        app: Optional Starlette app instance to inspect routes
    Returns:
        dict: Complete server blueprint
    """
    tools_list = _extract_tools(mcp)
    resources_list = _extract_resources(mcp)
    prompts_list = _extract_prompts(mcp)
    routes_list = _extract_routes_from_app(app) or DEFAULT_ROUTES
    blueprint = {
        "server_name": mcp.name,
        "server_version": "1.0.0",
        "status": "running",
        "generated_at": datetime.now().isoformat(),
        "tools": _format_section(tools_list),
        "resources": _format_section(resources_list),
        "prompts": _format_section(prompts_list),
        "routes": _format_section(routes_list)
    }
    return blueprint
def save_blueprint_to_file(blueprint, filename="server_blueprint.json"):
    """
    Save server blueprint to a JSON file.
    Args:
        blueprint (dict): Server blueprint data
        filename (str): Output filename
    """
    try:
        with open(filename, 'w') as f:
            json.dump(blueprint, f, indent=2)
        print(f"[OK] Blueprint saved to {filename}")
    except Exception as e:
        print(f"[ERROR] Error saving blueprint: {e}")
def print_blueprint(blueprint):
    """
    Print server blueprint in a formatted way.
    Args:
        blueprint (dict): Server blueprint data
    """
    def _print_section(section_name, section_data, format_func=None):
        """Helper to print a blueprint section."""
        print(f"\n{section_name} ({section_data['total']}):")
        if section_data['list']:
            for item in section_data['list']:
                if format_func:
                    format_func(item)
                else:
                    print(f"  - {item['name']}")
        else:
            print(f"  (No {section_name.lower()} registered)")
    print("\n" + "="*80)
    print("MCP SERVER BLUEPRINT")
    print("="*80)
    print(f"Server Name: {blueprint['server_name']}")
    print(f"Server Version: {blueprint['server_version']}")
    print(f"Status: {blueprint['status']}")
    print(f"Generated At: {blueprint['generated_at']}")
    print("-"*80)
    # Print Tools
    def format_tool(tool):
        print(f"  - {tool['name']}")
        print(f"    Description: {tool['description']}")
    _print_section("REGISTERED TOOLS", blueprint['tools'], format_tool)
    # Print Resources
    _print_section("REGISTERED RESOURCES", blueprint['resources'])
    # Print Prompts
    _print_section("REGISTERED PROMPTS", blueprint['prompts'])
    # Print Routes
    def format_route(route):
        print(f"  - {route['path']}")
        print(f"    Methods: {', '.join(route['methods'])}")
    _print_section("REGISTERED ROUTES", blueprint['routes'], format_route)
    print("\n" + "="*80 + "\n")
def initialize_server_blueprint(mcp, app=None, save_to_file=True, print_info=True):
    """
    Initialize server blueprint - generate, print, and optionally save to file.
    Args:
        mcp: FastMCP instance
        app: Optional Starlette app instance to inspect routes
        save_to_file (bool): Whether to save blueprint to file
        print_info (bool): Whether to print blueprint to console
    """
    blueprint = generate_blueprint(mcp, app)
    if print_info:
        print_blueprint(blueprint)
    if save_to_file:
        save_blueprint_to_file(blueprint)
    return blueprint
def add_blueprint_routes(app, mcp):
    """
    Add blueprint-related HTTP routes to the Starlette app.
    Args:
        app: Starlette app instance
        mcp: FastMCP instance
    """
    from starlette.responses import JSONResponse
    async def get_server_info(request):
        """Get server metadata and registered tools."""
        return JSONResponse({
            "server_name": mcp.name,
            "server_version": "1.0.0",
            "status": "running"
        })
    async def list_tools(request):
        """List all registered tools."""
        return JSONResponse({
            "tools": _extract_tools(mcp),
            "total_tools": len(_extract_tools(mcp))
        })
    async def list_resources(request):
        """List all registered resources."""
        return JSONResponse({
            "resources": _extract_resources(mcp),
            "total_resources": len(_extract_resources(mcp))
        })
    async def list_prompts(request):
        """List all registered prompts."""
        return JSONResponse({
            "prompts": _extract_prompts(mcp),
            "total_prompts": len(_extract_prompts(mcp))
        })
    async def get_blueprint(request):
        """Get complete server blueprint with all registered tools, resources, and prompts."""
        return JSONResponse(generate_blueprint(mcp))
    # Register routes
    app.add_route("/info", get_server_info, methods=["GET"])
    app.add_route("/tools", list_tools, methods=["GET"])
    app.add_route("/resources", list_resources, methods=["GET"])
    app.add_route("/prompts", list_prompts, methods=["GET"])
    app.add_route("/blueprint", get_blueprint, methods=["GET"])