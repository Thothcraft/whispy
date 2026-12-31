# `utils.sync.processing_hold`

<small>`utils/sync/processing_hold.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/processing_hold.py)</small>

Bounded sync finalization policy. Metadata only; the enrichment outbox owns wakes.

Lifecycle: ops kill switch, default on; owner rollout-meetings; review 2026-11-28.

**`QUIET_SECONDS`** = `600`

**`MIN_QUIET_SECONDS`** = `120`

**`MAX_HOLD_SECONDS`** = `3600`

**`MAX_LATE_RUNS`** = `1`

**`FIELD`** = `'sync_processing_hold'`

**`CLOCK_OFFSET_FIELD`** = `'content_clock_offset'`

**`CLOCK_END_FIELD`** = `'content_clock_end'`


## class `ProcessingDeferred(RuntimeError)`

Keep durable custody while a processing prerequisite is unavailable.

### `__init__(self, reason: str, available_at: float, *, ownership_target_id: str | None = None)`

## Functions

### `finalization_owner_deferral(*, target_id: str | None = None) -> ProcessingDeferred`

Retry durable enrichment later, including after a Python handback.

### `record(outcome: str) -> None`

### `enabled() -> bool`

### `quiet_seconds() -> int`

Arrival-quiet window before full processing, read per call.

Clients that send no end-of-recording proof wait this long after the last
content arrival. ``SYNC_PROCESSING_QUIET_SECONDS`` tunes it without a
release; a missing or malformed value keeps the 600 s default, and the
value is clamped to [120, 600] so a typo can neither remove the debounce
nor lengthen the wait.

### `enabled_for(row: Mapping[str, Any]) -> bool`

### `owns_runtime() -> bool`

### `scheduling_enabled() -> bool`

### `sync_sourced(row: Mapping[str, Any]) -> bool`

### `timestamp(value: Any) -> float`

### `content_snapshot(row: Mapping[str, Any]) -> dict[str, Any]`

### `activity_patch(row: Mapping[str, Any], now: float, *, clock_offset: float = 0.0, owns_end: bool = False) -> dict[str, Any]`

The hold state after one content arrival.

Uploaded audio from a phone whose clock runs ahead is stored shifted onto
the server clock by a per-request offset (``capture_clock_offset``). When
this arrival sets the row's end (``owns_end``), that offset is kept beside
the end it applies to, so the end-of-recording proof can compare the row
with the phone's own clock. An unshifted arrival that sets the end clears
it; an arrival that does not set the end leaves it alone. Nothing is
written for a row that was never shifted.

### `admission(row: Mapping[str, Any], obligation: Mapping[str, Any], *, now: float, end_proven: Callable[[], bool] | None = None) -> tuple[str, float | None]`

A missing watermark is unknown, never inferred from one uploaded file.

``end_proven`` is asked only when this call would otherwise wait. A true
answer means the phone has proven the recording ended and its speech has
landed (``utils.sync.capture_end.proof``), so the wait is skipped and the
outcome is ``end_proof``. The unchanged, immaterial and late-cap rules still
apply. No answer, or a false one, leaves the quiet rule exactly as it was.

### `completion_patch(existing: Mapping[str, Any], snapshot: Mapping[str, Any], *, automatic: bool = True) -> dict[str, Any]`

## Internal functions

### `_outcomes() -> Counter`

`@cache`

### `_arrival_gap() -> Histogram`

`@cache`
