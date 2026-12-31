# `database.batch_pipeline_projection_release`

<small>`database/batch_pipeline_projection_release.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/batch_pipeline_projection_release.py)</small>

Restore redrive: a held record unit re-enters projection when its target returns.

The quarantined receipt is replay-fenced by design, so nothing automatic will
ever re-assign a held unit. This module is the deliberate reset: it verifies the
record-target conflict is really gone (the target conversation is restored, not
merely undiscarded-but-unfinalized) and returns the row to the ordinary pending
state for the next assignment pass. Audio is never touched, and the reset marks
the row ``projection_redriven_at`` so the re-assignment cannot drag the owner
watermark backward onto already-terminal rows.

The reset writes falsy tombstones (empty receipt map, ``None`` stamps) rather
than field deletes: every consumer reads these fields through truthiness, and
tombstones keep the strict Firestore test fixture's sentinel contract intact.

**`RELEASE_PAGE`** = `128`

**`RELEASE_TICK_SECONDS`** = `5.0`

**`MAX_RELEASE_ATTEMPTS`** = `3`

**`GHOST_SETTLE_MAX_PER_PASS`** = `16`

**`GHOST_SETTLE_MIN_AGE_SECONDS`** = `86400`

**`GHOST_SKIP_CLASSES`** = `('hint_changed', 'receipt_not_ready', 'part_quarantined', 'target_not_restorable', 'privacy', 'binding', 'job_held', 'jo`

**`GHOST_AGE_BUCKETS`** = `('1d', '7d', '30d_plus')`

**`RELEASE_CURSOR_KEY`** = `'projection_release_cursor'`

**`ASSIGNMENT_RELEASE_CURSOR_KEY`** = `'projection_assignment_release_cursor'`

**`HELD_PARTIAL_CURSOR_KEY`** = `'projection_held_partial_cursor'`


## class `ProjectionReleaseStore`

Operator-free reset of one held unit; every assignment fence still applies.

### `__init__(self, store, *, ghost_budget: int = GHOST_SETTLE_MAX_PER_PASS)`

### `release(self, segment_id: str, now: float, *, dead_before: float | None = None, operator: bool = False, expected_job = None, expected_entry = None) -> bool`

Reset one held unit to pending iff its record target was restored.

**Internal methods**

### `_target_restorable(self, transaction, binding) -> bool`

Mirror ``replace_record``'s own raises: anything still raising there
has not actually been restored, and releasing into it would only
re-hold the unit on the next assignment.

### `_expire_assignment(self, transaction, segment_id, entry, now, expired, attempts)`

## Functions

### `release_counts() -> dict[str, int]`

### `ghost_age_bucket(entry, now: float) -> str | None`

Committed-age bucket for ghost telemetry; shared by every ghost return path.

### `ghost_class(entry, job, binding, segment_id: str, now: float) -> str`

Classify transaction-fresh hints; eligibility still requires the target fence before settling.

### `held_page_ids(client: Any, namespace: str, limit: int, after_id: str | None) -> list[str]`

### `assignment_held_page_ids(client: Any, namespace: str, limit: int, after_id: str | None) -> list[str]`

### `cursor_after_id(row: dict) -> str | None`

### `load_release_cursor(store, *, key = RELEASE_CURSOR_KEY, event = 'batch_projection action=release_held') -> dict`

### `load_held_partial_cursor(store) -> dict | None`

Return the raw checkpoint for comparison. An unreadable row has no baseline.

### `advance_held_partial_cursor(store, baseline: dict, after_id: str | None, now: float, *, record_read: Callable[[], None] | None = None) -> dict | None`

Publish a page or wrap only while the checkpoint it followed is current.

### `save_release_cursor(store, after_id: str | None, now: float, *, key = RELEASE_CURSOR_KEY, event = 'batch_projection action=release_held', **extra) -> bool`

### `release_page_settled(store, *, limit: int, after_id: str | None, now: float | None = None, deadline: float | None = None, assignment_held: bool = False, ghost_budget: int = GHOST_SETTLE_MAX_PER_PASS)`

Return (counts, next_after, settled segment ids).

### `release_page(*args, **kwargs)`

### `release_scan_pass_settled(store, *, limit: int, after_id: str | None, now: float, deadline: float | None = None)`

Two durable discovery cursors share the existing row and time budgets.

### `release_scan_pass(*args, **kwargs)`

### `finite_timestamp(value: Any) -> TypeGuard[int | float]`

### `expired_page_ids(client, namespace, limit, after_id)`

## Internal functions

### `_read_cursor(store, key, event) -> dict | None`
