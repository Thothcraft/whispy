# `utils.mcp_server.handlers.memories`

<small>`utils/mcp_server/handlers/memories.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/mcp_server/handlers/memories.py)</small>

Memory tool handlers for the hosted MCP server.

**`_MEMORY_KEYSET_SORTS`** = `frozenset({'scoring_desc', 'updated_desc'})`

**`_MEMORY_KEYSET_MAX_ROUNDS`** = `4`


## Functions

### `get_memories(uid: str, arguments: Dict[str, Any], auth_context: Optional[ProductAuthorizationContext] = None) -> Dict[str, Any]`

### `read_filtered_mcp_memories(uid: str, *, filters: dict, db_client: Any, budget: Optional[ListReadBudget] = None, max_candidates: int = 5000) -> Tuple[List[Dict[str, Any]], int]`

### `memories_page_core(uid: str, *, limit: int, offset: int = 0, cursor_token: Optional[str] = None, reviewed: Optional[bool] = None, manually_added: Optional[bool] = None, include_activity: bool = False, include_sensitive: bool = True, updated_after: Any = None, sort: str = 'created_desc', categories: Optional[List[str]] = None, max_scan: int = MCP_MEMORY_LIST_MAX_SCAN, cursor_kind: str, budget: Optional[ListReadBudget] = None) -> Dict[str, Any]`

Authorize upstream, then read complete candidates or a resumable keyset.

Unfiltered global sorts retain an explicitly bounded source window. Native
updated/scoring keysets keep their independent signed stream positions.
max_scan bounds each materialized source window; REST may share a stricter
request budget across candidate reads, lineage checks and suppression.

### `create_memory(uid: str, arguments: Dict[str, Any], auth_context: Optional[ProductAuthorizationContext] = None) -> Dict[str, Any]`

### `create_memories(uid: str, arguments: Dict[str, Any], auth_context: Optional[ProductAuthorizationContext] = None) -> Dict[str, Any]`

Create 1..25 memories in one call with per-item results.

Every VALID item — including duplicates and items that later fail to
store — is charged once against the ``memories:create`` bucket, so a
batch of 25 cannot bypass the singular write limit; malformed items are
rejected before their charge. The write bucket is charged
inside this handler (the tool spec carries no transport-level
``rate_bucket``), preserving the fail-closed 429/503 limiter errors as
per-item failures rather than aborting the whole batch. Within-batch
exact ``(content, category)`` duplicates answer ``duplicate`` pointing at
the first created id — dedupe is batch-local only; it never assumes a
cross-request/cross-user cache.

### `delete_memory(uid: str, arguments: Dict[str, Any], auth_context: Optional[ProductAuthorizationContext] = None) -> Dict[str, Any]`

### `edit_memory(uid: str, arguments: Dict[str, Any], auth_context: Optional[ProductAuthorizationContext] = None) -> Dict[str, Any]`

### `search_memories(uid: str, arguments: Dict[str, Any], auth_context: Optional[ProductAuthorizationContext] = None) -> Dict[str, Any]`

### `search_memories_core(uid: str, query: str, *, limit: int) -> Dict[str, Any]`

Shared authorized-by-caller search; eligibility remains in MemoryService.

## Internal functions

### `_log_grant_denial(tool: str, grant: Any) -> None`

Log a memory-grant denial's observability reason server-side.

The model-visible error stays generic; the structured ``reason`` (missing
grant, disabled key, rollout state) is what ops needs to tell "user has no
memories" apart from "credential is not authorized". Only the reason field
is logged — the rest of the observability payload can carry internal doc
ids and must stay out of logs.

### `_read_memories_keyset_page(uid: str, *, limit: int, uml_cursor: Optional[str], reviewed: Optional[bool], manually_added: Optional[bool], include_activity: bool, include_sensitive: bool, updated_after: Any, sort: str, categories: Optional[List[str]], budget: Optional[ListReadBudget] = None) -> tuple[Dict[str, Any], Optional[str]]`

Page the mixed memory view through ``MemoryService.read_page``.

Eligible only for the sorts that match the view's natural order
(``scoring_desc`` preserves it; ``updated_desc`` equals it); global
reorders like ``created_desc`` still need the bounded full-scan path.
Each round requests only what the page still needs so no filtered row is
ever collected past the emitted limit — the inner cursor always sits
after every row it scanned, so collected rows must all be emitted.
Returns ``(result, resume_uml_cursor)``.

### `_require_memory_write_grant(tool: str, auth_context: Optional[ProductAuthorizationContext]) -> None`

Authorize the credential's external default-memory write grant.

### `_resolve_memory_category(raw_category: Any, content: str) -> MemoryCategory`

### `_create_one_memory(uid: str, memory: Memory, *, operation: str, upsert_vector: bool = False) -> MemoryDB`

Create one memory through the same external write path as ``create_memory``.

### `_charge_memories_create(uid: str, auth_context: Optional[ProductAuthorizationContext]) -> None`

Charge one item against the shared ``memories:create`` write bucket.

Mirrors the transport's per-call write charge: OAuth/API-key grants are
limited per credential via the product context, with a per-UID fallback —
and the same fail-closed limiter errors (429/503) as a singular write.

### `_batch_item_error(exc: HTTPException) -> Dict[str, str]`

Map a limiter/write HTTPException to a per-item error object.
