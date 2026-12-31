# `database.memory_app_key_grants`

<small>`database/memory_app_key_grants.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/memory_app_key_grants.py)</small>

Canonical app/key memory grant Firestore reader (WS-G7).

**`APP_KEY_MEMORY_GRANTS_COLLECTION`** = `'memory_control'`

**`APP_KEY_MEMORY_GRANT_DOC_ID`** = `'app_key_memory_grants'`

**`APP_KEY_MEMORY_GRANT_SUBPATH`** = `f'{APP_KEY_MEMORY_GRANTS_COLLECTION}/{APP_KEY_MEMORY_GRANT_DOC_ID}'`

**`DEVELOPER_API_CONSUMER`** = `'developer_api'`

**`DEVELOPER_API_DEFAULT_APP_ID`** = `'developer_api'`

**`MCP_CONSUMER`** = `'mcp'`

**`MCP_DEFAULT_APP_ID`** = `'mcp-api'`


## class `AppKeyMemoryGrantStateRead`

Decorators: `dataclass(frozen=True)`

- **`present`** = `bool`
- **`malformed`** = `bool`
- **`state`** = `StatePayload`
- **`source_path`** = `str`
- **`reason`** = `str`

## Functions

### `app_key_memory_grants_document_path(uid: str) -> str`

### `read_app_key_memory_grants_state(uid: str, db_client: Any) -> AppKeyMemoryGrantStateRead`

Read the server-owned persisted memory app/key memory grant document.

Firestore path:
  users/{uid}/memory_control/app_key_memory_grants

Document shape is intentionally the same nested contract consumed by
`authorize_app_key_scope_memory_grant(...)`:
  grants.<consumer>.apps.<app_id>.keys.<key_id>

This helper only reads server-owned state through an explicitly supplied
backend/Admin SDK client. It does not accept request-body fields, and
missing/malformed state is surfaced so callers can fail closed through the
authorization contract.

### `build_app_key_scope_grant_contract_state(*, consumer: str, app_id: str, key_id: str, scopes: list[str], default_read: bool = False, archive_read: bool = False, write: bool = False, enabled: bool = True) -> StatePayload`

Build the persisted nested grant contract used by tests/admin tooling.

This is a pure shape helper, not a client-write API. Server admin tooling may
merge the returned nested map into
`users/{uid}/memory_control/app_key_memory_grants`.

### `seed_developer_api_key_memory_grant(uid: str, key_id: str, *, default_read: bool = False, write: bool = False, db_client: Optional[Any] = None) -> str`

Seed the server-owned app/key memory grant for a Developer API key.

Developer API keys created with ``memories:read`` and/or ``memories:write``
scopes need a matching persisted grant at
``users/{uid}/memory_control/app_key_memory_grants`` so the grant gate
(``authorize_memory_external_default_memory_read`` / ``_write``) does not
reject a freshly created key with ``missing_app_key_scope_grant``.

This performs a merge write so existing grants for other keys are preserved.
Returns the Firestore document path written.

### `seed_mcp_api_key_memory_grant(uid: str, key_id: str, *, default_read: bool = False, write: bool = False, db_client: Optional[Any] = None) -> str`

Seed the server-owned app/key memory grant for a hosted MCP key.

### `remove_developer_api_key_memory_grant(uid: str, key_id: str, *, db_client: Optional[Any] = None) -> None`

Remove the persisted app/key memory grant for a deleted Developer API key.

Deletes only the nested key entry via field-path deletion, preserving grants
for other keys under the same document.

## Internal functions

### `_looks_like_grants_contract(state: object) -> bool`

### `_default_db_client(db_client: Optional[Any]) -> Any`
