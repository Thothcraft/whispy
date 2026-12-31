# `utils.product_metrics`

<small>`utils/product_metrics.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/product_metrics.py)</small>

Bounded product-event counters in the existing Prometheus registry.

Stage-1 introduced ``omi_product_event_total``. This module is that helper:
closed event vocabulary, fail-open recording, never uid / conversation / device
IDs as labels. Label names follow the repo convention (``client_kind``,
``app_build``) rather than free-text surface/version strings.

Counters are per-pod. Alert queries must ``sum()`` across
``job=backend-listen-metrics``. Zero-initialize ``event × client_kind`` only;
``app_build`` is recorded when seen and is not pre-expanded. Per-user-daily
threshold crossings zero-initialize ``event × threshold``.

**`EVENTS`** = `frozenset({'conversation_created', 'conversation_finalized', 'duplicate_capture_detected', 'capture_group_joined', 'sync`

**`OUTCOMES`** = `frozenset({'none', 'ok', 'error', 'quota_exceeded', 'applied', 'replayed', 'conflict', 'success', 'failure', 'degraded',`

**`SOURCES`** = `frozenset({'none', 'client', 'import', 'extract', 'integration', 'live', 'sync', 'desktop'})`

**`USER_DAILY_THRESHOLDS`** = `(5, 10, 20, 50, 100, 200, 500)`

**`OPS`** = `frozenset({'none', 'update', 'toggle_complete', 'delete', 'batch_delete', 'visibility', 'read', 'baseline', 'review', 'e`

**`PER_USER_DAILY_EVENTS`** = `frozenset({'conversation_created', 'chat_message_sent', 'memory_created', 'sync_job_enqueued'})`

**`CLIENT_KIND_SET`** = `frozenset(CLIENT_KINDS)`

**`MAX_LABEL_LENGTH`** = `32`

**`MAX_APP_BUILDS`** = `128`

**`MAX_PER_USER_KEYS`** = `20000`

**`_SAFE_LABEL`** = `re.compile('[a-zA-Z0-9_.+-]+', re.ASCII)`

**`_VERSION`** = `re.compile('[0-9]{1,3}\\.[0-9]{1,3}\\.[0-9]{1,5}(?:\\+[0-9]{1,10})?', re.ASCII)`


## Functions

### `sanitize_label(value: object) -> str`

Reject rather than truncate unsafe/oversized input into plausible labels.

### `sanitize_app_build(*raw_values: object) -> str`

Normalize client version headers to a bounded ``app_build`` label.

Prefers ``parse_client_build`` (numeric Flutter ``version+build`` suffix or a
dedicated build header). Dotted release versions that are not integers
(desktop ``0.12.365``) stay as the sanitized version string. Anything else,
including raw User-Agent text, collapses to ``unknown``. A process-lifetime
cap bounds cardinality; overflow shares ``unknown``.

### `extract_app_build(request: object | None) -> str`

Flutter shared.dart, macOS OmiHTTPTransport, Windows apiClient use X-App-Version.

X-App-Build is preferred when present. User-Agent is never a version source.

### `extract_client_kind(request: object | None) -> str`

Closed ``CLIENT_KINDS`` value from first-party headers; never identifiers.

### `observe_per_user_daily(event: str, uid: str, app_build: str | None = None, *, increment: int = 1) -> None`

Increment uid-free threshold counters when this process's uid-day tally crosses N.

``uid`` is the in-memory grouping key and is never exported. ``app_build`` is
accepted for call-site compatibility and is not a label (threshold cardinality
is already event × 7). Fail-open. Crossings are pod-local: sum() across pods
counts (pod, uid-day) pairs, not globally unique users.

### `record_product_event(event: str, app_version: str | None = None, surface: str | None = None, *, client_kind: str | None = None, app_build: str | None = None, outcome: str | None = None, source: str | None = None, op: str | None = None, uid: str | None = None, request: Any = None, count: int = 1) -> None`

Best-effort telemetry: even label/collector failures cannot fail a request.

``app_version`` / ``surface`` remain accepted so the stage-1 exemplar call
site can be migrated independently; ``surface`` is ignored (replaced by
``client_kind``). ``uid`` is used only for the per-user-daily threshold counter.

## Internal functions

### `_headers_mapping(request: object | None) -> dict[str, str]`

### `_closed(value: object, allowed: frozenset[str], default: str) -> str`

### `_zero_initialize_label_children() -> None`

Export event×client_kind zeros so idle pods are distinguishable from missing scrapes.

``app_build`` is not pre-expanded: every historical build would multiply the
series. Default extra labels are the unused sentinels.
