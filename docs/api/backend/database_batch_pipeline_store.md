# `database.batch_pipeline_store`

<small>`database/batch_pipeline_store.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/batch_pipeline_store.py)</small>

Transactional document store for batch scheduling; lazy, explicitly namespaced.

Writes are buffered until the body returns so all Firestore reads precede writes.
The transaction callback must be pure; it may be retried by Firestore.

**`PROJECTION_DISCOVERY_STATES`** = `('pending', 'persisted', 'ready')`

**`PROJECTION_OBLIGATION_STATES`** = `(*PROJECTION_DISCOVERY_STATES, 'quarantine_held')`

**`PROJECTION_ASSIGNMENT_STATES`** = `('pending',)`

**`T`** = `TypeVar('T')`

**`OLDEST_POLICY_HOLD_SCAN_LIMIT`** = `500`

**`ADMISSIBLE_READY_SCAN_LIMIT`** = `20`

**`TIMELINESS_ACTIVE_STATES`** = `('leased', 'provider_running', 'result_ready')`

**`TIMELINESS_UNCOMMITTED_STATES`** = `(*TIMELINESS_ACTIVE_STATES, 'ready', 'retry', 'vendor_held')`

**`TIMELINESS_HOLD_SCAN_LIMIT`** = `20`

**`TIMELINESS_PROJECTION_SCAN_LIMIT`** = `50`

**`TIMELINESS_BACKLOG_COUNT_LIMIT`** = `10000`

**`RESEED_RPC_TIMEOUT_SECONDS`** = `1.5`


## class `Transaction(Protocol)`

### `get(self, table: str, key: str) -> dict`

### `get_existing(self, table: str, key: str) -> dict | None`

### `put(self, table: str, key: str, value: dict) -> None`

### `patch(self, table: str, key: str, fields: dict) -> None`

### `first_pending(self, owner_key: str) -> dict | None`

### `pending_page(self, owner_key: str, limit: int) -> list[dict]`

### `first_ready_pending(self, owner_key: str) -> dict | None`

### `fresh_first_pending(self, owner_key: str) -> dict | None`

### `fresh_first_ready_pending(self, owner_key: str) -> dict | None`

### `ready_predecessor(self, owner_key: str, priority: int, segment_id: str) -> dict | None`

### `protected_ready(self, owner_key: str, priority: int, now: float, *, after = None) -> list[dict]`

### `service_frontier(self, priority: int) -> float`

### `check_privacy(self, uid: str, conversation_ids = (), expected_generation: int | None = None) -> int`

## class `Store(Protocol)`

### `run(self, body: Callable[[Transaction], T]) -> T`

### `projection_finish_backfill_complete(self) -> bool`

### `projection_followup_backfill_complete(self) -> bool`

### `projection_outbox_page(self, now: float, limit: int) -> list[outbox.DueObligation]`

### `due(self, state: str, now: float, limit: int) -> list[str]`

### `protected_retries(self, now: float, limit: int, *, after = None) -> list[dict]`

### `oldest(self, priority: int, *, ready_only: bool) -> float | None`

### `oldest_retry(self, priority: int) -> float | None`

### `ready_for_capacity(self, priority: int, now: float) -> int`

### `control_candidate(self, priority: int, pool: str, now: float, *, worker_id: str = '', exclude = ()) -> str | None`

### `control_candidates(self, priority: int, pool: str, now: float, *, worker_id: str = '', fanout: int | None = None) -> list[str]`

### `acquire_pull_claim(self, shard: str, token: str, now: float, ttl: float) -> bool`

### `quarantine_fenced(self, segment_id: str, now: float) -> bool`

### `cancel_fenced_recovery(self, segment_id: str) -> bool`

### `defer_privacy_blocked_record(self, segment_id: str, until: float, now: float) -> bool`

### `longest_ready_pending(self, owner_key: str) -> dict | None`

### `packing_candidates(self, owner_key: str) -> list[dict]`

### `fresh_pending(self, owner_key: str, limit: int) -> list[dict]`

### `ready_pending(self, owner_key: str, limit: int, *, after = None) -> list[dict]`

### `ready_owners(self, after_owner_key: str | None, limit: int, *, ceiling_owner_key: str | None = None, descending: bool = False) -> list[tuple[str, str | None]]`

### `held_merge_owners(self, limit: int, *, after: str | None = None) -> list[tuple[str, str | None]]`

### `allowance_owners(self, now: float, limit: int) -> list[str]`

### `allowance_page(self, owner_key: str | None, after, limit: int) -> list[str]`

## class `FirestoreTransaction`

### `__init__(self, client: Any, namespace: str, transaction: Any, *, read_budget = None)`

### `intake_reference(cls, client: Any, namespace: str, key: str)`

`@classmethod`

Join canonical intake storage to a raw transaction without doing IO.

### `get(self, table: str, key: str) -> dict`

### `get_existing(self, table: str, key: str) -> dict | None`

Preserve absence separately from an existing empty document, including buffered writes.

### `put(self, table: str, key: str, value: dict) -> None`

### `patch(self, table: str, key: str, fields: dict) -> None`

### `defer_set(self, ref: Any, value: dict) -> None`

Set a document outside the batch tables at flush, after every read of this transaction.

Firestore refuses any transactional read after the first write, and flush itself reads
privacy state. A joining writer that set its document on the raw transaction mid-body made
every later read fail (ReadAfterWriteError: staging 11-01, every provider-route upload 503).

### `first_pending(self, owner_key: str) -> dict | None`

### `pending_page(self, owner_key: str, limit: int) -> list[dict]`

### `first_ready_pending(self, owner_key: str) -> dict | None`

### `fresh_first_pending(self, owner_key: str) -> dict | None`

### `fresh_first_ready_pending(self, owner_key: str) -> dict | None`

### `ready_predecessor(self, owner_key: str, priority: int, segment_id: str) -> dict | None`

### `protected_ready(self, owner_key: str, priority: int, now: float, *, after = None) -> list[dict]`

### `service_frontier(self, priority: int) -> float`

### `check_privacy(self, uid: str, conversation_ids = (), expected_generation: int | None = None) -> int`

### `flush(self)`

**Internal methods**

### `_note_hinted_activation(self, key: str, priority: int) -> None`

### `_ref(self, table: str, key: str)`

## class `FirestoreStore`

### `packing_candidates(self, owner_key: str) -> list[dict]`

One projected owner prefix, including rows that can block a pack.

### `allowance_owners(self, now: float, limit: int) -> list[str]`

### `allowance_page(self, owner_key: str | None, after, limit: int) -> list[str]`

### `__init__(self, namespace: str, *, firestore_client: Any = None)`

### `client(self)`

`@property`

### `run(self, body, *, before_attempt = None)`

### `due(self, state: str, now: float, limit: int = 100) -> list[str]`

### `protected_retries(self, now: float, limit: int, *, after = None) -> list[dict]`

### `oldest(self, priority: int, *, ready_only: bool = False) -> float | None`

### `ready_for_capacity(self, priority: int, now: float) -> int`

### `oldest_admissible_ready(self, priority: int, now: float) -> float | None`

### `control_candidate(self, priority: int, pool: str, now: float, *, worker_id: str = '', exclude = ()) -> str | None`

### `control_candidates(self, priority: int, pool: str, now: float, *, worker_id: str = '', fanout: int | None = None) -> list[str]`

### `acquire_pull_claim(self, shard: str, token: str, now: float, ttl: float) -> bool`

### `oldest_retry(self, priority: int) -> float | None`

### `quarantine_fenced(self, segment_id: str, now: float) -> bool`

### `cancel_fenced_recovery(self, segment_id: str) -> bool`

Revocation-only write, allowed after privacy rejects ordinary job writes.

### `defer_privacy_blocked_record(self, segment_id: str, until: float, now: float) -> bool`

### `longest_ready_pending(self, owner_key: str) -> dict | None`

### `fresh_pending(self, owner_key: str, limit: int) -> list[dict]`

### `ready_pending(self, owner_key: str, limit: int, *, after = None) -> list[dict]`

### `ready_owners(self, after_owner_key: str | None, limit: int, *, ceiling_owner_key: str | None = None, descending: bool = False) -> list[tuple[str, str | None]]`

### `held_merge_owners(self, limit: int, *, after: str | None = None) -> list[tuple[str, str | None]]`

### `projection_finish_backfill_complete(self) -> bool`

### `projection_followup_backfill_complete(self) -> bool`

### `projection_pending(self, limit: int = 100) -> list[str]`

### `projection_page(self, limit: int = 100, *, after: tuple | None = None, states: tuple[str, ...] = PROJECTION_DISCOVERY_STATES, due_before: float | None = None, exclude_async: bool = False, followup_due_before: float | None = None) -> tuple[list[str], Any]`

### `projection_page_with_outbox(self, **scope)`

### `projection_outbox_page(self, now: float, limit: int) -> list[outbox.DueObligation]`

### `projection_successor(self, owner_key: str, previous: str | None) -> str | None`

**Internal methods**

### `_require_stage(self)`

### `_run_committed(self, client, commit, last_view, *, before_attempt = None)`

## Functions

### `contention_tables(view: 'FirestoreTransaction') -> tuple[str, str]`

Sorted table names a transaction attempt read and wrote. Table names only, never keys.

### `projection_pending(client: Any, namespace: str, limit: int = 100) -> list[str]`

### `projection_page(client: Any, namespace: str, limit: int = 100, *, after: tuple | None = None, states: tuple[str, ...] = PROJECTION_DISCOVERY_STATES, due_before: float | None = None, exclude_async: bool = False, followup_due_before: float | None = None, include_outbox: bool = False)`

Stable keyset page; the cursor survives removal of its source row.

__name__ breaks committed_at ties (including siblings committed together).
Cursor values are discovery hints, never authorization or ordering fences.
``states`` narrows the same ``in`` filter to a subset of the drain states.
A seed cursor ``(committed_at, '')`` starts at that time, before every key
(the follow-up desync offset); keys are never empty.

``followup_due_before`` selects the independent follow-up due clock, only
after that clock's separately admitted writer/backfill rollout. It cannot
be combined with ``due_before`` on a shared cursor.

``due_before`` adds a finish-clock range filter: only rows whose
``projection_finish_due_at`` has passed. That field leads the ordering
because Firestore serves a range filter on the first ordered field only, so
the cursor becomes ``(due_at, committed_at, key)`` and a seed
``(due_at,)`` starts at that clock. ``exclude_async`` adds a lower bound
on that same field, excluding negative async ownership hints. Without a
clock ordering the option is inert and the legacy page stays unchanged.

### `projection_outbox_page(client: Any, namespace: str, now: float, limit: int) -> list[outbox.DueObligation]`

### `projection_successor(client: Any, namespace: str, owner_key: str, previous: str | None) -> str | None`

The owner's result committed directly after ``previous`` in its log.

The result log is a per-owner singly linked list; two matches fail closed.
A discovery hint only: the transactional predecessor check still decides.

### `first_pending(client: Any, namespace: str, owner_key: str, *, transaction: Any = None) -> dict | None`

### `pending_page(client: Any, namespace: str, owner_key: str, limit: int, *, transaction: Any = None) -> list[dict]`

The owner's earliest-captured pending rows, at most ``limit`` (capped at 160).

### `first_ready_pending(client: Any, namespace: str, owner_key: str, *, transaction: Any = None) -> dict | None`

The owner's earliest-captured pending row that already has a result (bounded head wait).

### `ready_pending(client: Any, namespace: str, owner_key: str, limit: int, *, after = None) -> list[dict]`

Bounded existing ready-head query, only for a sibling-blocked recording group.

### `longest_ready_pending(client: Any, namespace: str, owner_key: str) -> dict | None`

The owner's pending result that has waited longest; rows without ``ready_at`` never match.

Non-transactional discovery hint: it takes no transactional query lock.

### `ready_owners(client: Any, namespace: str, after_owner_key: str | None, limit: int, *, ceiling_owner_key: str | None = None, descending: bool = False) -> list[tuple[str, str | None]]`

### `held_merge_owners(client: Any, namespace: str, limit: int, *, after: str | None = None) -> list[tuple[str, str | None]]`

Owners whose catch-up commits are held for projection depth: (owner key, owner id or None).

Ordered by owner key after ``after`` so callers can rotate through every
marker. The marker stores no user ID; the owner's earliest pending job
supplies it. None means nothing is pending, so the marker is stale.

### `fresh_first_pending(client: Any, namespace: str, owner_key: str, *, ready: bool, transaction: Any) -> dict | None`

### `fresh_pending(client: Any, namespace: str, owner_key: str, limit: int) -> list[dict]`

The owner's earliest-captured pending fresh rows, ready or not (fresh-first merge).

Non-transactional discovery hint: it takes no transactional query lock.

### `protected_capture_page(client, namespace, state, now, limit, *, owner_key = None, priority = None, after = None, transaction = None)`

### `ready_predecessor(client: Any, namespace: str, owner_key: str, priority: int, segment_id: str, *, transaction: Any = None) -> dict | None`

### `promote_record_recoveries(client: Any, namespace: str, now: float, limit: int = 100, *, budget: Any = None) -> int`

Resume accepted bytes from the active repair path even after mode rollback.

### `due(client: Any, namespace: str, state: str, now: float, limit: int = 100, *, promote_recoveries: bool = True) -> list[str]`

### `allowance_held_count(client: Any, namespace: str) -> int`

Hourly leader census, outside the pending-work sample and never a row walk.

### `is_allowance_policy_hold(job: dict[str, Any]) -> bool`

A durable end-of-allowance hold parks the obligation outside compute.

scheduler.defer records the decision on the job document; an
allowance_exhausted hold is a policy parking state, not a compute
commitment, so age-based safety proxies must not measure it (2026-10-25:
131 such holds, ~26h old, kept the in-cluster guard's
uncommitted_job_age_over_30m proxy tripped permanently and masked real
wedges). An unevaluated re-evaluation clears the decision to BLIND without
ending the hold; until an allow or another hold replaces it, the job's
last_policy_hold still classifies it (2026-10-27: held jobs re-read as
decisionless between evaluations flapped the proxy to ~54h).

### `is_policy_hold(job: dict[str, Any], now: float | None = None) -> bool`

A parked obligation the uncommitted-age proxy must not measure: an allowance hold, or a live
``vendor_held`` provider unit (vendor_route_contracts.is_vendor_policy_hold). A vendor hold
whose redrive is overdue past the stale grace is measured again, so a dead redrive surfaces.

### `ready_for_capacity(client: Any, namespace: str, priority: int, now: float) -> int`

Count work awaiting a first/re-authorized attempt, never held legacy debt.

New admission explicitly records unattempted; existing workers already
replace it with allowed/held or clear it on an unevaluated refusal. Reusing
that authoritative state avoids a new eligibility bit that old workers
would fail to clear during a mixed-version roll. Unmarked legacy jobs remain
durable/drainable but cannot buy GPUs. This hint never grants paid compute.

### `is_admissible_ready(job: dict[str, Any], now: float) -> bool`

The ``ready_for_capacity`` predicate on one ready row: work a GPU would run if it had a lane.

### `oldest_admissible_ready(client: Any, namespace: str, priority: int, now: float) -> float | None`

Enqueue time of the oldest admissible ready unit, or None when the bounded prefix has none.

Same index as ``oldest(ready_only=True)``. A due allowance hold back in ``ready`` carries an
hours-old enqueue time, so it is skipped rather than read as GPU backlog. A prefix made only of
skipped rows reads as no backlog: overflow then fails toward GPU, which is today's routing.

### `oldest(client: Any, namespace: str, priority: int, *, ready_only: bool = False) -> float | None`

### `control_candidate(client: Any, namespace: str, priority: int, pool: str, now: float, *, worker_id: str = '', exclude = ()) -> str | None`

### `control_candidates(client: Any, namespace: str, priority: int, pool: str, now: float, *, worker_id: str = '', fanout: int | None = None) -> list[str]`

### `is_queue_dispositioned(job: dict[str, Any]) -> bool`

Custody has left the compute queue; recovery/projection have their own alarms.

A completed terminal marker alone is insufficient: result_ready still owes
its ordered commit. Unknown states remain measured, so schema drift fails closed.

### `oldest_retry(client: Any, namespace: str, priority: int) -> float | None`

### `is_timeliness_hold(job: dict[str, Any], now: float) -> bool`

A deliberate admission refusal (allowance, budget, fair use, daily ceiling) or a live vendor hold.

### `is_terminal_empty(job: dict[str, Any]) -> bool`

Settled empty_asr, failed held, with no recoverable speech: measured held VAD speech exactly 0.

### `timeliness_sample(client: Any, namespace: str, epoch: float, now: float, sla: float, *, terminal_empty_processed: bool = False) -> dict[str, Any]`

`@read_origin('job:batch_pipeline_store:timeliness_sample')`

Unpublished units by wait leg: oldest ``enqueued_at`` at or after ``epoch``, counts past ``sla`` for the
new cohort, and backlog counts before ``epoch``. With ``batch_timeliness_leader`` on, each backlog
count is capped at 10,000 index entries: values at the cap are lower bounds. The assignment-held
backlog alert treats saturation as actionable stock, independently of its one-hour growth condition.
Lever 0 restores the exact, unbounded historical counts. Post-epoch counts stay exact.

All-time companion counts are not computed here; see ``timeliness_all_time_counts``.

``terminal_empty`` is always counted. With ``terminal_empty_processed`` those units leave the quarantined
leg: its count subtracts them exactly, so a page of them can hide a younger unit but never a breach.

Holds must never fill a bound: ``ready`` is read through the capacity index with the decision filtered in
the query, admission holds park in ``retry`` without ``retry_started_at`` (compute-failure retries are read
by that field), and live ``vendor_held`` units are walked apart from active work. Results carry no enqueue
time, so the projection leg reads the jobs behind its oldest committed rows; its counts clock from
``committed_at``, a lower bound. ``truncated`` names a leg whose bounded prefix may hide an older unit.

### `timeliness_all_time_counts(client: Any, namespace: str) -> dict[str, int]`

Exact all-time counts for the companion legs, with no epoch filter and no document walk.

Diagnostic only. Run by the metrics caller after the epoch gauges publish, never on scrape and
never inside ``timeliness_sample``. Each leg fails alone: a failed COUNT logs and is omitted, so
the caller clears that series rather than exporting a fake zero.

### `reseed_hinted_activation(client: Any, namespace: str, key: str, priority: int) -> bool`

Lift a just-activated shard to the frontier as of now, if no pull has reached it yet.

Admission seeded the shard from a frontier read outside its transaction (lever
admission_frontier_hint); pulls that committed meanwhile were unseen. This re-reads the
frontier after that commit, again without a transaction, and lifts only while the
activation marker is still set, in a transaction on this shard's own control doc. A pull
that got there first consumed the marker, so waiting is never charged to the joiner.

### `service_frontier(client: Any, namespace: str, priority: int, *, transaction: Any = None, timeout: float | None = None) -> float`
