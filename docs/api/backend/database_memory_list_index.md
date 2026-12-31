# `database.memory_list_index`

<small>`database/memory_list_index.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/memory_list_index.py)</small>

Pure metadata window state and ordering for the legacy memory list.

## class `MemoryListIndexState`

Dual metadata prefixes owned by one synchronous read operation.

Retain snapshots (including Firestore's implicit name tiebreaker) so outer
compatibility/category expansions seek beyond prior work. Never share this
state across requests, users, clients, or retries; it contains no content.

### `__init__(self, uid: str) -> None`

## Functions

### `memory_passes_list_visibility(memory: Dict[str, Any], *, include_invalidated: bool) -> bool`

Return whether a historical memory row should appear in list/read results.

Product rule: exclude user-rejected rows (``user_review is False``) and, unless
``include_invalidated``, exclude superseded/retracted rows (``invalid_at`` set).

This cannot be expressed as a Firestore ``where`` without changing results for
legacy documents: inequality / ``not-in`` / ``!=`` exclude docs missing the
field, while ``== None`` only matches an explicit null — not a missing field.
Missing ``user_review`` and missing ``invalid_at`` both mean "still visible"
(see #4498). Closest safe query: omit those predicates and filter here.

### `merge_memory_list_index_docs(candidate_docs: List[Any], *, include_invalidated: bool, typed_doc: Callable[[Any], Dict[str, Any]]) -> List[Dict[str, Any]]`

## Internal functions

### `_memory_list_sort_key(memory: Dict[str, Any]) -> tuple[float, str]`
