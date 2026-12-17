from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from dataclasses import dataclass

from globus_compute_sdk import Client
from globus_sdk import AuthClient, GlobusApp, SearchClient, TransferClient
from mcp.server.mcpserver import MCPServer

from globus_mcp.auth import get_globus_app


@dataclass
class GlobusContext:
    app: GlobusApp
    auth_client: AuthClient | None = None
    transfer_client: TransferClient | None = None
    compute_client: Client | None = None
    search_client: SearchClient | None = None


@asynccontextmanager
async def lifespan(server: MCPServer[GlobusContext]) -> AsyncIterator[GlobusContext]:
    try:
        app = get_globus_app()
        yield GlobusContext(app=app)
    finally:
        pass
