# `database.sync_backfill_sequencer`

<small>`database/sync_backfill_sequencer.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/sync_backfill_sequencer.py)</small>

Durable per-UID dispatch ownership for accepted backfill sync jobs.

Pending jobs are separate documents so a large account never grows a single
Firestore document without bound. Only one payload per UID is active; Cloud
Tasks sees that job only after its owner/epoch has committed.

**`OWNER_REPAIRED`** = `Counter('sync_backfill_owner_repaired', 'Missing backfill owners recreated')`

**`COLLECTION`** = `'sync_backfill_sequencer'`

**`BUDGET_DEFERRALS_PAYLOAD_KEY`** = `'budget_deferrals'`

**`PENDING_COLLECTION`** = `'sync_backfill_pending'`

**`LEASE_SECONDS`** = `30 * 60`

**`HEARTBEAT_SECONDS`** = `120`

**`DEFAULT_REPAIR_WINDOW_SECONDS`** = `30 * 60`

**`DISPATCH_RETRY_SECONDS`** = `5 * 60`

**`WAIT_ALERT_SECONDS`** = `12 * 60 * 60`


## Functions

### `enabled() -> bool`

An absent setting and phase-one dev/prod manifests keep direct dispatch.

### `production_stage() -> bool`

The legacy registry belongs exclusively to the production runtime.

The customer Firestore project is also mounted in dev, so the Firestore
project ID cannot identify the sequencer owner.

### `is_registered(uid: str, job_id: str, *, firestore_client: Any = None) -> bool`

Resolve an uncertain admission acknowledgement without dropping durable work.

### `repair_window_seconds(value: Optional[int] = None) -> int`

### `repair_owner(uid: str, *, dry_run: bool = False, repair_window: Optional[int] = None, firestore_client: Any = None, now: Optional[datetime] = None) -> bool`

Repair only while pending entries still exist for this UID.

The queue and owner are read together: a stale scan cannot resurrect
an empty queue or overwrite a concurrent dispatch. Dry-run uses a read-only
transaction and reports whether a repair would be needed. Scheduled repair
is spread over the configured window and respected by pending fallback kicks.

### `register_job(uid: str, job_id: str, payload: dict[str, Any], oldest_capture_at: Optional[float], *, firestore_client: Any = None, now: Optional[datetime] = None) -> bool`

Persist an accepted job before 202; safe to repeat after an uncertain write.

### `has_pending(uid: str, *, firestore_client: Any = None) -> bool`

### `waiting_sample(uid: str, *, firestore_client: Any = None, now: Optional[datetime] = None) -> dict[str, Any]`

### `due_pending(*, limit: int = 100, firestore_client: Any = None, now: Optional[datetime] = None) -> list[dict[str, Any]]`

### `defer_pending(job_id: str, *, firestore_client: Any = None, now: Optional[datetime] = None) -> None`

### `pending_head(uid: str, *, firestore_client: Any = None) -> Optional[dict[str, Any]]`

Inspect a candidate; retirement rechecks owner and candidate atomically.

### `preparation_candidates(uid: str, job_id: str, epoch: int, *, firestore_client: Any = None) -> list[dict[str, Any]]`

Snapshot a bounded ordered prefix without reserving or dispatching it.

Epoch validation prevents obsolete heads initiating more speculative I/O.
Preparation grants no execution authority; claim_next must still select
its head transactionally after the active job finishes.

### `retire_expired(uid: str, job_id: str, *, epoch: Optional[int] = None, allow_active_owner: bool = False, firestore_client: Any = None, now: Optional[datetime] = None) -> bool`

Retire exact unbound work while caller holds its Redis lock and proves absence.

An epoch selects an already-dispatching owner. A worker that began running
wins the transaction race. Waiting retirement can repair a missing idle
owner but never releases an active reservation.

### `claim_next(uid: str, *, expected_job_id: Optional[str] = None, firestore_client: Any = None, now: Optional[datetime] = None) -> Optional[dict[str, Any]]`

Promote the configured waiting capture into a fenced dispatch reservation.

### `begin_job(uid: str, job_id: str, epoch: int, *, firestore_client: Any = None, now: Optional[datetime] = None) -> Optional[dict[str, Any]]`

Fence the delivery, then return its prior job state in the same DB leaf.

Stale epochs perform no job read. The snapshot only carries retry history;
the handler must still re-read under its run lock and before completion.

### `renew_job(uid: str, job_id: str, epoch: int, *, worker_token: Optional[str] = None, firestore_client: Any = None, now: Optional[datetime] = None) -> bool`

### `finish_job(uid: str, job_id: str, epoch: int, outcome: str, *, worker_token: Optional[str] = None, firestore_client: Any = None, now: Optional[datetime] = None) -> bool`

Only the current epoch releases the UID; duplicate completion is inert.

### `worker_candidates(*, limit: int = 100, after_uid: Optional[str] = None, firestore_client: Any = None) -> Iterator[dict[str, Any]]`

Page available owners lazily, including past a filtered first page.

Cohort/legacy policy can change after admission, leaving available owners
that claim must skip. A fixed prefix would permanently hide later owners.
Stop fetching as soon as the caller claims one; never scan pending jobs.

### `claim_worker(uid: str, job_id: str, epoch: int, token: str, *, firestore_client: Any = None, now: Optional[datetime] = None) -> Optional[dict[str, Any]]`

Only an unstarted dispatch reservation can choose the pull drive.

Cloud Tasks begin_job races this same document transaction. The winner
disables worker_available; the other drive cannot begin, renew or finish.
Redis's independent run token still gates every pipeline mutation.

### `fail_worker(uid: str, job_id: str, epoch: int, token: str, *, firestore_client: Any = None, now: Optional[datetime] = None) -> bool`

A drained worker hands back to the sweep; never marks audio failed.

The caller must first prove the Redis run lock absent. Unknown/quiescing
executor leaves keep that lock and recover through the normal TTL path.

### `get_owner(uid: str, *, firestore_client: Any = None) -> dict[str, Any]`

### `due_owners(*, limit: int = 100, firestore_client: Any = None, now: Optional[datetime] = None) -> list[dict[str, Any]]`

### `defer_owner(uid: str, seconds: int, *, firestore_client: Any = None, now: Optional[datetime] = None) -> None`

### `note_budget_deferral(uid: str, job_id: str, epoch: int, deferrals: int, *, firestore_client: Any = None, now: Optional[datetime] = None) -> bool`

Persist the handler-budget chain count on the running owner.

The count rides task payloads, but ``redrive_job`` re-dispatches the
owner's original ``active_payload``; without this copy, a lease that
expires before the delayed replacement begins would restart the chain at
zero and an over-budget job could defer forever.

Returns ``True`` when the count was written and ``False`` when the owner
no longer names this job/epoch (completed or released elsewhere) — the
caller must treat ``False`` as "nothing left to protect", not as a
failure. Transient Firestore failures raise: the write precedes the
replacement enqueue precisely so a lost count can abort the deferral
before any replacement exists.

### `finish_expired_job(uid: str, job_id: str, epoch: int, outcome: str, *, firestore_client: Any = None, now: Optional[datetime] = None) -> bool`

Release an owner whose lease expired, fenced exactly like redrive_job.

The deadline is re-checked inside the transaction: a delivery that began
and renewed between the sweeper's read and this write must never be
released out from under its running worker.

### `owner_release_due(uid: str, job_id: str, epoch: int, *, firestore_client: Any = None, now: Optional[datetime] = None) -> bool`

Read-only form of :func:`finish_expired_job`'s release fence.

Returns whether the owner still names this job/epoch and its deadline
(dispatch retry while dispatching, else the lease) has passed — the
exact preconditions under which ``finish_expired_job`` would release.
The budget-chain finalizer uses it after acquiring the finalization run
lock to prove no delivery renewed the lease after the sweeper's
expired-owner read, without mutating the owner.

### `redrive_job(uid: str, job_id: str, epoch: int, *, firestore_client: Any = None, now: Optional[datetime] = None) -> Optional[dict[str, Any]]`

Retry queued dispatch within its cap; fence expired running work.

## Internal functions

### `_require_production() -> None`

### `_now() -> datetime`

### `_root(client: Any, uid: str) -> Any`

### `_pending_ref(client: Any, uid: str, job_id: str) -> Any`

### `_pending_for_uid(client: Any, uid: str) -> Any`

### `_data(snapshot: Any) -> dict[str, Any]`

### `_ensure_owner(transaction: Any, root: Any, owner: dict[str, Any], current: datetime, *, repair_at: Optional[datetime] = None) -> bool`

Create or wake an owner after all reads, without resetting its epoch.

### `_repair_waiting(owner: dict[str, Any], current: datetime) -> bool`

### `_has_pending(client: Any, uid: str, *, transaction: Any, excluding_job_id: Optional[str] = None) -> bool`

### `_release_owner(transaction: Any, root: Any, owner: dict[str, Any], current: datetime, *, has_pending: bool) -> None`

### `_first_pending(client: Any, uid: str, *, transaction: Any = None) -> Optional[dict[str, Any]]`

### `_execution_matches(owner: dict, job_id: str, epoch: int, token: Optional[str], current: datetime) -> bool`
