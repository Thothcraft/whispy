# `utils.mcp_server.errors`

<small>`utils/mcp_server/errors.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/mcp_server/errors.py)</small>

Error types shared by hosted MCP handlers and transport.

## class `ToolExecutionError(Exception)`

Exception raised when a tool execution fails.

``http_status`` records the originating HTTP status when the failure came
from a REST-domain ``HTTPException``, so the REST routers can rethrow the
exact status (409/422/404...) while the JSON-RPC tool surface still maps
``code`` to its stable ``isError`` schema.

### `__init__(self, message: str, code: int = -32000, *, analytics_authorization_denied: bool = False, analytics_rate_limited: bool = False, http_status: Optional[int] = None)`

## Functions

### `authorization_denied_error(message: str) -> ToolExecutionError`

Preserve a product-authorization denial separately from its MCP code.

### `tool_error_from_http(exc: HTTPException) -> ToolExecutionError`

### `raise_tool_error_from_http(exc: HTTPException) -> NoReturn`

### `raise_screen_activity_index_error(exc: FailedPrecondition) -> NoReturn`

Turn a missing-Firestore-index failure into a typed, actionable tool error.

The app-filtered screen activity query needs a composite index (appName +
timestamp). Without it Firestore raises FailedPrecondition, which otherwise
surfaces to the MCP client as an opaque 500 (see AGENTS.md gotcha #7).

### `raise_conversation_index_error(exc: FailedPrecondition) -> NoReturn`

### `raise_action_item_index_error(exc: FailedPrecondition) -> NoReturn`

### `stable_error_code(exc: ToolExecutionError) -> str`

Map a tool failure to the stable snake_case code in ``structuredContent.error``.
