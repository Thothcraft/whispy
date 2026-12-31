# `database.mcp_oauth`

<small>`database/mcp_oauth.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/mcp_oauth.py)</small>

**`PRODUCTION_MCP_RESOURCE_URL`** = `'https://api.omi.me/v1/mcp'`

**`BETA_MCP_RESOURCE_URL`** = `'https://api.omiapi.com/v1/mcp'`

**`MCP_RESOURCE_URL`** = `canonical_mcp_resource_url(os.getenv('MCP_RESOURCE_URL', PRODUCTION_MCP_RESOURCE_URL))`

**`MCP_LEGACY_RESOURCE_URL`** = `legacy_mcp_resource_url(MCP_RESOURCE_URL)`

**`DEFAULT_CLIENT_ID`** = `os.getenv('MCP_OAUTH_CHATGPT_CLIENT_ID', 'omi-chatgpt-prod')`

**`DEFAULT_CLIENT_NAME`** = `os.getenv('MCP_OAUTH_CHATGPT_CLIENT_NAME', 'ChatGPT')`

**`DEFAULT_CLAUDE_CLIENT_ID`** = `os.getenv('MCP_OAUTH_CLAUDE_CLIENT_ID', 'omi-claude-prod')`

**`DEFAULT_CLAUDE_CLIENT_NAME`** = `os.getenv('MCP_OAUTH_CLAUDE_CLIENT_NAME', 'Claude')`

**`DEFAULT_PUBLIC_CLIENT_ID`** = `os.getenv('MCP_OAUTH_PUBLIC_CLIENT_ID', 'omi-mcp-public')`

**`DEFAULT_PUBLIC_CLIENT_NAME`** = `os.getenv('MCP_OAUTH_PUBLIC_CLIENT_NAME', 'Omi MCP Public')`

**`SUPPORTED_SCOPES`** = `MCP_SUPPORTED_SCOPES`

**`ACCESS_TOKEN_TTL_SECONDS`** = `int(os.getenv('MCP_OAUTH_ACCESS_TOKEN_TTL_SECONDS', '3600'))`

**`AUTH_CODE_TTL_SECONDS`** = `int(os.getenv('MCP_OAUTH_AUTH_CODE_TTL_SECONDS', '600'))`

**`REFRESH_TOKEN_TTL_DAYS`** = `int(os.getenv('MCP_OAUTH_REFRESH_TOKEN_TTL_DAYS', '365'))`

**`MCP_OAUTH_REPLAY_GRACE_SECONDS`** = `int(os.getenv('MCP_OAUTH_REPLAY_GRACE_SECONDS', '120'))`

**`MCP_OAUTH_REPLAY_REISSUE_LIMIT`** = `int(os.getenv('MCP_OAUTH_REPLAY_REISSUE_LIMIT', '2'))`

**`PKCE_ALLOWED_RE`** = `re.compile('^[A-Za-z0-9._~-]{43,128}$')`

**`SUPPORTED_TOKEN_AUTH_METHODS`** = `['client_secret_post', 'none']`

**`PUBLIC_CHATGPT_CLIENT_IDS`** = `set(CONNECTOR_ACCESS_REGISTRY['chatgpt']['client_ids'])`

**`CHATGPT_READ_SCOPE_FLOOR`** = `frozenset(CONNECTOR_ACCESS_REGISTRY['chatgpt']['required_scopes'])`

**`PRODUCTION_CROSS_PLANE_CLIENT_IDS`** = `{'omi-chatgpt-prod', 'omi-claude-prod'}`

**`CHATGPT_CONNECTOR_REDIRECT_URI_PREFIX`** = `'https://chatgpt.com/connector/oauth/'`

**`CLAUDE_CONNECTOR_REDIRECT_URI`** = `'https://claude.ai/api/mcp/auth_callback'`


## class `AccountDeletionAccessBlocked(RuntimeError)`

Raised when an OAuth write loses the deletion-admission race.

## class `RefreshRotationUnavailable(RuntimeError)`

Refresh rotation exhausted its transient Firestore retry budget.

## class `OAuthAccessTokenDict(TypedDict)`

MCP OAuth access-token document (mcp_oauth_access_tokens).

Every field is populated when the document is written, so all keys are
treated as required by the write-path contract.

- **`id`** = `str`
- **`grant_id`** = `str`
- **`uid`** = `str`
- **`client_id`** = `str`
- **`resource`** = `str`
- **`scopes`** = `List[str]`
- **`created_at`** = `datetime`
- **`expires_at`** = `datetime`
- **`revoked_at`** = `Optional[datetime]`

## class `OAuthRefreshTokenDict(TypedDict)`

MCP OAuth refresh-token document (mcp_oauth_refresh_tokens).

Every field is populated when the document is written, so all keys are
treated as required by the write-path contract.

- **`id`** = `str`
- **`grant_id`** = `str`
- **`token_family_id`** = `str`
- **`uid`** = `str`
- **`client_id`** = `str`
- **`resource`** = `str`
- **`scopes`** = `List[str]`
- **`created_at`** = `datetime`
- **`expires_at`** = `datetime`
- **`used_at`** = `Optional[datetime]`
- **`replaced_by`** = `Optional[str]`
- **`revoked_at`** = `Optional[datetime]`
- **`replay_detected_at`** = `Optional[datetime]`

## Functions

### `hash_secret(secret: str) -> str`

### `get_client(client_id: str) -> Optional[Dict[str, Any]]`

### `verify_client_secret(client: Dict[str, Any], client_secret: Optional[str]) -> bool`

### `verify_client_auth(client: Dict[str, Any], client_secret: Optional[str]) -> bool`

### `token_endpoint_auth_methods_supported() -> List[str]`

### `validate_redirect_uri(client: Dict[str, Any], redirect_uri: str) -> bool`

### `validate_resource(client: Dict[str, Any], resource: str) -> bool`

### `client_id_is_first_party_chatgpt(client_id: object) -> bool`

True for the first-party ChatGPT directory client ids (prod and dev).

### `implied_client_scopes(client_id: object) -> frozenset[str]`

Scopes every grant held by ``client_id`` carries, regardless of what it requested.

First-party ChatGPT grants carry the standard read floor. Grants approved
before the floor existed (memories.read only) are upgraded on their next
refresh by ``rotate_refresh_token``, so raising the floor here upgrades
every live ChatGPT grant within one access-token lifetime, with no
reconnect. Write and opt-in scopes are never implied.

### `normalize_scopes(scope: Optional[str], client: Optional[Dict[str, Any]] = None) -> List[str]`

### `pkce_s256(code_verifier: str) -> str`

### `validate_pkce_challenge(code_challenge: Optional[str], code_challenge_method: Optional[str]) -> bool`

### `create_or_update_grant(uid: str, client_id: str, resource: str, scopes: List[str]) -> Dict[str, Any]`

### `issue_authorization_code(uid: str, grant_id: str, client_id: str, redirect_uri: str, resource: str, scopes: List[str], code_challenge: str) -> str`

### `create_grant_and_authorization_code_if_allowed(uid: str, client_id: str, redirect_uri: str, resource: str, scopes: List[str], code_challenge: str) -> Tuple[Dict[str, Any], str]`

Atomically fence deletion admission with both OAuth consent writes.

### `consume_authorization_code(code: str, client_id: str, redirect_uri: str, resource: str, code_verifier: str) -> Optional[Dict[str, Any]]`

### `exchange_authorization_code_for_tokens(code: str, client_id: str, redirect_uri: str, resource: Optional[str], code_verifier: str) -> Optional[Dict[str, Any]]`

### `issue_token_pair(grant: Dict[str, Any], scopes: Optional[List[str]] = None, token_family_id: Optional[str] = None) -> Dict[str, Any]`

### `get_active_grant(grant_id: str) -> Optional[Dict[str, Any]]`

### `validate_access_token(access_token: str, resource: str = MCP_RESOURCE_URL) -> Optional[Dict[str, Any]]`

### `rotate_refresh_token(refresh_token: str, client_id: str, resource: Optional[str], scope: Optional[str] = None, *, on_outcome: Optional[Callable[[str], None]] = None) -> Optional[Dict[str, Any]]`

Rotate atomically; report a committed outcome without coupling to metrics.

### `revoke_grant(grant_id: str, replay_detected: bool = False) -> None`

### `list_user_grants(uid: str) -> List[Dict[str, Any]]`

### `revoke_user_grant(uid: str, grant_id: str) -> bool`

### `delete_user_oauth_credentials(uid: str) -> None`

Revoke and remove every OAuth credential and authorization code for a user.

## Internal functions

### `_typed_transactional(func: Callable[..., Any]) -> Callable[..., Any]`

Typed shim around firestore.transactional (SDK stub gap).

### `_typed_doc(doc: Any) -> Dict[str, Any]`

Typed adapter for Firestore DocumentSnapshot.to_dict().

### `_now() -> datetime`

### `_csv_env(name: str) -> List[str]`

### `_csv_values(value: object) -> List[str]`

### `_secret_hash_from_config(config: Dict[str, Any]) -> str`

### `_client_from_config(config: Dict[str, Any]) -> Optional[Dict[str, Any]]`

### `_env_clients() -> Dict[str, Dict[str, Any]]`

### `_legacy_chatgpt_client(client_id: Optional[str] = None) -> Dict[str, Any]`

### `_default_claude_client() -> Dict[str, Any]`

### `_public_redirect_uris() -> List[str]`

### `_builtin_public_chatgpt_client(client_id: str) -> Optional[Dict[str, Any]]`

Built-in public PKCE clients the desktop references by stable id.

### `_finalize_client(client: Optional[Dict[str, Any]]) -> Optional[Dict[str, Any]]`

Apply built-in provider defaults to configured and generated clients.

### `_default_public_client() -> Optional[Dict[str, Any]]`

### `_path_has_unsafe_segment(path: str) -> bool`

### `_redirect_uri_matches_prefix(redirect_uri: str, prefix: str) -> bool`

### `_grant_write(uid: str, client_id: str, resource: str, scopes: List[str], *, ref: Any, doc: Any, now: datetime) -> Tuple[Any, Dict[str, Any], Dict[str, Any]]`

### `_oauth_memory_grant_ref(uid: str) -> Any`

### `_oauth_memory_grant_contract(grant: Dict[str, Any]) -> Dict[str, Any]`

### `_oauth_memory_grant_entry_is_absent(state: object, grant: Dict[str, Any]) -> bool`

### `_oauth_memory_grant_entry(state: object, grant: Dict[str, Any]) -> Any`

### `_widen_enabled_memory_grant(entry: object, grant: Dict[str, Any]) -> Optional[Dict[str, Any]]`

Union newly consented memory capabilities onto an enabled grant entry.

A later consent that adds ``memories.read`` or ``memories.write`` must update
the persisted capability flags. Disabled entries are left untouched so a
re-consent cannot re-enable a control-plane disable, and ``archive_read``
is never granted from this path.

### `_memory_grant_fields_patch(grant: Dict[str, Any], fields: Dict[str, Any]) -> Dict[str, Any]`

### `_create_oauth_memory_grant_if_absent(transaction: Any, grant_ref: Any, snapshot: Any, grant: Dict[str, Any], *, widen: bool = False) -> bool`

### `_ensure_oauth_memory_grant(grant: Dict[str, Any]) -> bool`

Create a missing OAuth memory grant without changing control-plane state.

### `_grant_document_id(uid: str, client_id: str, resource: str) -> str`

### `_grant_is_revoked(grant: Dict[str, Any]) -> bool`

### `_grant_recency_key(grant: Dict[str, Any]) -> Any`

### `_authorization_code_write(uid: str, grant_id: str, client_id: str, redirect_uri: str, resource: str, scopes: List[str], code_challenge: str, *, now: datetime) -> Dict[str, Any]`

### `_new_access_token() -> str`

### `_new_refresh_token() -> str`

### `_build_token_pair_writes(grant: Dict[str, Any], scopes: Optional[List[str]] = None, token_family_id: Optional[str] = None) -> Tuple[str, str, Any, OAuthAccessTokenDict, Any, OAuthRefreshTokenDict, Any]`

### `_token_pair_response(access_token: str, refresh_token: str, scopes: List[str]) -> Dict[str, Any]`

### `_valid_oauth_scopes(value: object) -> Optional[List[str]]`

### `_nonempty_string(data: Dict[str, Any], field: str) -> Optional[str]`

### `_is_unexpired(value: object, now: datetime) -> bool`

### `_validated_access_token_identity(data: Dict[str, Any], grant: Dict[str, Any], resource: str, *, now: datetime) -> Optional[Dict[str, Any]]`

### `_record_grant_last_used(grant_id: str) -> None`
