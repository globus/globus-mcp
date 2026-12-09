from mcp.server.mcpserver import MCPServer
from mcp.types import ToolAnnotations

from globus_mcp.services.search.tools import ALL_SEARCH_TOOLS
from globus_mcp.services.search.tools.index_show import globus_search_show_index_description
from globus_mcp.services.search.tools.query import globus_search_query
from globus_mcp.services.search.tools.subject_show import globus_search_get_item

# What each tool does, for clients that ask the user before a change. Each one
# only reads from Globus Search. Indexes and their entries are written by anyone
# who creates one, so the tools keep MCP's open-world default.
_READ = ToolAnnotations(read_only_hint=True, destructive_hint=False)

# Each tool's title, to name it to the user in plain words, and its annotations.
SEARCH_TOOLS = {
    globus_search_show_index_description: ("Show a Globus Search index", _READ),
    globus_search_query: ("Query a Globus Search index", _READ),
    globus_search_get_item: ("Show a Globus Search entry", _READ),
}


def register_search(mcp: MCPServer) -> None:
    for tool in ALL_SEARCH_TOOLS:
        title, annotations = SEARCH_TOOLS[tool]
        mcp.add_tool(tool, title=title, annotations=annotations)
