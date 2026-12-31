# `services.frame_request_retention`

<small>`services/frame_request_retention.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/services/frame_request_retention.py)</small>

Scheduled convergence for temporary frame-request pixels.

This worker is intentionally independent from the queue delivery endpoint and
its product rollout.  It only deletes owner-scoped temporary objects whose
terminal metadata records a retryable cleanup state; attached evidence is
never selected.

**`_STATE_COLLECTION`** = `'maintenance_state'`

**`_STATE_DOCUMENT`** = `'frame_request_retention'`

**`_LEASE_SECONDS`** = `20 * 60`


## Functions

### `run_frame_request_retention_maintenance(*, user_limit: int = 1000, rows_per_user: int = 32, firestore_client: Any | None = None) -> dict[str, int]`

Run one bounded scheduled pass and return content-free counters.

## Internal functions

### `_acquire_lease(client: Any, *, owner: str, now: datetime) -> int | None`

### `_release_lease(client: Any, *, owner: str, generation: int) -> bool`

### `_retry_collection(client: Any) -> Any`

### `_load_user_page(client: Any, *, user_limit: int) -> tuple[list[Any], str | None, list[str]]`

Load one stable user page and return its durable continuation cursor.

A cursor is cleared at the end of a cycle so the next invocation wraps to
the first account. Duplicate work after a crash is safe; advancing only
after the page finishes prevents a skipped account.

### `_store_user_cursor(client: Any, cursor_uid: str | None, retry_cursor_uid: str | None = None, *, lease_owner: str | None = None, lease_generation: int | None = None) -> bool`

### `_drain_due_pages(operation: Any, *, page_size: int, max_pages: int = 8) -> tuple[int, bool]`

Drain a finite due query while preserving its bounded page size.
