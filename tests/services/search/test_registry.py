from unittest.mock import create_autospec

from mcp.server.mcpserver import MCPServer

from globus_mcp.services.search.registry import SEARCH_TOOLS, register_search
from globus_mcp.services.search.tools import ALL_SEARCH_TOOLS


def test_register_search_with_titles_and_annotations():
    """Every tool has a title and says whether it only reads, so clients can ask before a change."""
    mcp = create_autospec(MCPServer, instance=True)
    register_search(mcp)
    registered = {call.args[0] for call in mcp.add_tool.call_args_list}
    assert registered == set(ALL_SEARCH_TOOLS) == set(SEARCH_TOOLS)
    for call in mcp.add_tool.call_args_list:
        title, annotations = SEARCH_TOOLS[call.args[0]]
        assert call.kwargs == {"title": title, "annotations": annotations}
        assert title
        assert annotations.title is None
        assert annotations.read_only_hint is not None
        if annotations.read_only_hint:
            # Reads return what other people wrote, so none claims a closed world.
            assert annotations.open_world_hint is None
        else:
            assert annotations.destructive_hint is not None
