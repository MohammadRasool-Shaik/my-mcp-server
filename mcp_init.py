"""
MCP Server - Initialize and register all tools, resources, and prompts
"""

from mcp.server.fastmcp import FastMCP
from tools import fetch_weather


def register_tools(mcp: FastMCP) -> None:
    """
    Register all tools with the MCP server.

    Args:
        mcp: FastMCP instance
    """
    @mcp.tool()
    def fetch_weather_tool(city: str) -> str:
        """Get current weather for a city."""
        return fetch_weather(city)


def register_resources(mcp: FastMCP) -> None:
    """
    Register all resources with the MCP server.

    Args:
        mcp: FastMCP instance
    """
    # Add resources here
    pass


def register_prompts(mcp: FastMCP) -> None:
    """
    Register all prompts with the MCP server.

    Args:
        mcp: FastMCP instance
    """
    # Add prompts here
    pass


def initialize_mcp(mcp: FastMCP) -> None:
    """
    Initialize and register all MCP components.

    Args:
        mcp: FastMCP instance
    """
    register_tools(mcp)
    register_resources(mcp)
    register_prompts(mcp)

