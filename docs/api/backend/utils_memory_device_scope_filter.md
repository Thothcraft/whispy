# `utils.memory.device_scope_filter`

<small>`utils/memory/device_scope_filter.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/device_scope_filter.py)</small>

Device-scope filtering for memory retrieval (provenance only).

## Functions

### `memory_matches_device(item: MemoryItem, client_device_id: str) -> bool`

### `scoped_device_id_required(device_scope: DeviceScope) -> bool`

### `device_scope_validation_error(device_scope: DeviceScope, client_device_id: Optional[str]) -> Optional[str]`

Return a client-facing error message when scoped filtering cannot run.

### `filter_items_by_device_scope(items: List[MemoryItem], *, device_scope: DeviceScope = 'all', client_device_id: Optional[str] = None) -> List[MemoryItem]`
