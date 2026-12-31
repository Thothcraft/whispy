# `database.jobstore.postgres_store`

<small>`database/jobstore/postgres_store.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/jobstore/postgres_store.py)</small>

A1 doc mode: the batch ``Store`` / ``Transaction`` protocol over Postgres.

Same contract as ``database.batch_pipeline_store.FirestoreStore``: reads inside a transaction see its
own buffered writes, writes are applied when the body returns, the body must be pure (it is retried
on a serialization failure, exactly as Firestore retries on contention), a transaction is bounded to
450 writes, and every written ``jobs`` / ``results`` row re-runs the privacy fence for its owner and
conversation before anything is applied.

Isolation matches Firestore's server-side transactions: per-document pessimistic locks held to commit,
on READ COMMITTED. ``get`` locks the row it reads (``FOR UPDATE``, which also returns the newest committed
version), and a document read as missing is locked by key with a transaction advisory lock, the same key
the A2 mirror locks; a write to a key not read first takes that lock before it is applied. Strict
two-phase locking on documents makes ported check-then-act code serializable without SERIALIZABLE's
page-granular predicate locks, whose false conflicts between unrelated owners exhausted retries and
stranded shard pull claims under concurrent pullers (A3 contention bench, 2026-11-01). A transactional
query locks the rows it returns and restarts the transaction if one changed in between; per-owner
queries are phantom-safe because admission and merge serialize on the owner document (scheduler.py).
Deadlocks and lock timeouts retry the body; exhausted retries raise the scheduler's typed contention
error so it backs off exactly as it does on Firestore.

The privacy authority is still the customer-data Firestore (A5 mirrors it into Postgres later), so
``customer_client`` is required. ``conversations`` / ``content`` documents belong to Firestore; they
reach Postgres only under ``harness_customer_tables=True`` (hermetic goldens), never in production:
moving them is the A4 outbox + receipt-fence seam, not this PR.

**`PROVIDER_STATES`** = `frozenset({'provider_pending', 'provider_running', 'vendor_held'})`

**`T`** = `TypeVar('T')`

**`WRITE_BUDGET`** = `450`

**`MAX_SERIALIZATION_RETRIES`** = `8`

**`LOCK_TIMEOUT`** = `'2s'`

**`_TYPED`** = `{'jobs', 'results', 'control'}`

**`_CUSTOMER_TABLES`** = `{'conversations', 'content'}`

**`_DUE_FIELDS`** = `{'leased': 'lease_until', 'retry': 'available_at', 'result_ready': 'enqueued_at', 'record_pending': 'available_at'}`

**`_NAMESPACE`** = `re.compile('batch_pipeline_(prod|dev|test_[a-z0-9_]{1,40})')`

**`_SERIALIZATION_FAILURE`** = `'40001'`

**`_DEADLOCK`** = `'40P01'`

**`_LOCK_NOT_AVAILABLE`** = `'55P03'`


## class `DocumentChanged(Exception)`

A row a transactional query returned changed before it was locked; the body restarts.

## class `JobStoreContentionExhausted(FirestoreContentionExhausted)`

Every bounded attempt met a conflict. The scheduler's contention backoff catches the base type.

## class `PostgresTransaction`

### `__init__(self, store: 'PostgresStore', conn: Any)`

### `get(self, table: str, key: str) -> dict`

### `get_existing(self, table: str, key: str) -> dict | None`

### `put(self, table: str, key: str, value: dict) -> None`

### `patch(self, table: str, key: str, fields: dict) -> None`

### `defer_set(self, ref: Any, value: dict) -> None`

### `first_pending(self, owner_key: str) -> dict | None`

### `pending_page(self, owner_key: str, limit: int) -> list[dict]`

### `first_ready_pending(self, owner_key: str) -> dict | None`

The owner's earliest-captured pending row that already has a result (bounded head wait).

### `fresh_first_pending(self, owner_key: str) -> dict | None`

### `fresh_first_ready_pending(self, owner_key: str) -> dict | None`

### `ready_predecessor(self, owner_key: str, priority: int, segment_id: str) -> dict | None`

### `protected_ready(self, owner_key, priority, now, *, after = None)`

### `service_frontier(self, priority: int) -> float`

### `check_privacy(self, uid: str, conversation_ids = (), expected_generation: int | None = None) -> int`

### `flush(self) -> None`

**Internal methods**

### `_lock_read(self, table: str, key: str) -> dict`

The newest committed document, locked until this transaction ends ({} if missing, key locked).

### `_locked_query_row(self, key: str, doc: dict) -> dict`

Lock a job row a transactional query returned; restart if it changed before the lock.

### `_fresh_first(self, owner_key: str, *, ready: bool) -> dict | None`

## class `PostgresStore`

### `packing_candidates(self, owner_key: str) -> list[dict]`

### `allowance_owners(self, now: float, limit: int) -> list[str]`

### `allowance_page(self, owner_key: str | None, after, limit: int) -> list[str]`

### `__init__(self, namespace: str, *, pool: Pool, customer_client: Any, harness_customer_tables: bool = False)`

### `run(self, body: Callable[[PostgresTransaction], T]) -> T`

### `due(self, state: str, now: float, limit: int = 100) -> list[str]`

### `protected_retries(self, now, limit, *, after = None)`

### `protected_page_in(self, conn, state, now, limit, *, owner_key = None, priority = None, after = None)`

### `oldest(self, priority: int, *, ready_only: bool = False) -> float | None`

### `ready_for_capacity(self, priority: int, now: float) -> int`

Due ready work awaiting a first or re-authorized attempt; held and decisionless rows never count.

### `oldest_admissible_ready(self, priority: int, now: float) -> float | None`

A bounded ready prefix walked past holds and deferred rows, as on Firestore.

### `longest_ready_pending(self, owner_key: str) -> dict | None`

### `fresh_pending(self, owner_key: str, limit: int) -> list[dict]`

### `ready_pending(self, owner_key: str, limit: int, *, after = None) -> list[dict]`

### `ready_owners(self, after_owner_key: str | None, limit: int, *, ceiling_owner_key: str | None = None, descending: bool = False) -> list[tuple[str, str | None]]`

### `held_merge_owners(self, limit: int, *, after: str | None = None) -> list[tuple[str, str | None]]`

Owners whose catch-up commits are held: (owner key, owner id from the earliest pending job, or None).

### `projection_successor(self, owner_key: str, previous: str | None) -> str | None`

The owner's result committed directly after ``previous``; two matches fail closed (a hint).

### `oldest_retry(self, priority: int) -> float | None`

### `acquire_pull_claim(self, shard: str, token: str, now: float, ttl: float) -> bool`

### `control_candidate(self, priority: int, pool: str, now: float, *, worker_id: str = '', exclude = ()) -> str | None`

### `control_candidates(self, priority: int, pool: str, now: float, *, worker_id: str = '', fanout: int | None = None) -> list[str]`

### `quarantine_fenced(self, segment_id: str, now: float) -> bool`

Revoke a fenced detached lease/retry; same fence recheck and revoke-only write as Firestore.

### `cancel_fenced_recovery(self, segment_id: str) -> bool`

Revoke a prepared/running recovery when privacy blocks; same fence recheck and revoke-only write as Firestore.

### `defer_privacy_blocked_record(self, segment_id: str, until: float, now: float) -> bool`

Same fence recheck and available_at-only change as the Firestore privacy defer.

### `projection_pending(self, limit: int = 100) -> list[str]`

### `projection_finish_backfill_complete(self) -> bool`

### `projection_followup_backfill_complete(self) -> bool`

### `projection_page(self, limit: int = 100, *, after: tuple | None = None, states: tuple[str, ...] = PROJECTION_DISCOVERY_STATES, due_before: float | None = None, exclude_async: bool = False, followup_due_before: float | None = None) -> tuple[list[str], Any]`

### `projection_page_with_outbox(self, **scope)`

### `projection_outbox_page(self, now: float, limit: int) -> list[outbox.DueObligation]`

### `require_table(self, table: str) -> None`

### `read_doc(self, conn: Any, table: str, key: str, *, lock: bool = False) -> dict`

### `read_existing_doc(self, conn: Any, table: str, key: str, *, lock: bool = False) -> dict | None`

### `lock_name(self, conn: Any, table: str, key: str) -> None`

Hold one document's advisory lock until the transaction ends (the key may not exist yet).

### `first_pending_in(self, conn: Any, owner_key: str, *, result_ready: bool = False) -> tuple[str, dict] | None`

### `pending_page_in(self, conn: Any, owner_key: str, limit: int) -> list[tuple[str, dict]]`

``first_pending_in``'s rows, at most ``limit`` (capped at 160).

### `write_doc(self, conn: Any, table: str, key: str, value: dict) -> None`

### `delete_doc(self, conn: Any, table: str, key: str) -> None`

### `service_frontier_in(self, conn: Any, priority: int) -> float`

### `check_privacy_for(self, uid: str, conversation_ids, expected_generation: int | None) -> int`

### `purge_namespace(self) -> None`

Test-only cleanup of this namespace (conformance fixtures own throwaway namespaces).

**Internal methods**

### `_projection_page(self, limit: int = 100, *, after: tuple | None = None, states: tuple[str, ...] = PROJECTION_DISCOVERY_STATES, due_before: float | None = None, exclude_async: bool = False, followup_due_before: float | None = None, include_outbox: bool = False)`

### `_read_conn(self) -> Iterator[Any]`

`@contextmanager`

## Functions

### `jsonb(value: dict)`

### `lock_key(namespace: str, table: str, key: str) -> str`

The advisory-lock name of one document; DualStore's mirror locks the same name.

## Internal functions

### `_is_retryable(exc: BaseException) -> bool`
