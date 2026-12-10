from mcp.server.mcpserver import MCPServer

from globus_mcp.services.transfer.tools import ALL_TRANSFER_TOOLS
from globus_mcp.tool import register_tools


def register_transfer(mcp: MCPServer) -> None:
    register_tools(mcp, ALL_TRANSFER_TOOLS)
