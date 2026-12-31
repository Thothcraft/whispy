# `database.outbox_firestore`

<small>`database/outbox_firestore.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/outbox_firestore.py)</small>

Firestore ``Outbox`` (contract (b)) for ``OutboxKind.ENRICHMENT``, row-compatible with ``sync_reprocess_outbox``.

The row is the state; a Cloud Task is only a wake. Rows keep today's collection, document id
(``key(uid, conversation_id[+'\0effects'])``), field names and ``sr-`` task names, so rows written by
``utils.enrichment.outbox.mark`` and rows written here are interchangeable, and in-flight rows drain.

Field mapping: ``Claim.lease_token`` is the row's ``owner`` (minted per claim, as ``run`` does today),
``Claim.wake_token`` is ``task_token`` ('' for pull claims), ``Claim.owner_id`` is ``uid``. ``claim_attempts``
and ``policy_id`` are additive fields. Post-claim calls are fenced on ``lease_token`` only (invariant 1): a
producer may rotate ``task_token`` under a live lease, and that must not strand the lease holder.

Wakes (lead ruling 10-19): this implementation creates Cloud Tasks itself through the existing
``_enqueue`` (binding checks, demand scheduling, eager effects recovery): after a non-transactional
``enqueue``, on ``defer``, on a not-due ``claim_key`` (returns ``Outcome.DEFERRED``) and on re-armed
``ack``. A transactional ``enqueue`` returns the wake token and the caller calls ``wake`` after commit.

**`_DOCUMENT_ID`** = `re.compile('[0-9a-f]{64}')`

**`_TOKEN`** = `re.compile('[0-9a-f]{32}')`

**`_PAYLOAD_LIMIT`** = `4096`

**`_PAYLOAD_FIELDS`** = `('conversation_id', 'language', 'effects_only', 'sync_hold', 'merge_hold', 'sync_hold_requested', 'immediate', 'version'`

**`SUPERSEDE_STREAK_FIELD`** = `'supersede_streak'`

**`SUPERSEDE_STREAK_CAP`** = `8`

**`ENRICHMENT_OUTBOX`** = `FirestoreEnrichmentOutbox()`


## class `FirestoreEnrichmentOutbox`

- **`kind`** = `OutboxKind.ENRICHMENT`

### `__init__(self, client: Any = None, *, privacy_blocked: Callable[[str, Mapping[str, Any]], bool] | None = None, create_wake: Callable[[str, str, float], None] | None = None)`

### `enqueue(self, dedupe_key: str, owner_id: str, payload: Mapping[str, Any], available_at: float, *, policy_id: str | None = None, coalesce: Literal['min', 'max'] = 'max', tx: Any = None, now: float, new_dispatch: Callable[[], dict[str, str] | None] | None = None, snapshot_summary: bool = False, eager_if_unheld: bool = False, processing_hold_deadline: bool = False, pending_writes: list | None = None) -> EnqueueResult`

``new_dispatch`` (Firestore enrichment only) supplies a new row's queue binding, e.g. backfill.

### `expedite(self, row_id: str, *, now: float, tx: Any, pending_writes: list | None = None) -> str | None`

Make an open obligation due now inside the caller's transaction; the new wake token, if any.

For a recording whose transcript became complete: the obligation already
exists and would otherwise wait for its first-summary deadline. Never
creates, reopens or interrupts one (``outbox.expedite_update``). The
caller passes the token to ``wake`` after its commit.

### `wake(self, row_id: str, wake_token: str) -> None`

Create the named task for ``wake_token`` if the row still wants it; repeat calls are harmless.

### `claim_key(self, row_id: str, wake_token: str, lease_seconds: float, *, now: float) -> Claim | Outcome`

### `claim(self, n: int, lease_seconds: float, *, now: float) -> list[Claim]`

Pull: claim up to ``n`` due, unleased rows by their stored wake token.

A pull claim was not delivered by a wake, so ``Claim.wake_token`` is '' (contract (a)).

### `heartbeat(self, claim: Claim, lease_seconds: float, *, now: float) -> bool`

### `record_summary(self, claim: Claim) -> bool`

Enrichment-only: this lease delivered the first summary, so ``ack`` keeps a dormant receipt.

### `ack(self, claim: Claim, reason: str, *, now: float) -> bool`

Settle a processed lease with today's ``run`` completion rules (``finish``).

### `defer(self, claim: Claim, available_at: float, reason: str, *, now: float) -> str | None`

Re-arm a deferred row. ``reason`` is the consumer's custody cause when it has one.

Same episode rule as the sync handler's custody deferral (#24264): a cause that has deferred
the row past the grace polls hourly. The C3 consumer serves prod (ENRICHMENT_ROUTE=
enrichment_queue), where this claim/defer loop was ~130k writes/h on 2026-11-02.

### `repair(self, claim: Claim, retry_revision: int, *, now: float) -> str | None`

Enrichment-only: a repair lost its revision race; re-arm now behind the newer revision's fence.

### `release(self, claim: Claim, reason: str, *, now: float) -> bool`

RETRY: drop the lease and keep the wake token, so the queue's own retry can claim again.

If a producer rotated the wake token under this lease, the queue retries the old (now stale) task and
the new wake may already have been answered BUSY. Then re-arm under a fresh token and wake it.

### `rearm_released(self, row_id: str, wake_token: str, *, now: float) -> bool`

Re-arm a released row whose queue retry was already answered, under a fresh token, and wake it.

The enrichment route answers a 409 at its delivery budget while the worker still holds the lease, so
that retry is consumed as BUSY. A worker that then releases (RETRY) has no live task left; without this
its row waits for the sweep's repair threshold.

### `sweep(self, *, now: float, limit: int = 100) -> SweepCounts`

**Internal methods**

### `_client(self) -> Any`

### `_mutate(self, row_id: str, operation)`

### `_wake(self, row: Mapping[str, Any]) -> None`

### `_rearmed(self, row: Mapping[str, Any]) -> None`

Wake a row this outbox just re-armed. The row is durable, so a failed create is left to the sweep
(invariant 4) rather than failing the delivery, whose retry would only find a stale token.

### `_can_wake(self, row: Mapping[str, Any], *, effects: bool = False) -> bool`

An injected task creator stands in for the queue binding; otherwise the row must carry one.

### `_blocked(self, row_id: str) -> bool`

Discard the row when its owner is privacy-fenced (invariant 6); True when it was discarded.

### `_mutate_in(self, tx: Any, document_id: str, update, *, pending_writes = None)`

Read and write the row inside the caller's Firestore transaction (contract (b) invariant 5).

## Functions

### `FirestoreOutbox(kind: OutboxKind, *, client: Any = None, privacy_blocked: Callable[[str, Mapping[str, Any]], bool] | None = None, create_wake: Callable[[str, str, float], None] | None = None) -> Outbox`

A Firestore outbox bound to ``client``; the conformance suite injects the privacy check and task creator.

### `firestore_outbox(kind: OutboxKind) -> Outbox`

The Firestore implementation behind ``database.outbox.outbox_for`` in this window.

## Internal functions

### `_outbox()`

### `_claim(row: Mapping[str, Any], row_id: str) -> Claim`

### `_supersede_streak() -> Any`

`@functools.cache`

### `_bump_streak(row: dict[str, Any], observed: dict[str, int]) -> None`

### `_observe_streak(observed: dict[str, int], committed: bool) -> None`

### `_holds(row: Mapping[str, Any] | None, claim: Claim) -> bool`

### `_document_id(row: Mapping[str, Any]) -> str`

### `_provider_stt_outbox() -> Outbox`

`@functools.cache`
