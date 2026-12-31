# `utils.mcp_server.auth`

<small>`utils/mcp_server/auth.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/mcp_server/auth.py)</small>

Authentication for the hosted MCP transport (OAuth bearer + legacy MCP keys).

**`MCP_RESOURCE_URL`** = `mcp_oauth_db.MCP_RESOURCE_URL`

**`MCP_AUTH_UNAVAILABLE_RETRY_AFTER_SECONDS`** = `int(os.getenv('MCP_AUTH_UNAVAILABLE_RETRY_AFTER_SECONDS', '30'))`

**`MCP_LEGACY_API_KEY_SCOPES`** = `list(MCP_FULL_ACCESS_SCOPES)`

**`READ_SCOPE_HINT`** = `' '.join(sorted((scope for scope in MCP_FULL_ACCESS_SCOPES if scope.endswith('.read'))))`


## class `MCPAuthContext`

Decorators: `dataclass`

- **`uid`** = `str`
- **`auth_type`** = `str`
- **`scopes`** = `List[str]`
- **`app_id`** = `Optional[str]`
- **`key_id`** = `Optional[str]`
- **`client_id`** = `Optional[str]`
- **`resource`** = `Optional[str]`
- **`grant_id`** = `Optional[str]`
- **`memory_context`** = `Optional[ProductAuthorizationContext]`

## Functions

### `authenticate_api_key_auth_context(authorization: Optional[str]) -> Optional[ProductAuthorizationContext]`

### `authenticate_mcp_request(authorization: Optional[str], request: Optional[Request] = None) -> Optional[MCPAuthContext]`

Validate Authorization and return an MCP auth context.

Raises 503 (never 401) when the token store itself is unreachable: a client
told "unauthorized" discards its token and restarts the whole OAuth dance,
which is the wrong answer to a transient backend outage.

### `mcp_auth_store_unavailable_exception() -> HTTPException`

Return a retryable failure for an unreachable MCP token store.

### `authenticate_api_key(authorization: Optional[str]) -> Optional[str]`

Validate API key from Authorization header and return user_id if valid.

### `invalid_mcp_auth_exception(detail: str = 'Missing, malformed, unknown, or revoked MCP credential. Use an omi_mcp_ key or MCP OAuth bearer token in Authorization; omi_dev_ keys belong to /v1/dev/.', path_kind: str = 'canonical') -> HTTPException`

Return an MCP OAuth discovery hint for clients that need authorization.

The challenge advertises the protected-resource document for the path that
was actually requested, so a legacy-path client discovers the legacy
``/v1/mcp/sse`` audience rather than the canonical one.

## Internal functions

### `_enforce_mcp_cutover_access(uid: str, request: Optional[Request] = None) -> None`

Fence MCP product principals when cutover enforcement is enabled.

HTTP callers pass the live Request so generation rules see the real
method/path/headers; Request-free callers evaluate as a mutating product
path so positive-generation and migrating/new rules apply fail-closed.

### `_mcp_memory_context_from_auth_data(user_data: Dict[str, Any]) -> ProductAuthorizationContext`

### `_authenticate_mcp_token(token: str, request: Optional[Request] = None) -> Optional[MCPAuthContext]`
