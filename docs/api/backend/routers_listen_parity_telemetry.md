# `routers.listen.parity_telemetry`

<small>`routers/listen/parity_telemetry.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/listen/parity_telemetry.py)</small>

Privacy-safe, fail-open telemetry for dev parity-pack capture.

**`OMI_PARITY_PACK_CAPTURE_EVENTS_TOTAL`** = `Counter('omi_parity_pack_capture_events_total', 'Dev-only parity-pack capture lifecycle events by closed stage, outcome,`

**`_STAGES`** = `frozenset({'listen', 'allowlist', 'initialize', 'persist', 'export'})`

**`_OUTCOMES`** = `frozenset({'accepted', 'rejected', 'succeeded', 'failed', 'attempted', 'skipped'})`

**`_REASON_CLASSES`** = `frozenset({'none', 'allowed', 'capture_disabled', 'stage_not_dev', 'principal_missing', 'allowlist_miss', 'root_invalid'`

**`_LIFECYCLE_BOUNDARIES`** = `frozenset({'enabled', 'admitted', 'bootstrap', 'observe', 'persist', 'export'})`

**`_LIFECYCLE_RESULTS`** = `frozenset({'enabled', 'disabled', 'allowed', 'rejected', 'attempted', 'succeeded', 'failed', 'skipped'})`


## Functions

### `record_parity_capture_event(stage: str, outcome: str, reason_class: str, *, environ: Mapping[str, str] | None = None) -> None`

Emit one bounded dev-only counter/log event without principal or payload data.

### `record_parity_capture_lifecycle(boundary: str, result: str, *, error_type: str = 'none', environ: Mapping[str, str] | None = None) -> None`

Log one bounded capture lifecycle marker independently of Prometheus.

The configured-capture gate intentionally does not require a valid dev
stage. Otherwise the diagnostic intended to expose a stage rejection would
be suppressed by that same rejection. No request or capture identity is
accepted by this interface.
