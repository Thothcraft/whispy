# `database.batch_privacy_write_fence`

<small>`database/batch_privacy_write_fence.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/batch_privacy_write_fence.py)</small>

Atomic batch-privacy invalidation at the Firestore Commit boundary.

The opaque token is independent of the admission/erasure generation. No reads,
credentials or clients are needed to prepare it. Source preconditions and result
positions are preserved. Install in every writer process before enabling readers.

**`_ROOT_AUTHORITIES`** = `frozenset({ACCOUNT_DELETION_COLLECTION, 'legal_holds', 'legal_hold_deletion_gates'})`

**`_CONVERSATION_FIELDS`** = `CONVERSATION_AUTHORITY_FIELDS`

**`_AUTHORITY_STATE_TYPES`** = `{'generation': 'integer_value', 'blocked': 'boolean_value', 'purging': 'boolean_value'}`


## Functions

### `authority_tokens(writes: Any) -> set[str]`

Return fully qualified token documents, including project AND database.

All writes to authority documents qualify, including dynamic payloads,
field deletes/transforms, metadata-only creates and hard deletes. Subcollection
content that the privacy guard never reads does not qualify.

### `account_write_observations(request: Any) -> list[tuple[str, str, bool]]`

Observe the primitive's source, owner patch, durable head and create receipt.

A legacy generation update, a receipt for a different owner or a second raw
write to the same account cannot certify the classified source write.

### `token_write(path: str) -> Write`

### `augment_commit(request: Any) -> tuple[Any, int]`

### `install_write_fence() -> None`

## Internal functions

### `_authority_path(path: str) -> tuple[str, ...]`

### `_validate_authority_write(write: Any) -> None`

Invalidate a decision without silently removing its durable authority.

### `_changes_answer(write: Any, fields: frozenset[str]) -> bool`

### `_write_path(write: Write) -> str`

### `_account_write_group(write: Write, family: str) -> str | None`

### `_written_epoch(write: Write, path: str, *, create: bool = False) -> int | None`

### `_observe_account_writes(request: Any) -> None`

### `_wrap_commit(original: Any) -> Any`

### `_bulk_parts(request, kwargs)`

### `_bulk_failure(error)`

### `_wrap_bulk(original: Any) -> Any`
