# `database.product_memory_items`

<small>`database/product_memory_items.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/product_memory_items.py)</small>

## class `ProductMemoryItemDecision`

Decorators: `dataclass(frozen=True)`

- **`allowed`** = `bool`
- **`reason`** = `str`
- **`access_reason`** = `str`
- **`lifecycle_reason`** = `Optional[str]`

## class `DefaultProductMemoryReadReport`

Decorators: `dataclass(frozen=True)`

- **`visible_items`** = `List[MemoryItem]`
- **`decisions`** = `Dict[str, ProductMemoryItemDecision]`
- **`lifecycle_audit_metadata`** = `Dict[str, LifecycleAuditMetadata]`

## Functions

### `filter_default_product_memory_items(items: Iterable[MemoryItem], *, policy: MemoryAccessPolicy, now: Optional[datetime] = None) -> DefaultProductMemoryReadReport`

Filter authoritative memory memory items for default product reads.

This helper is intentionally narrow: callers pass already-fetched authoritative
`memory_items`, and the seam returns only default-visible Short-term/Long-term
items. Archive remains excluded by the base product policy and Short-term
freshness/L2/source-tombstone handling is delegated to the deterministic
lifecycle evaluator so later workers can persist the exposed audit metadata.

## Internal functions

### `_empty_memory_items() -> List[MemoryItem]`

### `_empty_decisions() -> Dict[str, 'ProductMemoryItemDecision']`

### `_empty_lifecycle_audit_metadata() -> Dict[str, LifecycleAuditMetadata]`

### `_current_time(now: Optional[datetime]) -> datetime`

### `_decision_from_access(access: AccessDecision) -> ProductMemoryItemDecision`

### `_decision_from_lifecycle(access: AccessDecision, lifecycle: ShortTermLifecycleDecision) -> ProductMemoryItemDecision`
