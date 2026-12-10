# Contributing

## Development

```sh
make sync    # install dependencies
make format  # format and auto-fix lint issues
make check   # format-check, lint, mypy, and tests
```

## Adding a Tool

Tools live in `src/globus_mcp/services/<service>/` and are registered by adding them to that
service's `ALL_<SERVICE>_TOOLS` list. Every tool is decorated with `@tool(...)` from
`globus_mcp.tool`:

```python
from mcp.types import ToolAnnotations

from globus_mcp.tool import tool


@tool(
    title="Transfer: List Directory",
    annotations=ToolAnnotations(read_only_hint=True, open_world_hint=True),
)
def globus_transfer_list_directory(...):
    """Docstring becomes the tool description shown to the model."""
```

### Titles

Titles are human-readable and take the form:

```
<Service>: <Verb> <Object>
```

- `<Service>` is the service name as passed to `--services` (`Transfer`, `Search`, `Compute`).
- `<Verb>` should come from a small, consistent vocabulary:
  - `List` — return many resources (`List Endpoints`, `List Task Events`)
  - `Get` — return one known resource by ID (`Get Index`, `Get Task Status`)
  - `Search` / `Query` — filter or query a set of resources
- Don't repeat the service in the object: `Compute: Submit Task`, not
  `Compute: Submit Compute Task`.

### Names

Tool names are derived from the Python function name and must mirror the title:

```
globus_<service>_<verb>_<object>
```

The name is `globus_` followed by the title, lowercased, with `": "` and spaces replaced by
underscores:

| Title                                      | Name                                             |
| ------------------------------------------ | ------------------------------------------------ |
| `Transfer: List Directory`                 | `globus_transfer_list_directory`                 |
| `Transfer: List Endpoints and Collections` | `globus_transfer_list_endpoints_and_collections` |
| `Search: Query Index`                      | `globus_search_query_index`                      |
| `Compute: Get Task Status`                 | `globus_compute_get_task_status`                 |

Renaming a tool is a breaking change for clients — call it out in the release notes and update
the tool list in `README.md`.

### Annotations

Every tool must set `annotations=ToolAnnotations(...)` with at least `read_only_hint`. Also set
the hints that apply:

- `read_only_hint=True` — the tool does not modify any state.
- `destructive_hint` — for non-read-only tools, whether it may overwrite or delete data.
- `idempotent_hint` — for non-read-only tools, whether repeating the call has no further effect.
- `open_world_hint=True` — the tool talks to an external service (true for all Globus API calls).

### Enforcement

`tests/test_tool.py` checks every registered tool for:

- a title and annotations with `read_only_hint` set
  (`test_all_service_tools_advertise_title_and_annotations`)
- a title prefixed with its service, and a name matching the title
  (`test_all_service_tool_names_follow_title_pattern`)
