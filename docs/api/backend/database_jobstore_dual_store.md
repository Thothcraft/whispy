# `database.jobstore.dual_store`

<small>`database/jobstore/dual_store.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/jobstore/dual_store.py)</small>

A2 shadow: Firestore stays the primary and the only authority; Postgres is a best-effort mirror.

After a primary transaction commits, the batch documents it wrote are copied into Postgres (doc mode, the
same rows ``PostgresStore`` reads) by one background thread per store. The copy is the primary's current
state, re-read under a per-key Postgres advisory lock, never the commit's snapshot, so mirrors that arrive out
of commit order cannot regress a row (one extra primary read per mirrored document; shadow never runs in
prod). The caller never waits for the
mirror and nothing on the mirror path raises into it: the queue is bounded (a full queue drops the copy),
the pool wait and every statement are bounded by ``budget_s`` (200 ms), and any failure is counted.

Parity is measured on reads, not timings (plan A risk 7). In the same Postgres transaction, before the
writes are applied, the mirror reads its own copy of every batch document the primary transaction read
and compares it with what Firestore returned. A complete mirror holds the same pre-image.

``omi_jobstore_shadow_parity_total{table,op,outcome}``:
- ``op=read``: ``match``; ``mismatch``; ``missing`` (Firestore has the document, Postgres has no copy:
  written before the shadow started, until the A6 backfill, or a lost mirror write); ``extra`` (Postgres
  has a document Firestore lacks); ``uncomparable`` (a value the job store cannot encode).
- ``op=write``: ``mirrored``; ``error``; ``timeout``; ``dropped`` (queue full); ``skipped`` (kill switch).
- ``op=refresh``: the same outcomes, for documents re-copied after a writer outside ``Store.run``.

Writers that commit outside ``Store.run`` (the projection apply transaction, purge) call
``mirror_refresh(namespace, keys)`` after their commit: the mirror thread re-reads those documents from the
primary and copies them to Postgres, or deletes the copy when the primary no longer has the document. It
returns at once, without constructing anything, unless this process runs ``BATCH_JOBSTORE_MODE=shadow``.

Customer documents (``conversations``, ``content``) are never mirrored. The selector is
``BATCH_JOBSTORE_MODE=shadow`` (default ``firestore``: no shadow, no Postgres connection), and the live
stop lever is the ops kill switch ``JOBSTORE_SHADOW_WRITES`` (on unless set off; cross-plan L3/X3).
Every namespace requires explicit ``JOBSTORE_SHADOW_NAMESPACES`` admission (default empty).
The ``batch_pipeline_prod`` namespace is additionally refused outside a staging deployment
on the staging Firestore database, which keeps that worker namespace
(``utils.staging_fence.jobstore_shadow_admits``, ruling L02-2).

**`T`** = `TypeVar('T')`

**`BUDGET_S`** = `0.2`

**`QUEUE_LIMIT`** = `1000`

**`PURGE_TIMEOUT_S`** = `30.0`

**`PURGE_CHUNK`** = `200`

**`PURGE_SETTLE_S`** = `2.0`

**`MIRRORED_TABLES`** = `frozenset({'jobs', 'queues', 'owners', 'control', 'results', 'gpus', 'intakes', 'artifacts', 'allowance_holds', 'pull_cl`

**`UNMIRRORED_FIELDS`** = `frozenset({'repair_lineage'})`

**`UNMIRRORED_TABLE_FIELDS`** = `{'gpus': frozenset({'segment_id'})}`

**`_OFF`** = `{'0', 'false', 'off', 'no'}`

**`_QUERY_CANCELED`** = `'57014'`

**`SHADOW_PARITY_TOTAL`** = `Counter('omi_jobstore_shadow_parity_total', 'A2 job-store shadow: Postgres mirror writes and read-parity comparisons aga`

**`CONVERGENCE_DELAYS_S`** = `(0.0, 0.5, 1.0, 2.0, 5.0, 10.0)`

**`CONVERGENCE_QUEUE_LIMIT`** = `1000`

**`SHADOW_CONVERGENCE_TOTAL`** = `Counter('omi_jobstore_shadow_convergence_total', 'A2 job-store shadow: non-matching reads re-checked until Postgres equa`

**`SHADOW_CONVERGENCE_SECONDS`** = `Histogram('omi_jobstore_shadow_convergence_seconds', 'A2 job-store shadow: seconds from a non-matching read comparison u`

**`DIAG_LINES_PER_MINUTE`** = `120`

**`DIAG_MAX_FIELDS`** = `8`

**`_FIELD_NAME`** = `re.compile('[a-z][a-z0-9_]{0,47}')`

**`_SHADOWED_LOCK`** = `threading.Lock()`


## class `ShadowParityOutcome(StrEnum)`

- **`UNKNOWN`** = `'unknown'`
- **`MATCH`** = `'match'`
- **`MISMATCH`** = `'mismatch'`
- **`MISSING`** = `'missing'`
- **`EXTRA`** = `'extra'`
- **`UNCOMPARABLE`** = `'uncomparable'`
- **`MIRRORED`** = `'mirrored'`
- **`ERROR`** = `'error'`
- **`TIMEOUT`** = `'timeout'`
- **`DROPPED`** = `'dropped'`
- **`SKIPPED`** = `'skipped'`

## class `ShadowConvergenceOutcome(StrEnum)`

``omi_jobstore_shadow_convergence_total{outcome}``: what became of a non-matching read (lead ruling a2d720).

- **`UNKNOWN`** = `'unknown'`
- **`CONVERGED`** = `'converged'`
- **`DIVERGED`** = `'diverged'`
- **`DROPPED`** = `'dropped'`
- **`ERROR`** = `'error'`

## class `_Recorder` *(internal)*

The primary's transaction view, recording the pre-image of each batch document the body reads.

### `__init__(self, inner: Any)`

### `get(self, table: str, key: str) -> dict`

### `patch(self, table: str, key: str, fields: dict) -> None`

### `__getattr__(self, name: str) -> Any`

## class `DualStore`

``Store`` protocol: every call is the primary's; committed batch writes are mirrored to ``shadow``.

### `__init__(self, primary: Any, shadow: Any, *, budget_s: float = BUDGET_S, queue_limit: int = QUEUE_LIMIT, inline: bool = False, erasure_pool: Any = None)`

### `__getattr__(self, name: str) -> Any`

### `packing_candidates(self, owner_key: str) -> list[dict]`

### `observe_discovery(self, name: str, args: tuple, kwargs: dict) -> None`

Keep optional parity on its bounded queue when an index supplies the discovery answer.

### `acquire_pull_claim(self, shard: str, token: str, now: float, ttl: float) -> bool`

### `run(self, body: Callable[[Any], T]) -> T`

### `refresh(self, keys) -> None`

Queue a re-copy of ``keys`` from the primary (after a commit outside ``Store.run``). Never raises.

### `copy_current(self, conn: Any, keys: list[tuple[str, str]], phase: list[str] | None = None, reader: Callable[[Any, list[tuple[str, str]]], dict] | None = None) -> None`

Copy the primary's CURRENT state of ``keys`` into Postgres (upsert, or delete when gone).

Commits reach the mirror out of order: two threads can queue in the reverse of Firestore's commit
order, and every instance runs its own mirror thread. Applying a commit's captured snapshot could
therefore land an older write after a newer one (or undo a purge). Instead each key is locked with a
transaction advisory lock, then re-read from the primary and copied. Firestore reads are strongly
consistent, so whichever mirror takes a key's lock later also reads a state at least as new, and the
last copy applied is the current one. ``keys`` is sorted, so the lock order cannot deadlock.

The re-read is ``read_current``: one lock-free ``get_all``, never a read-write transaction. A
transactional read takes Firestore locks that contend with the pipeline's own writers while the
Postgres locks are held, and the SDK does not retry an ``Aborted`` raised on a transaction's read
path (staging 10-20: every ``op=refresh outcome=error`` was ``Aborted``).

Every copy first takes the namespace's purge barrier SHARED, before it reads the primary, and holds it
to commit. An owner purge takes it exclusively while it scans (``purge_owner_now``), so a copy that read
the primary before the purge has committed by then and is visible to the scan, and any later copy
reads the already-purged primary.

### `owner_rows(self, conn: Any, owner_id: str) -> list[tuple[str, str]]`

Every mirrored Postgres row that belongs to ``owner_id``, plus its scheduler shard (sorted).

### `purge_owner_now(self, owner_id: str) -> int`

A5: after the primary's purge, make Postgres hold exactly the primary's state for one owner.

Account and conversation deletion must not depend on the best-effort mirror (a full queue or the
200 ms budget drops a refresh), so this runs in the deletion flow, synchronously, and RAISES on any
failure: the caller's purge is already bounded and retryable. Every Postgres row of the owner is
re-copied from the primary under its key lock (deleted when the primary no longer has it, or
overwritten with the erased form a conversation purge keeps), in bounded chunks. Returns the rows
reconciled.

A second scan after ``PURGE_SETTLE_S`` covers copies from mirror workers that predate the purge
barrier (a rolling deploy): such a copy that read the pre-purge primary and committed after the first
scan is found and erased, provided it finishes within the settle window.

### `refresh_now(self, keys: list[tuple[str, str]]) -> None`

Re-copy ``keys`` from the primary into Postgres (upsert, or delete when gone). Never raises.

### `mirror(self, reads: dict[tuple[str, str], dict], writes: list[tuple[str, str]]) -> None`

One Postgres transaction: compare the read pre-images, then copy the written keys. Never raises.

### `drain_convergence(self, timeout: float = 15.0) -> bool`

Wait until every tracked read has converged or diverged (tests). True when drained.

### `drain(self, timeout: float = 10.0) -> bool`

Wait until every queued mirror has been applied (tests and shutdown). True when drained.

**Internal methods**

### `_observe_query(self, name, args, kwargs)`

### `_drain_queries(self)`

### `_after_commit(self, view: _Recorder) -> None`

### `_ensure_worker(self) -> None`

### `_drain_forever(self) -> None`

### `_purge_barrier(self) -> str`

### `_reconcile_owner(self, owner_id: str) -> list[tuple[str, str]]`

### `_track_convergence(self, differing: list[tuple[str, str, ShadowParityOutcome, dict, dict]]) -> None`

Re-check every mismatch / missing / extra read until Postgres equals the primary or the window ends.

A read that converges is mirror lag (``converged``, with its lag in seconds); one that does not is a
divergence. The parity counter itself is unchanged: this is a second, separately gated signal.
Never raises.

### `_converge_forever(self) -> None`

### `_read_shadow(self, table: str, key: str) -> dict`

### `_check_convergence(self, item: tuple[float, int, str, str, float, int]) -> None`

One observation. ``converged`` needs a STABLE pair inside the window (Grok #22965 B1).

Postgres is read, then the primary (lock-free), then Postgres again: a mirror committing between the
reads (a torn pair) cannot count. And the observation must finish within the last re-check offset
plus one ``budget_s`` of slop, so a late check after a backlog cannot turn a stuck row into lag.
Anything else re-schedules, and the last step counts ``diverged``. Never raises; any failure counts
``error`` (fail closed).

### `_log_failure(self, op: str, outcome: ShadowParityOutcome, exc: BaseException, phase: str, keys: list[tuple[str, str]]) -> None`

### `_log_differing(self, differing: list[tuple[str, str, ShadowParityOutcome, dict, dict]]) -> None`

Rate-limited diagnostics for non-matching reads. Never raises; never logs a raw key or value.

## class `_ErasurePrimary` *(internal)*

Read-only erasure view across both stage namespaces on the customer data plane.

Purge intentionally visits prod and dev irrespective of runtime stage. It
cannot use the stage-qualified serving factory or grant a write transaction.

### `__init__(self, namespace: str)`

### `client(self)`

`@property`

## Functions

### `shadow_writes_enabled() -> bool`

### `mirrored(doc: dict, table: str | None = None) -> dict`

``doc`` without the fields that stay Firestore-only (``UNMIRRORED_FIELDS``, plus its table's own).

### `compare(primary_doc: dict, shadow_doc: dict, table: str | None = None) -> ShadowParityOutcome`

### `key_hash(namespace: str, table: str, key: str) -> str`

### `differing_fields(primary_doc: dict, shadow_doc: dict) -> str`

Comma-separated schema names of the top-level fields that differ; dynamic names collapse to ``other``.

### `read_current(primary: Any, keys: list[tuple[str, str]]) -> dict[tuple[str, str], dict]`

The primary's current state of ``keys`` (``{}`` when absent).

On Firestore this is one strongly consistent ``get_all`` outside any transaction, so it takes no locks
and cannot abort a writer's transaction. Other primaries (the simulator) read through ``run``.

### `shadow_from_env(primary: Any) -> Any`

``primary`` unchanged unless shadow/index mode and an explicit mirror target are configured.

Falls back to ``primary`` if mode, namespace/context, target or driver is unavailable.
One ``DualStore`` (one mirror thread) serves each namespace per process.
All namespaces and cold erasure calls share the process's fixed target pools: two normal connections
and one reserved for erasure. No Postgres connection is opened here (the pools dial lazily).

### `purge_owner(namespace: str, owner_id: str) -> int`

Erase retained copies even with mirror mode, admission and writes disabled.

Keep the PG target configured until all retained copies have been retired. Partial
configuration, missing drivers and database failures raise so erasure retries.
No new target is opened when no copy target was ever configured.

### `mirror_refresh(namespace: str, keys) -> None`

Post-commit hook for batch writers outside ``Store.run``: re-copy ``keys`` [(table, key)] to the shadow.

A strict no-op (nothing constructed, nothing read) unless this process runs ``BATCH_JOBSTORE_MODE=shadow``;
otherwise queued for the mirror thread. Never raises into the caller.

## Internal functions

### `_statement_timeout(seconds: float)`

A bounded ``SET LOCAL statement_timeout``; the value is a literal, never interpolated text.

### `_table_label(table: str) -> str`

### `_converge_count(table: str, outcome: ShadowConvergenceOutcome) -> None`

### `_count(table: str, op: str, outcome: ShadowParityOutcome, n: int = 1) -> None`

### `_diag_allowed() -> bool`

### `_error_class(exc: BaseException) -> str`

### `_is_timeout(exc: BaseException) -> bool`

### `_configured_copy(primary: Any) -> DualStore | None`

Build a lazy copy handle, independently of writer mode/admission. Also used by erasure.
