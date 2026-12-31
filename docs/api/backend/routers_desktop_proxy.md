# `routers.desktop_proxy`

<small>`routers/desktop_proxy.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/desktop_proxy.py)</small>

Desktop Gemini proxy (/v1/proxy/gemini*): company-paid Vertex lanes with
reservation-aware admission, BYOK passthrough, and sanitized request bodies.

Reserved capacity is finite and shared with internal workloads, so requests are
admitted against live reservation state and refused rather than queued when the
lane is exhausted; body sanitization and size limits live in utils/llm so this
router stays routing-only (backend/docs/llm/model_endpoint_inventory.yaml).

**`_DESKTOP_ALLOWED_MODELS`** = `_ALLOWED_MODELS | {LUNA_MODEL}`

**`_VERTEX_MODELS`** = `_ALLOWED_MODELS - {LUNA_MODEL}`

**`_VERTEX_ACTIONS`** = `frozenset({'generateContent', 'streamGenerateContent', 'embedContent'})`

**`VERTEX_PT_MODEL`** = `ptr.PT_MODEL_CURRENT`

**`VERTEX_PT_TARGET_MODEL`** = `ptr.PT_MODEL_TARGET`

**`_PT_MODEL_OVERRIDE_ENV`** = `ptr.PT_MODEL_OVERRIDE_ENV`

**`_OVERFLOW_MODEL_OVERRIDE_ENV`** = `ptr.OVERFLOW_MODEL_OVERRIDE_ENV`

**`_OVERFLOW_ENABLED_ENV`** = `ptr.OVERFLOW_ENABLED_ENV`

**`_MULTI_REGION_LOCATION_ENV`** = `ptr.MULTI_REGION_LOCATION_ENV`

**`_PT_PROBE_TTL_SECONDS`** = `600.0`

**`VERTEX_PT_LOCATION`** = `'us-central1'`

**`VERTEX_PT_EXPIRES`** = `'~2027-05-28'`

**`VERTEX_PT_CONTRACT`** = `'Vertex PT: 5 GSU gemini-2.5-flash us-central1, expires ~2027-05-28'`

**`_MAX_BODY_BYTES`** = `5 * 1024 * 1024`

**`_MAX_OUTPUT_TOKENS`** = `desktop_gemini_gateway._MAX_OUTPUT_TOKENS`

**`_SERVER_PAID_MAX_OUTPUT_TOKENS`** = `2048`

**`_DEFAULT_THINKING_BUDGET`** = `desktop_gemini_gateway._DEFAULT_THINKING_BUDGET`

**`_MAX_CONTENT_ITEMS`** = `desktop_gemini_gateway._MAX_CONTENT_ITEMS`

**`_MAX_CONTENT_PARTS`** = `desktop_gemini_gateway._MAX_CONTENT_PARTS`

**`_MAX_INLINE_MEDIA_PARTS`** = `desktop_gemini_gateway._MAX_INLINE_MEDIA_PARTS`

**`_BURST_LIMIT`** = `30`

**`_DAILY_HARD_LIMIT`** = `1500`

**`_TOTAL_TIMEOUT_SECONDS`** = `75.0`

**`_CREDENTIAL_TIMEOUT_SECONDS`** = `5.0`

**`_POOL_WAIT_SECONDS`** = `5.0`

**`_DISCONNECT_POLL_SECONDS`** = `0.1`

**`_PROVIDER_UNAVAILABLE_RETRY_AFTER_SECONDS`** = `1`

**`T`** = `TypeVar('T')`

**`_PLAN_GATED_PROXY_GENERATE_ACTIONS`** = `frozenset({'generateContent', 'streamGenerateContent'})`

**`_PLAN_GATED_PROXY_EMBED_ACTIONS`** = `frozenset({'embedContent', 'batchEmbedContents'})`

**`_PLAN_GATED_PROXY_ACTIONS`** = `_PLAN_GATED_PROXY_GENERATE_ACTIONS | _PLAN_GATED_PROXY_EMBED_ACTIONS`

**`_PLAN_GATED_PROXY_FEATURE`** = `'screen_frame_judge'`


## class `RoutingFailure(Exception)`

### `__init__(self, *, code: str, message: str, phase: str = 'credential') -> None`

## class `_GeminiRateLimitExceeded(HTTPException)` *(internal)*

Rate-limit response with explicit client replay semantics.

### `__init__(self, detail: str, *, retryable: bool, retry_after: int) -> None`

## class `_StreamingUsageObserver` *(internal)*

Incrementally inspect SSE data fields without retaining response content.

- **`MAX_EVENT_BYTES`** = `1024 * 1024`

### `__init__(self, telemetry: ProxyTelemetry) -> None`

### `feed(self, chunk: bytes) -> None`

### `finish(self) -> None`

**Internal methods**

### `_observe_event(self, event: bytes) -> None`

## class `_DesktopProactivityStreamOutcome` *(internal)*

Prove a Gemini SSE stream emitted content and a terminal candidate.

### `__init__(self) -> None`

### `observe(self, item: object) -> None`

### `failure_when(self, item: object) -> bool`

### `success_when(self, _item: object) -> bool`

## Functions

### `async gemini_proxy(request: Request, path: str, uid: str = Depends(get_current_user_uid)) -> Response`

`@router.post('/v1/proxy/gemini/{path:path}')`

### `async gemini_stream_proxy(request: Request, path: str, uid: str = Depends(get_current_user_uid)) -> Response`

`@router.post('/v1/proxy/gemini-stream/{path:path}')`

## Internal functions

### `_path_parts(path: str) -> tuple[str, str, str]`

### `_output_token_cap(model: str | None = None) -> int`

BYOK keeps its historical 8192 ceiling; Omi-paid Luna output is bounded at 2048.

### `_use_vertex_ai() -> bool`

### `_model_believed_available(model: str) -> bool`

### `_unreachable_models() -> frozenset[str]`

### `_learns_reachability() -> bool`

Whether the current request may teach the reachability table.

BYOK traffic goes to AI Studio on the user's own key, so its answers say
nothing about what this project can reach on Vertex. One user's key must
never be able to latch a model dead for the whole fleet.

### `_record_model_unavailable(model: str) -> None`

### `_record_model_available(model: str) -> None`

### `_reservation_states() -> dict[str, State]`

### `async _refresh_reservations() -> dict[str, State]`

### `async _observe_dedicated_response(model: str, capacity: str, response: httpx.Response) -> None`

### `_protected_models() -> frozenset[str]`

Every model currently protected from degraded fallback traffic.

### `_overflow_enabled() -> bool`

### `_fallback_chain(model: str, *, origin_model: str | None = None) -> tuple[str, ...]`

Reachable models that may serve `model`'s traffic, best first.

### `_first_reachable(model: str, *, origin_model: str | None = None) -> str`

`model`, or the best rung of its chain if traffic has proved it dead.

Falling back before dispatch is what keeps a known-unreachable model from
costing a wasted round trip on every single request.

### `_serving_model(model: str) -> str`

### `_retarget_path(path: str, model: str, action: str) -> str`

### `_server_paid_flash_text(model: str, action: str) -> bool`

Whether this is company-paid PT-class text that must never reach AI Studio.

Covers both the current reservation and the migration target so the
2026-08-04 double-pay regression cannot reappear mid-migration.

### `_vertex_required(model: str, action: str) -> bool`

### `_regional_location() -> str`

### `_multi_region_location() -> str`

Multi-region for the model families that have no regional endpoint.

Defaults to `us`, not `global`: both answer, but `global` may serve from
anywhere in the world while every other server-paid call in this service
runs in `us-central1`. Widening the residency of users' conversations and
transcripts is an operator decision, so it is one env flip and not a
literal buried in a URL builder.

### `_vertex_endpoint(model: str) -> tuple[str, str]`

The (host, location) a model is actually addressed at.

Per model, never per process: `gemini-3.x` has no regional endpoint, so a
fallback chain that crosses families also crosses endpoints.

### `_vertex_location(model: str) -> str`

### `_vertex_url(model: str, action: str) -> str | None`

### `_studio_url(path: str) -> str`

### `_safe_provider_query(query: dict[str, str]) -> dict[str, str]`

### `async _upstream(path: str, model: str, action: str, query: dict[str, str], *, request_type: str | None = None) -> UpstreamRoute`

### `_overflow_plan(served_model: str, *, origin_model: str | None = None) -> list[tuple[str, str]]`

Ordered (model, request_type) attempts to try after prepaid capacity is full.

Only traffic that was actually routed at the reservation can exhaust it, so
anything else returns an empty plan and keeps its own error.

### `_recovery_plan(served_model: str, status: int, message: str, *, origin_model: str | None = None, capacity: str = '') -> list[tuple[str, str]]`

Attempts to make after a response this proxy can route around.

Two distinct recoverable conditions, for ANY routable model rather than
just the migration target:
  * the model is not reachable  -> latch the observation so later requests
    skip it entirely, and walk its declared fallback chain
  * the reservation is full     -> walk the overflow ladder

BYOK responses teach this proxy nothing: they come from a different
provider and a different project, so one user's key must never latch a
model dead for everyone.

### `_overflow_triggered(status: int, message: str) -> bool`

### `async _meter_server_request(uid: str, path: str, model: str, action: str) -> str`

### `_vertex_embedding_request(body: bytes) -> bytes`

### `_vertex_embedding_response(body: bytes) -> bytes`

### `async _cancel_on_disconnect(request: Request, awaitable: Awaitable[T]) -> T`

### `async _read_request_body(request: Request) -> bytes`

### `_response_headers(telemetry: ProxyTelemetry, *, provider: str | None = None, error_class: str | None = None, phase: str | None = None, retryable: bool | None = None, upstream_status: int | None = None) -> dict[str, str]`

### `_error_response(telemetry: ProxyTelemetry, *, status_code: int, code: str, message: str, phase: str, retryable: bool, upstream_status: int | None = None, retry_after: int | None = None) -> JSONResponse`

### `_timeout_phase(exc: httpx.TimeoutException) -> str`

### `_provider_error(response: httpx.Response, telemetry: ProxyTelemetry) -> Response`

### `async _acquire_provider_slot(semaphore: asyncio.Semaphore) -> None`

### `_stream_error_event(*, code: str, phase: str, telemetry: ProxyTelemetry) -> bytes`

### `async _stream_provider(request: Request, route: UpstreamRoute, body: bytes, telemetry: ProxyTelemetry, *, model: str = '', action: str = '', query: Mapping[str, str] | None = None) -> AsyncIterator[bytes]`

### `_gemini_payload_outcome(payload: Mapping[str, object]) -> tuple[bool, bool]`

### `_proxy_client_kind(request: Request) -> ClientKind`

### `_attempt_error_class(status_code: int, body: str) -> str`

Why a direct provider attempt failed, for the ledger's bounded error_class.

### `_proxy_issue_class(status_code: int) -> str`

### `_company_paid_via_gateway(model: str, action: str) -> bool`

### `_gateway_envelope() -> desktop_gemini_gateway.ProxyEnvelope`

### `async _proxy_via_gateway(request: Request, body: bytes, *, model: str, action: str, streaming: bool, uid: str, telemetry: ProxyTelemetry) -> Response`

### `async _proxy(request: Request, path: str, streaming: bool, uid: str) -> Response`

### `async _proxy_unobserved(request: Request, path: str, streaming: bool, uid: str) -> Response`

### `_plan_gate_detail(decision: Decision) -> dict[str, str]`

### `async _enforce_managed_plan_gate(uid: str, path: str, local_embeddings: str | None = None) -> None`
