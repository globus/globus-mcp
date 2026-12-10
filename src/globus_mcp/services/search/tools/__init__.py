from collections.abc import Callable
from typing import Any

from globus_mcp.services.search.tools.index_show import globus_search_get_index
from globus_mcp.services.search.tools.query import globus_search_query_index
from globus_mcp.services.search.tools.subject_show import globus_search_get_item

ALL_SEARCH_TOOLS: list[Callable[..., Any]] = [
    globus_search_get_index,
    globus_search_query_index,
    globus_search_get_item,
]
