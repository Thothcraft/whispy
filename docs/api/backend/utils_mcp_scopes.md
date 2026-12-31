# `utils.mcp_scopes`

<small>`utils/mcp_scopes.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/mcp_scopes.py)</small>

**`MCP_DEFAULT_APP_ID`** = `'mcp-api'`

**`MCP_MEMORY_GRANT_SCOPES`** = `['memories.read', 'memories.write']`

**`MCP_MEMORY_CONTROL_COLLECTION`** = `'memory_control'`

**`MCP_APP_KEY_MEMORY_GRANTS_DOC_ID`** = `'app_key_memory_grants'`


## Functions

### `validate_mcp_scopes(scopes: object) -> bool`

Return True iff ``scopes`` is a non-empty list of supported MCP scopes.

### `normalize_mcp_scopes(scopes: Optional[list[str]], *, explicit_scopes: bool = False) -> list[str]`

Normalize MCP API key scopes while preserving explicitly narrowed grants.

When ``explicit_scopes`` is False (legacy keys and omitted-scopes creation),
keys receive the full compatibility default scope set plus any explicitly
requested opt-in scopes. When ``explicit_scopes`` is True, only the
caller's validated scope set is retained without widening to defaults.
