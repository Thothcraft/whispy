# `utils.memory.canonical_lineage`

<small>`utils/memory/canonical_lineage.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/canonical_lineage.py)</small>

Canonical memory lineage resolution shared by default read surfaces.

## Functions

### `canonical_lineage_root(item: MemoryItem, *, items_by_id: Dict[str, MemoryItem]) -> str`

Resolve an item to its canonical target without trusting alias cycles.

### `canonical_lineage_survivor_sort_key(item: MemoryItem, *, lineage_root: str) -> tuple[int, int, float, str]`

Prefer the Long-term canonical survivor, then the newest stable row.

### `collapse_canonical_lineages(items: Iterable[MemoryItem], *, lineage_context: Optional[Iterable[MemoryItem]] = None, survivor_context: Optional[Iterable[MemoryItem]] = None) -> List[MemoryItem]`

Return at most one item per lineage while preserving first-match order.

``lineage_context`` may contain authoritative items that are not themselves
visible. They are used only to traverse alias chains. ``survivor_context``
contains eligible rows that may be returned even when they did not themselves
match a query. Keeping these roles separate lets traversal cross a restricted
intermediate without ever selecting that restricted row.
