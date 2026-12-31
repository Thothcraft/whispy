# `utils.observability.capture_loss`

<small>`utils/observability/capture_loss.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/observability/capture_loss.py)</small>

Finalize-attempt accounting; receipt coverage is never inferred from text.

Mapped means positions were mapped, not that an entire meeting was recorded.
Only anchored receipt runs can measure wall coverage. Legacy and sync receipts
without wall anchors remain explicitly unmeasurable. Retries/reprocesses count
as attempts, not unique conversations; no persisted schema is changed.

**`CAPTURE_FINALIZED_TOTAL`** = `Counter('omi_capture_finalized_total', 'Persisted finalization attempts by receipt coverage and measurability.', ['cover`

**`CAPTURE_FINALIZED_SECONDS`** = `Counter('omi_capture_finalized_seconds_total', 'Covered and conversation wall-span seconds on finalization attempts.', [`


## Functions

### `coverage_accounting(conversation: Any) -> tuple[str, float | None, float | None]`

### `record_capture_loss(conversation: Any) -> None`

Best-effort metrics, called only after persistence accepted the result.

## Internal functions

### `_timestamp(value: Any) -> float | None`
