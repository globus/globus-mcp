from mcp.server.mcpserver import MCPServer

from globus_mcp.services.search.tools import ALL_SEARCH_TOOLS
from globus_mcp.tool import register_tools


def register_search(mcp: MCPServer) -> None:
    register_tools(mcp, ALL_SEARCH_TOOLS)
