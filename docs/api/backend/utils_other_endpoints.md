# `utils.other.endpoints`

<small>`utils/other/endpoints.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/other/endpoints.py)</small>

**`WS_AUTH_CODE_TOKEN_REFRESH`** = `4001`

**`WS_AUTH_CODE_RELOGIN_REQUIRED`** = `4004`

**`WS_AUTH_CODE_ACCOUNT_DELETION`** = `4005`

**`WS_AUTH_CODE_ACCOUNT_CUTOVER`** = `4006`

**`_MAX_RATE_LIMIT_ENTRIES`** = `100000`

**`F`** = `TypeVar('F', bound=Callable[..., Any])`


## Functions

### `async run_critical_ws(fn: Callable[..., Any], *args: Any) -> Any`

Run critical WebSocket work and turn overload into a retryable close frame.

### `get_user_deletion_wipe_status(uid: str) -> str | None`

Read deletion state; Redis faults always fall back to the durable authority.

### `enforce_account_deletion_http_access(uid: str, *, allow_grace_erase_now: bool = False) -> None`

### `enforce_account_deletion_ws_access(uid: str) -> None`

### `get_user(uid: str) -> Any`

### `verify_token(token: str) -> str`

Verify a Firebase token or ADMIN_KEY and return the uid.

Args:
    token: The token to verify (Firebase ID token or ADMIN_KEY format)

Returns:
    The user's uid

Raises:
    InvalidIdTokenError: If the token is invalid

### `get_current_user_uid_for_deletion_status(authorization: str = Header(None), _x_app_platform: str = Header(None, alias='X-App-Platform'), _x_device_id_hash: str = Header(None, alias='X-Device-Id-Hash'), _x_app_version: str = Header(None, alias='X-App-Version'), _read_scope: Any = Depends(request_read_scope)) -> str`

Authenticate the owner without opening ordinary account access.

Used by the account-deletion status, restore, and erase-now endpoints,
which must remain reachable while the normal auth fence blocks a
pending-deletion account. The optional client headers preserve the
released delete-account contract without running registration, device,
BYOK, or content-recovery side effects.

### `get_current_user_uid_readonly(authorization: str = Header(None), request: Request = None, _read_scope: Any = Depends(request_read_scope)) -> str`

Verify owner and security fences without device/platform/recovery writes.

### `get_current_user_uid(authorization: str = Header(None), x_app_platform: str = Header(None, alias='X-App-Platform'), x_device_id_hash: str = Header(None, alias='X-Device-Id-Hash'), x_app_version: str = Header(None, alias='X-App-Version'), request: Request = None, _read_scope: Any = Depends(request_read_scope)) -> str`

Authenticate, enforce account fences and BYOK, then optional registration/recovery.

### `get_current_user_uid_no_byok_validation(authorization: str = Header(None), x_app_platform: str = Header(None, alias='X-App-Platform'), x_device_id_hash: str = Header(None, alias='X-Device-Id-Hash'), x_app_version: str = Header(None, alias='X-App-Version'), request: Request = None, _read_scope: Any = Depends(request_read_scope)) -> str`

Auth dependency that skips BYOK fingerprint validation.

Used ONLY by the BYOK activation/deactivation endpoints — those need to
update Firestore fingerprints, so validating the old fingerprints first
would deadlock key rotation.

### `async get_current_user_uid_ws_listen(websocket: WebSocket = None, authorization: str = Header(None))`

WebSocket auth for /v4/listen — NO rate limiting.

Mobile apps reconnect legitimately on network switch / backgrounding,
so the per-UID rate limiter must not block them.

Also extracts BYOK headers from the WS upgrade request and validates
them against Firestore enrollment (BaseHTTPMiddleware doesn't fire for
WebSocket scope, so this is the shared entry point for WS BYOK).

**Why async:** Starlette runs sync WS deps in a worker thread via
``anyio.to_thread.run_sync``, which copies the context. ContextVar
mutations inside the sync dep (``set_byok_keys``) are discarded when
control returns to the async handler, so ``get_byok_key('deepgram')``
would return None downstream. Running the dep on the event loop keeps
the mutation in the handler's context; the blocking Firebase and
Firestore calls are offloaded via ``run_blocking``.

### `get_current_user_uid_ws(websocket: WebSocket = None, authorization: str = Header(None))`

WebSocket auth WITH per-UID rate limiting (7s window).

Use for WebSocket endpoints that need retry-storm protection.

### `async get_current_user_uid_from_ws_message(message: Dict[str, Any], *, websocket: WebSocket | None = None) -> str`

Authenticate first-message WebSocket clients without blocking the ASGI loop.

Pass ``websocket`` so account-cutover enforcement can fence product surfaces
such as ``/v4/web/listen`` the same way header-auth listen does.

### `rate_limit_custom(endpoint: str, request: Request, requests_per_window: int, window_seconds: int) -> bool`

### `rate_limit_dependency(endpoint: str = '', requests_per_window: int = 60, window_seconds: int = 60) -> Callable[[Request], bool]`

### `rate_limit_key_for_context(auth_context: Any) -> str`

Return the narrowest stable rate-limit subject for an auth context.

### `check_api_key_rate_limit(*, prefix: str, uid: str, app_id: Optional[str], key_id: Optional[str], policy_name: str) -> None`

### `with_rate_limit(auth_dependency: Callable[..., Any], policy_name: str, *, fail_closed: bool = False) -> Callable[..., Any]`

Wrap an auth dependency with per-UID rate limiting.

After auth succeeds, checks the rate limit for that UID.
One Redis call per request. Fail-open on Redis errors for first-party user paths.

Args:
    auth_dependency: FastAPI dependency that returns a UID string.
    policy_name: Key in RATE_POLICIES (utils/rate_limit_config.py).
    fail_closed: Reject requests when Redis is unavailable (default: False).

### `with_rate_limit_context(auth_context_dependency: Callable[..., Any], policy_name: str) -> Callable[..., Any]`

Wrap a context-returning auth dependency with per-subject rate limiting.

After auth succeeds, checks the rate limit for app/key identity when present,
falling back to UID for first-party or legacy auth contexts.
One Redis call per request. Fail-closed on Redis errors for API-key paths.

Args:
    auth_context_dependency: FastAPI dependency that returns an auth context
        object with a ``uid`` attribute (e.g. ProductAuthorizationContext).
    policy_name: Key in RATE_POLICIES (utils/rate_limit_config.py).

### `check_rate_limit_context(auth_context: Any, policy_name: str) -> None`

Check rate limit inline for an already-authenticated context.

### `check_rate_limit_inline(key: str, policy_name: str) -> None`

Check rate limit inline (for endpoints with custom auth).

Use when auth is not a standard Depends() pattern (e.g., MCP, integration).

### `timeit(func: F) -> F`

Decorator for measuring function's running time.

### `delete_account(uid: str) -> Dict[str, str]`

## Internal functions

### `_resolve_request_plane_or_503(uid, *, request = None, signup_platform = None, signup_os = None) -> None`

### `_resolve_request_plane_ws(uid: str) -> None`

### `_executor_saturated_http_exception(error: ExecutorSaturatedError) -> HTTPException`

Return the retryable HTTP response for bounded critical-work overload.

### `_account_deletion_status(uid: str) -> str | None`

Read deletion state, failing closed if the durable authority is unavailable.

### `_enforce_cutover_http_if_request(uid: str, request: Request | None) -> None`

Apply cutover fencing only when FastAPI injected a Request.

Direct unit-test / helper callers keep the established
``get_current_user_uid(authorization=...)`` API. Request-aware enforcement
runs for real HTTP dependency injection without rewriting those callers.

### `_recover_locked_content_if_request(uid: str, request: Request | None) -> None`

### `_verify_ws_auth(authorization: str) -> str`

Common WebSocket auth — verifies token, returns uid.

Raises WebSocketException instead of HTTPException(401) so the ASGI server
sends a proper WebSocket close frame (not a handshake crash). Auth failures
use 1008 by default, 4001 when the client should refresh its token, and
4004 when it should force re-login.

### `_log_ws_auth_rejection(close_code: int, error: Exception) -> None`

Log a token rejection at the severity its fault origin deserves.

InvalidIdTokenError means Firebase *evaluated* the client-supplied token
and rejected it for a client-side reason — expired, signed by a key Google
retired, wrong audience, malformed. The close frame (4001/4004/1008)
already tells that client what to do; the rejection is the protocol
working, not a server failure. Logging each attempt at ERROR turned the
stale-client reconnect population into a top-3 production error
signature (backend-listen, GCP 2026-08-30/31: ``Token expired`` up to
×47/30m and ``Certificate for key id … not found`` ×34/30m for a single
retired key id), burying real serving faults in the same feed.

CertificateFetchError is the other fault domain: the server could not
fetch Google's public certificates, so it could not even evaluate the
token. That is a server fault and stays at ERROR.

Failure-Class: FC-request-input-rejection-escapes-as-server-fault — a
route owns the classification of its own request input; a client-caused
token rejection must not be indistinguishable from a serving outage in
error metrics. Close codes are unchanged; only severity is classified.

### `_get_ws_auth_close(error: Exception) -> 'tuple[int, str]'`

### `_verify_user_uid_from_ws_message(message: Dict[str, Any]) -> str`

Get user uid from WebSocket first-message auth.

Expected message format: {"type": "auth", "token": "<token>"}

Returns:
    The user's uid

Raises:
    ValueError: If message format is invalid
    InvalidIdTokenError: If token is invalid

### `_store_rate_limit(key: str, value: str) -> None`

### `_enforce_rate_limit(key: str, policy_name: str, *, fail_closed: bool = False) -> None`

Shared rate limit enforcement. Raises HTTPException(429) or logs in shadow mode.

One Redis round-trip per call (Lua script). Fail-open on Redis errors.
