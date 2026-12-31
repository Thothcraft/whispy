# `utils.memory.vector_search_service`

<small>`utils/memory/vector_search_service.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/vector_search_service.py)</small>

**`DEFAULT_MEMORY_VECTOR_SEARCH_LIMIT`** = `10`

**`MAX_MEMORY_VECTOR_SEARCH_LIMIT`** = `100`

**`DEFAULT_MEMORY_VECTOR_OVERFETCH_FACTOR`** = `3`

**`DEFAULT_MEMORY_VECTOR_MAX_CANDIDATES`** = `50`

**`MAX_MEMORY_VECTOR_OVERFETCH_FACTOR`** = `10`

**`DEFAULT_MEMORY_VECTOR_MAX_QUERIES`** = `3`

**`MAX_MEMORY_VECTOR_MAX_QUERIES`** = `10`

**`MAX_STALE_INDEX_DELETES_PER_REQUEST`** = `50`

**`DEFAULT_VECTOR_SEARCH_LIMIT`** = `DEFAULT_MEMORY_VECTOR_SEARCH_LIMIT`

**`MAX_VECTOR_SEARCH_LIMIT`** = `MAX_MEMORY_VECTOR_SEARCH_LIMIT`


## Functions

### `fetch_default_vector_memory_search(uid: str, query: str, *, db_client: Any, policy: MemoryAccessPolicy, vector_query: Optional[Callable[..., Any]] = None, repair_purge_callback: Optional[Callable[[List[Dict[str, Any]]], Any]] = None, repair_purge_outbox_writer: Optional[Callable[[List[Dict[str, Any]]], Any]] = None, stale_index_deleter: Optional[Callable[[str, List[str]], Any]] = None, telemetry_emitter: Optional[Callable[[Dict[str, Any]], Any]] = None, telemetry_config: Optional[VectorSearchTelemetryConfig] = None, limit: int = DEFAULT_MEMORY_VECTOR_SEARCH_LIMIT, overfetch_factor: int = DEFAULT_MEMORY_VECTOR_OVERFETCH_FACTOR, max_candidates: int = DEFAULT_MEMORY_VECTOR_MAX_CANDIDATES, max_vector_queries: int = DEFAULT_MEMORY_VECTOR_MAX_QUERIES, max_candidate_hydration_reads: Optional[int] = None, timeout_seconds: Optional[float] = None, clock: Optional[Callable[[], float]] = None, required_projection_commit_id: str, required_account_generation: int, now: Optional[datetime] = None) -> Dict[str, Any]`

Hydrate memory vector candidates through authoritative `memory_items` before returning results.

Vector DB is only a candidate source. This service asks for a bounded overfetch
window, hydrates candidates by ID from `users/{uid}/memory_items`, and refills
by increasing the vector candidate request up to a hard `max_candidates` cap
when early candidates are removed by freshness/access checks. Archive search
remains a separate explicit capability path.

## Internal functions

### `_emit_vector_search_telemetry(*, response: Dict[str, Any], telemetry_emitter: Optional[Callable[[Dict[str, Any]], Any]], telemetry_config: Optional[VectorSearchTelemetryConfig]) -> Dict[str, Any]`

### `_validate_limit(limit: int) -> int`

### `_validate_overfetch_factor(overfetch_factor: Any) -> int`

### `_validate_max_candidates(*, max_candidates: Any, bounded_limit: int) -> int`

### `_validate_max_vector_queries(max_vector_queries: Any) -> int`

### `_validate_max_candidate_hydration_reads(*, max_candidate_hydration_reads: Any, candidate_budget: int) -> int`

### `_validate_timeout_seconds(timeout_seconds: Any) -> Optional[float]`

### `_validate_freshness_fence(*, required_projection_commit_id: Any, required_account_generation: Any) -> None`

### `_hydrate_vector_candidate_items_by_id(*, uid: str, db_client: Any, hits: List[SearchVectorHit], hydrated_items: Dict[str, MemoryItem], missing_authoritative_memory_ids: Set[str], stale_index_memory_ids: List[Tuple[str, str]], max_candidate_hydration_reads: int, candidate_hydration_read_count: int, deadline: Optional[float], clock: Callable[[], float]) -> Dict[str, Any]`

### `_note_stale_index_memory_id(stale_index_memory_ids: List[Tuple[str, str]], memory_id: str, projection_commit_id: str) -> None`

### `_delete_stale_canonical_memory_vectors(uid: str, observed: List[Tuple[str, str]]) -> int`

Delete stale rows with one commit-fenced metadata filter call.

The filter matches the projection commit observed on the hit. A later
reactivation upserts a new commit on the same provider id and is left in
place. The provider helper holds the destructive-operation gate across
the delete, and returns zero when a legal hold or another gate owner
blocks it.

### `_delete_stale_vector_index_ids(*, uid: str, memory_ids: List[Tuple[str, str]], deleter: Optional[Callable[[str, List[str]], Any]]) -> int`

Delete a bounded batch of stale memory vectors after hydration.

Missing and tombstoned authoritative rows stay out of results, but the
vector id would otherwise be hydrated on every later query. The repair
outbox is a separate, flag-gated write; this delete is what stops the
repeat Firestore lookup. Failures stay off the search result.

### `_filter_read_candidate_hits(*, hits: List[SearchVectorHit], hydrated_items: Dict[str, MemoryItem], missing_authoritative_memory_ids: Set[str]) -> List[SearchVectorHit]`

### `_is_deadline_exhausted(*, deadline: Optional[float], clock: Callable[[], float]) -> bool`

### `_search_status(*, timeout_exhausted: bool, hydration_read_budget_exhausted: bool, vector_query_budget_exhausted: bool, candidate_budget_exhausted: bool) -> str`

### `_count_decisions(decisions: Dict[str, SearchDecision], decision: SearchDecision) -> int`
