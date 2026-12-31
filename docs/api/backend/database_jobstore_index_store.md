# `database.jobstore.index_store`

<small>`database/jobstore/index_store.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/jobstore/index_store.py)</small>

Firestore-authoritative discovery with a small, explicit Postgres hint allowlist.

Only ``due`` for leased/retry/result_ready is admitted. Scheduler recovery
rechecks each job in a Firestore transaction; the ready drain discovers an
owner and runs the existing transactional merge. Missing hints can delay that
work, so each query starts on Firestore and returns to it periodically. There
is no cursor, completion marker, queue gauge or scheduling-priority decision
on this path. In particular, control_candidates must stay on Firestore: an
empty higher-priority answer can permit a lower-priority pull.

The mirror remains responsible for every transaction and mutation. This
wrapper does not create connections, perform backfills or change erasure.
Index reads require an already warm connection; no IAM refresh or dial can
enter the caller. Both the server statement and the synchronous psycopg
network wait have deadlines. A failed connection is discarded by its pool.
Generic production discovery stays on Firestore. The only exception is the
qualified leased-recovery gateway, with explicit bounded-hint exposure and
current-candidate feedback. It makes no complete-copy or backlog claim.

**`INDEX_QUERIES`** = `frozenset({'due_leased', 'due_retry', 'due_result_ready'})`

**`_DUE_QUERIES`** = `{'leased': 'due_leased', 'retry': 'due_retry', 'result_ready': 'due_result_ready'}`

**`_WAIT_INTERVAL_S`** = `0.01`

**`INDEX_READS_TOTAL`** = `Counter('omi_jobstore_index_reads_total', 'Discovery answers by source; Postgres returns non-authoritative IDs only.', [`


## class `IndexReadReason(StrEnum)`

- **`UNKNOWN`** = `'unknown'`
- **`INDEX`** = `'index'`
- **`SAFETY_SWEEP`** = `'safety_sweep'`
- **`DISABLED`** = `'disabled'`
- **`UNSELECTED`** = `'unselected'`
- **`EXCLUDED`** = `'excluded'`
- **`ERROR`** = `'error'`
- **`TIMEOUT`** = `'timeout'`
- **`COVERAGE_UNKNOWN`** = `'coverage_unknown'`
- **`BACKLOG`** = `'backlog'`
- **`HINT_INELIGIBLE`** = `'hint_ineligible'`
- **`POLICY_UNSET`** = `'policy_unset'`
- **`POLICY_INVALID`** = `'policy_invalid'`

## class `IndexReadOutcome(StrEnum)`

- **`UNKNOWN`** = `'unknown'`
- **`RETURNED`** = `'returned'`
- **`ERROR`** = `'error'`

## class `IndexReadSource(StrEnum)`

- **`FIRESTORE`** = `'firestore'`
- **`POSTGRES`** = `'postgres'`

## class `BoundedPostgresReader(PostgresStore)`

Reuse the serving SQL while bounding every step on a read-only session.

### `__init__(self, source: PostgresStore, budget_s: float)`

**Internal methods**

### `_read_conn(self) -> Iterator[Any]`

`@contextmanager`

## class `IndexStore`

Wrap an existing DualStore; only selected discovery calls may use its copy.

``enabled`` is read for each call and again before returning a PG answer,
so callers can supply a live kill switch. ``clock`` controls sweep cadence
only; the transport deadline always uses real monotonic time. Sweep state
is bounded by the three admitted queries and advances only after a
successful Firestore answer. A failed sweep never silently becomes PG.

### `__init__(self, mirror: DualStore, *, enabled_queries: Collection[str], enabled: Callable[[], bool] = lambda: True, sweep_interval_s: float = 60.0, read_budget_s: float = 0.2, clock: Callable[[], float] = time.monotonic, wall_clock: Callable[[], float] = time.time, observe: Callable[[str, tuple[Any, ...], dict[str, Any]], None] | None = None, recovery_policy: Callable[[], str] = lambda: '')`

### `__getattr__(self, name: str) -> Any`

### `due(self, state: str, now: float, limit: int = 100) -> list[str]`

### `recovery_due(self, recovery: RecoveryQuery) -> list[str]`

**Internal methods**

### `_primary_due(self, state: str, now: float, limit: int, query: str, reason: IndexReadReason, *, fallback_reason: FallbackReason | None = None) -> list[str]`

### `_observe_due(self, state: str, now: float, limit: int) -> None`

### `_fallback(reason: FallbackReason, outcome: str) -> None`

`@staticmethod`

### `_due(self, state: str, now: float, limit: int, *, recovery: RecoveryQuery | None = None) -> list[str]`

## Functions

### `connection_deadline(conn: Any, deadline: float) -> Iterator[None]`

`@contextmanager`

## Internal functions

### `_metric_namespace(namespace: str) -> str`

### `_count(query: str, source: IndexReadSource, reason: IndexReadReason, outcome: IndexReadOutcome) -> None`

### `_remaining(deadline: float) -> float`

### `_deadline_steps(generator: Generator[Any, Any, Any], deadline: float) -> Generator[Any, Any, Any]`

Pass through psycopg's readiness protocol, checking every socket wait.

Connection.wait's polling interval also sends readiness=0 when the socket
never responds. The driver therefore cannot wait beyond the deadline plus
one 10ms polling interval. No connection/cancel worker survives the call.
