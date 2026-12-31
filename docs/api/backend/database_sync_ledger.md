# `database.sync_ledger`

<small>`database/sync_ledger.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/sync_ledger.py)</small>

Durable Firestore ledger for once-only sync processing and metering.

**`LEDGER_RETENTION_DAYS`** = `45`

**`BATCH_PARTIAL_STATUS`** = `'partial'`

**`CLAIM_STALE_SECONDS`** = `2 * 24 * 60 * 60`

**`REPEAT_FAILURE_LIMIT`** = `3`

**`REPEAT_FAILURE_WINDOW`** = `timedelta(hours=24)`

**`REPEAT_FAILURE_PAUSE`** = `timedelta(hours=24)`

**`_INVALID_AUDIO_FINGERPRINT`** = `'decode:sync_invalid_audio'`

**`_SIDE_EFFECT_FIELDS`** = `{'speech_ms': 'metered_at', 'usage': 'usage_recorded_at', 'dg_ms': 'dg_recorded_at'}`

**`SEGMENT_MARKED`** = `'marked'`

**`SEGMENT_ALREADY_PROCESSED`** = `'already_processed'`

**`SEGMENT_FOREIGN_OWNER`** = `'foreign_owner'`


## class `SyncContentRunBindingOutcome(str, Enum)`

Ownership result when a Redis run token enters the durable ledger.

- **`BOUND`** = `'bound'`
- **`COMPLETED`** = `'completed'`
- **`HELD`** = `'held'`
- **`LOST`** = `'lost'`

## class `SyncContentRunBinding`

A ledger run-token bind result, optionally carrying durable completion.

Decorators: `dataclass(frozen=True)`

- **`outcome`** = `SyncContentRunBindingOutcome`
- **`result`** = `Optional[Dict[str, Any]]`

### `bound(self) -> bool`

`@property`

### `completed(self) -> bool`

`@property`

### `held(self) -> bool`

`@property`

## Functions

### `sync_content_reference(client: Any, uid: str, content_id: str) -> Any`

Share the canonical owner-scoped reference with a custody transfer.

### `sync_content_owner_matches(existing: Dict[str, Any], job_id: str, run_token: str | None, run_epoch: int | None = None) -> bool`

Custody transfer uses the same token/epoch fence as normal completion.

### `is_valid_completed_sync_content_result(result: Any) -> bool`

A ledger completion may converge Redis only for an all-success result.

### `is_valid_partial_sync_content_result(result: Any) -> bool`

A batch partial: every failed segment is a held unit, none is an error.

Never an all-success result, so no legacy path converges Redis from it.

### `batch_ledger_owes_held_units(ledger: Dict[str, Any]) -> bool`

Operator redrive precondition: nothing is charged yet, or a partial still counts held units.

A partial charged only its projected siblings, so a reviewed redrive of a
held unit stays allowed; its ordinary completion charges the remainder.

### `is_valid_held_sync_content_result(result: Any) -> bool`

### `claim_sync_content(uid: str, content_id: str, job_id: str, lane: str, *, firestore_client: Any = None) -> Dict[str, Any]`

### `bind_sync_content_run_token(uid: str, content_id: str, job_id: str, run_token: str, run_epoch: int, *, firestore_client: Any = None) -> SyncContentRunBinding`

Transactionally bind a live Redis run token to its ledger claim.

### `try_mark_sync_content_side_effect(uid: str, content_id: str, job_id: str, tag: str, value: int, *, run_token: str | None = None, run_epoch: int | None = None, firestore_client: Any = None) -> bool`

### `try_mark_sync_content_metered(uid: str, content_id: str, job_id: str, speech_ms: int, *, run_token: str | None = None, run_epoch: int | None = None, firestore_client: Any = None) -> bool`

### `get_processed_sync_segment_ids(uid: str, content_id: str, *, firestore_client: Any = None) -> set[str]`

### `get_sync_content_partial_result(uid: str, content_id: str, *, firestore_client: Any = None) -> Dict[str, Any]`

### `checkpoint_sync_content_partial_result(uid: str, content_id: str, job_id: str, partial_result: Dict[str, Any], *, run_token: str | None = None, run_epoch: int | None = None, firestore_client: Any = None) -> bool`

Atomically checkpoint a partial result for its current ledger owner.

### `checkpoint_and_mark_sync_segment(uid: str, content_id: str, job_id: str, partial_result: Dict[str, Any], segment_id: str, *, run_token: str | None = None, run_epoch: int | None = None, firestore_client: Any = None) -> str`

Checkpoint a segment's partial result and mark it processed atomically.

The marker can never precede its result contribution, which the separate
calls only guaranteed by ordering.

### `add_processed_sync_segment_id(uid: str, content_id: str, job_id: str, segment_id: str, *, run_token: str | None = None, run_epoch: int | None = None, firestore_client: Any = None) -> bool`

### `mark_sync_content_completed(uid: str, content_id: str, job_id: str, result: Dict[str, Any], *, run_token: str | None = None, run_epoch: int | None = None, firestore_client: Any = None, staging_custody: Dict[str, Any] | None = None) -> bool`

Atomically publish a completed result for the matching ledger owner.

### `release_sync_content_claim(uid: str, content_id: str, job_id: str, *, run_token: str | None = None, run_epoch: int | None = None, failure_key: str | None = None, failure_fingerprint: str | None = None, firestore_client: Any = None) -> bool`

Atomically free the matching retry claim, returning whether it changed.

### `release_sync_content_claim_after_job_retired(uid: str, content_id: str, job_id: str, *, failure_key: str | None = None, failure_fingerprint: str | None = None, firestore_client: Any = None) -> bool`

Free an exact retired job claim without treating it as a live worker write.

### `complete_batch_projection_in_transaction(transaction: Any, ref: Any, existing: Dict[str, Any], job_id: str, result: Dict[str, Any], now: datetime, *, run_token: str | None = None, run_epoch: int | None = None) -> None`

Write-only completion after the caller reads all projected sibling receipts.

Kept here beside legacy completion validation/ownership; the batch consumer
supplies a snapshot from this same transaction, before assignment writes.

### `complete_batch_partial_in_transaction(transaction: Any, ref: Any, existing: Dict[str, Any], job_id: str, result: Dict[str, Any], now: datetime, *, run_token: str | None = None, run_epoch: int | None = None) -> None`

Write-only partial completion; the batch owner keeps the row for an upgrade.

### `sync_content_ledger_ref(client: Any, uid: str, content_id: str) -> Any`

Shared transaction address for atomic batch admission/projection.

## Internal functions

### `_validated_failure_fingerprint(key: str | None, fingerprint: str | None) -> str | None`

### `_repeat_failure_capped(existing: Dict[str, Any], now: datetime) -> bool`

### `_repeat_failure_updates(existing: Dict[str, Any], key: str | None, fingerprint: str | None, now: datetime) -> Dict[str, Any]`

### `_ledger_ref(client: Any, uid: str, content_id: str) -> Any`

### `_processing_claim_updates(job_id: str, lane: str, now: datetime, *, existing: Optional[Dict[str, Any]] = None, clear_invalid_completion: bool = False) -> Dict[str, Any]`

Move a claim to processing without discarding valid retry checkpoints.

Only emit ``DELETE_FIELD`` for keys that already exist. Real Firestore no-ops
missing deletes, but hermetic fakes and sparse first-time claims should not
depend on that quirk for every admission.

### `_claim_transaction(transaction: Any, ref: Any, job_id: str, lane: str, now: datetime, missing_owner: Optional[str] = None) -> Dict[str, Any]`

`@firestore.transactional`

### `_bind_run_token_transaction(transaction: Any, ref: Any, job_id: str, run_token: str, run_epoch: int, now: datetime) -> SyncContentRunBinding`

`@firestore.transactional`

Bind one Redis lease token or expose a durable completed result.

A replacement worker uses a fresh token for the same job id. Once it binds,
every mutation from the old token rejects. A previously committed success
is returned rather than overwritten so the replacement can converge its
Redis job state without re-running provider work.

### `_side_effect_transaction(transaction: Any, ref: Any, job_id: str, tag: str, value: int, now: datetime, run_token: str | None = None, run_epoch: int | None = None) -> bool`

`@firestore.transactional`

### `_checkpoint_partial_result_transaction(transaction: Any, ref: Any, job_id: str, partial_result: Dict[str, Any], now: datetime, run_token: str | None = None, run_epoch: int | None = None) -> bool`

`@firestore.transactional`

Checkpoint only while the same ledger job still owns the content.

### `_checkpoint_and_mark_transaction(transaction: Any, ref: Any, job_id: str, partial_result: Dict[str, Any], segment_id: str, now: datetime, run_token: str | None = None, run_epoch: int | None = None) -> str`

`@firestore.transactional`

Checkpoint and processed marker in one commit (one billed write, not two).

Same outcomes as the checkpoint transaction followed by the processed
transaction: a foreign owner writes nothing (the checkpoint would have
failed); an already-processed segment still checkpoints (only the marker
would have failed).

### `_processed_segment_transaction(transaction: Any, ref: Any, job_id: str, segment_id: str, now: datetime, run_token: str | None = None, run_epoch: int | None = None) -> bool`

`@firestore.transactional`

### `_mark_completed_transaction(transaction: Any, ref: Any, job_id: str, result: Dict[str, Any], now: datetime, run_token: str | None = None, run_epoch: int | None = None, staging_custody: Dict[str, Any] | None = None) -> bool`

`@firestore.transactional`

Publish completion only while ``job_id`` still owns the ledger entry.

### `_release_claim_transaction(transaction: Any, ref: Any, job_id: str, now: datetime, run_token: str | None = None, run_epoch: int | None = None, failure_key: str | None = None, failure_fingerprint: str | None = None) -> bool`

`@firestore.transactional`

Release only the claim that is still owned by ``job_id``.

This must be transactional: a stale worker can otherwise read an old claim,
let a newer upload acquire it, then overwrite that newer owner with a plain
Firestore ``set``. The transaction re-reads on contention and makes the
old release a no-op once ownership has changed.

### `_release_claim_after_job_retired_transaction(transaction: Any, ref: Any, job_id: str, now: datetime, failure_key: str | None = None, failure_fingerprint: str | None = None) -> bool`

`@firestore.transactional`

Release a matching claim after Redis has proved its job is retired.

This intentionally does not compare ``ledger_run_token``. It is only safe
after a successful fenced Redis terminal transition, or after Redis has
expired the job entirely. The exact job-id comparison remains transactional
so it cannot erase a newer upload's claim.
