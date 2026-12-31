# `database.memory_vector_repair_pinecone_adapter`

<small>`database/memory_vector_repair_pinecone_adapter.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/memory_vector_repair_pinecone_adapter.py)</small>

Canonical Pinecone adapter for vector repair/purge worker (WS-G7).

**`VECTOR_REPAIR_PINECONE_NAMESPACE`** = `'ns2'`


## class `VectorRepairNotReady(RuntimeError)`

Raised when a repair record lacks authoritative source data needed to rebuild a memory vector.

## Functions

### `make_pinecone_vector_deleter(*, delete_vectors: Callable[..., Any], namespace: str = VECTOR_REPAIR_PINECONE_NAMESPACE) -> Callable[[Dict[str, Any]], Dict[str, Any]]`

Return a worker-compatible deleter for memory vector repair/purge records.

Cleanup is fenced by canonical UID + memory metadata, so a legacy bare-ID
row cannot make one user's repair delete another user's scoped projection.

### `make_pinecone_vector_repairer(*, embed_text: Callable[[str], Iterable[float]], delete_vectors: Callable[..., Any], upsert_vectors: Callable[..., Any], namespace: str = VECTOR_REPAIR_PINECONE_NAMESPACE, now: Optional[datetime] = None) -> Callable[[Dict[str, Any], Any], Dict[str, Any]]`

Return a worker-compatible repairer that upserts an authoritative memory vector.

This seam rebuilds only from live authoritative memory item data plus the
outbox record's required projection fence. It deliberately does not fake
embeddings: callers must inject `embed_text`. If content or freshness/source
fields are missing, it raises `VectorRepairNotReady` before any embed or
upsert side effect so the existing worker retry/dead-letter path records the
not-ready state deterministically.

## Internal functions

### `_coerce_live_authoritative_item(item: Any) -> MemoryItem`

### `_required_item_str(item: MemoryItem, key: str) -> str`

### `_required_str(value: Dict[str, Any], key: str) -> str`

### `_validate_namespace(namespace: str) -> None`

### `_observed_now(value: Optional[datetime]) -> datetime`
