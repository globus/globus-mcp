from unittest.mock import Mock

from mcp.server.mcpserver import MCPServer

from globus_mcp.services.search.registry import SEARCH_TOOL_ANNOTATIONS, register_search
from globus_mcp.services.search.tools import ALL_SEARCH_TOOLS


def test_register_search_with_annotations():
    """Every tool says whether it only reads, so clients can ask before a change."""
    mcp = Mock(spec=MCPServer)
    register_search(mcp)
    registered = {call.args[0] for call in mcp.add_tool.call_args_list}
    assert registered == set(ALL_SEARCH_TOOLS)
    for call in mcp.add_tool.call_args_list:
        annotations = call.kwargs["annotations"]
        assert annotations is SEARCH_TOOL_ANNOTATIONS[call.args[0]]
        assert annotations.title
        assert annotations.read_only_hint is True
        assert annotations.open_world_hint is None
    assert set(SEARCH_TOOL_ANNOTATIONS) == registered
