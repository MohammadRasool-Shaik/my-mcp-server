from mcp.server.fastmcp import FastMCP

mcp = FastMCP('Test')

@mcp.tool()
def test_tool() -> str:
    """Test tool"""
    return 'test'

# Check tool manager
print("Tool Manager:", mcp._tool_manager)
print("Tool Manager type:", type(mcp._tool_manager))
print("Tool Manager attributes:", [a for a in dir(mcp._tool_manager) if not a.startswith('__')])

# Try to get tools from tool manager
if hasattr(mcp._tool_manager, 'tools'):
    print("Tool Manager.tools:", mcp._tool_manager.tools)

if hasattr(mcp._tool_manager, '_tools'):
    print("Tool Manager._tools:", mcp._tool_manager._tools)

# Check list_tools method
print("\nlist_tools method:", mcp.list_tools)
print("list_tools result:", mcp.list_tools())

# Check call_tool
print("\ncall_tool method:", mcp.call_tool)

