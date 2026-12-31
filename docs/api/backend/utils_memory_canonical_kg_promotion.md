# `utils.memory.canonical_kg_promotion`

<small>`utils/memory/canonical_kg_promotion.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/canonical_kg_promotion.py)</small>

KG extraction on long-term promotion + citation pruning on retraction (WS-O O-W2).

## class `CanonicalKgPromotionResult`

Decorators: `dataclass(frozen=True)`

- **`attempted`** = `bool`
- **`success`** = `bool`
- **`skipped_reason`** = `Optional[str]`
- **`node_count`** = `int`
- **`edge_count`** = `int`

### `empty(self) -> bool`

`@property`

## Functions

### `set_canonical_memory_kg_extracted(uid: str, memory_id: str, *, db_client: Any = None) -> bool`

### `set_canonical_memory_kg_extracted_without_touching_updated_at(uid: str, memory_id: str, *, db_client: Any = None) -> bool`

Mark KG extraction complete without changing the product-memory timestamp.

### `extract_kg_for_promoted_memory(uid: str, item: MemoryItem, *, user_name: str = 'User', db_client: Any = None, preserve_item_updated_at: bool = False) -> CanonicalKgPromotionResult`

Extract KG nodes/edges for a newly promoted long_term memory.

## Internal functions

### `_current_memory_is_user_rejected(uid: str, memory_id: str, *, db_client: Any) -> bool`

### `_remove_rejected_kg_projection(uid: str, memory_id: str, *, db_client: Any) -> None`

### `_content_for_kg_extraction(item: MemoryItem) -> str`
