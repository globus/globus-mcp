from mcp.server.mcpserver import MCPServer
from mcp.types import ToolAnnotations

from globus_mcp.services.compute.tools import (
    ALL_COMPUTE_TOOLS,
    globus_compute_get_task_status,
    globus_compute_list_endpoints,
    globus_compute_register_python_function,
    globus_compute_register_shell_command,
    globus_compute_submit_task,
)

# What each tool does, for clients that ask the user before a change. Endpoints
# and task results can come from other people's endpoints and code, so the reads
# keep MCP's open-world default. Registering only writes to Globus Compute.
_READ = ToolAnnotations(read_only_hint=True, destructive_hint=False)
_REGISTER = ToolAnnotations(
    read_only_hint=False, destructive_hint=False, idempotent_hint=False, open_world_hint=False
)

# Each tool's title, to name it to the user in plain words, and its annotations.
COMPUTE_TOOLS = {
    globus_compute_list_endpoints: ("List Globus Compute endpoints", _READ),
    globus_compute_get_task_status: ("Show a Globus Compute task's status", _READ),
    globus_compute_register_python_function: (
        "Register a Globus Compute Python function",
        _REGISTER,
    ),
    globus_compute_register_shell_command: ("Register a Globus Compute shell command", _REGISTER),
    # A task runs the registered code on an endpoint, which can do anything the code does.
    globus_compute_submit_task: (
        "Run a Globus Compute task",
        ToolAnnotations(
            read_only_hint=False,
            destructive_hint=True,
            idempotent_hint=False,
            open_world_hint=True,
        ),
    ),
}


def register_compute(mcp: MCPServer) -> None:
    for tool in ALL_COMPUTE_TOOLS:
        title, annotations = COMPUTE_TOOLS[tool]
        mcp.add_tool(tool, title=title, annotations=annotations)
