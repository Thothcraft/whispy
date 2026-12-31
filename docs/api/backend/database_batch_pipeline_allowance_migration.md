# `database.batch_pipeline_allowance_migration`

<small>`database/batch_pipeline_allowance_migration.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/batch_pipeline_allowance_migration.py)</small>

Resumable CAS migration of current allowance decisions; no content reads.

**`KEY`** = `'allowance_parking_v1'`


## class `MigrationOwnerChanged(RuntimeError)`

A row's owner moved after discovery. Nothing is parked for that row; replaying the page is safe.

## class `_Stopped(Exception)` *(internal)*

Another worker failed; leave this page uncheckpointed.

## class `RowRateLimiter`

One shared monotonic token bucket, including transaction retries.

Capacity one deliberately smooths starts instead of allowing a page-sized
burst. Keep this instance across pages; never reset its credit per page.

### `__init__(self, rate: float | None = None, *, clock = time.monotonic)`

### `acquire(self, stopped: threading.Event) -> None`

## Functions

### `candidates(store)`

### `counts(store) -> dict`

COUNT aggregations only: a dry run never reads or prints a user row.

### `apply_page(store, now: float, *, size: int = 100, concurrency: int = 1, rate_limiter: RowRateLimiter | None = None) -> dict`

## Internal functions

### `_prefetch_row(tx, segment_id, owner)`

Migration-only BatchGet into this attempt's FirestoreTransaction cache.

Enroll both documents in the same conflict set as individual get() calls.
BatchGet order is unspecified; match reference paths, including absent holds.
This changes no shared store or privacy behavior outside this operator tool.

### `_apply_rows(store, rows, now, concurrency, limiter)`
