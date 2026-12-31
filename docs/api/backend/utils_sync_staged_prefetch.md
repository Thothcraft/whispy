# `utils.sync.staged_prefetch`

<small>`utils/sync/staged_prefetch.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/staged_prefetch.py)</small>

Disposable, bounded byte cache. No job, content, or conversation ownership.

The consumer still downloads metadata to validate the bucket and generation.
Cancellation may leave a storage leaf alive, but it can only populate this
bounded cache; it never writes another job's local paths or shared state.

**`MAX_FILE_BYTES`** = `2 * 1024 * 1024`

**`MAX_OWNER_BYTES`** = `8 * 1024 * 1024`

**`MAX_CACHE_BYTES`** = `32 * 1024 * 1024`

**`MAX_CACHE_ENTRIES`** = `128`

**`CACHE_SECONDS`** = `120`

**`MAX_PREPARERS`** = `2`


## class `StagedBytes`

Decorators: `dataclass(frozen=True)`

- **`data`** = `bytes`
- **`bucket`** = `str`
- **`generation`** = `int`

## class `StagedPrefetch`

### `__init__(self)`

### `acquire(self, uid: str) -> object | None`

### `release(self, uid: str, token: object)`

### `put(self, uid: str, token: object, path: str, value: StagedBytes) -> bool`

### `take(self, path: str) -> StagedBytes | None`

### `contains(self, path: str) -> bool`

**Internal methods**

### `_expire(self)`
