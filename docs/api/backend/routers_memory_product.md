# `routers.memory_product`

<small>`routers/memory_product.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/memory_product.py)</small>

Canonical product memory router (WS-G9).

Neutral ``memory_product`` is the source of truth. Legacy ``memory_product``
remains an importable alias. Registers ``/memory/*`` product paths.

## Functions

### `search_product_memory(query: str = Query(''), limit: int = Query(100), offset: int = Query(0), view: Optional[str] = Query(None), as_of: Optional[datetime] = Query(None), uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/memory/search', tags=['memories', 'memory'], response_model=ProductMemorySearchResponse)`

Search default-visible memory product memory for the authenticated user.

This product endpoint constructs the default Omi-chat access policy explicitly
and delegates Firestore reads/filtering to the memory product read service. It
never enables Archive capability; beta useful-now reads admit current, fading,
and unknown records while an explicit history view retrieves dated non-Archive
records under the same grant.

### `search_vector_memory(query: str = Query(...), limit: int = Query(10), uid: str = Depends(auth.get_current_user_uid), vector_query = None)`

`@router.get('/memory/vector/search', tags=['memories', 'memory'], response_model=VectorMemorySearchResponse)`

Search default-visible memory memory through hydrated vector candidates.

The route fails closed unless the persisted server-owned default-read rollout
state enables `omi_chat` memory reads and default memory. Vector hits are only
candidates: the service hydrates authoritative `users/{uid}/memory_items`
before returning default-visible Short-term/Long-term results. Archive is
never available through this default vector route.

### `search_archive_memory(query: str = Query(''), limit: int = Query(100), offset: int = Query(0), include_archive: bool = Query(False), uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/memory/archive/search', tags=['memories', 'memory'], response_model=ArchiveProductMemorySearchResponse)`

Search explicit memory Archive memory for archive-capable product callers only.

This route is intentionally separate from `/memory/search` and requires
both an explicit caller opt-in flag and a persisted server-owned Archive
capability before it constructs a policy with Archive access. The default
search route remains Archive-free.

## Internal functions

### `_sanitize_search_error(exc: ValueError, context: str) -> HTTPException`

### `_current_time() -> datetime`

### `_default_omi_chat_policy() -> MemoryAccessPolicy`

### `_archive_omi_chat_policy() -> MemoryAccessPolicy`

### `_validate_search_pagination(limit: int, offset: int) -> None`

### `_validate_vector_limit(limit: int) -> None`

### `_policy_payload(policy: MemoryAccessPolicy) -> dict`

### `_write_vector_repair_purge_outbox_records(records: list[dict]) -> list[dict]`

### `_global_read_gate_observability(gate) -> dict`

### `_require_product_authorization(context: ProductAuthorizationContext)`
