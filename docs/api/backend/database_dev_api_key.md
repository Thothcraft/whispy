# `database.dev_api_key`

<small>`database/dev_api_key.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/dev_api_key.py)</small>

**`DEV_API_KEY_APP_ID`** = `'developer_api'`

**`_DEV_API_KEY_PATTERN`** = `re.compile('omi_dev_[0-9a-f]{32}')`


## Functions

### `create_dev_key(user_id: str, name: str, scopes: Optional[List[str]] = None) -> Tuple[str, DevApiKey]`

Creates a new Developer API key for a user.
If scopes are not provided, defaults to read-only scopes.
Returns the raw key and the key's metadata.

### `get_dev_keys_for_user_with_repair_info(user_id: str) -> tuple[List[DevApiKey], frozenset[ApiKeyMetadataRepair]]`

Retrieves Developer API keys and bounded metadata-repair reasons for a user.

### `get_dev_keys_for_user(user_id: str) -> List[DevApiKey]`

Retrieves all Developer API keys for a user.

### `delete_dev_key(user_id: str, key_id: str)`

Deletes a Developer API key.

### `get_user_id_by_api_key(api_key: str) -> Optional[str]`

Verifies a Developer API key and returns the associated user ID.
Uses a cache to avoid frequent database lookups.
Also updates the last_used_at timestamp on cache miss.

### `get_api_key_auth_result(api_key: str) -> ApiKeyAuthLookupResult`

Verifies a Developer API key and returns the associated user ID and scopes.
Uses a cache to avoid frequent database lookups.
Also updates the last_used_at timestamp on cache miss.
Returns dict with 'user_id' and 'scopes' keys, or None if invalid.
If scopes don't exist in the database, returns None (treated as read-only by has_scope).

### `get_user_and_scopes_by_api_key(api_key: str) -> Optional[dict]`

## Internal functions

### `_db() -> Any`

### `_normalize_dev_scopes(value: object, *, new_key_default: bool = False) -> Optional[list[str]]`

### `_valid_cached_auth_context(cached_data: dict[str, Any]) -> bool`

### `_get_api_key_auth_result(hashed_key: str, *, cache_available: bool = True) -> ApiKeyAuthLookupResult`

Use Firestore only after an unreadable marker; never reuse a prior read.

The deny side of the revocation fence runs at every checkpoint — entry,
after the cache read, after the Firestore read, and after the fill — even
on paths where a malformed cache payload already disabled the positive
cache, so a concurrent revoke cannot slip through a cache-error path. An
unreadable marker (None) reloads the lookup once without the positive
cache; on that reloaded pass the marker read is not retried, and the
authoritative Firestore record decides.
