# `database.mcp_api_key`

<small>`database/mcp_api_key.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/mcp_api_key.py)</small>

**`_MCP_API_KEY_PATTERN`** = `re.compile('omi_mcp_[0-9a-f]{32}')`

**`MCP_EXPLICIT_SCOPES_FIELD`** = `'explicit_scopes'`


## Functions

### `create_mcp_key(user_id: str, name: str, scopes: Optional[list[str]] = None, app_id: Optional[str] = MCP_DEFAULT_APP_ID) -> Tuple[str, McpApiKey]`

Creates a new MCP API key for a user.
Returns the raw key and the key's metadata.

### `get_mcp_keys_for_user_with_repair_info(user_id: str) -> tuple[list[McpApiKey], frozenset[ApiKeyMetadataRepair]]`

Retrieves all MCP API keys and bounded metadata-repair reasons for a user.

### `get_mcp_keys_for_user(user_id: str) -> list[McpApiKey]`

Retrieves all MCP API keys for a user.

### `delete_mcp_key(user_id: str, key_id: str) -> None`

Deletes an MCP API key.

### `get_user_id_by_api_key(api_key: str) -> Optional[str]`

Verifies an API key and returns the associated user ID.
Uses a cache to avoid frequent database lookups.
Also updates the last_used_at timestamp on cache miss.

### `get_api_key_auth_result(api_key: str) -> ApiKeyAuthLookupResult`

Verifies an MCP API key and returns uid plus server-owned app/key/scopes.

MCP keys receive the compatible default agent scopes; risky capabilities
such as People cleanup remain explicit opt-ins. Older key documents may be
missing the app identity, scopes, and memory grant state introduced by the
app/key grant layer; repair them lazily on successful authentication so
existing agents keep working without regenerating keys.

### `get_user_and_scopes_by_api_key(api_key: str) -> Optional[Dict[str, Any]]`

## Internal functions

### `_db() -> Any`

### `_has_explicit_mcp_scopes(data: Dict[str, Any]) -> bool`

### `_memory_grant_spec(scopes: Optional[Sequence[str]] = None) -> tuple[list[str], bool, bool]`

### `_seed_mcp_memory_grant(user_id: str, key_id: str, app_id: str = MCP_DEFAULT_APP_ID, firestore_client: Any = None, batch: Any = None, *, scopes: Optional[Sequence[str]] = None) -> None`

### `_ensure_mcp_memory_grant(user_id: str, key_id: str, app_id: str, firestore_client: Any, batch: Any, *, key_scopes: Optional[Sequence[str]] = None) -> bool`

### `_delete_mcp_memory_grant(user_id: str, key_id: str, app_id: str = MCP_DEFAULT_APP_ID, firestore_client: Any = None) -> None`

### `_valid_cached_auth_context(cached_data: Dict[str, Any]) -> bool`

### `_get_api_key_auth_result(hashed_key: str, *, cache_available: bool = True) -> ApiKeyAuthLookupResult`

Use Firestore only after an unreadable marker; never reuse a prior read.

The deny side of the revocation fence runs at every checkpoint — entry,
after the cache read, after the Firestore read, and after the atomic
repair batch commits — even on paths where a malformed cache payload
already disabled the positive cache, so a concurrent revoke cannot slip
through a cache-error path. An unreadable marker (None) reloads the
lookup once without the positive cache; on that reloaded pass the marker
read is not retried, and the authoritative Firestore record decides.
