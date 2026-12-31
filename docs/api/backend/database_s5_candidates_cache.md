# `database.s5_candidates_cache`

<small>`database/s5_candidates_cache.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/s5_candidates_cache.py)</small>

Versioned compatibility-scan cache; task Candidate writers invalidate it.

Only staged-compatible task/create records are cached. Workstream resolution
writes outside candidates.py cannot change this projection. Historical staged
rows and the account-generation fence are always read by the caller.

**`CACHE_OPERATIONS`** = `Counter('omi_candidates_compatibility_cache_total', 'Candidate compatibility cache operations by bounded outcome', ['out`


## Functions

### `invalidate_after_write(fn)`

### `load_compatibility_candidates(uid: str, generation: int, loader) -> list[CandidateRecord]`

## Internal functions

### `_cache_unavailable(outcome: str) -> None`

### `_redis()`

`@functools.lru_cache(maxsize=1)`

Lazy, bounded I/O for every best-effort cache operation.

### `_ttl() -> int`

### `_version_key(uid: str) -> str`

### `_invalidate_dependency(uid: str) -> bool`
