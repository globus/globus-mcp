from unittest.mock import Mock

import pytest
from mcp.server.mcpserver import MCPServer
from mcp.types import ToolAnnotations

from globus_mcp.server import service_registry
from globus_mcp.tool import get_tool_options, register_tools, tool


def _plain(x: int) -> int:
    return x


def test_tool_decorator_returns_original_function():
    @tool(title="Echo")
    def echo(x: int) -> int:
        return x

    assert echo(3) == 3
    assert get_tool_options(echo)["title"] == "Echo"


def test_get_tool_options_undecorated():
    assert get_tool_options(_plain) == {}


def test_register_tools_forwards_options():
    annotations = ToolAnnotations(read_only_hint=True)

    @tool(title="Echo", annotations=annotations)
    def echo(x: int) -> int:
        return x

    mcp = Mock(spec=MCPServer)
    register_tools(mcp, [echo, _plain])

    first, second = mcp.add_tool.call_args_list
    assert first.args == (echo,)
    assert first.kwargs["title"] == "Echo"
    assert first.kwargs["annotations"] is annotations
    assert second.args == (_plain,)
    assert second.kwargs == {}


@pytest.mark.asyncio
@pytest.mark.parametrize("service", sorted(service_registry))
async def test_all_service_tools_advertise_title_and_annotations(service: str):
    mcp = MCPServer("test")
    service_registry[service](mcp)

    tools = await mcp.list_tools()
    assert tools
    for t in tools:
        assert t.title, f"{t.name} has no title"
        assert t.annotations is not None, f"{t.name} has no annotations"
        assert t.annotations.read_only_hint is not None, f"{t.name} has no read_only_hint"


def _expected_tool_name(title: str) -> str:
    """``"Transfer: List Directory"`` -> ``"globus_transfer_list_directory"``."""
    service, _, action = title.partition(": ")
    return "_".join(["globus", service, *action.split()]).lower()


@pytest.mark.asyncio
@pytest.mark.parametrize("service", sorted(service_registry))
async def test_all_service_tool_names_follow_title_pattern(service: str):
    """Tool names are ``globus_<service>_<verb>_<object>``, mirroring the
    ``"<Service>: <Verb> <Object>"`` title."""
    mcp = MCPServer("test")
    service_registry[service](mcp)

    tools = await mcp.list_tools()
    assert tools
    for t in tools:
        assert t.title
        assert t.title.lower().startswith(f"{service}: "), f"{t.title!r} lacks '{service}:' prefix"
        assert t.name == _expected_tool_name(t.title), f"{t.name} does not match title {t.title!r}"
