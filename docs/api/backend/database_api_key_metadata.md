# `database.api_key_metadata`

<small>`database/api_key_metadata.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/api_key_metadata.py)</small>

**`MCP_API_KEY_AUTH_CONTEXT_VERSION`** = `3`

**`DEV_API_KEY_AUTH_CONTEXT_VERSION`** = `1`

**`_EPOCH_UTC`** = `datetime(1970, 1, 1, tzinfo=timezone.utc)`

**`_PREFIX_PATTERNS`** = `{'mcp': re.compile('omi_mcp_[0-9a-f]{4}\\.\\.\\.[0-9a-f]{4}'), 'dev': re.compile('omi_dev_[0-9a-f]{4}\\.\\.\\.[0-9a-f]{4`

**`_LEGACY_PREFIXES`** = `{'mcp': 'omi_mcp_legacy', 'dev': 'omi_dev_legacy'}`

**`_LEGACY_NAMES`** = `{'mcp': 'Legacy MCP API key', 'dev': 'Legacy Developer API key'}`

**`_APP_ID_PATTERN`** = `re.compile('[A-Za-z0-9][A-Za-z0-9_-]{0,127}')`

**`_RAW_TOKEN_PATTERN`** = `re.compile('omi_(?:mcp|dev)_[0-9a-f]{32}')`

**`_HASH_PATTERN`** = `re.compile('[0-9a-f]{64}')`


## class `ApiKeyMetadataRepair(str, Enum)`

- **`NAME`** = `'name'`
- **`KEY_PREFIX`** = `'key_prefix'`
- **`CREATED_AT`** = `'created_at'`
- **`LAST_USED_AT`** = `'last_used_at'`
- **`APP_ID`** = `'app_id'`
- **`SCOPES`** = `'scopes'`

## class `ApiKeyAuthRepair(str, Enum)`

- **`DOCUMENT_ID`** = `'document_id'`
- **`APP_ID`** = `'app_id'`
- **`SCOPES`** = `'scopes'`
- **`MEMORY_GRANT`** = `'memory_grant'`
- **`CACHE_READ`** = `'cache_read'`
- **`CACHE_WRITE`** = `'cache_write'`

## class `ApiKeyCacheReadMode(str, Enum)`

- **`HIT`** = `'hit'`
- **`MISS`** = `'miss'`
- **`ERROR`** = `'error'`

## class `ApiKeyValidationError(ValueError)`

Raised only for caller-correctable API-key creation input.

## class `ApiKeyRevocationUnavailableError(RuntimeError)`

Raised when revocation cannot invalidate an active auth cache safely.

## class `ApiKeyMetadataProjection`

Decorators: `dataclass(frozen=True)`

- **`metadata`** = `dict[str, Any]`
- **`repairs`** = `frozenset[ApiKeyMetadataRepair]`

## class `ApiKeyAuthLookupResult`

Decorators: `dataclass(frozen=True)`

- **`context`** = `Optional[dict[str, Any]]`
- **`repairs`** = `frozenset[ApiKeyAuthRepair]`

## class `ApiKeyCacheReadResult`

Decorators: `dataclass(frozen=True)`

- **`mode`** = `ApiKeyCacheReadMode`
- **`data`** = `Optional[dict[str, Any]]`

## Functions

### `contains_raw_api_key(value: object) -> bool`

### `is_valid_api_key_hash(value: object) -> TypeGuard[str]`

### `project_api_key_metadata(*, document_id: object, raw: object, snapshot_create_time: object, key_kind: str) -> ApiKeyMetadataProjection`

Project non-auth key metadata into a complete, safe API response shape.

Firestore's document ID is the sole public identity. Malformed display-only
fields are repaired at this read boundary so a key that can authenticate is
still visible and revocable, without echoing a possible raw token from the
stored ``key_prefix`` field.

### `normalize_api_key_scopes(value: object, *, allowed_scopes: Sequence[str], required_scopes: Sequence[str] = (), missing_scopes: Optional[Sequence[str]] = None) -> Optional[list[str]]`

Return scopes in canonical order, dropping malformed or unknown values.

### `api_key_scopes_need_repair(value: object, normalized: Optional[Sequence[str]], *, allowed_scopes: Sequence[str], missing_is_valid: bool) -> bool`

Compare scope sets without treating equivalent list ordering as damage.

### `normalize_api_key_app_id(value: object, *, default: str) -> str`

Return a bounded app identity, or the credential type's stable default.

### `valid_api_key_app_id(value: object) -> Optional[str]`

Validate a persisted app identity without repairing malformed values.

### `api_key_auth_user_id(raw: object) -> Optional[str]`

Extract the only data field required to authenticate a matching key doc.

## Internal functions

### `_coerce_utc_datetime(value: object) -> Optional[datetime]`
