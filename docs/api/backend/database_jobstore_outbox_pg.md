# `database.jobstore.outbox_pg`

<small>`database/jobstore/outbox_pg.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/jobstore/outbox_pg.py)</small>

Contract (b): the Postgres ``Outbox`` (one table, every ``OutboxKind``; see migration 0002).

The row is the source of truth; a Cloud Task is only a wake. Semantics (conformance-tested in
``tests/integration/test_outbox_conformance.py`` against the same invariants as the Firestore one):

- ``enqueue`` coalesces on an OPEN ``(kind, dedupe_key)`` row (partial unique index): version + 1 and
  ``available_at`` folds with min or max. It returns a fresh ``wake_token`` only when a task has to be
  (re)created, i.e. a new row or a moved ``available_at``; the old token then goes stale. With ``tx`` the
  row is written inside the caller's ``PostgresStore`` transaction, so it commits or rolls back with it.
- ``claim`` is ``FOR UPDATE SKIP LOCKED``; ``claim_key`` serves a task delivery (STALE on a wrong token,
  BUSY on a live foreign lease). Every later call carries the ``lease_token`` minted at claim.
- The outbox OWNS wake creation (lead ruling, 10-19): ``defer`` and a not-due ``claim_key`` re-arm the row
  under a new wake token, create the task through the injected ``create_wake`` hook after commit, and a
  not-due delivery returns ``Outcome.DEFERRED`` (``run_push`` maps that to 200). Transactional enqueuers call
  ``wake(row_id, wake_token)`` after their own commit; it is idempotent on ``(row_id, wake_token)``.
- A token stays ``wake_pending`` until its task create succeeded. ``enqueue`` without ``tx`` creates its own
  wake after commit. ``sweep`` pages only actionable rows: it re-arms expired leases under a new token,
  retries every pending wake, and closes the privacy-fenced rows among them. A hook error is counted, never
  raised, and leaves the row pending for the next sweep (invariant 4: durable before wake).

Time is always the caller's ``now`` (epoch seconds), never the database clock.

**`MAX_PAYLOAD_BYTES`** = `4096`

**`_COLUMNS`** = `'id, owner_id, payload, policy_id, available_at, attempts, wake_token, lease_token, lease_until'`


## class `PostgresOutbox`

### `__init__(self, kind: OutboxKind, store: PostgresStore, *, privacy_blocked: PrivacyProbe | None = None, create_wake: WakeHook | None = None)`

### `enqueue(self, dedupe_key: str, owner_id: str, payload: Mapping[str, Any], available_at: float, *, policy_id: str | None = None, coalesce: Literal['min', 'max'] = 'max', tx: Any = None, now: float) -> EnqueueResult`

### `claim(self, n: int, lease_seconds: float, *, now: float) -> list[Claim]`

### `claim_key(self, row_id: str, wake_token: str, lease_seconds: float, *, now: float) -> Claim | Outcome`

### `wake(self, row_id: str, wake_token: str) -> None`

Create the task for ``(row_id, wake_token)``; idempotent, a no-op for a stale token or closed row.

Callers that enqueue inside a store transaction call this after their commit. Errors propagate so the
caller can log; the row stays ``wake_pending`` and ``sweep`` retries it.

### `heartbeat(self, claim: Claim, lease_seconds: float, *, now: float) -> bool`

### `ack(self, claim: Claim, reason: str, *, now: float) -> bool`

### `defer(self, claim: Claim, available_at: float, reason: str, *, now: float) -> str | None`

### `release(self, claim: Claim, reason: str, *, now: float) -> bool`

### `sweep(self, *, now: float, limit: int = 100) -> SweepCounts`

Re-arm expired leases and retry pending wakes; privacy-fenced rows among them are closed instead.

Only actionable rows fill the page: an expired lease, or an unleased row whose wake is still pending.
A backlog of healthy, already-woken rows therefore cannot crowd them out (M1 L12-2); those rows are
closed on delivery, where ``claim`` and ``claim_key`` run the same privacy probe. The probe runs before
any row lock, and the locked pass re-checks the predicate, so claims never wait behind it.

**Internal methods**

### `_claim_from(self, row: tuple, wake_token: str) -> Claim`

### `_fenced(self, owner_id: str, payload: Mapping[str, Any]) -> bool`

### `_close(self, conn: Any, row_id: int, reason: str, now: float) -> None`

### `_enqueue(self, conn: Any, dedupe_key: str, owner_id: str, payload: Any, available_at: float, policy_id, coalesce, now) -> EnqueueResult`

### `_try_wake(self, row_id: str, wake_token: str) -> bool`

### `_fenced_update(self, claim: Claim, sets: LiteralString, params: tuple, *, live: bool = False, now: float = 0.0) -> Any`

Run an UPDATE guarded by the claim's lease token; return the RETURNING row or None.

## Internal functions

### `_token() -> str`
