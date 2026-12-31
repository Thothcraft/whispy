# `utils.memory.product_memory_read_service`

<small>`utils/memory/product_memory_read_service.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/product_memory_read_service.py)</small>

Canonical product memory read service module (WS-G8a).

Neutral ``product_memory_read_service`` is the source of truth. Legacy ``product_memory_read_service`` remains an importable alias.

**`DEFAULT_PRODUCT_MEMORY_READ_LIMIT`** = `100`

**`MAX_PRODUCT_MEMORY_READ_LIMIT`** = `500`

**`SOURCE_REPLACEMENT_QUERY_PAGE_LIMIT`** = `100`

**`FIRESTORE_IN_QUERY_MAX_VALUES`** = `30`

**`MAX_ORDERED_PRODUCT_MEMORY_SCAN_LIMIT`** = `MAX_PRODUCT_MEMORY_READ_LIMIT + 1`


## Functions

### `fetch_default_product_memory_search(uid: str, query: str, *, db_client: Any, policy: MemoryAccessPolicy, now: Optional[datetime] = None, limit: int = DEFAULT_PRODUCT_MEMORY_READ_LIMIT, offset: int = 0, view: str = 'released', as_of: Optional[datetime] = None) -> Dict[str, Any]`

Return the universal default-memory product view.

The lazy import avoids a module cycle: ``MemoryService`` uses this module's
authoritative canonical-item iterator internally, while this released
product seam delegates the final mixed-origin view back to the universal
repository.

### `fetch_archive_product_memory_search(uid: str, query: str, *, db_client: Any, policy: MemoryAccessPolicy, now: Optional[datetime] = None, limit: int = DEFAULT_PRODUCT_MEMORY_READ_LIMIT, offset: int = 0, view: str = 'history', as_of: Optional[datetime] = None) -> Dict[str, Any]`

Fetch authoritative memory `memory_items` and return explicit archive search results.

Archive search is intentionally separate from default product reads. Callers
must pass a policy with `archive_capability=True`; without it, the underlying
archive query returns no items and this response advertises the denied gate.

### `iter_authoritative_product_memory_items(uid: str, *, db_client: Any, budget: Optional['ListReadBudget'] = None) -> Iterator[MemoryItem]`

Stream validated authoritative memory items for one user.

With a ``budget`` the collection stream runs under the request's per-RPC
timeout and each fetched row is charged (#11831).

### `iter_authoritative_product_memory_items_newest_first(uid: str, *, db_client: Any, limit: int, start_after: Optional[tuple[datetime, str]] = None, budget: Optional['ListReadBudget'] = None) -> Iterator[MemoryItem]`

Read a bounded authoritative page in stable newest-first order.

The explicit ``updated_at DESC, __name__ ASC`` keyset order matches the
registered universal canonical-list index.  This seam is for consumers
that must choose a deterministic bounded cohort; it deliberately does not
imply that the returned page is exhaustive.

### `fetch_authoritative_product_memory_items(uid: str, *, db_client: Any, budget: Optional['ListReadBudget'] = None) -> List[MemoryItem]`

Load and coerce all authoritative memory product memory item docs for one user.

### `fetch_authoritative_product_memory_items_by_ids(uid: str, memory_ids: Iterable[str], *, db_client: Any, budget: Optional[ListReadBudget] = None) -> List[MemoryItem]`

Load a bounded, owner- and document-id-checked canonical subset.

Search providers return candidates, not authority. This seam hydrates only
requested document ids so bounded ledger search does not scan or
materialize an entire user's canonical collection. Missing, malformed,
cross-owner, and payload/document-id-mismatched rows fail closed.

### `fetch_authoritative_product_memory_items_for_source(uid: str, source_id: str, *, db_client: Any, page_size: int = SOURCE_REPLACEMENT_QUERY_PAGE_LIMIT) -> List[MemoryItem]`

Load one complete source cohort through the indexed, cursor-paged boundary.

### `fetch_authoritative_superseded_memory_items_for_targets(uid: str, target_memory_ids: Iterable[str], *, db_client: Any, page_size: int = SOURCE_REPLACEMENT_QUERY_PAGE_LIMIT) -> List[MemoryItem]`

Load superseded aliases of target rows, including the pre-canonical edge.

## Internal functions

### `_fetch_authoritative_memory_query_pages(uid: str, *, query: Any, page_size: int) -> List[MemoryItem]`

### `_memory_item_sort_key(item: MemoryItem) -> tuple[float, str]`

### `_validate_limit(limit: int) -> int`

### `_validate_offset(offset: int) -> int`
