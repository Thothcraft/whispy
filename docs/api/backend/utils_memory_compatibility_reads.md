# `utils.memory.compatibility_reads`

<small>`utils/memory/compatibility_reads.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/compatibility_reads.py)</small>

Request-local evidence and ordering for mixed canonical/historical reads.

## class `CompatibilityReadState`

Reuse metadata and status evidence only within one admitted list read.

### `__init__(self, uid: str) -> None`

## Functions

### `memory_sort_key(memory: MemoryDB) -> tuple[float, str]`

### `next_historical_scan_limit(current: int, *, step: int, max_window: int) -> int`

Grow the adaptive historical scan at least geometrically.

Every expansion round re-reads the whole newest-first prefix from the
start, so a linear step makes one page cost O(rounds x prefix): a fully
suppressed account at window=500 stepped 500, 1000, ... 5000 and read
27,500 documents over 55 queries for a single page. Doubling keeps the
light case identical (the first expansion is still ``current + step``)
and bounds the heavy case to a logarithmic number of rescans.
