# `database.vector_db`

<small>`database/vector_db.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/vector_db.py)</small>

**`R`** = `TypeVar('R')`

**`MEMORIES_NAMESPACE`** = `'ns2'`

**`WORKSTREAM_ASSOCIATION_NAMESPACE`** = `'workstream-association-v1'`

**`WORKSTREAM_ASSOCIATION_SCHEMA_VERSION`** = `1`

**`X_POSTS_NAMESPACE`** = `'ns_x'`

**`SCREEN_ACTIVITY_NAMESPACE`** = `'ns3'`

**`ACTION_ITEMS_NAMESPACE`** = `'ns4'`

**`_ACTION_ITEM_QUERY_MAX_CHARS`** = `8000`

**`TRANSCRIPT_CHUNKS_NAMESPACE`** = `'ns_tchunks'`


## class `VectorMetadataDoc(TypedDict)`

Metadata sub-document attached to a Pinecone vector record.

Captures the union of metadata keys written across this module's
namespaces (ns1 conversations, ns2 memories, ns3 screen activity,
ns4 action items, ns_tchunks transcript chunks, ns_x X posts).
Canonical memory vectors (built by ``build_memory_vector_metadata``)
add further projection keys not enumerated here, which is why the
``metadata`` field on ``VectorRecordDoc`` stays ``Dict[str, Any]``.

- **`uid`** = `str`
- **`memory_id`** = `str`
- **`conversation_id`** = `str`
- **`action_item_id`** = `str`
- **`post_id`** = `str`
- **`screenshot_id`** = `str`
- **`chunk_index`** = `int`
- **`created_at`** = `int`
- **`timestamp`** = `int`
- **`category`** = `str`
- **`subject_entity_id`** = `str`
- **`kind`** = `str`
- **`appName`** = `str`

## class `VectorRecordDoc(TypedDict)`

Pinecone upsert payload: ``id`` + ``values`` + ``metadata``.

All three keys are always populated by every upsert site in this module,
so the contract is total=True. ``metadata`` stays ``Dict[str, Any]`` so
canonical memory projection keys (added by ``build_memory_vector_metadata``)
remain representable without enumerating every metadata field.

- **`id`** = `str`
- **`values`** = `List[float]`
- **`metadata`** = `Dict[str, Any]`

## class `VectorMatchDoc(TypedDict)`

Single match returned by a Pinecone ``query`` response.

- **`id`** = `str`
- **`score`** = `float`
- **`values`** = `List[float]`
- **`metadata`** = `Dict[str, Any]`

## class `VectorCandidateQueryResult`

Decorators: `dataclass(frozen=True)`

- **`hits`** = `List[SearchVectorHit]`
- **`rejected_count`** = `int`

## Functions

### `embed_query_once(text: str, *, deadline_monotonic: float) -> List[float]`

Load the optional summary provider only on its isolated request path.

### `upsert_vector2(uid: str, conversation_id: str, vector: List[float], metadata: Dict[str, Any]) -> bool`

`@_account_external_data_write`

### `update_vector_metadata(uid: str, conversation_id: str, metadata: Dict[str, Any]) -> Dict[str, Any]`

`@_account_external_data_write`

### `query_vectors(query: str, uid: str, starts_at: Optional[int] = None, ends_at: Optional[int] = None, k: int = 5, query_vector: Optional[List[float]] = None) -> List[str]`

### `query_vectors_by_metadata(uid: str, vector: List[float], dates_filter: List[datetime], people: List[str], topics: List[str], entities: List[str], dates: List[str], limit: int = 5) -> List[str]`

### `delete_vector(uid: str, conversation_id: str) -> None`

Delete a conversation vector from Pinecone.

Note: Vectors are stored with ID format '{uid}-{conversation_id}'

### `upsert_workstream_association_vector(uid: str, workstream_id: str, *, objective: str, current_state_summary: str, account_generation: int = 0) -> bool`

`@_account_external_data_write`

Write a rebuildable retrieval projection for one open workstream.

### `query_workstream_association_candidates(uid: str, summary: str, *, account_generation: int = 0, limit: int = 5) -> List[str]`

Return derived candidate IDs only; callers must hydrate authority.

### `delete_workstream_association_vector(uid: str, workstream_id: str, *, account_generation: int = 0) -> bool`

### `reset_workstream_association_vectors(uid: str, *, account_generation: int = 0) -> bool`

### `build_legacy_memory_vector_filter(uid: str, subject_entity_id: str | None = None) -> Dict[str, Any]`

Return the legacy ns2 memory-search filter with an explicit memory schema barrier.

Legacy memory vectors in ``ns2`` do not carry ``memory_schema_version``. memory
vectors intentionally do, so every legacy search path must exclude that
field before top-k is selected. This prevents memory Short-term, Long-term,
Archive, stale-revision, or tombstoned candidates from occupying legacy
result slots or being hydrated as legacy memories.

### `upsert_memory_vector(uid: str, memory_id: str, content: str, category: str, subject_entity_id: str | None = None, projection_metadata: Dict[str, Any] | None = None) -> List[float] | None`

`@_account_external_data_write`

Upsert a memory embedding to Pinecone.

### `upsert_memory_vectors_batch(uid: str, items: List[Dict[str, Any]]) -> int`

`@_account_external_data_write`

Upsert many memory embeddings to Pinecone in a single request.

Each item must be a dict with keys: 'memory_id', 'content', 'category'.
Batching cuts latency from N embedding calls + N upserts to one embedding
call + one upsert. Used by POST /v3/memories/batch and the dev batch API.
Returns the number of vectors written (0 if Pinecone is not configured).

### `find_similar_memories(uid: str, content: str, threshold: float = 0.85, limit: int = 5, subject_entity_id: str | None = None, *, timeout_seconds: Optional[float] = None, owner_summary: bool = False) -> List[Dict[str, Any]]`

Find memories similar to the given content.
Returns list of matches with similarity scores.
Used for duplicate detection and semantic search.

### `upsert_canonical_memory_vector(item: MemoryItem, *, projection_commit_id: str | None = None) -> List[float] | None`

`@_account_external_data_write`

Upsert one canonical memory vector using a user-scoped provider id.

### `delete_canonical_memory_vectors(uid: str, memory_id: str | None = None) -> bool`

Delete canonical vectors by authoritative UID metadata, including legacy bare-ID rows.

### `delete_canonical_memory_vectors_by_ids(uid: str, observed: List[tuple]) -> int`

Delete one user's canonical vectors for these observed commits in one call.

Each pair is ``(memory_id, projection_commit_id)``. A replacement upsert
writes a new projection commit on the same provider id, so this filter
does not remove that replacement. A provider failure raises once.

### `query_memory_vector_candidates(uid: str, query: str, *, mode: SearchMode = SearchMode.default, limit: int = 10, ledger_kinds: Optional[List[str]] = None, timeout_seconds: Optional[float] = None, owner_summary: bool = False) -> VectorCandidateQueryResult`

Query ns2 for canonical neutral-metadata memory vector candidates.

### `delete_memory_vector(uid: str, memory_id: str) -> None`

Delete a memory vector from Pinecone.

### `upsert_x_post_vectors_batch(uid: str, items: List[Dict[str, Any]]) -> int`

`@_account_external_data_write`

Upsert X post embeddings in one request. Each item: {'post_id', 'content', 'kind'}.
Returns the number of vectors written (0 if Pinecone is not configured).

### `find_similar_x_posts(uid: str, content: str, limit: int = 10) -> List[Dict[str, Any]]`

Semantic search over the user's X posts. Returns [{post_id, kind, score}].

### `upsert_screen_activity_vectors(uid: str, rows: List[Dict[str, Any]]) -> int`

`@_account_external_data_write`

Batch upsert screenshot embeddings to Pinecone ns3.

### `search_screen_activity_vectors(uid: str, query_vector: List[float], start_date: Optional[int] = None, end_date: Optional[int] = None, app_filter: Optional[str] = None, k: int = 10) -> List[Dict[str, Any]]`

Vector search across screenshot embeddings in ns3.

### `delete_screen_activity_vectors(uid: str, ids: List[str]) -> None`

Delete screen activity vectors by screenshot IDs.

### `upsert_action_item_vector(uid: str, action_item_id: str, description: str) -> List[float] | None`

`@_account_external_data_write`

Index one action item for semantic search.

Every caller runs this *after* the Firestore write has already committed, so an
embedding/Pinecone failure must not propagate: it would turn a successful
create/update into an HTTP 500 (and make clients retry a write that landed).
Degrades to ``None`` — the task is simply absent from semantic search until it
is next indexed, matching ``find_similar_action_items``.

### `upsert_action_item_vectors_batch(uid: str, items: List[Dict[str, Any]]) -> int`

`@_account_external_data_write`

Index a batch of action items. Best-effort, for the same reason as
``upsert_action_item_vector``: returns 0 instead of raising into a caller
whose Firestore writes already succeeded.

### `search_action_items_by_vector(uid: str, query: str, limit: int = 10, min_score: float = 0.3) -> List[str]`

### `find_similar_action_items(uid: str, query: str, threshold: float = 0.6, limit: int = 10) -> List[Dict[str, Any]]`

Find action items semantically similar to the given query text. Used to
feed the conversation extraction prompt with potentially-duplicate open
tasks so the LLM can suppress true duplicates.

Returns matches at or above the threshold. Each result is
`{'action_item_id': str, 'score': float}` ordered by Pinecone relevance.
Pinecone or embedding failures degrade silently to an empty list — the
caller treats "no candidates" as "user has nothing relevant," which is
the same behavior as a brand-new user.

### `delete_action_item_vector(uid: str, action_item_id: str) -> None`

### `delete_action_item_vectors_batch(uid: str, action_item_ids: List[str]) -> None`

### `delete_conversation_vectors_batch(uid: str, conversation_ids: List[str]) -> None`

Delete a user's conversation vectors (ns1) in one batched, chunked call.

Chunked so a single failure can't abandon the rest (and to stay under Pinecone's per-delete id
limit). Used by account deletion to purge all of a user's conversation vectors.

### `delete_memory_vectors_batch(uid: str, memory_ids: List[str]) -> int`

Delete a user's memory vectors (ns2) in batched, chunked calls.

Each chunk is individually wrapped in try/except so a transient failure
on one chunk does not abandon the rest. Returns the number of vectors
successfully deleted (0 if Pinecone is not configured).

### `upsert_transcript_chunk_vectors(uid: str, conversation_id: str, chunks: List[Dict[str, Any]]) -> int`

`@_account_external_data_write`

chunks: [{'text': str, 'created_at': int unix ts, 'chunk_index': int}]

### `search_transcript_chunks(uid: str, query: str, limit: int = 20, starts_at: Optional[int] = None, ends_at: Optional[int] = None, query_vector: Optional[List[float]] = None, *, timeout_seconds: Optional[float] = None) -> List[Dict[str, Any]]`

Semantic search over transcript chunks. Returns chunk references
[{conversation_id, chunk_index, created_at, score}] — hydrate text from
Firestore (utils.conversations.transcript_chunks.hydrate_chunk_texts).

### `delete_transcript_chunk_vectors(uid: str, conversation_id: str) -> None`

`@_account_external_data_write`

Delete all chunk vectors for one conversation (id-prefix listing on serverless).

### `delete_transcript_chunk_vectors_batch(uid: str, conversation_ids: List[str], *, raise_on_failure: bool = False) -> int`

Account-deletion purge: drop all transcript-chunk vectors for the user's conversations.

### `delete_all_user_vector_copies(uid: str) -> None`

Purge every feature and retained migration copy for an account wipe.

## Internal functions

### `_account_external_data_write(func: Callable[..., R]) -> Callable[..., R]`

Linearize provider mutations against explicit/account deletion.

### `_get_data(uid: str, conversation_id: str, vector: List[float]) -> VectorRecordDoc`

### `_created_at_filter(starts_at: Optional[int] = None, ends_at: Optional[int] = None) -> Optional[Dict[str, int]]`

### `_retry_stale_vector_gate_finish(uid: str, token: str, outcome: str) -> None`

Record the gate outcome once more if the context manager's finish failed.

A running gate blocks other provider writes until the six-hour stale bound.
Search cleanup is allowed to fail, but it must not leave that row running.

### `_prepare_action_item_query(query: str) -> Optional[str]`

Strip, reject empty, and clip untrusted action-item query text.
