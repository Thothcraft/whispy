# `database.mcp_cache_integrity`

<small>`database/mcp_cache_integrity.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/mcp_cache_integrity.py)</small>

Signed envelopes for MCP Redis cache values.

Redis is a shared cache, not a trusted store: any producer (or a stolen
credential) can write a value under a ``mcp:*`` key. Every cache payload is
therefore wrapped in an HMAC-SHA256 envelope so an unsigned or foreign-signed
blob is dropped and the caller falls through to the authoritative Firestore
read instead of minting an identity or client record.

The signing key is derived from ``ENCRYPTION_SECRET`` with HKDF-SHA256
(``info="mcp-cache-v1"``), so cache MACs never reuse a raw application secret
directly. Each envelope also binds a short type tag (``"cimd"`` for client
metadata, ``"at"`` for access-token identities): a valid signed blob copied
across cache types fails closed instead of being reinterpreted.

**`_SECRET_ENV`** = `'ENCRYPTION_SECRET'`

**`_HKDF_INFO`** = `b'mcp-cache-v1'`

**`_ENVELOPE_VERSION`** = `2`


## Functions

### `integrity_available() -> bool`

### `dumps_signed(payload: Any, type_tag: str) -> Optional[str]`

Serialize ``payload`` with its type tag and a MAC over both fields, or
``None`` when no signing secret is configured — an unsigned envelope must
never be produced, so callers must treat ``None`` as "do not cache".

### `loads_verified(raw: Optional[str], type_tag: str) -> Optional[Any]`

Return the payload only when the envelope is shaped right, carries the
expected type tag, and MACs under the configured key.

Any mismatch — wrong tag, wrong key, tampered fields, malformed JSON —
returns ``None``; cross-type reuse and unsigned attacker writes can never
serve cache content.

## Internal functions

### `_derive_key(secret: str) -> bytes`

`@functools.lru_cache(maxsize=8)`

### `_key() -> Optional[bytes]`

Derive the cache-signing key, or ``None`` when no secret is configured.
The HKDF derivation is memoized per distinct secret, so a changed
``ENCRYPTION_SECRET`` still switches keys while the hot path derives once.

### `_canonical(payload: Any) -> bytes`
