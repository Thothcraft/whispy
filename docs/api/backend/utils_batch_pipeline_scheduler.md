# `utils.batch_pipeline.scheduler`

<small>`utils/batch_pipeline/scheduler.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/scheduler.py)</small>

Fenced, duration-fair pull scheduling over durable transactional documents.

**`QUANTUM_SECONDS`** = `30.0`

**`LEASE_SECONDS`** = `120.0`

**`RETRY_BACKOFF_CAP_SECONDS`** = `600`

**`MAX_ACTIVE_OWNERS`** = `1024`

**`MAX_VISITS`** = `128`

**`PULL_WRITE_HEADROOM`** = `300`

**`HEAD_OWNER_BUDGET`** = `64`

**`CONTENTION_BACKOFF_CAP_SECONDS`** = `30.0`

**`PULL_CLAIM_SECONDS`** = `30.0`


## class `RedriveResult`

Updated job staged by a successful re-drive and its post-commit signal.

Decorators: `dataclass(frozen=True)`

- **`job`** = `dict`
- **`spent`** = `bool`

## class `_OwnWrites` *(internal)*

A pull transaction whose index queries see the jobs it already wrote.

Firestore and Postgres transactions buffer writes until commit, and their
index queries read the snapshot. Once one transaction leases or splices
several units, a later query must not return those units as still ready.

### `__init__(self, tx: Transaction)`

### `__getattr__(self, name)`

### `get(self, table: str, key: str) -> dict`

### `get_existing(self, table: str, key: str) -> dict | None`

### `put(self, table: str, key: str, value: dict) -> None`

### `buffered_writes(self) -> int`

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

**Internal methods**

### `_own(self, job: dict | None) -> dict | None`

## class `Scheduler`

### `__init__(self, store: Store, *, metrics: QueueMetrics | None = None, pool: str = 'batch', worker_id: str = '', recovery_caller: RecoveryCaller = RecoveryCaller.UNKNOWN)`

### `enqueue(self, item: WorkItem, now: float) -> bool`

### `enqueue_in_transaction(tx: Transaction, item: WorkItem, now: float, *, policy = None, park_allowance: bool = False) -> bool`

`@staticmethod`

### `pull(self, now: float, limit: int = 1, *, capacity: PoolCapacity | None = None, borrow_when_fresh_busy: bool = False) -> list[LeasedWork]`

### `heartbeat(self, segment_id: str, token: str, now: float) -> bool`

### `complete(self, result: WorkResult, token: str, now: float) -> bool`

### `fail(self, segment_id: str, token: str, now: float, *, quarantine: bool = False, padded_retry_empty: bool = False, padded_retry: str | None = None, worker_failure: dict | None = None, measured_held_vad_speech_seconds: float | None = None, worker_vad_receipt: dict | None = None) -> bool`

### `defer(self, segment_id: str, token: str, now: float, retry_after: float = 30, *, held_reason: str | None = None, admission_refused: bool = False) -> bool`

Policy/capacity refusal is waiting, not a provider failure attempt.

``held_reason`` carries the bounded machine reason from the admission
decision that caused the defer; it records the latest decision in the
same transaction, so an outside reader can classify the wait without
a second round-trip. Refund defers (shutdown, GPU abort) pass none and
preserve the previously recorded decision. ``last_policy_hold`` keeps
the latest hold across an unevaluated re-evaluation (which clears the
decision to BLIND) until an allow is sealed or another hold replaces
it, so the uncommitted-age proxy does not flap on a parked job.

### `release(self, segment_id: str, token: str, now: float) -> bool`

Expire a held lease now: the lease-expiry transition without the wait.

For a holder that can no longer publish. The attempt stays charged and
the retry backoff applies, exactly as ``recover`` would after expiry;
a stale token is fenced like every other transition.

### `recover(self, now: float, limit: int = 100, *, caller: RecoveryCaller | None = None) -> int`

### `release_allowance_in_transaction(tx: Transaction, job: dict, now: float) -> None`

`@staticmethod`

Capture-ordered owner release rejoins DRR; current admission is still mandatory.

### `restore_audio_in_transaction(tx: Transaction, job: dict, now: float) -> None`

`@staticmethod`

Requeue one CAS-verified missing-input repair under its original identity.

The artifact-missing store owns the content/privacy/staging checks. No
paid recovery intent or sibling receipt is reset by this queue mutation.

### `held_requeue_eligible(tx: Transaction, job: dict, now: float, *, allow_dead = True) -> bool`

`@staticmethod`

Dormant worker holds only; never reopen an active paid/operator intent.

### `requeue_quarantined_in_transaction(tx: Transaction, job: dict, now: float, *, account = True) -> RedriveResult | None`

`@staticmethod`

CAS requeue without deleting audio, results, intent or attempt history.

RecoveryStore owns content/ledger/privacy checks, as the missing-input
store does for restore_audio_in_transaction. The commit fence still runs.

### `redrive_in_transaction(tx: Transaction, job: dict, now: float, *, operator = False, checked = None) -> RedriveResult | None`

`@staticmethod`

Return the staged job and spent signal; refuse without a result.

### `redrive_dead(self, segment_id: str, now: float) -> bool`

Authenticated recovery of historical dead records; never skips a gap.

### `acknowledge_gpu_idle(self, gpu_id: str, token: str) -> bool`

Only the hardware admission owner may call this after GPU quiescence.

Complete/fail/lease expiry never proves non-preemptible inference stopped.
An orphaned shared reservation stays closed until that owner verifies idle.

**Internal methods**

### `_service_phases(self, protected, plan, slots)`

### `_pull_one(self, now: float, *, allow_backfill: bool, max_seconds: float, shared_gpu_id: str | None = None, max_fresh: int = 1, max_backfill: int = 1, borrow_when_fresh_busy: bool = False, protected: bool = False, discovery_budget: list[int] | None = None, service_plan: dict | None = None, service_slots = 0) -> list[LeasedWork]`

### `_pull_shard(self, now, shard, priority, max_seconds, shared_gpu_id, max_leases = 1, *, protected_phase = False, discovery_budget: list[int] | None = None, service = None)`

### `_recover(self, now: float, limit: int, query: RecoveryQuery) -> int`

## Functions

### `owner_key(owner_id: str) -> str`

### `owns_lease(job: dict, token: str, now: float) -> bool`

### `stored_identity(job: dict) -> dict`

The job as admitted: a demoted row compares against its admission priority.

### `requeue_due_retry(tx: Transaction, job: dict, now: float, *, priority: int | None = None) -> str | None`

A due retry row rejoins DRR, or parks if its latest decision is an allowance hold.

``priority`` may only lower the service class; the admission priority stays the row's identity.

### `held_redrives(job: dict) -> int`

Nonnegative integer metadata; integral Firestore doubles are valid.

Invalid legacy metadata is repaired from zero on the next committed re-drive.
Log only the static signal, never the malformed value or content.

### `account_held_redrive(job: dict, now: float) -> bool`

Account a verified held re-drive; return its once-per-unit spent event.

Durable accounting bounds class 3 independently of the telemetry switch.
The caller emits the returned signal only after the transaction commits.
Input-expiring repairs consume no held grant.

### `retry_cap_enforced_for(owner_id: str) -> bool`

Whether the batch lease-expiry retry cap quarantines at the cap for this owner.

## Internal functions

### `_admission_retry_delay(value: object, streak: int) -> float`

### `_append(tx: Transaction, control: dict, job: dict) -> None`

### `_pool_allows(job: dict, max_seconds: float, shared_gpu: bool) -> bool`

### `_park_reason(job: dict, max_seconds: float, shared_gpu: bool) -> str`

Bounded label for a head this pull cannot lease; privacy is labeled by the caller.

### `_prefer_merge_head(tx: Transaction, queue: dict, job: dict, budget: list[int], observations: list, *, now: float, max_seconds: float, shared_gpu: bool, candidates = None) -> dict`

Promote an indexed capture head with O(1) queries, independent of FIFO depth.

The budget bounds owners visited, not positions within an owner's backlog.
An ordinary FIFO remains valid with head priority disabled. Compute can run
concurrently for an owner; OrderedMerge alone enforces pending predecessors.

### `_prefer_protected(tx, queue, job, budget, now, max_seconds, shared_gpu)`

One indexed page per owner visit, sharing the original FIFO and DRR credit.

Old workers see a valid ordinary queue at every commit. A failed splice
changes no links. The cursor can skip held/invalid/future-due candidates
without an unbounded walk or a new priority value that old readers ignore.

### `_defer(job: dict, now: float, reason: str) -> None`
