# `database.error_class_baseline`

<small>`database/error_class_baseline.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/error_class_baseline.py)</small>

Redis-backed 7-day hourly baseline and alert dedupe for error classes.

Stores counts and sanitized fingerprints only - never raw log content. The
baseline hash expires after ``BASELINE_TTL_SECONDS`` of no refreshes so idle
classes drop out on their own, and buckets older than the 7-day window are
pruned by age on every write, so a long-idle class returns as new. Each
alerted class is its own string key whose 6-hour TTL *is* the dedupe window,
so one class alerting cannot extend another's suppression.

**`BASELINE_KEY`** = `'errclass:baseline'`

**`ALERTED_KEY`** = `'errclass:alerted'`

**`KEEP_BUCKETS`** = `168`

**`BASELINE_TTL_SECONDS`** = `9 * 24 * 3600`

**`ALERT_TTL_SECONDS`** = `6 * 3600`


## Functions

### `baseline_client()`

### `record_window(client: Any, *, fingerprint: str, label: str, level: str, window_buckets: dict[int, int], now_epoch: int) -> dict`

Merge one class's window counts into its baseline (max, not sum).

Overlapping 15-minute reads of the same hour re-observe entries, so a
bucket keeps the largest count seen rather than accumulating duplicates.
Buckets older than the 7-day window are dropped by age, so a class that
goes silent for a week loses its history and returns as new.

### `baseline_mean(client: Any, fingerprint: str, *, before_bucket: int, record: dict | None = None) -> float | None`

Mean hourly count over the span since the class first appeared.

The divisor is the hour span from the earliest prior bucket to
``before_bucket`` (capped at the 7-day window), not the number of buckets
with observations: a class that logged once and then went silent must trend
toward zero, not keep the rate of its one active hour.

### `first_seen_epoch(client: Any, fingerprint: str, record: dict | None = None) -> int | None`

### `mark_alerted(client: Any, fingerprint: str, *, now_epoch: int) -> None`

### `recently_alerted(client: Any, fingerprint: str) -> bool`

True while the 6-hour dedupe TTL is still running for this class.

## Internal functions

### `_load_record(client: Any, fingerprint: str) -> dict | None`
