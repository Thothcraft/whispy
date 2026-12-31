# `utils.memory.memory_read_api`

<small>`utils/memory/memory_read_api.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/memory_read_api.py)</small>

Canonical memory read api module (WS-G8a).

Neutral ``memory_read_api`` is the source of truth. Legacy ``memory_read_api`` remains an importable alias.

## Functions

### `query_working_memory(query: str, records: Iterable[WorkingObservation | Dict[str, Any]]) -> List[Dict[str, Any]]`

### `query_default_product_memory_items(query: str, records: Iterable[MemoryItem | Dict[str, Any]], *, policy: MemoryAccessPolicy, now: Optional[datetime] = None, view: str = 'released') -> List[Dict[str, Any]]`

Search memory product memory items for default-visible product output.

Callers pass authoritative `memory_items`; this seam applies the product default
memory filter before query matching, so stale Short-term and Archive records are
never default-visible even when their content matches.

### `query_archive_product_memory_items(query: str, records: Iterable[MemoryItem | Dict[str, Any]], *, policy: MemoryAccessPolicy, now: Optional[datetime] = None, view: str = 'history') -> List[Dict[str, Any]]`

Search Archive product memory only for explicit archive-capable callers.

### `query_l1_archive(query: str, records: Iterable[WorkingObservationArchiveItem | Dict[str, Any]], *, include_sensitive: bool = False) -> List[Dict[str, Any]]`

### `query_durable_memory(query: str, records: Iterable[Dict[str, Any]], *, include_superseded: bool = False) -> List[Dict[str, Any]]`

### `query_memory_context(query: str, *, working_records: Iterable[WorkingObservation | Dict[str, Any]], durable_records: Iterable[Dict[str, Any]], l1_archive_records: Iterable[WorkingObservationArchiveItem | Dict[str, Any]] = (), include_superseded: bool = False, include_l1_archive: bool = False) -> List[Dict[str, Any]]`

## Internal functions

### `_tokens(query: str) -> set[str]`

### `_matches(query: str, content: str) -> bool`

### `_risk_flags(raw: Any) -> List[str]`

### `_agent_use_for_working(status: str, risk_flags: List[str]) -> str`

### `_agent_use_for_durable(status: str, risk_flags: List[str]) -> str`

### `_coerce_archive_item(record: WorkingObservationArchiveItem | Dict[str, Any]) -> WorkingObservationArchiveItem`

### `_coerce_product_memory_item(record: MemoryItem | Dict[str, Any]) -> MemoryItem`

### `_tier_value(item: MemoryItem) -> str`

### `_product_memory_result(item: MemoryItem, *, agent_use: str, access_reason: str, now: Optional[datetime] = None) -> Dict[str, Any]`
