# `models.memory_search_gateway`

<small>`models/memory_search_gateway.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/memory_search_gateway.py)</small>

## class `SearchMode(str, Enum)`

- **`default`** = `'default'`
- **`archive_explicit`** = `'archive_explicit'`

## class `SearchDecision(str, Enum)`

- **`allowed`** = `'allowed'`
- **`missing_authoritative_item`** = `'missing_authoritative_item'`
- **`stale_projection`** = `'stale_projection'`
- **`stale_vector`** = `'stale_vector'`
- **`access_denied`** = `'access_denied'`

## class `VectorRepairPurgeReason(str, Enum)`

- **`missing_authoritative_item`** = `'missing_authoritative_item'`
- **`stale_projection_commit`** = `'stale_projection_commit'`
- **`missing_vector_freshness_metadata`** = `'missing_vector_freshness_metadata'`
- **`stale_account_generation`** = `'stale_account_generation'`
- **`cross_user_vector_metadata`** = `'cross_user_vector_metadata'`
- **`stale_item_revision`** = `'stale_item_revision'`
- **`stale_source_commit`** = `'stale_source_commit'`
- **`stale_content_hash`** = `'stale_content_hash'`
- **`stale_vector_updated_at`** = `'stale_vector_updated_at'`

## class `SearchVectorHit(BaseModel)`

- **`vector_id`** = `Optional[str]`
- **`memory_id`** = `str`
- **`score`** = `float`
- **`projection_commit_id`** = `str`
- **`vector_updated_at`** = `datetime`
- **`uid`** = `Optional[str]`
- **`account_generation`** = `Optional[int]`
- **`item_revision`** = `Optional[int]`
- **`source_commit_id`** = `Optional[str]`
- **`content_hash`** = `Optional[str]`

## class `HydratedSearchResult(BaseModel)`

- **`item`** = `MemoryItem`
- **`score`** = `float`
- **`projection_commit_id`** = `str`

## class `SearchGatewayResult(BaseModel)`

- **`results`** = `List[HydratedSearchResult]`
- **`decisions`** = `Dict[str, SearchDecision]`
- **`repair_purge_candidates`** = `List[Dict[str, Any]]`

## Functions

### `hydrate_and_filter_vector_hits(*, hits: List[SearchVectorHit], authoritative_items: Dict[str, MemoryItem], policy: MemoryAccessPolicy, mode: SearchMode, required_projection_commit_id: str, required_account_generation: int, now: Optional[datetime] = None) -> SearchGatewayResult`

Fail-closed vector gateway.

Vector hits are never returned directly. Every hit must hydrate against the
authoritative memory item and pass projection freshness + access checks.
Hydration rejects that prove a stale vector ID are returned as repair/purge
candidates for a fake-injectable worker/outbox seam; access-policy rejects
are not purge candidates.

## Internal functions

### `_repair_purge_candidate(*, hit: SearchVectorHit, reason: VectorRepairPurgeReason, required_projection_commit_id: str, required_account_generation: int, authoritative_item: Optional[MemoryItem]) -> Dict[str, Any]`
