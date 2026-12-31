# `thoth.mcp`

<small>`thoth/mcp.py` · [source](https://github.com/Thothcraft/thothcraft-iot/blob/main/firmware/room-node/thoth/mcp.py)</small>

MCP (Model Context Protocol) stdio server for Thoth.

Exposes the platform to MCP hosts (Claude Desktop, agents, IDEs) as
tools backed by the same context/event model as the REST API — no
separate logic: context reads ``/v1/context``, events stream over
``/v1/events/stream`` (SSE), collection/actuation ride the node relay.

Run: ``thoth mcp`` — speaks JSON-RPC 2.0 on stdin/stdout (newline-
delimited). Credentials come from ``WHISPY_API_KEY`` or
``~/.whispy/credentials.json`` (``whispy login``).

**`PROTOCOL_VERSION`** = `'2025-03-26'`

**`SERVER_INFO`** = `{'name': 'thoth', 'version': '1.0.0'}`

**`TOOLS`** = `[{'name': 'thoth_devices', 'description': "List the user's Thoth nodes: id, name, online, health summary.", 'inputSchema`


## Functions

### `serve() -> None`

Newline-delimited JSON-RPC 2.0 on stdio.

## Internal functions

### `_client()`

### `_call_tool(name: str, args: Dict[str, Any]) -> Any`

### `_result(request_id: Any, result: Any) -> Dict[str, Any]`

### `_error(request_id: Any, code: int, message: str) -> Dict[str, Any]`

### `_handle(req: Dict[str, Any]) -> Optional[Dict[str, Any]]`
