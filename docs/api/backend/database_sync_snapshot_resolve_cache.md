# `database.sync_snapshot_resolve_cache`

<small>`database/sync_snapshot_resolve_cache.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/sync_snapshot_resolve_cache.py)</small>

Bounded, invocation-local discovery snapshots; never mutation authority.

**`P`** = `ParamSpec('P')`

**`R`** = `TypeVar('R')`

**`MAX_ENTRIES`** = `128`


## class `_Memo` *(internal)*

### `__init__(self)`

### `entry(self, key, client)`

### `close(self)`

## Functions

### `sync_snapshot_resolve_job(fn: Callable[P, Awaitable[R]]) -> Callable[P, Awaitable[R]]`

Fresh scope per delivery/pipeline invocation, including retries and nesting.

run_blocking propagates this context to executor leaves. Closing also
disables it in copied contexts retained by a later task or callback.

### `memoize_resolve(fn)`

Coalesce only discovery reads; keep the original resolver/metric caller.
