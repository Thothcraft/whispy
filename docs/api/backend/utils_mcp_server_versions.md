# `utils.mcp_server.versions`

<small>`utils/mcp_server/versions.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/mcp_server/versions.py)</small>

MCP protocol revision constants and version negotiation helpers.

Supported revisions, newest first: the 2026 stateless revision plus every
handshake revision released clients still negotiate.

**`JSONRPC_VERSION`** = `'2.0'`

**`META_PROTOCOL_VERSION`** = `'io.modelcontextprotocol/protocolVersion'`

**`META_CLIENT_INFO`** = `'io.modelcontextprotocol/clientInfo'`

**`META_CLIENT_CAPABILITIES`** = `'io.modelcontextprotocol/clientCapabilities'`

**`META_SERVER_INFO`** = `'io.modelcontextprotocol/serverInfo'`

**`PROTOCOL_VERSION_2026`** = `'2026-07-28'`

**`NEGOTIATED_FALLBACK_VERSION`** = `'2025-11-25'`

**`DEFAULT_PROTOCOL_VERSION`** = `'2025-03-26'`

**`BATCH_PROTOCOL_VERSIONS`** = `frozenset({'2025-03-26', '2024-11-05'})`

**`SERVER_INFO`** = `{'name': 'omi-mcp-server', 'version': '1.0.0'}`

**`MCP_CAPABILITIES`** = `{'tools': {}}`

**`TOOLS_LIST_TTL_MS`** = `3600000`

**`TOOLS_LIST_CACHE_SCOPE`** = `'private'`

**`MCP_PROTOCOL_VERSION_HEADER`** = `'mcp-protocol-version'`

**`MCP_METHOD_HEADER`** = `'mcp-method'`

**`MCP_NAME_HEADER`** = `'mcp-name'`


## class `JsonRpcProtocolError(Exception)`

A message-level protocol failure carried as a JSON-RPC error.

### `__init__(self, code: int, message: str, data: Optional[Dict[str, Any]] = None)`

## Functions

### `is_supported_version(version: Optional[str]) -> bool`

### `is_batch_era_version(version: Optional[str]) -> bool`

### `negotiate_protocol_version(requested: Any) -> str`

``initialize`` negotiation: echo a supported handshake revision else fall back.

### `declared_protocol_version(message: Dict[str, Any]) -> Optional[str]`

Per-message stateless revision from ``params._meta`` or message ``_meta``.

### `declared_client_capabilities(message: Dict[str, Any]) -> Any`

The ``_meta`` clientCapabilities value a stateless message carries, if any.

### `client_info_name(message: Dict[str, Any]) -> Optional[str]`

Best-effort client identity for analytics, from ``clientInfo`` or ``_meta``.

### `unsupported_version_error(requested: Optional[str] = None) -> JsonRpcProtocolError`

``UnsupportedProtocolVersionError`` (-32022) per the 2026-07-28 schema.

``error.data`` is exactly ``{supported, requested}`` — the client picks a
mutually supported version from ``supported`` and retries.

### `resolve_effective_version(message: Dict[str, Any], header_version: Optional[str]) -> str`

Resolve the effective revision for one message.

A stateless ``_meta`` declaration wins over the header; the two must agree
when both are present. Undeclared messages fall back to the header, then to
the legacy default. Unsupported explicit versions are rejected.
