# `utils.batch_pipeline.retention`

<small>`utils/batch_pipeline/retention.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/retention.py)</small>

Batch artifact erasure and completion-only retention; no import-time IO.

Object cleanup is due 24h after successful projection. Metadata receipts expire
45d later, matching the existing content-ledger replay window. Pending outboxes
and dead letters have no TTL: accepted audio must not silently expire.

**`ARTIFACT_RETENTION`** = `timedelta(hours=24)`

**`RECEIPT_RETENTION`** = `timedelta(days=45)`

**`HOLD_RECHECK`** = `timedelta(hours=1)`

**`BATCH_OBJECT_BUCKET_ENV`** = `('BUCKET_BATCH_PIPELINE', 'BUCKET_TEMPORAL_SYNC_LOCAL')`


## Functions

### `batch_object_address(uid: str, uri: str, allowed_buckets: set[str]) -> tuple[str, str, int | None]`

### `delete_batch_object(uid: str, uri: str, *, timeout: float | None = None, storage_client: Any = None, resolve_generation: bool = False) -> None`

Delete only a configured, owner-scoped object; foreign refs fail closed.

Inside ``rpc_deadline`` (a gate-held unit) the delete is one attempt with
no SDK retry, bounded by the time left; ``storage_client`` lets such a
caller reuse a client whose session is bound to that deadline.

### `run_retention_transaction(client: Any, operation: Callable[[Any], Any]) -> Any`

Run a retention transaction with the projection path's bounded retries.

A bare ``operation(client.transaction())`` is retried by the SDK only for a
commit ``Aborted``, reusing one transaction id: a read-time ``Aborted``, an
expired transaction (``InvalidArgument`` on commit) and the SDK's
exhausted-commit ``ValueError`` all escaped and failed the completion's
retention phase. Aborted and expired transactions write nothing, and the
body rereads every document, so a fresh transaction replays it safely.

### `cleanup_completed_artifacts(store: Any, now: datetime, *, delete_uri: Callable[[str, str], None] = delete_batch_object, limit: int = 100) -> int`

Erase objects first; only then permit TTL to remove their last reference.

### `batch_artifact_authorize(store: Any, item: Any, *, snapshots: dict | None = None, read_budget = None)`

Authorize artifact IO with partial exports on owner-memo hits.

The walk fills ``loaded`` whenever it walks live (identical reads and order
to the lever-off path). When the owner memo (bpp_owner_memo) serves the
check, already-certified IDs are not exported; unseen IDs are still checked
live and their conversation rows may be exported. The protection rows this
callback needs — the user row and, for ``snapshots`` callers, the target
conversation row — are read explicitly below when the decision did not
export them.

### `batch_artifact_register(store: Any, item: Any, uri: str, kind: str, context: Any) -> None`

B's register_artifact(item, uri, kind, context) callback (before upload).

### `purge_batch_storage_owner(uid: str, namespace: str, *, wal_originals: bool = False) -> None`

Sweep deterministic owner prefixes; privacy callers include WAL orphans.

### `register_batch_artifact(store: Any, uid: str, segment_id: str, uri: str, kind: str, expected_generation: int, *, item: Any = None) -> str`

Scoped entry point (lever bpp_attempt_scope, key = uid); see _register_batch_artifact.

### `expire_completed_segment(store: Any, uid: str, segment_id: str, now: float) -> bool`

Scoped entry point (lever bpp_attempt_scope, key = uid); see _expire_completed_segment.

## Internal functions

### `_register_batch_artifact(store: Any, uid: str, segment_id: str, uri: str, kind: str, expected_generation: int, *, item: Any = None) -> str`

Register BEFORE object upload; rejected late upload must delete its object.

Caller repeats the privacy guard after storage IO. The pre-upload reference
remains retryable during any storage/metadata crash, even if the job is gone.

### `_expire_completed_segment(store: Any, uid: str, segment_id: str, now: float) -> bool`

Arm cleanup only after C has durably checkpointed successful projection.

### `_flag_invalid_cleanup_receipt(artifact: Any, now: datetime, reason: str) -> bool`

Park inconsistent metadata without overwriting a newer privacy request.
