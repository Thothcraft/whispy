# `database.outbox_provider_stt`

<small>`database/outbox_provider_stt.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/outbox_provider_stt.py)</small>

Firestore ``Outbox`` (contract (b)) for ``OutboxKind.PROVIDER_STT``; lane 8 owns it (lead ruling 10-19).

One row per provider unit, keyed by its batch segment id, in ``batch_pipeline_{stage}_provider_stt_outbox`` so
dev and prod (which share a Firestore project) never claim each other's rows. The row is the state; a Cloud Task
``pst-{row_id[:32]}-{wake_token}`` is only a wake. Behind ``database.outbox_firestore.FirestoreOutbox`` /
``firestore_outbox`` with the same seam as the enrichment outbox: ``client``, ``privacy_blocked`` and
``create_wake`` are injectable.

Invariants (contract (b)): every mutation after a claim is fenced by ``lease_token``; a stale wake token is
``STALE``; a live foreign lease is ``BUSY``; ``defer`` mints a new wake token; a transactional ``enqueue`` writes
in the caller's transaction and the caller wakes after commit; privacy-fenced rows are discarded at claim and
sweep. A provider unit is admitted exactly once, so a second ``enqueue`` of an open row coalesces with no new wake.

**`_ROW_ID`** = `re.compile('[0-9a-f]{64}')`

**`_TOKEN`** = `re.compile('[0-9a-f]{32}')`

**`TASK_PREFIX`** = `'pst'`

**`REWAKE_AFTER_SECONDS`** = `600.0`


## class `FirestoreProviderSttOutbox`

- **`kind`** = `OutboxKind.PROVIDER_STT`

### `__init__(self, client: Any = None, *, privacy_blocked: Callable[[str, Mapping[str, Any]], bool] | None = None, create_wake: Callable[[str, str, float], None] | None = None, collection: str | None = None)`

### `enqueue(self, dedupe_key: str, owner_id: str, payload: Mapping[str, Any], available_at: float, *, policy_id: str | None = None, coalesce: Literal['min', 'max'] = 'max', tx: Any = None, now: float) -> EnqueueResult`

### `wake(self, row_id: str, wake_token: str) -> None`

### `claim_key(self, row_id: str, wake_token: str, lease_seconds: float, *, now: float) -> Claim | Outcome`

### `claim(self, n: int, lease_seconds: float, *, now: float) -> list[Claim]`

Pull: due, unleased open rows (single-field filter; lease checked by the CAS).

### `heartbeat(self, claim: Claim, lease_seconds: float, *, now: float) -> bool`

### `ack(self, claim: Claim, reason: str, *, now: float) -> bool`

### `defer(self, claim: Claim, available_at: float, reason: str, *, now: float) -> str | None`

### `release(self, claim: Claim, reason: str, *, now: float) -> bool`

### `sweep(self, *, now: float, limit: int = 100) -> SweepCounts`

Re-wake due open rows whose lease is absent or expired; discard privacy-fenced rows.

**Internal methods**

### `_client(self) -> Any`

### `_ref(self, row_id: str, client: Any = None) -> Any`

### `_mutate(self, row_id: str, operation: Callable[[Row | None], tuple[Row | None, Any]]) -> Any`

### `_wake(self, row: Mapping[str, Any]) -> None`

### `_blocked(self, row_id: str, owner_id: str) -> bool`

### `_close(row: Mapping[str, Any], reason: str) -> Row`

`@staticmethod`

## Functions

### `collection_name(stage: str | None = None) -> str`

### `task_name(row_id: str, wake_token: str) -> str`

## Internal functions

### `_new_row(row_id: str, owner_id: str, available_at: float, policy_id: str | None, now: float) -> Row`

### `_claim(row: Mapping[str, Any]) -> Claim`

### `_holds(row: Mapping[str, Any] | None, claim: Claim) -> bool`

### `_default_wake(row_id: str, wake_token: str, available_at: float) -> None`
