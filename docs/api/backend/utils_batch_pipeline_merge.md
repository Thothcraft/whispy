# `utils.batch_pipeline.merge`

<small>`utils/batch_pipeline/merge.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/merge.py)</small>

Ordered durable result log. Projection consumers must use stable segment IDs.

**`HEAD_WAIT_UNAVAILABLE_RETRY_SECONDS`** = `300`

**`FRESH_PROBE_ROWS`** = `32`

**`RECORD_SIBLING_PROBE_ROWS`** = `FRESH_PROBE_ROWS + 128`

**`STALE_HEAD_PAGE_ROWS`** = `128`

**`_STARVED_CLOCKS`** = `{'ready': 'available_at', 'retry': 'available_at', 'leased': 'lease_until'}`

**`RELEASE_SIBLINGS_MAX`** = `32`

**`STALE_HEAD_SWITCH`** = `'BATCH_PIPELINE_MERGE_STALE_HEAD_PROMOTE_ENABLED'`

**`STALE_HEAD_PROMOTE_ROWS`** = `8`

**`STALE_HEAD_PROMOTE_RATE`** = `2.0`

**`STALE_HEAD_PROMOTE_BURST`** = `16`

**`STALE_HEAD_PROMOTIONS_PER_ROW`** = `3`

**`STALE_OWNERS_TRACKED`** = `1024`

**`STALE_OWNER_TTL_SECONDS`** = `600.0`

**`_HEAD_STATES`** = `frozenset({'ready', 'leased', 'retry', 'record_pending', 'privacy_blocked'})`

**`_FRESH_FIRST_HEAD_STATES`** = `_HEAD_STATES | {'result_ready'}`

**`_RELEASE_HEAD_STATES`** = `_FRESH_FIRST_HEAD_STATES | {'held'}`

**`_WAIT_BUCKETS`** = `(60, 120, 300, 600, 1800)`

**`_PROMOTIONS`** = `_TokenBucket(STALE_HEAD_PROMOTE_RATE, STALE_HEAD_PROMOTE_BURST)`


## class `HeadWaitUnavailable(Exception)`

The head-wait query has no serving index; the merge keeps strict order.

## class `_FreshGateReadError(Exception)` *(internal)*

### `__init__(self, error: GoogleAPICallError)`

## class `_TokenBucket` *(internal)*

### `__init__(self, rate: float, burst: int, clock = time.monotonic)`

### `take(self) -> bool`

### `empty(self) -> bool`

## class `OrderedMerge`

### `__init__(self, store: Store, *, metrics: QueueMetrics | None = None, commit_source: str = 'ordered_merge', head_wait_seconds: float | None = None, catch_up_depth: int | None = None)`

### `release_hold(self, key: str, *, force: bool = False) -> None`

Clear an owner's durable hold marker once it is below the depth cap (or has nothing pending).

### `marked_page(self, limit: int = 50) -> list[tuple[str, str | None]]`

The next page of durable hold markers; the cursor rotates so every
marked owner is reached however many stay held.

### `reoffer_marked(self, drain, limit: int = 50) -> None`

Leader maintenance: re-offer owners holding durable markers, which an
in-memory set loses on restart and the global ready page can hide.

### `release_set(self, segment_id: str) -> list[str]`

The recovered unit first, then its content's other units (bounded).

A recovery wake passes this to ``commit_next(release=...)``. Only rows
still pending and ready are ever committed from it.

### `commit_next(self, owner_id: str, now: float, *, release: list[str] | None = None) -> dict | None`

Commit the owner's next result-log row, or return None.

``release`` (a recovery wake's ``release_set``, consumed in place):
when strict order, fresh-first and the head wait commit nothing, the
first still-pending ready row in it commits at once. Recovered units
already waited out quarantine and recovery, so the set skips the head
wait; only the recovered unit also passes the catch-up depth hold. The
body, late marking and chain are the same as every other commit.

A due ``retry`` row read at the owner's head is promoted before the
head wait, so it runs (or parks) now instead of blocking newer rows.

### `committed_result(self, segment_id: str) -> dict`

Idempotent re-read after a lost commit reply; no external side effects.

**Internal methods**

### `_head_wait(self) -> float`

### `_catch_up_depth(self) -> int`

### `_head_wait_unavailable(self) -> None`

### `_next_release(self, key: str, release: list[str]) -> str | None`

Drop release rows that are not this owner's pending, ready rows; return the first that is.

### `_stale_pending(self, owner_id: str) -> bool`

### `_mark_stale(self, owner_id: str, more: bool) -> None`

### `_promote_stale_heads(self, owner_id: str, stale: dict[str, dict], now: float) -> None`

Requeue (or allowance-park) the owner's due retry rows through recovery's transition.

Recovery requeues due retries oldest-first, 100 per pass. Behind a large
backlog that runs days late (prod 2026-11-18: 1.07M due retries, the oldest
94 h overdue), so an owner's retry head held every newer recording in the
head wait. Each row is re-verified in its own transaction, keeps its
admission identity and drops to the service class its capture age earns.
Protected-share eligibility is not consulted: like recovery's ordinary
oldest-due page this is a plain requeue, and lease admission rechecks it.

## Internal functions

### `_wait_bucket(seconds: float) -> str`

### `_catch_up(job: dict) -> bool`

### `_backlog_held(job: dict) -> bool`

A provider backlog row requiring either the metered lane or the legacy hold.

### `_ready_since(row: dict) -> float | None`

When the row became ready. A provider row settled before provider settle stamped
``ready_at`` carries a settle instant on its intent.

### `_fresh_pick(rows: list[dict], now: float, wait: float) -> tuple[dict | None, dict | None]`

The earliest pending fresh row once ready. If it is not, and a ready fresh
row has waited ``wait`` behind it, the earliest ready one (the bounded head
wait among fresh rows; the skipped row appends later as late_capture).

### `_promotable(row: dict, now: float) -> bool`

A due retry whose promotion cannot cycle.

Worker failures and lease expiries charge an attempt, and an allowance hold parks. An
admission refusal refunds its attempt (``Scheduler.defer``), so a non-allowance policy
hold or an unevaluated refusal stays with recovery and the head wait, as before.

### `_aged_priority(job: dict, now: float) -> int`

The stored class, lowered by capture age the way record intake classifies (never raised).

### `_awaiting_projection(tx, owner: dict) -> int`

Committed rows not yet projected. A missing watermark row never holds a commit.

### `_record_sibling_pending(tx, job: dict) -> bool`

Every merge route preserves the immutable native recording's unit order.

### `_starved(job: dict, now: float) -> bool`

Admitted 30+ min ago and waiting 30+ min for a lease: it will not finish within the head wait.

### `_only_starved_ahead(tx, key: str, row: dict, now: float) -> bool`

Every pending row captured before ``row`` is starved. A full page refuses.

### `_native_sibling_pending(tx, job: dict) -> bool`
