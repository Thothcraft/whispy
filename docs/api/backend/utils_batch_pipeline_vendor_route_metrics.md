# `utils.batch_pipeline.vendor_route_metrics`

<small>`utils/batch_pipeline/vendor_route_metrics.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/vendor_route_metrics.py)</small>

All-vendor batch routing collectors. Names, labels and owners are frozen by slice A.

Every label value is a closed enum member or a fixed route/state name, so these
collectors add no ``reason_label_debt.json`` entries. No child is pre-initialised:
until a slice records, the labelled collectors export no series (the unlabelled
oldest-age gauge reads 0, which is true: nothing is held). Each slice records only its own
collectors through the helpers below, which never raise on a serving path.

**`ROUTE_DECISIONS`** = `Counter(contracts.METRIC_ROUTE_DECISIONS, 'Batch vendor route selections', ['route', 'reason'])`

**`TABLE_LOADS`** = `Counter(contracts.METRIC_TABLE_LOADS, 'Route table resolutions by ladder rung', ['outcome'])`

**`GPU_OVERFLOW_ACTIVE`** = `Gauge(contracts.METRIC_GPU_OVERFLOW_ACTIVE, '1 while this process reads a priority of the GPU ring as past its backlog S`

**`GPU_BACKLOG_AGE`** = `Gauge(contracts.METRIC_GPU_BACKLOG_AGE, 'Oldest admissible GPU-ring unit age for a priority at the last overflow sample'`

**`ATTEMPTS`** = `Counter(contracts.METRIC_ATTEMPTS, 'Settled batch vendor attempts', ['provider', 'outcome'])`

**`ATTEMPT_AUDIO`** = `Counter(contracts.METRIC_ATTEMPT_AUDIO, 'Audio seconds sent to a vendor, by settled outcome', ['provider', 'outcome'])`

**`FAILOVERS`** = `Counter(contracts.METRIC_FAILOVERS, 'Batch units moved to another route', ['from_route', 'to_route'])`

**`LATE_RESULTS`** = `Counter(contracts.METRIC_LATE_RESULTS, 'Vendor results found after their attempt settled', ['provider', 'outcome'])`

**`PAID_INTENT_VIOLATIONS`** = `Counter(contracts.METRIC_PAID_INTENT_VIOLATIONS, 'Attempt mints refused by the paid-once bounds; must stay 0', ['provide`

**`HOLD_TRANSITIONS`** = `Counter(contracts.METRIC_HOLD_TRANSITIONS, 'vendor_held transitions', ['outcome'])`

**`HELD_UNITS`** = `Gauge(contracts.METRIC_HELD_UNITS, 'Units parked in vendor_held', ['reason'])`

**`HELD_OLDEST_AGE`** = `Gauge('omi_batch_pipeline_vendor_held_oldest_age_seconds', 'Oldest vendor_held unit age; alert above 2h')`

**`HEALTH_DECISIONS`** = `Counter(contracts.METRIC_HEALTH_DECISIONS, 'VendorHealth.allows answers', ['provider', 'reason'])`

**`BREAKER_STATE`** = `Gauge(contracts.METRIC_BREAKER_STATE, 'Vendor breaker state, 1 for the current one', ['provider', 'state'])`

**`AUDIO_HOURS_USED`** = `Gauge(contracts.METRIC_AUDIO_HOURS_USED, 'Vendor audio hours used today, cross-pod', ['provider'])`

**`AUDIO_HOURS_CAP`** = `Gauge(contracts.METRIC_AUDIO_HOURS_CAP, 'Configured vendor daily audio-hour cap', ['provider'])`

**`CAP_HITS`** = `Counter(contracts.METRIC_CAP_HITS, 'Vendor sends refused at a spend cap', ['provider', 'reason'])`

**`OVERFLOW_AUDIO`** = `Counter('omi_batch_pipeline_vendor_overflow_audio_seconds_total', 'Billed vendor audio seconds for units routed to a ven`

**`SHORT_SPEECH_SKIPPED_AUDIO`** = `Counter(contracts.METRIC_SHORT_SPEECH_SKIPPED_AUDIO, 'Unit audio seconds not sent to a vendor because measured speech wa`

**`COLLECTORS`** = `(ROUTE_DECISIONS, TABLE_LOADS, GPU_OVERFLOW_ACTIVE, GPU_BACKLOG_AGE, ATTEMPTS, ATTEMPT_AUDIO, FAILOVERS, LATE_RESULTS, P`


## Functions

### `route_decision(route: str, reason: VendorRouteReason | str) -> None`

### `overflow_attempt(stt_route: Any, service: str, audio_seconds: float) -> None`

Billed vendor audio for a unit whose route chose a vendor over a capable GPU.

``provider_reason == 'none'`` marks exactly that choice (``route_selection._as_stt_route``):
a vendor serving a language the GPU cannot is ``unsupported_language`` and BYOK is ``byok``.
Under an ordered GPU-first table it is GPU-saturation overflow; the $50/day overflow-spend
alert reads this counter.

### `table_load(outcome: VendorRouteTableOutcome | str) -> None`

### `gpu_overflow(active: bool, backlog_age_seconds: float, priority: int = Priority.FRESH) -> None`

### `attempt(provider: str, outcome: VendorAttemptOutcome | str, audio_seconds: float) -> None`

### `failover(from_route: str, to_route: str) -> None`

### `late_result(provider: str, outcome: str) -> None`

### `paid_intent_violation(provider: str) -> None`

### `hold_transition(outcome: VendorHoldOutcome | str) -> None`

### `held_units(counts: dict, oldest_age_seconds: float) -> None`

Leader/sweep snapshot: every hold reason is set, so a drained reason reads 0, not stale.

### `health_decision(provider: str, reason: VendorHealthReason | str) -> None`

### `breaker_state(provider: str, state: str) -> None`

### `audio_hours(provider: str, used: float, cap: float | None) -> None`

### `cap_hit(provider: str, reason: VendorHealthReason | str) -> None`

### `short_speech_skip(provider: str, audio_seconds: float) -> None`

Count the unbilled audio of a unit answered as silence below the speech minimum.

## Internal functions

### `_route(value: object) -> str`

### `_vendor(value: object) -> str`

### `_late_outcome(value: object) -> str`
