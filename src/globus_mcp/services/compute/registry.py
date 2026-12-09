from mcp.server.mcpserver import MCPServer

from globus_mcp.services.compute.tools import ALL_COMPUTE_TOOLS
from globus_mcp.tool import register_tools


def register_compute(mcp: MCPServer) -> None:
    register_tools(mcp, ALL_COMPUTE_TOOLS)
