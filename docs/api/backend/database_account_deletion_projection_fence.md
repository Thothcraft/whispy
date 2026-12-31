# `database.account_deletion_projection_fence`

<small>`database/account_deletion_projection_fence.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/account_deletion_projection_fence.py)</small>

Durable account-deletion fence for external memory projections.

**`ACCOUNT_DELETION_COLLECTION`** = `'account_deletions'`

**`_UNSET`** = `object()`


## class `AccountDeletionProjectionFence`

Decorators: `dataclass(frozen=True)`

- **`status`** = `str | None`
- **`blocks_projection_writes`** = `bool`

## Functions

### `read_account_deletion_projection_fence(uid: str, *, db_client: Any, retry: Any = _UNSET, timeout: Any = _UNSET) -> AccountDeletionProjectionFence`

Read the top-level deletion authority that survives the user-data wipe.

``retry``/``timeout`` are thread-through read kwargs for callers that own a
bounded per-attempt budget (the canonical apply-control boundary); unset by
default, so every other caller keeps the SDK-default read behavior.
