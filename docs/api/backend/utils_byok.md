# `utils.byok`

<small>`utils/byok.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/byok.py)</small>

Per-request BYOK (Bring Your Own Keys) key plumbing.

The desktop client sends user-provided API keys as headers on every request
(`X-BYOK-OpenAI`, `X-BYOK-Anthropic`, `X-BYOK-Gemini`, `X-BYOK-Deepgram`).
A FastAPI middleware stashes them in a per-request contextvar; the LLM/STT
clients can then read them without re-reading the request object.

Keys are NEVER persisted — only fingerprints (see `database.users.set_byok_active`).

Firestore BYOK state is the **source of truth**.  Per-request headers are
validated against enrolled fingerprints so that:
  - BYOK-active users MUST send keys that match their enrolled fingerprints.
  - Non-BYOK users' headers are silently ignored (Omi keys are used).

**`_BYOK_PEPPER`** = `os.getenv('BYOK_FINGERPRINT_PEPPER', '')`

**`_BYOK_STATE_CACHE_MAX`** = `1024`

**`_BYOK_STATE_CACHE_TTL`** = `30`

**`BYOK_HEADERS`** = `{'openai': 'x-byok-openai', 'anthropic': 'x-byok-anthropic', 'gemini': 'x-byok-gemini', 'openrouter': 'x-byok-openrouter`

**`_BYOK_RECOVERY_PATHS`** = `frozenset({'/v1/payments/available-plans', '/v1/users/budget-choice', '/v1/payments/overage-info', '/v1/users/me/byok-ac`


## class `BYOKMiddleware(BaseHTTPMiddleware)`

Extract BYOK headers from each HTTP request into the contextvar.

NOTE: BaseHTTPMiddleware does NOT fire for WebSocket connections
(scope["type"] == "websocket"). WebSocket handlers must call
``extract_byok_from_websocket`` + ``set_byok_keys`` manually.

### `async dispatch(self, request: Request, call_next: Callable[[Request], Awaitable[Any]]) -> Any`

## Functions

### `peppered_fingerprint(client_fingerprint: str) -> str`

Wrap a client-computed SHA-256 key fingerprint with a server-side HMAC
pepper before it's persisted or compared.

The client only ever sends/knows plain SHA-256(raw_key) — that's a
deliberate privacy property (the server never sees raw BYOK keys at
enrollment). But a plain, unsalted SHA-256 of a well-known-prefix API key
(sk-, sk-ant-, AIza, ...) is rainbow-table attackable if the stored
fingerprint ever leaks (e.g. a Firestore export). Mixing in a
server-only secret closes that without changing the client protocol at
all — clients still send the same plain fingerprint/raw key they always
did; only what Omi's server persists changes.

Falls back to the identity function (legacy behavior, no pepper) when
BYOK_FINGERPRINT_PEPPER isn't configured, so this stays a strict
improvement rather than a required migration.

### `get_cached_byok_state(uid: str) -> Dict[str, Any]`

Return BYOK state for *uid*, hitting Firestore at most once per TTL window.

### `invalidate_byok_state_cache(uid: str) -> None`

Call after activation/deactivation to bust the cache immediately.

### `get_byok_keys() -> Dict[str, str]`

The keys attached to the current request (may be empty).

### `get_byok_key(provider: str) -> Optional[str]`

### `get_byok_uid() -> Optional[str]`

Return the authenticated uid for the current request, when known.

### `set_byok_uid(uid: Optional[str]) -> None`

Attach the authenticated uid to the current request context.

### `has_byok_keys() -> bool`

True if the current request carries at least one BYOK header.

### `has_validated_byok_keys() -> bool`

True when the current request's BYOK headers passed enrollment validation.

### `set_byok_keys(keys: Dict[str, str])`

Used by the middleware; also useful from WS handlers that read headers manually.

### `set_validated_byok_keys(keys: Dict[str, str], uid: str) -> None`

Install already-validated BYOK keys in the current request context.

### `extract_byok_from_websocket(websocket: WebSocket) -> Dict[str, str]`

Read BYOK headers from a WebSocket's initial upgrade request.

BaseHTTPMiddleware only fires for HTTP scope, so WebSocket handlers must
call this manually and then pass the result to ``set_byok_keys``.

### `validate_byok_request(uid: str) -> None`

Validate BYOK keys for HTTP endpoints (chat, etc.).

Raises ``HTTPException(403)`` when the user is BYOK-active but the
request headers are missing or don't match enrolled fingerprints.

### `validate_byok_websocket(uid: str) -> Optional[str]`

Validate BYOK keys for WebSocket endpoints (listen, etc.).

Returns an error message string on failure, or ``None`` on success.
The caller is responsible for closing the WebSocket with an appropriate
error when a non-None value is returned.

### `validate_byok_websocket_keys(uid: str, request_keys: Dict[str, str]) -> tuple[Dict[str, str], Optional[str]]`

Validate WebSocket BYOK keys without mutating worker-local ContextVars.

## Internal functions

### `_validated_byok_keys(uid: str, request_keys: Dict[str, str]) -> tuple[Dict[str, str], Optional[str]]`

Core validation: Firestore BYOK state is source of truth.

Returns an error message string on failure, or ``None`` on success.

Behaviour:
- If NO BYOK headers on this request → returns None immediately without
  touching Firestore.  This is the fast path for mobile and non-BYOK users.
- If user is NOT BYOK-active but sends headers → clears headers from the
  context (so they are never used) and returns None.
- If user IS BYOK-active **and sends BYOK headers** → every header key's
  SHA-256 must match the enrolled fingerprint.  Mismatch → error string.

### `_check_byok_validity(uid: str) -> Optional[str]`

Validate current context keys and retain only the enrolled capabilities.
