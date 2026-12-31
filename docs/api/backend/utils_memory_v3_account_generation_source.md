# `utils.memory.v3.account_generation_source`

<small>`utils/memory/v3/account_generation_source.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/v3/account_generation_source.py)</small>

Canonical module for ``utils.memory.v3.account_generation_source`` (WS-G8b).

This module owns the trusted V3 account-generation read contract.

**`V3_TRUSTED_ACCOUNT_GENERATION_SCHEMA_VERSION`** = `MEMORY_STATE_HEAD_SCHEMA_VERSION`

**`V3_TRUSTED_ACCOUNT_GENERATION_SOURCE`** = `MEMORY_STATE_HEAD_SOURCE`

**`_MALFORMED_SNAPSHOT_DATA`** = `object()`


## class `V3AccountGenerationFailureReason(str, Enum)`

- **`MISSING_STATE_HEAD`** = `'missing_state_head'`
- **`MALFORMED_STATE_HEAD`** = `'malformed_state_head'`
- **`UNSUPPORTED_SCHEMA`** = `'unsupported_schema'`
- **`UID_MISMATCH`** = `'uid_mismatch'`
- **`SOURCE_MISMATCH`** = `'source_mismatch'`
- **`MALFORMED_ACCOUNT_GENERATION`** = `'malformed_account_generation'`
- **`READ_FAILED`** = `'read_failed'`

## class `V3TrustedAccountGenerationReadError(RuntimeError)`

### `__init__(self, reason: V3AccountGenerationFailureReason, message: str | None = None)`

## class `V3TrustedAccountGenerationResult`

Decorators: `dataclass(frozen=True)`

- **`uid`** = `str`
- **`source_path`** = `str`
- **`account_generation`** = `int | None`
- **`head_commit_id`** = `str | None`
- **`commit_sequence`** = `int | None`
- **`source`** = `str | None`
- **`schema_version`** = `int | None`
- **`read_error_reason`** = `V3AccountGenerationFailureReason | None`

### `require_account_generation(self) -> int`

## Functions

### `read_memory_v3_trusted_account_generation(*, uid: str, db_client: Any, transaction: Any | None = None) -> V3TrustedAccountGenerationResult`

Read and validate the independent account-generation state-head source.

Future `/v3` GET wiring must feed this returned generation into projection
reads and then compare it with control/projection/cursor generations. It must
not derive ``expected_account_generation`` from the projection state being
verified or from the memory control decision document.

## Internal functions

### `_snapshot_data(snapshot: Any) -> dict[str, Any] | None | object`

### `_fail(*, uid: str, source_path: str, reason: V3AccountGenerationFailureReason) -> V3TrustedAccountGenerationResult`
