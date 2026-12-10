"""
Co-locate MCP tool metadata (title, annotations, ...) with tool definitions.

Tool modules don't have access to the ``MCPServer`` instance, so the SDK's
``@mcp.tool(...)`` decorator isn't usable. ``@tool(...)`` records the same
keyword arguments on the function, and ``register_tools`` forwards them to
``MCPServer.add_tool`` when a service is enabled.
"""

from collections.abc import Callable, Iterable
from typing import Any, TypeVar

from mcp.server.mcpserver import MCPServer
from mcp.types import Icon, ToolAnnotations

F = TypeVar("F", bound=Callable[..., Any])

_TOOL_OPTIONS_ATTR = "__globus_mcp_tool_options__"


def tool(
    *,
    name: str | None = None,
    title: str | None = None,
    description: str | None = None,
    annotations: ToolAnnotations | None = None,
    icons: list[Icon] | None = None,
    meta: dict[str, Any] | None = None,
    structured_output: bool | None = None,
) -> Callable[[F], F]:
    """Attach ``MCPServer.add_tool`` keyword arguments to a tool function.

    Mirrors the signature of ``@mcp.tool(...)``. The function itself is returned
    unchanged, so it can still be called directly (e.g. in tests).
    """
    options = {
        "name": name,
        "title": title,
        "description": description,
        "annotations": annotations,
        "icons": icons,
        "meta": meta,
        "structured_output": structured_output,
    }

    def decorator(fn: F) -> F:
        setattr(fn, _TOOL_OPTIONS_ATTR, options)
        return fn

    return decorator


def get_tool_options(fn: Callable[..., Any]) -> dict[str, Any]:
    """Return the options recorded by ``@tool(...)``, or ``{}`` if undecorated."""
    options: dict[str, Any] = getattr(fn, _TOOL_OPTIONS_ATTR, {})
    return options


def register_tools(mcp: MCPServer, tools: Iterable[Callable[..., Any]]) -> None:
    """Register each tool on ``mcp``, applying any ``@tool(...)`` options."""
    for fn in tools:
        mcp.add_tool(fn, **get_tool_options(fn))
