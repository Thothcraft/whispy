# `utils.sync.receipt_clock`

<small>`utils/sync/receipt_clock.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/receipt_clock.py)</small>

Future-only receipt placement; existing early-clock intake never enters here.

**`POLICY`** = `'future_device_offset_v1'`

**`ESTIMATED_POLICY`** = `'estimated_source_isolated_v1'`

**`_RECOVERY_METRIC_NAME`** = `'omi_sync_future_capture_recovery_total'`

**`_RETRY_OUTCOMES`** = `{'capture_clock_anchor_pending': FutureCaptureRecoveryOutcome.ANCHOR_PENDING, 'capture_clock_identity_required': FutureC`


## class `FutureCaptureRefused(HTTPException)`

### `__init__(self)`

## class `FutureCaptureRetry(HTTPException)`

### `__init__(self, code: str = 'capture_clock_anchor_unavailable')`

## Functions

### `require_future_upload(paths: list[str], *, received_at: float) -> None`

### `clock_scope(path: str, device_id: str) -> str`

### `receipt_clock_offsets(spans: list[tuple[str, float, float]], *, uid: str, device_id: str | None, received_at: float, source_ids: dict[str, str] | None = None, retained_offsets: dict[str, float] | None = None) -> dict[str, float]`

Freeze decoded-end offsets before staging or acknowledging any unit.

### `retained_source_offsets(paths: list[str], *, uid: str, device_id: str | None, received_at: float) -> dict[str, float]`

Reclassification can never erase an already admitted owner/source anchor.

## Internal functions

### `_recovery_counter() -> Counter`

`@cache`

### `_record_recovery_outcome(outcome: FutureCaptureRecoveryOutcome) -> None`

### `_resolve_receipt_clock_offsets(spans: list[tuple[str, float, float]], *, uid: str, device_id: str | None, received_at: float, source_ids: dict[str, str] | None, retained_offsets: dict[str, float] | None) -> dict[str, float]`
