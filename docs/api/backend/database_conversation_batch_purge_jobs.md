# `database.conversation_batch_purge_jobs`

<small>`database/conversation_batch_purge_jobs.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/conversation_batch_purge_jobs.py)</small>

Durable per-conversation batch-purge obligations and their runner.

A conversation delete arms one obligation in the same write as its tombstone.
Only the reconciler dispatches obligations, each dispatch as a new generation
(a new task name, so a spent or reserved name never swallows the work).

A run owns the obligation through a unique ``run_token`` and a lease that every
checkpoint and every destructive unit renews in a transaction that also proves
ownership, so an expired, superseded or duplicate execution stops before its
next erasure. Progress (scan position plus the content-free segment ids found
before any erasure) is checkpointed under that same check; a run hands off
well before the Cloud Tasks deadline and the next generation resumes from it.
The obligation is removed only by its owning run after the last phase.

A delete accepted while a same-account delete held the account gate owes its
whole cascade erasure instead: one ``conversation_erasure_jobs`` obligation,
written with the tombstone, dispatched and leased the same way (so an older
consumer that cannot run it answers ``missing`` and it is redriven, never
dropped), and run serially under the account gate by ``run_erasure_job``.

**`COLLECTION`** = `'conversation_batch_purge_jobs'`

**`ERASURE_COLLECTION`** = `'conversation_erasure_jobs'`

**`SEGMENTS`** = `'segments'`

**`TOMBSTONES`** = `'deleted_conversations'`

**`LEASE_SECONDS`** = `300`

**`RUN_BUDGET_SECONDS`** = `1200`

**`RUN_FINALIZE_SECONDS`** = `120`

**`REDRIVE_SECONDS`** = `600`

**`MAX_REDRIVE_SECONDS`** = `6 * 60 * 60`

**`HOLD_RECHECK_SECONDS`** = `60 * 60`

**`UNIT_GATE_WAIT_SECONDS`** = `30.0`

**`UNIT_YIELD_SECONDS`** = `0.6`

**`GATE_KIND`** = `'explicit_memory_deletion'`

**`BUSY_RETRY_SECONDS`** = `30`

**`ARTIFACT_RETRY_SECONDS`** = `240`


## class `RunSuperseded(Exception)`

This execution no longer owns the obligation; it must stop without writing.

## class `RunProgress`

The purge's view of one owned run: fenced checkpoints, segment records, units.

### `__init__(self, client: Any, job: str, generation: int, token: str, uid: str, position: dict[str, Any] | None, *, clock: Callable[[], float] = time.monotonic, sleep: Callable[[float], None] = time.sleep, budget_seconds: float = RUN_BUDGET_SECONDS, started: float | None = None)`

### `checkpoint(self, position: dict[str, Any], *, add_segments: tuple[str, Iterable[str]] | None = None) -> None`

### `segments(self, namespace: str) -> set[str]`

### `pending_segments(self, namespace: str, limit: int) -> list[str]`

### `segments_done(self, namespace: str, segment_ids: Iterable[str]) -> None`

### `unit(self) -> Iterator[legal_holds.UnitAuthority]`

`@contextmanager`

### `settle_stuck(self, resolve: Callable[[str], bool]) -> None`

Settle a unit gate left held by an unknown remote outcome, under that gate's own token.

### `expired(self) -> bool`

**Internal methods**

### `_ref(self) -> Any`

### `_owned(self, transaction: Any) -> None`

### `_renewal() -> dict[str, Any]`

`@staticmethod`

## Functions

### `job_id(uid: str, conversation_id: str) -> str`

### `job_ref(client: Any, uid: str, conversation_id: str) -> Any`

### `erasure_job_id(uid: str, conversation_id: str) -> str`

### `erasure_job_ref(client: Any, uid: str, conversation_id: str) -> Any`

### `accept_fields(uid: str, conversation_id: str, *, audio_source_ids: list[str] | None = None, now: datetime | None = None) -> dict[str, Any]`

Fields an accepted delete writes (merge) next to its tombstone; generation/attempts survive re-accepts.

### `arm_fields(uid: str, conversation_id: str, now: datetime | None = None) -> dict[str, Any]`

Fields a delete writes (merge) next to its tombstone; generation/attempts/progress survive re-arms.

### `due_jobs(*, now: datetime | None = None, limit: int = 50, firestore_client: Any = None, collection: str = COLLECTION) -> list[Any]`

Obligations whose next dispatch is due, oldest first (single-field ``due_at`` index).

### `segment_records(job: str, namespace: str, *, limit: int | None = None, firestore_client: Any = None) -> list[dict[str, Any]]`

Persisted (content-free) segment ids still owed erasure for one namespace.

### `segment_ref(client: Any, job: str, namespace: str, segment_id: str) -> Any`

### `lease_held(row: dict[str, Any], *, now: datetime | None = None) -> bool`

Whether a run owns this obligation row right now (renewals move ``lease_until``, never ``due_at``).

### `claim_dispatch(job: str, *, now: datetime | None = None, firestore_client: Any = None, collection: str = COLLECTION) -> tuple[int, int] | None`

Advance to a new generation and schedule its redrive: (generation, attempts) or None.

### `defer(job: str, seconds: float, *, now: datetime | None = None, firestore_client: Any = None, collection: str = COLLECTION, generation: int | None = None) -> None`

Make an obligation due after ``seconds`` (e.g. its dispatch could not be enqueued).

With ``generation``, only while that is still the obligation's generation.

### `begin_run(job: str, generation: int, *, now: datetime | None = None, firestore_client: Any = None, collection: str = COLLECTION) -> tuple[str, dict[str, Any] | None, str | None]`

Take ownership of ``generation``: (run|missing|superseded|in_progress, row, run_token).

### `finish_run(job: str, generation: int, token: str, outcome: str, *, now: datetime | None = None, firestore_client: Any = None, collection: str = COLLECTION) -> bool`

Record the owning run's outcome; only ``completed`` removes the obligation. False if not owner.

### `run_job(job: str, generation: int, *, firestore_client: Any = None, clock: Callable[[], float] = time.monotonic, sleep: Callable[[float], None] = time.sleep, budget_seconds: float = RUN_BUDGET_SECONDS) -> str`

Execute (or resume) one dispatched generation. Raises on a retryable failure.

### `lost_gate_to_peer(error: BaseException, uid: str) -> bool`

### `run_erasure_job(job: str, generation: int, *, erase: Callable[[str, str, list[str]], None], firestore_client: Any = None) -> str`

Erase one accepted delete: the request's own cascade, serially under the account gate.

``erase(uid, conversation_id, audio_source_ids)`` acquires the gate (its
acquisition re-checks the hold and refuses an account wipe's gate) and raises
when it cannot. The cascade is idempotent, so a duplicate or superseded run
only repeats finished steps behind the same gate. Raises on a retryable failure.

## Internal functions

### `_now() -> datetime`

### `_arm(row: dict[str, Any]) -> dict[str, Any]`

### `_in_transaction(client: Any, body: Callable[[Any], Any]) -> Any`

### `_owes_segments(client: Any, job: str) -> bool`

### `_drop_segment_records(client: Any, job: str) -> None`

### `_finish_failed(finish: Callable[[str], bool]) -> None`
