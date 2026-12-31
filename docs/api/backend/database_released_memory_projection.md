# `database.released_memory_projection`

<small>`database/released_memory_projection.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/released_memory_projection.py)</small>

Versioned raw-query projections; released read policy always runs afterwards.

The content-free head is authoritative for invalidation, never for access.
No head is cached. Missing coverage/head, bulk writers, faults and churn all
retain the existing query/lever path. A complete fill is published only if
its before/after heads match. No scan, backfill, polling cap or Redis is added.

**`EVENTS`** = `_projection_events_counter()`

**`SURFACES`** = `frozenset({'canonical_scan', 'historical_scan', 'list_window', 'status_pairs', 'mcp_cards'})`

**`MAX_ENTRIES`** = `128`

**`MAX_BYTES`** = `16 * 1024 * 1024`

**`MAX_ENTRY_BYTES`** = `2 * 1024 * 1024`

**`TTL_SECONDS`** = `60`

**`MIN_CACHE_ROWS`** = `3`

**`MAX_COMMIT_GENERATION`** = `(1 << 63) - 1`


## Functions

### `enabled() -> bool`

### `projected_stream_list(query: Any, budget: Any = None, *, surface: str, _source: Any = None) -> list[Any]`

Reuse only exact, complete raw query snapshots under a fresh atomic head.

Transactional and unknown query shapes never participate. Cache hits still
check the request deadline, and charge only their actual head RPCs. Source
query exceptions retain their original type/partial-snapshot semantics.

### `projected_stream_iter(query: Any, budget: Any = None, *, surface: str, offset_reads: int | None = None) -> Any`

Preserve MCP's verified partial prefix when a bounded stream times out.

## Internal functions

### `_projection_events_counter() -> Counter`

### `_head(client: Any, uid: str, budget: Any) -> tuple[str, int, str] | None`

### `_pack(snapshots: list[Any]) -> list[dict[str, Any]]`

### `_unpack(client: Any, records: Any) -> list[Any]`

### `_prune(now: float) -> None`

### `_source_read(query: Any, budget: Any) -> list[Any]`

### `_source_iter_read(query: Any, budget: Any, *, offset_reads: int | None = None) -> list[Any]`

### `_size(value: Any) -> int`

### `_unavailable(surface: str) -> None`
