# `utils.mcp_client`

<small>`utils/mcp_client.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/mcp_client.py)</small>

MCP (Model Context Protocol) client for connecting to remote MCP servers.

Handles:
- OAuth metadata discovery and authorization flow
- MCP tool discovery via JSON-RPC (initialize + tools/list)
- MCP tool execution via JSON-RPC (tools/call)
- Brandfetch logo fetching

**`MCP_CLIENT_NAME`** = `'Omi'`

**`MCP_CLIENT_VERSION`** = `'1.0.0'`

**`MCP_PROTOCOL_VERSION`** = `'2025-03-26'`

**`MCP_OAUTH_STATE_EXPIRY_SECONDS`** = `600`


## Functions

### `async discover_oauth_metadata(server_url: str) -> Optional[dict[str, Any]]`

Discover OAuth authorization server metadata from an MCP server.

Checks /.well-known/oauth-authorization-server relative to the server origin.
Returns metadata dict or None if the server does not require OAuth.

### `async register_oauth_client(registration_endpoint: str, redirect_uri: str, scopes: Optional[list[str]] = None) -> dict[str, Any]`

Dynamically register an OAuth client (RFC 7591).

Returns dict with client_id and optionally client_secret.

### `generate_pkce_pair() -> tuple[str, str]`

Generate a PKCE code_verifier and code_challenge (S256).

Returns (code_verifier, code_challenge).

### `build_authorization_url(authorization_endpoint: str, client_id: str, redirect_uri: str, state: str, scopes: Optional[list[str]] = None, code_challenge: Optional[str] = None) -> str`

Build the authorization URL for the OAuth flow.

### `async exchange_oauth_code(token_endpoint: str, code: str, redirect_uri: str, client_id: str, client_secret: Optional[str] = None, code_verifier: Optional[str] = None) -> dict[str, Any]`

Exchange an authorization code for access + refresh tokens.

### `async refresh_oauth_token(token_endpoint: str, refresh_token: str, client_id: str, client_secret: Optional[str] = None) -> dict[str, Any]`

Refresh an expired access token.

### `async discover_mcp_tools(server_url: str, access_token: Optional[str] = None) -> list[ChatTool]`

Connect to an MCP server and discover available tools.

Tries Streamable HTTP transport first (POST-based), then falls back to
SSE transport (GET event stream + POST to advertised endpoint).
Returns a list of ChatTool objects with is_mcp=True.

### `async call_mcp_tool(server_url: str, tool_name: str, arguments: dict[str, Any], access_token: Optional[str] = None, oauth_tokens: Optional[dict[str, Any]] = None, transport: str = 'streamable_http') -> str`

Call an MCP tool and return the text result.

Supports both Streamable HTTP and SSE transports.
If a 401 is received and oauth_tokens are available, attempts a token refresh and retries once.

### `async fetch_brandfetch_logo(domain: str) -> Optional[str]`

Fetch a logo URL for a domain using Brandfetch CDN.

Strips subdomains (e.g. mcp.notion.com -> notion.com) since logo services
only have logos for root domains.
Returns the logo CDN URL (which can be used as an image URL directly).

### `create_mcp_oauth_state(app_id: str, uid: str) -> str`

Create a single-use OAuth state for an MCP app connection.

The state is an opaque random token; the app_id/uid pair it stands for lives
server-side in Redis. The callback trusts only a state this server issued, so a
caller cannot forge a state that binds an app connection to another account.

### `consume_mcp_oauth_state(state_token: str) -> Optional[tuple[str, str]]`

Atomically consume an MCP OAuth state and return its (app_id, uid) pair.

Returns None for a missing, expired, already-used, or malformed state. GETDEL
keeps consumption single-use: a separate GET then DELETE would let two concurrent
callbacks carrying the same state both read it before either delete runs.

## Internal functions

### `_jsonrpc_request(method: str, params: Optional[dict[str, Any]] = None, req_id: Optional[int] = None) -> dict[str, Any]`

### `_resolve_mcp_url(server_url: str) -> list[str]`

Return a list of candidate URLs to try for an MCP server.

Many MCP servers expose their Streamable HTTP transport at /http or /sse
rather than at the root. If the user provides just the origin (no path or
path is /), we generate candidates with the common suffixes so that tool
discovery and invocation succeed without requiring the user to know the
exact path.

### `async _mcp_post(server_url: str, payload: dict[str, Any], access_token: Optional[str] = None, session_id: Optional[str] = None) -> tuple[dict[str, Any], Optional[str]]`

Send a JSON-RPC request to an MCP server via Streamable HTTP.

Returns (response_dict, session_id). The session_id may be updated from the
Mcp-Session-Id response header and should be passed to subsequent requests.

### `_parse_sse_response(text: str) -> dict[str, Any]`

Parse an SSE response and extract the last JSON-RPC result.

### `async _sse_send_and_receive(sse_url: str, payloads: list[dict[str, Any]], access_token: Optional[str] = None, timeout_seconds: float = 30.0) -> list[dict[str, Any]]`

Send JSON-RPC requests via the MCP SSE transport and collect responses.

Opens a GET connection to the SSE endpoint, waits for the endpoint event,
then POSTs each payload to the advertised endpoint URL and collects
JSON-RPC responses from the SSE stream.

Returns a list of JSON-RPC response dicts (one per payload that has an id).

### `async _sse_send_and_receive_inner(sse_url: str, payloads: list[dict[str, Any]], access_token: Optional[str] = None) -> list[dict[str, Any]]`

Inner SSE implementation wrapped by _sse_send_and_receive with a timeout.

### `async _discover_tools_via_sse(sse_url: str, access_token: Optional[str] = None) -> list[dict[str, Any]]`

Discover MCP tools using SSE transport.

Sends initialize + notifications/initialized + tools/list via SSE and returns
the raw tool dicts from the server.

### `async _call_tool_via_sse(sse_url: str, tool_name: str, arguments: dict[str, Any], access_token: Optional[str] = None) -> dict[str, Any]`

Call an MCP tool using SSE transport. Returns the JSON-RPC response dict.

### `_resolve_sse_url(server_url: str) -> list[str]`

Return candidate SSE endpoint URLs.

### `_build_chat_tools(mcp_tools: list[dict[str, Any]], endpoint_url: str, transport: str = 'streamable_http') -> list[ChatTool]`

Convert raw MCP tool dicts to ChatTool objects.

### `async _initialize_session(server_url: str, access_token: Optional[str] = None) -> Optional[str]`

Establish an MCP session by sending initialize + notifications/initialized.

Returns the session_id to use for subsequent requests.

### `async _call_mcp_tool_http(server_url: str, tool_name: str, arguments: dict[str, Any], access_token: Optional[str] = None, oauth_tokens: Optional[dict[str, Any]] = None) -> str`

Call an MCP tool via Streamable HTTP transport.

### `async _call_mcp_tool_sse(server_url: str, tool_name: str, arguments: dict[str, Any], access_token: Optional[str] = None, oauth_tokens: Optional[dict[str, Any]] = None) -> str`

Call an MCP tool via SSE transport.

### `_extract_tool_result(resp: dict[str, Any]) -> str`

Extract text result from a JSON-RPC tool call response.

Tool execution failures are reported in-band as result.isError=true (MCP
spec), not as JSON-RPC errors. Those must be returned with an "Error"
prefix: callers (utils/retrieval/tools/app_tools.py) detect failures by
prefix to drive circuit-breaker/webhook-health tracking, and the LLM needs
an explicit failure marker to avoid claiming the action succeeded.

### `_extract_root_domain(domain: str) -> str`

Extract root domain from a full domain (e.g. mcp.notion.com -> notion.com).
