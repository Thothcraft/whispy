# `utils.memory.canonical_vector_sync`

<small>`utils/memory/canonical_vector_sync.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/canonical_vector_sync.py)</small>

Sync universal canonical memory items to Pinecone using user-scoped provider ids.

## Functions

### `delete_canonical_memory_vector(uid: str, memory_id: str) -> bool`

Delete all provider identities for one user's canonical memory.

### `sync_canonical_memory_vector(item: MemoryItem, *, projection_commit_id: Optional[str] = None, on_hard_failure: Optional[Callable[[], None]] = None, db_client: Any = None) -> bool`

Converge one live canonical item without indexing restricted content.
