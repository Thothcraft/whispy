# `utils.stt.soniox_usage`

<small>`utils/stt/soniox_usage.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/soniox_usage.py)</small>

Usage-only Soniox spend sample for the backend-listen cost receipt.

**`SONIOX_MONTH_SPEND`** = `Gauge('omi_soniox_month_spend_usd', 'Current-month Soniox spend in USD')`

**`SONIOX_USAGE_SOURCE`** = `Gauge('omi_soniox_usage_source', 'Active Soniox usage source', ['source'])`

**`SONIOX_USAGE_SAMPLE_TIMESTAMP`** = `Gauge('omi_soniox_usage_sample_timestamp_seconds', 'Last successful spend sample')`


## Functions

### `parse_usage_summary(payload: object) -> float`

### `async poll_once(now: datetime | None = None) -> float | None`

### `async poll_forever() -> None`

### `start_if_configured(start_background_task: Callable[..., object]) -> None`

## Internal functions

### `async _vendor_month_spend(now: datetime) -> float`
