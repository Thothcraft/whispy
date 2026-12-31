# `utils.mcp_server.metadata`

<small>`utils/mcp_server/metadata.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/mcp_server/metadata.py)</small>

OAuth discovery metadata documents for the hosted MCP server.

**`MCP_AUTHORIZATION_SERVER_URL`** = `os.getenv('MCP_AUTHORIZATION_SERVER_URL', 'https://api.omi.me')`

**`MCP_AUTHORIZATION_ENDPOINT`** = `f'{MCP_AUTHORIZATION_SERVER_URL}/authorize'`

**`MCP_TOKEN_ENDPOINT`** = `f'{MCP_AUTHORIZATION_SERVER_URL}/token'`

**`MCP_PROTECTED_RESOURCE_METADATA_URL`** = `f'{MCP_AUTHORIZATION_SERVER_URL}/.well-known/oauth-protected-resource/v1/mcp'`

**`MCP_LEGACY_PROTECTED_RESOURCE_METADATA_URL`** = `f'{MCP_AUTHORIZATION_SERVER_URL}/.well-known/oauth-protected-resource/v1/mcp/sse'`

**`MCP_SCOPES_SUPPORTED`** = `list(MCP_SUPPORTED_SCOPES)`

**`OPENAI_APPS_CHALLENGE_TOKEN`** = `'ZsVB_wpc4R35_tHloCZCokY6H2fBkKyBJrz-4MtXjYE'`

**`SCOPE_PERMISSION_TEXT`** = `{'memories.read': 'Read your Omi memories', 'memories.write': 'Create, edit, and delete your Omi memories', 'conversatio`


## Functions

### `protected_resource_metadata_url(path_kind: str) -> str`

The well-known document URL a challenge on ``path_kind`` must advertise.

### `protected_resource_document(resource: str) -> Dict[str, Any]`

RFC 9728 document for one resource path: ``resource`` equals the URL
the document describes — canonical for ``/v1/mcp``, legacy for
``/v1/mcp/sse`` (and the unqualified root document, for now).

### `authorization_server_document() -> Dict[str, Any]`
