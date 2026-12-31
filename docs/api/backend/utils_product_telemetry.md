# `utils.product_telemetry`

<small>`utils/product_telemetry.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/product_telemetry.py)</small>

Shared fail-open server capture seam; no content or raw identity properties.

Credential admission stays family-scoped: product/integration/extraction prefer
POSTHOG_PRODUCT_CAPTURE_TOKEN, then use POSTHOG_PROJECT_API_KEY (legacy
POSTHOG_API_KEY only when project is absent); billing uses
POSTHOG_BILLING_API_KEY, and MCP uses POSTHOG_EVENTS_API_KEY.
An absent/invalid family key disables that family: no cross-family fallback.
In particular, project=disabled plus a valid billing key enables billing only.
At most one lazy SDK per family holds its own immutable capture key. Product
and MCP use bounded SDK queues; billing stays synchronous in its post-response
worker so webhook delivery can settle only after capture returns. No capture
lock spans network I/O. Queued acceptance does not prove ingestion.
Flag-only clients retain separate credentials and never emit events.

**`SOURCE_PLATFORMS`** = `frozenset({'macos', 'ios', 'android', 'windows', 'web', 'mcp', 'server', 'unknown'})`

**`BUILD_CHANNELS`** = `frozenset({'stable', 'beta', 'dev', 'production', 'testflight', 'app_store', 'appstore', 'debug', 'release', 'canary', '`

**`_CAPTURE_KEYS`** = `('POSTHOG_PRODUCT_CAPTURE_TOKEN', 'POSTHOG_PROJECT_API_KEY', 'POSTHOG_EVENTS_API_KEY', 'POSTHOG_BILLING_API_KEY', 'POSTH`

**`BILLING_EVENTS`** = `frozenset({'Billing Subscription Started', 'Billing Subscription Churned', 'Billing Subscription Cancellation Scheduled'`

**`MCP_EVENTS`** = `frozenset({'MCP Active', 'MCP Tool Call', 'MCP Tool Use Succeeded'})`


## Functions

### `normalize_source_platform(value: Any) -> str`

### `product_telemetry_context(*, headers: Mapping[str, str])`

`@contextmanager`

Request-scoped, non-authoritative client metadata; never trust exclusion headers.

### `bind_websocket_telemetry_context(headers: Mapping[str, str]) -> None`

### `server_event_properties(uid: str, properties: Mapping[str, Any]) -> dict[str, Any]`

Enrich the emitter's closed dictionary, rejecting raw IDs and content.

Explicit source metadata wins over request context (e.g. a background
conversation was captured on a different device than the current viewer).
Missing roster membership is unknown, never proof of external status.

### `get_server_posthog_client(event: str = '') -> Optional[Any]`

### `emit_product_event(*, uid: str, event: str, properties: Mapping[str, Any], timestamp: Optional[datetime] = None) -> bool`

Return capture acceptance; telemetry failures never fail the owning operation.

### `set_product_telemetry_client_for_tests(client: Optional[Any]) -> None`

## Internal functions

### `_capture_project_key(event: str) -> Optional[str]`

Resolve only the owning family's configuration; invalid is not absent.

### `_roster_contains(name: str, uid: str) -> bool`

### `_fallback(reason: str = 'other') -> None`

### `_capture_error(error: Exception, batch: Any) -> None`
