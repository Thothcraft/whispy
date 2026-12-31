# `utils.llm.desktop_gemini_telemetry`

<small>`utils/llm/desktop_gemini_telemetry.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/desktop_gemini_telemetry.py)</small>

Terminal telemetry and request-state for the desktop Gemini proxy.

**`ALLOWED_ACTIONS`** = `frozenset({'generateContent', 'streamGenerateContent', 'embedContent', 'batchEmbedContents'})`

**`ALLOWED_MODELS`** = `frozenset(ptr.DESKTOP_TEXT_LANES) | {ptr.DESKTOP_EMBEDDING_MODEL}`

**`_ALLOWED_WORKLOADS`** = `GEMINI_WORKLOADS`

**`_ALLOWED_TRAFFIC_TYPES`** = `frozenset({'PROVISIONED_THROUGHPUT', 'ON_DEMAND'})`

**`_DIRECT_LEDGER_ROUTES`** = `frozenset({'vertex_ai', 'ai_studio', 'ai_studio_byok'})`

**`_LEDGER_PROVIDER`** = `'gemini'`

**`_REVISION_PATTERN`** = `re.compile('^[A-Za-z0-9][A-Za-z0-9._-]{0,126}$')`

**`_TRACE_PATTERN`** = `re.compile('^([0-9a-fA-F]{32})(?:/[^;]+)?(?:;o=[01])?$')`

**`_LEGACY_PREVIEW_MODEL`** = `'gemini-3-flash-preview'`

**`_PROXY_TELEMETRY_ATTR`** = `'desktop_gemini_proxy_telemetry'`


## class `UpstreamRoute`

Decorators: `dataclass(frozen=True)`

- **`url`** = `str`
- **`headers`** = `dict[str, str]`
- **`params`** = `dict[str, str]`
- **`provider`** = `str`
- **`credential_source`** = `str`
- **`region`** = `str`

## class `ProxyTelemetry`

### `__init__(self, request: Request, *, streaming: bool) -> None`

### `identify(self, path: str) -> None`

### `set_route(self, route: UpstreamRoute) -> None`

### `observe_gemini_response(self, response: Mapping[str, Any]) -> None`

Retain only bounded billing metadata from a Gemini response.

### `complete(self, *, outcome: str, status_code: int, retryable: bool, upstream_status: int | None = None, phase: str | None = None) -> None`

### `fail_request(self, *, outcome: str, status_code: int, phase: str, retryable: bool = False) -> None`

Override deferred delivery disposition without rewriting a known provider result.

### `flush_terminal(self, **override: Any) -> None`

### `note_dispatch(self, route: UpstreamRoute, *, reservation_state = None, reservation_states = None) -> None`

A provider request is about to leave for `route`. Only these become ledger rows.

Anything that fails before a dispatch (validation, credentials, routing)
was never a provider attempt and writes nothing.

### `record_attempt(self, outcome: str, error_class: str) -> None`

Close the pending provider attempt with one ledger row, best-effort.

Overflow recovery calls this for each attempt that failed before moving
to the next route; `complete()` closes the last one. Gateway-routed and
stub traffic never dispatch here (the gateway writes its own row).

**Internal methods**

### `_emit_terminal(self, *, outcome: str, status_code: int, retryable: bool, upstream_status: int | None = None, phase: str | None = None) -> None`

## class `DesktopGeminiProxyRoute(APIRoute)`

### `get_route_handler(self)`

## Functions

### `get_proxy_telemetry(request: Request, *, streaming: bool) -> ProxyTelemetry`

## Internal functions

### `_canonical_outcome(outcome: str) -> tuple[str, str]`

Telemetry outcomes → the ledger's `success | error | cancelled` with the detail as error_class.

### `_safe_revision(value: object) -> str`

### `_safe_region(value: object) -> str`

### `_status_class(status: int | None) -> str`

### `_dependency_outcome(exc: HTTPException) -> str`

### `async _terminal_stream_guard(source: AsyncIterable[Any], telemetry: ProxyTelemetry) -> AsyncIterator[Any]`
