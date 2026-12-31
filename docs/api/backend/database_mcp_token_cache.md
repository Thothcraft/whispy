# `database.mcp_token_cache`

<small>`database/mcp_token_cache.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/mcp_token_cache.py)</small>

Redis positive-only cache for MCP OAuth access-token validation.

``validate_access_token`` runs on every hosted MCP request. A validated token
identity is cached for at most ``CACHE_TTL_CAP_SECONDS`` so steady traffic does
not re-read the token and grant documents per request; every hit still
revalidates shape, expiry, scopes, audience equivalence, and the per-grant
revocation marker, so a hit is only ever as fresh as the marker.

Revocation writes a ``mcp:oauth:revoked:{sha256(grant_id)}`` marker BEFORE the
Firestore revoke so a validation that slipped between the marker and the
Firestore write still fails, then deletes every cached token the grant index
knows about. All Redis failures raise ``McpTokenStoreUnavailable`` — revocation
callers keep it fail-closed (a revoke that cannot write its marker reports no
success), while ``validate_access_token`` degrades to the authoritative
Firestore path when the cache, marker, or throttle store is down.

Plaintext tokens are never placed in keys, values, or logs: keys are sha256
digests of the token and grant ids. Cached identities are HMAC-signed via
``database.mcp_cache_integrity`` so a forged Redis write can never mint an
identity; when the signing secret is absent the OAuth path fails closed.

**`ACCESS_TOKEN_CACHE_TTL_CAP_SECONDS`** = `60`

**`LAST_USED_THROTTLE_SECONDS`** = `600`

**`_ACCESS_TOKEN_KEY_PREFIX`** = `'mcp:oauth:at:'`

**`_REVOKED_GRANT_KEY_PREFIX`** = `'mcp:oauth:revoked:'`

**`_GRANT_TOKENS_KEY_PREFIX`** = `'mcp:oauth:grant_tokens:'`

**`_LAST_USED_KEY_PREFIX`** = `'mcp:oauth:last_used:'`

**`_INTEGRITY_TAG`** = `'at'`


## class `McpTokenStoreUnavailable(RuntimeError)`

A Redis cache/marker/throttle operation failed — the caller decides
whether its operation can safely fall back to Firestore.

## Functions

### `grant_revocation_marker_exists(grant_id: str) -> bool`

Fail-closed marker read: a Redis error raises, never silently passes.

### `read_access_token(access_token: str, resource: str) -> Optional[Dict[str, Any]]`

Return a validated cached identity for ``access_token``, or ``None``.

``None`` covers cache miss, malformed or forged (MAC-invalid) entries,
expired entries, audience mismatch, and revoked grants — the caller then
runs the Firestore path. A missing signing secret fails closed: unsigned
cache data can never be trusted.

### `fill_access_token(access_token: str, identity: Dict[str, Any], expires_at_epoch: float, *, index_ttl_seconds: int) -> None`

Cache a fully validated identity with TTL min(60s, token time-to-live),
and index the token hash under its grant for targeted revocation.
``index_ttl_seconds`` is the access-token TTL the caller guarantees.

### `invalidate_grant(grant_id: str, *, marker_ttl_seconds: int) -> None`

Mark the grant revoked (the marker outlives the access-token TTL so
late validations still fail), purge every cached token the grant index
tracks, and clear the index itself. Called before the Firestore revoke:
the marker write is the mandatory part — if it cannot be written the
caller must not report a successful revoke, and once written it keeps
blocking cached entries even when a later purge step fails.

### `claim_last_used_write(access_token: str) -> bool`

Throttle ``last_used_at`` writes to one per token per 600s: only the
caller whose ``SET NX EX`` claim lands may write Firestore.

## Internal functions

### `_redis() -> Any`

### `_sha256(value: str) -> str`

### `_access_token_key(access_token: str) -> str`

### `_revoked_grant_key(grant_id: str) -> str`

### `_grant_tokens_key(grant_id: str) -> str`

### `_last_used_key(access_token: str) -> str`

### `_decode(raw: Any) -> Optional[str]`

### `_entry_is_valid(entry: object, resource: str, now: float) -> bool`

Revalidate a cached identity on every hit: shape, scopes, expiry, and
canonical/legacy audience equivalence (cross-host audiences never match).

### `_access_token_key_from_hash(token_hash: str) -> str`
