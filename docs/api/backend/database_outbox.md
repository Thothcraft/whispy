# `database.outbox`

<small>`database/outbox.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/outbox.py)</small>

Outbox interface: durable rows woken by Cloud Tasks or claimed by pull (contract (b)).

The row is the source of truth; a task is only a wake. Implementations:

- Firestore: ``database/outbox_firestore.py`` (lane 9). ``OutboxKind.ENRICHMENT`` stays row-compatible with
  ``sync_reprocess_outbox`` (collection, document id ``reprocess.key(...)``, field names, ``sr-`` prefix).
- Postgres: ``database/jobstore/outbox_pg.py`` (lane 12), conformance-tested only in this window.

Both must pass ``tests/integration/test_outbox_conformance.py`` (lane 12). ``Outcome`` and ``Claim`` live
here; ``utils/workers/consumer.py`` re-exports them. This module imports nothing from ``utils.workers``.

## class `OutboxKind(StrEnum)`

- **`ENRICHMENT`** = `'enrichment'`
- **`PROVIDER_STT`** = `'provider_stt'`
- **`CAP_HOLD_REDRIVE`** = `'cap_hold_redrive'`
- **`PROJECT_CONVERSATION`** = `'project_conversation'`

## class `Outcome(StrEnum)`

- **`DONE`** = `'done'`
- **`DEFERRED`** = `'deferred'`
- **`RETRY`** = `'retry'`
- **`DISCARDED`** = `'discarded'`
- **`STALE`** = `'stale'`
- **`BUSY`** = `'busy'`

## class `Claim`

Decorators: `dataclass(frozen=True)`

- **`kind`** = `OutboxKind`
- **`row_id`** = `str`
- **`lease_token`** = `str`
- **`wake_token`** = `str`
- **`attempt`** = `int`
- **`lease_until`** = `float`
- **`owner_id`** = `str`
- **`payload`** = `Mapping[str, Any]`
- **`policy_id`** = `str | None`

## class `EnqueueResult`

Decorators: `dataclass(frozen=True)`

- **`row_id`** = `str`
- **`coalesced`** = `bool`
- **`wake_token`** = `str | None`

## class `SweepCounts`

Decorators: `dataclass(frozen=True)`

- **`rewoken`** = `int`
- **`expired_leases`** = `int`
- **`discarded`** = `int`
- **`errors`** = `int`

## class `Outbox(Protocol)`

- **`kind`** = `OutboxKind`

### `enqueue(self, dedupe_key: str, owner_id: str, payload: Mapping[str, Any], available_at: float, *, policy_id: str | None = None, coalesce: Literal['min', 'max'] = 'max', tx: 'Transaction | None' = None, now: float) -> EnqueueResult`

Durable before wake. Without ``tx`` the outbox commits the row, then creates its wake. With ``tx`` the
row is written in the caller's transaction and the caller calls ``wake(row_id, wake_token)`` after commit.

``policy_id`` is copied onto the row and surfaces as ``Claim.policy_id``. ``coalesce`` picks the
``available_at`` rule when ``dedupe_key`` already has an open row: 'min' for first-summary deadlines,
'max' for settle. With ``tx`` the row is written in the caller's ``Store`` transaction.

### `claim(self, n: int, lease_seconds: float, *, now: float) -> list[Claim]`

### `claim_key(self, row_id: str, wake_token: str, lease_seconds: float, *, now: float) -> Claim | Outcome`

A wrong wake token returns ``Outcome.STALE``; a live foreign lease returns ``Outcome.BUSY``; a row that is
not yet due is re-armed (new wake created by the outbox) and returns ``Outcome.DEFERRED``; a privacy-fenced
or deleted row is closed and returns ``Outcome.DISCARDED``.

### `heartbeat(self, claim: Claim, lease_seconds: float, *, now: float) -> bool`

### `ack(self, claim: Claim, reason: str, *, now: float) -> bool`

### `defer(self, claim: Claim, available_at: float, reason: str, *, now: float) -> str | None`

Re-arm the row and create its new wake; returns the new wake token (old deliveries become STALE).

### `release(self, claim: Claim, reason: str, *, now: float) -> bool`

RETRY: lease_until=0, keep the wake token.

### `wake(self, row_id: str, wake_token: str) -> None`

Create the wake task for ``(row_id, wake_token)``; idempotent on that pair (named-task 409 = success).

Called by transactional enqueuers after commit. A failed create leaves the row for ``sweep``.

### `sweep(self, *, now: float, limit: int = 100) -> SweepCounts`

## Functions

### `outbox_for(kind: OutboxKind) -> Outbox`

Select the outbox implementation for ``kind``.

Reads the table-group mode 'outbox' from A's ``BATCH_JOBSTORE_MODE``; in this window it always returns the
Firestore implementation (lane 9). The mode for a unit is pinned in its policy snapshot (``jobstore_mode``).
