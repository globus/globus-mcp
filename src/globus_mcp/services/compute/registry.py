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

# What each tool does, for clients that ask the user before a change.
_READ = {"read_only_hint": True, "destructive_hint": False, "open_world_hint": False}
_REGISTER = {
    "read_only_hint": False,
    "destructive_hint": False,
    "idempotent_hint": False,
    "open_world_hint": False,
}

COMPUTE_TOOL_ANNOTATIONS = {
    globus_compute_list_endpoints: ToolAnnotations(title="List Globus Compute endpoints", **_READ),
    globus_compute_get_task_status: ToolAnnotations(
        title="Show a Globus Compute task's status", **_READ
    ),
    globus_compute_register_python_function: ToolAnnotations(
        title="Register a Globus Compute Python function", **_REGISTER
    ),
    globus_compute_register_shell_command: ToolAnnotations(
        title="Register a Globus Compute shell command", **_REGISTER
    ),
    # A task runs the registered code on an endpoint, which can do anything the code does.
    globus_compute_submit_task: ToolAnnotations(
        title="Run a Globus Compute task",
        read_only_hint=False,
        destructive_hint=True,
        idempotent_hint=False,
        open_world_hint=True,
    ),
}


def register_compute(mcp: MCPServer) -> None:
    for tool in ALL_COMPUTE_TOOLS:
        mcp.add_tool(tool, annotations=COMPUTE_TOOL_ANNOTATIONS[tool])
