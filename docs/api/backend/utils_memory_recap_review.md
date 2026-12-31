# `utils.memory.recap_review`

<small>`utils/memory/recap_review.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/recap_review.py)</small>

Refresh stored recap learning references without reviving retired memories.

A recap is a snapshot, not memory authority. Resolve explicit successor links
before rendering controls, and show the successor's text along with its id.
Source replacement receipts can resolve several old rows to one replacement;
a set of several newly extracted facts is not a per-fact successor.

**`MAX_SUCCESSOR_HOPS`** = `12`

**`MAX_RESPONSE_READ_SECONDS`** = `5`

**`MAX_CONCURRENT_RESOLUTIONS`** = `4`

**`SUCCESSOR_FIELDS`** = `('canonical_memory_id', 'superseded_by', 'merged_into', 'replaced_by', 'replacement_memory_id')`

**`_METADATA_FIELDS`** = `('uid', 'memory_id', 'id', 'status', 'source_state', *SUCCESSOR_FIELDS)`


## class `_CanonicalBatch` *(internal)*

Decorators: `dataclass(frozen=True)`

- **`client`** = `Any`
- **`rows`** = `dict[str, Any]`
- **`direct`** = `dict[str, MemoryDB | None]`

## class `_Resolver` *(internal)*

### `__init__(self, uid: str, client: Any, canonical: dict[str, Any], deadline: float) -> None`

### `resolve(self, memory_id: str) -> MemoryDB | None`

## Functions

### `refresh_recap_learning_refs(uid: str, summaries: list[DailySummaryResponse], *, firestore_client: Any = None) -> list[DailySummaryResponse]`

Read-only response projection shared by recap list, search and detail.

The kill switch is on by default. No collection-wide memory scan, write,
materialization, or model call is made. Memoization lasts one response only.

## Internal functions

### `_valid_id(value: Any) -> TypeGuard[str]`

### `_remaining(deadline: float) -> float`

### `_source_successor(uid: str, memory_id: str, *, client: Any, deadline: float | None = None) -> tuple[str | None, bool]`

Return a unique committed replacement and positive retirement evidence.

### `_canonical_batch(uid: str, memory_ids: list[str], client: Any, deadline: float) -> _CanonicalBatch`

One direct-live read round, independent of page size (at most 300 ids).

Keep payloads local to the read workers; no worker receives recap objects.
Firestore get_all is unordered, so snapshot identity is mandatory.

### `_project_active(uid: str, mid: str, raw: dict[str, Any]) -> MemoryDB | None`

### `_reviewable(memory: MemoryDB, uid: str, mid: str, raw: dict[str, Any] | None) -> MemoryDB | None`

### `_resolve_one(uid: str, mid: str, client: Any, canonical: dict[str, Any], deadline: float) -> MemoryDB | None`

### `_read_results(uid: str, memory_ids: list[str], client: Any, deadline: float) -> dict[str, MemoryDB | None]`
