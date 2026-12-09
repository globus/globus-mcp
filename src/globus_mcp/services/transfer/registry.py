from mcp.server.mcpserver import MCPServer
from mcp.types import ToolAnnotations

from globus_mcp.services.transfer.tools import (
    ALL_TRANSFER_TOOLS,
    globus_transfer_get_task_events,
    globus_transfer_list_directory,
    globus_transfer_list_endpoints_and_collections,
    globus_transfer_search_endpoints_and_collections,
    globus_transfer_submit_task,
)

# What each tool does, for clients that ask the user before a change. The
# collections, folders and task events they return come from endpoints that
# other institutions run, so they are left open-world, as the MCP default has it.
_READ = ToolAnnotations(read_only_hint=True, destructive_hint=False)

# Each tool's title, to name it to the user in plain words, and its annotations.
TRANSFER_TOOLS = {
    globus_transfer_search_endpoints_and_collections: ("Search Globus collections", _READ),
    globus_transfer_list_endpoints_and_collections: (
        "List Globus collections by relationship",
        _READ,
    ),
    globus_transfer_get_task_events: ("Show a Globus transfer task's events", _READ),
    globus_transfer_list_directory: ("List a folder on Globus", _READ),
    # A transfer writes to the destination and can replace files already there.
    globus_transfer_submit_task: (
        "Submit a Globus transfer",
        ToolAnnotations(
            read_only_hint=False,
            destructive_hint=True,
            idempotent_hint=False,
        ),
    ),
}


def register_transfer(mcp: MCPServer) -> None:
    for tool in ALL_TRANSFER_TOOLS:
        title, annotations = TRANSFER_TOOLS[tool]
        mcp.add_tool(tool, title=title, annotations=annotations)
