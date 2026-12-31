# `utils.enrichment.outbox`

<small>`utils/enrichment/outbox.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/enrichment/outbox.py)</small>

Durable, trailing-edge enrichment outbox (moved from ``utils/sync/reprocess.py``, plan C2).

Only IDs and scheduling metadata live here. A deterministic task name survives a
lost enqueue acknowledgement. The existing sequencer sweep repairs missing or
exhausted tasks in bounded batches, including a crash between mark and enqueue.

**`COLLECTION`** = `'sync_reprocess_outbox'`

**`LEASE_SECONDS`** = `1800`

**`FIRST_SUMMARY_LEASE_SECONDS`** = `120`

**`FIRST_SUMMARY_HEARTBEAT_SECONDS`** = `30`

**`REPAIR_SECONDS`** = `1800`

**`WAKE_CHECK_SECONDS`** = `300`

**`LIVE_DEFER_SECONDS`** = `120`

**`OWNERSHIP_PROBE_SECONDS`** = `3600`

**`STUCK_DEFER_REASONS`** = `frozenset({'redirect_unresolved', 'conversation_missing', 'open_live_target', 'pending_live_bridge'})`

**`STUCK_DEFER_GRACE_SECONDS`** = `6 * 3600`

**`STUCK_DEFER_POLL_SECONDS`** = `3600`

**`HANDLER_PATHS`** = `('/v2/sync-jobs/run', '/v2/enrichment/run')`

**`COALESCED`** = `Counter('sync_reprocess_coalesced_total', 'Sync updates folded into an existing enrichment obligation')`

**`UNBOUND`** = `Counter('sync_reprocess_unbound_total', 'Sync obligations awaiting a complete worker binding', ['action'])`

**`HELD_DOCUMENT_SIZE_LIMIT`** = `'document_size_limit'`

**`V3_CUSTODY_DEFER_REASON`** = `ConsumerReason.V3_CUSTODY_CONFLICT.value`

**`V3_CUSTODY_MAX_DEFERS`** = `2`

**`EMPTY_OUTPUT_DEFER_REASON`** = `'empty_output'`


## class `FirstSummaryCallbackPending(RuntimeError)`

No processing output exists yet; retain the lease/debt without empty-result spend.

## Functions

### `custody_deferred_since(row: Row, reason: str, now: float) -> float`

Start of the row's current, uninterrupted deferral for ``reason``.

A different reason, or a completed callback, starts a new episode. It can
never predate the obligation's own acceptance, so a reopened dormant row
does not inherit an old episode.

### `custody_defer_until(context: Row, deferred_since: float, now: float) -> float`

Next wake for a callback custody deferral; long-stuck causes poll hourly.

### `key(uid: str, conversation_id: str) -> str`

### `owns_runtime() -> bool`

### `ownership_parked(row: Row) -> bool`

### `park_for_ownership(row: Row, now: float) -> Row`

### `mutate_row(document_id: str, operation: Callable[[Row | None], tuple[Row | None, ResultT]], *, client: Any = None) -> ResultT`

Public CAS entry for ``database.outbox_firestore``; resolves ``_mutate`` per call unless bound to a client.

### `wake_row(row: Row) -> None`

Public wake entry for ``database.outbox_firestore``; resolves ``_enqueue`` per call.

### `valid_dispatch_binding(dispatch: object) -> TypeGuard[dict[str, str]]`

A binding belongs to the receiving sync handler, including its audience.

### `valid_effects_binding(row: dict[str, Any]) -> bool`

### `conversation_finished_at(uid: str, conversation_id: str) -> object`

Public read of the freshness clock (``finished_at``, else ``created_at``) for lane checks.

### `dispatch_binding(*, backfill: bool = False, effects_only: bool = False, recent: bool = False) -> dict[str, str] | None`

### `effects_may_run_early(row: Any) -> bool`

### `mark(uid: str, conversation_id: str, language: str, *, now: float | None = None, mutate: Callable | None = None, effects_only: bool = False, snapshot_summary: bool = False, sync_hold: bool = False, merge_hold: bool = False) -> None`

Record one enrichment obligation.

Projection may inject a transactional mutation to commit its replay receipt
and privacy fences with this obligation. The default retains the normal
CAS path; both paths enqueue only after durable persistence.

### `mark_update(uid: str, conversation_id: str, language: str, *, current: float, settle_at: float, coalesce: Literal['min', 'max'], effects_only: bool, batch: bool, policy_id: str | None = None, new_dispatch: Callable[[], dict[str, str] | None] | None = None, snapshot_summary: bool = False, stamps: list[tuple[str, str]] | None = None, sync_hold: bool = False, merge_hold: bool = False) -> Callable[[Row | None], tuple[Row, tuple[Row, bool]]]`

The CAS operation behind ``mark`` and ``Outbox.enqueue``: one obligation per key, coalesced.

``settle_at`` is the requested wake; an open row keeps the later (``max``, settle) or the earlier
(``min``, deadline) of the two. ``new_dispatch`` may supply a new row's binding (backfill); it is
called only when no row exists, so a coalesced append never re-resolves it.

``snapshot_summary`` (E1) records the first-summary policy on a new or reopened obligation, or on an
open one that predates snapshots; ``stamps`` collects ``(source, policy_id)`` for telemetry after commit.

### `expedite_update(now: float) -> Callable[[Row | None], tuple[Row | None, Row | None]]`

The CAS operation behind ``FirestoreEnrichmentOutbox.expedite``: an open obligation becomes due now.

It never creates, reopens or re-leases a row, so it cannot start an extra
processing run: a missing, dormant, parked, empty-blocked, leased or already
due row is returned unchanged. Moving the wake re-arms its named task under a
new token; the old task fails its stale-token check.

### `summary_policy_for(row: Row) -> bool`

E1: a snapshotted obligation decides first summary once; older rows read the live flags.

### `stamp_claim_policy(row: Row, cache: dict[str, FirstSummaryPolicy], stamps: list[tuple[str, str]]) -> None`

E1: a batch obligation claimed without a snapshot gets a deterministic fallback one.

### `record_summary_stamps(stamps: list[tuple[str, str]]) -> None`

### `run(document_id: str, task_token: str, process: Callable[[str, str, str], Any], *, now: float | None = None) -> str`

### `sweep(*, now: float | None = None, limit: int = 100, discard: Callable[[str], bool] | None = None, client: Any = None, wake: Callable[[Row], None] | None = None, cursor: bool = True) -> dict[str, int]`

Re-wake due obligations; ``discard`` retires privacy-fenced rows instead (contract (b) invariant 6).

``client``/``wake`` bind the pass to an injected store and task creator (the outbox conformance suite);
an injected creator stands in for the queue binding and the named-task probe. ``cursor=False`` (the
optional oldest-first scan) scans from the oldest due row instead of resuming the shared
``sync_reprocess_scan`` checkpoint. An expired lease is fenced and re-woken under a new token, and
``wake_check_after`` throttles a row only once its wake was created.

### `due_rows(*, now: float, limit: int, client: Any = None) -> list[tuple[str, Row]]`

Pull mode: up to ``limit`` due, unleased, awake rows as ``(document_id, row)`` (single-field index).

### `mark_effects(uid: str, conversation_id: str, language: str, *, immediate: bool = False) -> None`

Blind-write lazy debt: no extra Firestore read on visible completion.

Increment preserves concurrent dirtying; merge preserves an active worker's
lease. The existing CAS completion sees that increment and retains the debt.
Token changes fence older deliveries; all effects read the settled row.

## Internal functions

### `_is_document_size_limit(error: BaseException) -> bool`

### `_ownership_released(row: Row, client: Any) -> bool`

Probe parked debt on the same conversation path as its callback.

### `_mutate(document_id: str, operation: Callable[[Row | None], tuple[Row | None, ResultT]]) -> ResultT`

### `_cas(client: Any, document_id: str, operation: Callable[[Row | None], tuple[Row | None, ResultT]]) -> ResultT`

### `_conversation_finished_at(uid: str, conversation_id: str) -> object`

Read scheduling metadata only; a late obligation is not a fresh conversation.

### `_recent_conversation(uid: str, conversation_id: str, now: float) -> bool`

### `_task_name(row: Row) -> str`

### `_wake_exists(row: Row) -> bool`

### `_enqueue(row: dict[str, Any]) -> None`

### `_deadline_seconds(row: Row) -> int`

### `_heartbeat(document_id: str, task_token: str, owner: str, context: Row) -> Iterator[None]`

`@contextmanager`

Renew only this request's owner/token, stopping when the request exits.

This scoped daemon does only a bounded CAS heartbeat, never model work.
A lost owner cannot resurrect its lease; an in-flight RPC on shutdown also
checks the stop event inside its CAS before writing.

### `_skip_ancient_fresh(row: Row, *, now: float) -> bool`

### `_effects_binding() -> dict[str, str]`
