# `database.pinecone_partition_state`

<small>`database/pinecone_partition_state.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/pinecone_partition_state.py)</small>

Uncached owner routing and mutation fences for Pinecone partition migrations.

Provider IO happens outside these transactions. An unfinished mutation never
expires: an unknown provider outcome must block migration until reconciled.

**`COLLECTION`** = `'pinecone_partition_routes'`

**`FAMILIES`** = `frozenset({'ns1', 'ns2', 'ns3', 'ns4', 'ns_x', 'ns_tchunks', 'workstream-association-v1'})`

**`BUCKET_COUNT`** = `256`

**`MAX_PENDING`** = `128`

**`MAX_AFFECTED_IDS`** = `1000`

**`OPERATION_KINDS`** = `frozenset({'unknown', 'upsert', 'update', 'delete', 'copy_upsert', 'copy_delete'})`


## class `PartitionStateError(RuntimeError)`

Routing authority is malformed or unavailable; never guess a namespace.

## class `PartitionBusy(PartitionStateError)`

An outstanding mutation or migration prevents the transition.

## class `PartitionConflict(PartitionStateError)`

The evidence no longer describes the current generation.

## class `PartitionKey`

Decorators: `dataclass(frozen=True)`

- **`index_name`** = `str`
- **`family`** = `str`
- **`uid`** = `str`

### `__post_init__(self) -> None`

### `document_id(self) -> str`

`@property`

### `partition_namespace(self) -> str`

`@property`

## class `Route`

Decorators: `dataclass(frozen=True)`

- **`mode`** = `str`
- **`primary_namespace`** = `str`
- **`source_namespace`** = `str`
- **`target_namespace`** = `str | None`
- **`revision`** = `int`
- **`pending_count`** = `int`
- **`migration_token`** = `str | None`
- **`latest_write_lsn`** = `int`
- **`unknown_freshness`** = `bool`
- **`uncertain_count`** = `int`

## class `MutationTicket`

Decorators: `dataclass(frozen=True)`

- **`key_id`** = `str`
- **`token`** = `str`
- **`revision`** = `int`
- **`primary_namespace`** = `str`
- **`migration_token`** = `str | None`

## Functions

### `start_mutations() -> None`

### `drain_mutations() -> int`

Shutdown-only: close admission, wait briefly, preserve stragglers as uncertain.

### `get_route(key: PartitionKey, *, firestore_client: Any | None = None) -> Route`

Read fresh authority, registering a first-seen owner for future sweeps.

Existing rows require one read and no write. A missing row is checked again
transactionally so registration cannot overwrite concurrent activity.

### `begin_mutation(key: PartitionKey, *, affected_ids: Sequence[str] = (), full_owner: bool = False, operation_id: str | None = None, operation_kind: str = 'unknown', attempted_namespaces: Sequence[str] | None = None, filter_digest: str | None = None, firestore_client: Any | None = None) -> MutationTicket`

Admit one provider mutation and return its sole primary namespace.

``full_owner`` is required for filtered deletes or any mutation whose exact
affected provider IDs are unknown. The migration runner must reconcile the
full owner's copied inventory for such an operation.

### `finish_mutation(key: PartitionKey, ticket: MutationTicket, *, write_lsn: int | None = None, firestore_client: Any | None = None) -> Route`

Call ONLY after the primary acknowledged success, never from ``finally``.

A failed or timed-out provider operation intentionally retains its pending
marker. Retrying a completed finish is harmless and never repeats IO.

### `mark_mutation_uncertain(key: PartitionKey, ticket: MutationTicket, *, firestore_client: Any | None = None) -> Route`

Preserve an unknown outcome without exhausting normal mutation slots.

The caller has stopped awaiting the provider, but this does NOT assert the
provider stopped executing. Migration remains blocked indefinitely until an
operator proves final state and reconciles the durable operation record.

### `uncertain_mutations_are_deletes(key: PartitionKey, revision: int, *, firestore_client: Any | None = None) -> bool`

Whether every uncertain operation at ``revision`` is a delete.

Account-purge verification only; migration still requires reconciliation.

### `reconcile_mutation(key: PartitionKey, operation_id: str, expected_revision: int, receipt: Mapping[str, Any], *, firestore_client: Any | None = None) -> Route`

Operator-only recovery of a definitively settled provider operation.

This is not an HTTP API or a timeout escape. The operator must inspect and
preserve the referenced provider trace artifacts and authoritative scope
reconciliation; this module validates their binding, not their truth.
Every admitted namespace needs a final rejection or an acknowledged write
indexed through its LSN. A timeout, age, boolean-only claim or probe of an
unrelated request cannot settle an unknown original request.

### `begin_migration(key: PartitionKey, token: str, *, rollback: bool = False, firestore_client: Any | None = None) -> Route`

Reserve a non-expiring migration; any pending old operation blocks it.

### `begin_rollback(key: PartitionKey, token: str, *, firestore_client: Any | None = None) -> Route`

Rollback is a fresh verified migration, never a direct route toggle.

### `cancel_migration(key: PartitionKey, token: str, *, firestore_client: Any | None = None) -> Route`

Invalidate a quiet migration without changing the served primary.

This does not purge the unserved target. Deletion callers must separately
purge both namespaces and verify absence after all admitted work drains.

### `cutover(key: PartitionKey, token: str, expected_revision: int, receipt: Mapping[str, Any], *, firestore_client: Any | None = None) -> Route`

Switch only with fresh external parity evidence for this exact revision.

The caller must prove provider freshness, complete owner inventory parity
and correct metadata/values/absence before supplying this receipt. Counts
alone are not parity. This module cannot itself prove provider visibility.

## Internal functions

### `_client(firestore_client: Any | None) -> Any`

### `_transactional(function: Any) -> Any`

### `_document(client: Any, key: PartitionKey) -> Any`

### `_mutation_transaction(client: Any, key: PartitionKey, function: Any, *args: Any, finish: bool = False) -> Any`

### `_read(ref: Any, key: PartitionKey, transaction: Any | None = None) -> dict[str, Any]`

### `_snapshot_row(snapshot: Any, key: PartitionKey) -> dict[str, Any]`

### `_route(row: Mapping[str, Any]) -> Route`

### `_valid_token(token: Any) -> bool`

### `_register_missing_route(transaction: Any, ref: Any, key: PartitionKey) -> Route`

`@_transactional`

### `_begin_mutation(transaction: Any, ref: Any, key: PartitionKey, token: str, ids: list[str], full_owner: bool, operation_kind: str, namespaces: list[str] | None, filter_digest: str | None) -> MutationTicket`

`@_transactional`

### `_finish_mutation(transaction: Any, ref: Any, key: PartitionKey, ticket: MutationTicket, write_lsn: int | None) -> Route`

`@_transactional`

### `_mark_mutation_uncertain(transaction: Any, ref: Any, key: PartitionKey, ticket: MutationTicket) -> Route`

`@_transactional`

### `_uncertain_operation_refs(ref: Any, transaction: Any, limit: int) -> list[Any]`

### `_uncertain_mutations_are_deletes(transaction: Any, ref: Any, key: PartitionKey, revision: int) -> bool`

`@_transactional`

### `_is_digest(value: Any) -> bool`

### `_artifact_evidence(value: Mapping[str, Any]) -> bool`

### `_validate_recovery_receipt(key: PartitionKey, operation_id: str, operation: dict, receipt: dict) -> dict[str, int]`

### `_reconcile_mutation(transaction: Any, ref: Any, key: PartitionKey, operation_id: str, expected_revision: int, receipt: dict) -> Route`

`@_transactional`

### `_cancel_migration(transaction: Any, ref: Any, key: PartitionKey, token: str) -> Route`

`@_transactional`

### `_begin_migration(transaction: Any, ref: Any, key: PartitionKey, token: str, rollback: bool, deletion_ref: Any) -> Route`

`@_transactional`

### `_cutover(transaction: Any, ref: Any, key: PartitionKey, token: str, revision: int, receipt: dict[str, Any]) -> Route`

`@_transactional`
