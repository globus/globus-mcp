# Globus MCP Server

The Globus [MCP](https://modelcontextprotocol.io) Server enables LLM applications to interact
with [Globus](https://www.globus.org/) services.

## About

This server is a basic abstraction over the Globus platform and its service APIs (e.g.,
Transfer, Search, Compute). Each tool is a thin wrapper around a Globus API operation. There is
little to no extra business logic and no additional policy layer: a tool can do only what the
authenticated Globus identity is already allowed to do. Access control is enforced by Globus
(collection permissions, Auth policies) and by your MCP client's tool approvals.

### Running Locally

Running locally is the primary use case. The server is designed to run on your own machine,
launched by a desktop MCP client (e.g. Claude Desktop, Claude Code) over stdio. By default it
acts **as you**, using your Globus login.

Restrictions:

- **Login needs a local browser.** The first tool call opens a browser on the same machine
  and completes login through a localhost callback. Headless machines, SSH sessions,
  containers, and remote dev environments aren't supported for interactive login.
- **You may be asked to log in again.** Refresh tokens aren't requested, so you'll log in
  again after access tokens expire. A tool that needs additional consent (e.g. a collection
  requiring a specific identity) triggers another browser login partway through the call.
- **Tokens are stored locally** in the Globus SDK's default token file.
- **Single user.** One server process serves one Globus identity.

## Supported Tools

### [Globus Auth](https://docs.globus.org/api/auth/)
- `globus_auth_userinfo` - Identify the current logged-in user. (always enabled)

### [Globus Transfer](https://docs.globus.org/api/transfer/)

These tools are gated by `--services transfer`.

- `globus_transfer_list_endpoints_and_collections` - List endpoints and collections the user has
  access to
- `globus_transfer_search_endpoints_and_collections` - Use a filter string to search all endpoints
  and collections that are visible to the user
- `globus_transfer_submit_task` - Submit a transfer task between two collections
- `globus_transfer_list_task_events` - Get a list of task events
- `globus_transfer_list_directory` - List contents of a directory on a collection

### [Globus Search](https://docs.globus.org/api/search/)

These tools are gated by `--services search`.

- `globus_search_get_index` — Fetch metadata for a single Globus Search index. List mode is not presently supported.
- `globus_search_query_index` — query an index. Supports all search options: filters, facets, boosts, sort. Optional control of what fields are returned.
- `globus_search_get_item` - Fetch one known subject ID from a given search index. Optional control of what fields are returned.

### [Globus Compute](https://docs.globus.org/compute/)

These tools are gated by `--services compute`.

- `globus_compute_list_endpoints` - List endpoints that the user has access to
- `globus_compute_register_python_function` - Register a Python function
- `globus_compute_register_shell_command` - Register a shell command
- `globus_compute_submit_task` - Submit a task to an endpoint
- `globus_compute_get_task_status` - Retrieve the status and result of a task

## Configuration

The following configuration is compatible with most LLM applications that support MCP such as
[Claude Desktop](https://modelcontextprotocol.io/docs/develop/connect-local-servers):

```json
{
  "mcpServers": {
    "globus-mcp": {
      "command": "uvx",
      "args": ["globus-mcp"]
    }
  }
}
```

### Limiting Tool Registration

By default, the Globus MCP server registers tools for the most common services. To register tools for only
specific services, use the `--services` command-line flag:

```json
{
  "mcpServers": {
    "globus-mcp": {
      "command": "uvx",
      "args": ["globus-mcp", "--services", "transfer", "search"]
    }
  }
}
```

### Specifying Client Credentials

If you've [registered a client application](https://docs.globus.org/api/auth/developer-guide/#register-app)
in the [Globus Web Application](https://app.globus.org/settings/developers/), you can specify the client
credentials via the `GLOBUS_CLIENT_ID` and `GLOBUS_CLIENT_SECRET` environment variables:

```json
{
  "mcpServers": {
    "globus-mcp": {
      "command": "uvx",
      "args": ["globus-mcp"],
      "env": {
        "GLOBUS_CLIENT_ID": "...",
        "GLOBUS_CLIENT_SECRET": "..."
      }
    }
  }
}
```

> **Note:** With client credentials set, all tools act as the client's identity rather than yours.
> "My endpoints", "my tasks", and directory listings reflect the client, and collections must
> grant it access directly.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for development setup and the conventions for adding
tools.
