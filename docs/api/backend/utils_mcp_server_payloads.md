# `utils.mcp_server.payloads`

<small>`utils/mcp_server/payloads.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/mcp_server/payloads.py)</small>

Tool-result payload shaping shared by the MCP transport and handlers.

Leaf module: imports only ``versions`` constants so tool handlers can measure
the exact serialized size of what the transport will emit without importing
the transport itself.

## Functions

### `json_safe(value: Any) -> Any`

### `compact_json(value: Any) -> str`

### `tool_result_payload(result: Dict[str, Any]) -> Dict[str, Any]`

### `tool_error_payload(code: str, message: str) -> Dict[str, Any]`

### `complete_result(result: Dict[str, Any], effective_version: str) -> Dict[str, Any]`

2026-07-28 results carry resultType and serverInfo ``_meta``.

### `tool_response_serialized_chars(result: Dict[str, Any]) -> int`

Largest serialized size a tool response can take on the wire.

Measures the SSE frame variant — ``json.dumps`` defaults (``ensure_ascii``
escaping and spaced separators) plus ``data:`` framing — with the
2026-07-28 ``complete_result`` decoration and a small ``id``. The plain
``JSONResponse`` body is strictly smaller for the same result, so this is
an upper bound for both transports. A client echoing an oversized ``id``
inflates only its own envelope.

## Internal functions

### `_json_default(value: Any) -> Any`
