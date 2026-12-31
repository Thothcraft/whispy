# `utils.mcp_server.transport`

<small>`utils/mcp_server/transport.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/mcp_server/transport.py)</small>

Streamable HTTP transport and JSON-RPC dispatch for the hosted MCP server.

Both the canonical ``/v1/mcp`` and legacy ``/v1/mcp/sse`` routes delegate here.
The transport is stateless: bearer-token auth scopes every request, POST-level
rate limiting charges once per JSON-RPC message, and tool execution failures
surface as model-visible ``isError`` results rather than JSON-RPC errors.

## class `McpRequestContext`

Per-POST context shared by every message in the request.

Decorators: `dataclass`

- **`auth_context`** = `MCPAuthContext`
- **`header_version`** = `Optional[str]`
- **`mcp_method`** = `Optional[str]`
- **`mcp_name`** = `Optional[str]`
- **`in_batch`** = `bool`
- **`client_name`** = `str`
- **`user_agent`** = `Optional[str]`
- **`path_kind`** = `str`
- **`extra`** = `Dict[str, Any]`

## Functions

### `create_mcp_response(id: Any, result: Dict[str, Any]) -> Dict[str, Any]`

Create a JSON-RPC 2.0 response.

### `create_mcp_error(id: Any, code: int, message: str, data: Optional[Dict[str, Any]] = None) -> Dict[str, Any]`

Create a JSON-RPC 2.0 error response.

### `require_tool_scope(auth_context: MCPAuthContext, tool_name: str) -> None`

### `handle_mcp_message(auth_context: MCPAuthContext, message: Dict[str, Any], request: Optional[McpRequestContext] = None) -> Optional[Dict[str, Any]]`

Process one MCP JSON-RPC message and return its response, or None.

### `async dispatch_message(auth_context: MCPAuthContext, message: Dict[str, Any], request: McpRequestContext) -> Optional[Dict[str, Any]]`

Dispatch one message: write-bucket charge on critical_executor, then the
sync handler on db_executor.

### `prepare_messages(body: Any, *, header_version: Optional[str], mcp_method: Optional[str], mcp_name: Optional[str]) -> Tuple[Optional[List[Dict[str, Any]]], Optional[Dict[str, Any]]]`

Validate the POST body shape and batch-era rules.

Returns ``(messages, None)`` on success or ``(None, error_response)``; batch
failures are single JSON-RPC errors with a null id, never HTTP 500s.

### `header_violation_error(body: Any, *, header_version: Optional[str], mcp_method: Optional[str], mcp_name: Optional[str]) -> Optional[Dict[str, Any]]`

Return a JSON-RPC error body when the request HEADERS are at fault.

``HeaderMismatchError`` (-32020) and ``UnsupportedProtocolVersionError``
(-32022) caused by HTTP headers answer HTTP 400 per the 2026-07-28 schema.
Body-level ``_meta`` version problems are NOT checked here — they stay
per-message errors on a 200 response.

### `async handle_post_request(request: Request, authorization: Optional[str], *, path_kind: str) -> Response`

Serve one Streamable HTTP POST on either the canonical or legacy path.

### `no_stream_get_response() -> Response`

GET: this server offers no server-initiated stream, so 405 per spec.

### `handle_head(authorization: Optional[str], path_kind: str = 'canonical', request: Optional[Request] = None) -> Response`

### `handle_delete(authorization: Optional[str], path_kind: str = 'canonical', request: Optional[Request] = None) -> Response`

## Internal functions

### `_protocol_error_response(msg_id: Any, exc: JsonRpcProtocolError) -> Dict[str, Any]`

### `_tools_for_scopes(scopes: List[str]) -> List[Dict[str, Any]]`

### `_tool_call_analytics(auth_context: MCPAuthContext, request: McpRequestContext, tool_name: Any, *, outcome: str, authorization_outcome: str, error_category: str, error_code: str, duration_ms: float, result_count: int, effective_version: str) -> None`

### `_handle_tool_call(auth_context: MCPAuthContext, request: McpRequestContext, msg_id: Any, params: Dict[str, Any], effective_version: str, marker_client_name: Optional[str] = None) -> Optional[Dict[str, Any]]`

### `_envelope_error(message: Dict[str, Any]) -> Optional[Tuple[int, str, Any]]`

Validate the JSON-RPC envelope of one message.

Returns ``(code, message, response_id)`` for malformed requests or ``None``
when the envelope is well-formed. Envelope failures answer ``-32600`` with
a null id; a present ``params`` that is not an object answers ``-32602``
bound to the request id.

### `_charge_write_bucket(auth_context: MCPAuthContext, policy_name: str) -> None`

### `_write_bucket_failure(exc: HTTPException) -> Tuple[str, str, str, str]`

Map a write-bucket limiter failure to (stable code, model-visible
message, authorization_outcome, error_category).

Only the 429 detail is forwarded — it is the limiter's own message. Other
details can carry internal identifiers (limiter backend addresses, bucket
keys), so model-visible text stays generic.

### `_write_rate_policy(auth_context: MCPAuthContext, message: Dict[str, Any], request: McpRequestContext) -> Optional[str]`

Return the write-bucket policy a tools/call would consume, or None.

Quota is only burned for messages that would actually reach the handler:
malformed envelopes, integrity-header mismatches, unresolvable versions,
unknown tools, and scope failures all answer before execution.

### `_client_capabilities_error(message: Dict[str, Any], header_version: Optional[str]) -> Optional[Dict[str, Any]]`

2026-07-28 requires every request to carry ``clientCapabilities`` ``_meta``.

Both official SDKs (``mcp`` Python 2.0.0, ``@modelcontextprotocol/client``
2.0.0) stamp it on every modern call, so a 2026-declared request without a
capabilities OBJECT is a malformed request: ``-32602`` on HTTP 400.
Notifications (no ``id``, the same test as the all-notifications 202 path)
and ``initialize`` are exempt: the spec requirement is on requests.
Older revisions and undeclared messages are untouched.

### `_request_client_name(messages: List[Any], user_agent: Optional[str]) -> str`

### `_request_protocol_version(messages: List[Any], header_version: Optional[str]) -> str`

Analytics-facing version for the whole POST.

An explicit ``_meta`` declaration wins. When no message declares one but
the POST carries an ``initialize``, the version the server actually
negotiated for it — not a disagreeing header — is what the client observes.

### `_emit_request_observability(*, uid: str, auth_type: str, path_kind: str, http_status: int, method_enums: List[str], message_count: int, is_handshake: bool, protocol_version: str, client_name: str, tool_name: Optional[str], duration_ms: float) -> None`

The 100% ``mcp_request`` structured log plus the daily ``MCP Active`` marker.

### `_sse_response(responses: List[Dict[str, Any]]) -> StreamingResponse`

Wrap JSON-RPC payloads as ``event: message`` SSE frames.
