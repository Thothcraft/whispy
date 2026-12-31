# `utils.memory.memory_service`

<small>`utils/memory/memory_service.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/memory_service.py)</small>

Memory routing seam — surfaces route reads/writes/search through MemoryService (WS-L).

**`MAX_LEDGER_HISTORY_PROVIDER_WINDOW`** = `500`

**`MAX_LEDGER_REVERT_CHAIN_LENGTH`** = `64`

**`_LEDGER_QUERY_TOKEN_RE`** = `re.compile("[a-z0-9][a-z0-9']{1,63}")`

**`MEMORY_LIST_SCAN_ROW_BUDGET`** = `4000`

**`MEMORY_LIST_SCAN_DEADLINE_SECONDS`** = `6.0`

**`MEMORY_LIST_SCAN_BUDGET_DETAIL`** = `'Memory scan budget exceeded'`

**`MEMORY_LIST_SCAN_CHUNK_SIZE`** = `50`


## class `DeviceScopeNotSupportedError(ValueError)`

device_scope filtering is only supported on the canonical memory backend.

## class `ExternalMemoryWriteContext`

Released compatibility context for universal external memory mutations.

Decorators: `dataclass(frozen=True)`

- **`memory_system`** = `MemorySystem`
- **`legacy_write_allowed`** = `bool`
- **`legacy_write_status_code`** = `int`
- **`legacy_write_detail`** = `Any`

## class `UniversalMemoryListPage`

A mixed page; budget-truncated pages have no cursor because consumed
scan positions cannot all be proven.

Decorators: `dataclass(frozen=True)`

- **`memories`** = `List[MemoryDB]`
- **`next_cursor`** = `Optional[str]`
- **`truncated`** = `bool`

## class `MemorySearchMatch`

Decorators: `dataclass(frozen=True)`

- **`memory`** = `MemoryDB`
- **`score`** = `float`

## class `LedgerHistoryPage`

Bounded canonical ledger history with an honest provider-window signal.

Decorators: `dataclass(frozen=True)`

- **`memories`** = `Tuple[MemoryDB, ...]`
- **`truncated`** = `bool`
- **`scanned_count`** = `int`
- **`next_start_after`** = `Optional[Tuple[datetime, str]]`

## class `LedgerHistorySearchPage`

Historical query results plus whether the canonical provider window ended.

Decorators: `dataclass(frozen=True)`

- **`matches`** = `Tuple[MemorySearchMatch, ...]`
- **`truncated`** = `bool`
- **`scanned_count`** = `int`
- **`next_offset`** = `Optional[int]`

## class `LedgerRevertIdentity`

Canonical fact identity that every row in a revert chain must share.

Decorators: `dataclass(frozen=True)`

- **`kind`** = `MemoryKind`
- **`slot`** = `Optional[str]`
- **`subject_scope`** = `Optional[MemorySubjectScope]`
- **`subject_entity_id`** = `Optional[str]`

## class `LegacyMemoryBackend`

### `read(self, uid: str, *, limit: int = 100, offset: int = 0, device_scope_request: Optional[DeviceScopeRequest] = None, include_pending_processing: bool = False, include_archive: bool = False, now: Optional[datetime] = None) -> List[MemoryDB]`

### `search(self, uid: str, query: str, *, limit: int = 5, device_scope_request: Optional[DeviceScopeRequest] = None) -> List[MemorySearchMatch]`

### `write(self, uid: str, data: Dict[str, Any]) -> str`

### `review(self, uid: str, memory_id: str, value: bool) -> None`

### `update_product_fields(self, uid: str, memory_id: str, *, tags: Optional[List[str]] = None, category: Optional[str] = None, is_baseline: Optional[bool] = None, is_read: Optional[bool] = None, is_dismissed: Optional[bool] = None) -> MemoryDB`

### `write_batch(self, uid: str, items: List[Dict[str, Any]]) -> List[str]`

### `update_content(self, uid: str, memory_id: str, content: str) -> MemoryDB`

### `update_visibility(self, uid: str, memory_id: str, visibility: str) -> None`

### `delete(self, uid: str, memory_id: str) -> None`

### `delete_all(self, uid: str) -> None`

### `delete_default(self, uid: str) -> None`

## class `CanonicalMemoryBackend`

### `__init__(self, *, db_client: Any = None)`

### `read(self, uid: str, *, limit: int = 100, offset: int = 0, device_scope_request: Optional[DeviceScopeRequest] = None, include_pending_processing: bool = False, include_archive: bool = False, now: Optional[datetime] = None, budget: Optional[ListReadBudget] = None, view: str = 'released', as_of: Optional[datetime] = None) -> List[MemoryDB]`

### `read_authoritative(self, uid: str, *, limit: int = 100, offset: int = 0, device_scope_request: Optional[DeviceScopeRequest] = None, include_pending_processing: bool = False, include_archive: bool = False, now: Optional[datetime] = None, budget: Optional[ListReadBudget] = None, view: str = 'released', as_of: Optional[datetime] = None) -> List[MemoryDB]`

Full-collection canonical read kept for the released search seam.

List reads use :meth:`read`. Chat and product search still call this
so a text query is not silently cut to a keyset prefix.

### `search(self, uid: str, query: str, *, limit: int = 5, device_scope_request: Optional[DeviceScopeRequest] = None, item_filter: Optional[Callable[[MemoryItem], bool]] = None, ledger_kinds: Optional[Collection[str]] = None, view: str = 'released', as_of: Optional[datetime] = None, vector_only: bool = False, budget: Optional[ListReadBudget] = None, owner_summary: bool = False) -> List[MemorySearchMatch]`

### `write(self, uid: str, data: Dict[str, Any]) -> str`

### `review(self, uid: str, memory_id: str, value: bool) -> None`

### `update_product_fields(self, uid: str, memory_id: str, *, tags: Optional[List[str]] = None, category: Optional[str] = None, is_baseline: Optional[bool] = None, is_read: Optional[bool] = None, is_dismissed: Optional[bool] = None) -> MemoryDB`

### `write_batch(self, uid: str, items: List[Dict[str, Any]]) -> List[str]`

### `update_content(self, uid: str, memory_id: str, content: str) -> MemoryDB`

### `update_visibility(self, uid: str, memory_id: str, visibility: str) -> None`

### `delete(self, uid: str, memory_id: str) -> List[str]`

### `delete_batch(self, uid: str, memory_ids: List[str]) -> List[str]`

Atomically tombstone a bounded set of canonical identities.

### `delete_all(self, uid: str) -> None`

### `delete_default(self, uid: str) -> None`

**Internal methods**

### `_read_keyset_window(self, uid: str, *, limit: int, offset: int, device_scope_request: Optional[DeviceScopeRequest], include_pending_processing: bool, include_archive: bool, now: Optional[datetime], budget: Optional[ListReadBudget], as_of: Optional[datetime]) -> List[MemoryDB]`

Fill one offset window from bounded canonical keyset pages.

Stops when the window is full, the collection is exhausted, the request
budget dies, or the raw-row cap is hit. A short stop marks the request
budget truncated so the route can set ``X-Omi-List-Truncated``.

## class `MemoryLocator`

Origin-qualified physical location for a released public memory id.

Decorators: `dataclass(frozen=True)`

- **`uid`** = `str`
- **`origin`** = `str`
- **`physical_id`** = `str`

## class `HistoricalMemoryRecord`

Read-only adaptation of one ``users/{uid}/memories`` document.

Decorators: `dataclass(frozen=True)`

- **`memory`** = `MemoryDB`
- **`locator`** = `MemoryLocator`
- **`lifecycle`** = `str`
- **`hydrated`** = `bool`

## class `HistoricalMemoryAdapter`

Bounded, protected, read-only reader for historical memory documents.

This class deliberately has no create/update/delete methods.  Physical
deletion is exposed only through ``cleanup`` and is called after a
canonical mutation has committed.

- **`MAX_PAGE_SIZE`** = `500`
- **`MAX_COMPATIBILITY_WINDOW`** = `5000`

### `__init__(self, *, db_client: Any = None)`

### `matches_device(record: HistoricalMemoryRecord, request: Optional[DeviceScopeRequest]) -> bool`

`@staticmethod`

### `hydrate_records(self, uid: str, records: List[HistoricalMemoryRecord], *, budget: Optional[ListReadBudget] = None) -> List[HistoricalMemoryRecord]`

### `read(self, uid: str, *, limit: int = 100, offset: int = 0, device_scope_request: Optional[DeviceScopeRequest] = None, hydrate: bool = True, budget: Optional[ListReadBudget] = None, index_state: Optional[memories_db.MemoryListIndexState] = None) -> List[HistoricalMemoryRecord]`

### `read_scan_page(self, uid: str, *, limit: int = 100, scan_offset: int = 0, device_scope_request: Optional[DeviceScopeRequest] = None) -> NoReturn`

Retired offset scan — cursor paging must use dual keyset streams.

Kept only so accidental callers fail loudly instead of silently
reintroducing the 5000/source-window offset race.

### `adapt_scan_payloads(self, uid: str, payloads: List[Dict[str, Any]], cursors: List[Tuple[datetime, str]], *, device_scope_request: Optional[DeviceScopeRequest], drop_updated_at_present: bool = False, include_locked_content: bool = False) -> List[Tuple[Optional[HistoricalMemoryRecord], Tuple[datetime, str]]]`

### `read_index_window_scan_page(self, uid: str, *, kind: str, limit: int, cursor: str, budget: Optional[ListReadBudget], device_scope_request: Optional[DeviceScopeRequest]) -> Tuple[List[Tuple[Optional[HistoricalMemoryRecord], Tuple[datetime, str]]], bool]`

### `read_updated_scan_page(self, uid: str, *, limit: int = 100, start_after: Optional[Tuple[datetime, str]] = None, device_scope_request: Optional[DeviceScopeRequest] = None, include_locked_content: bool = False, budget: Optional[ListReadBudget] = None) -> Tuple[List[Tuple[Optional[HistoricalMemoryRecord], Tuple[datetime, str]]], bool]`

Bounded updated_at-present historical keyset page.

### `read_created_scan_page(self, uid: str, *, limit: int = 100, start_after: Optional[Tuple[datetime, str]] = None, device_scope_request: Optional[DeviceScopeRequest] = None, include_locked_content: bool = False, budget: Optional[ListReadBudget] = None) -> Tuple[List[Tuple[Optional[HistoricalMemoryRecord], Tuple[datetime, str]]], bool]`

Bounded created_at historical keyset page with updated_at-present filtered out.

### `get(self, uid: str, memory_id: str) -> Optional[HistoricalMemoryRecord]`

### `search(self, uid: str, query: str, *, limit: int = 5, device_scope_request: Optional[DeviceScopeRequest] = None, budget: Optional[ListReadBudget] = None, owner_summary: bool = False) -> List[MemorySearchMatch]`

### `cleanup(uid: str, memory_id: str, *, delete_vector: bool = True, db_client: Any = None, required: bool = False) -> None`

`@staticmethod`

Physically clean one historical row after canonical authority commits.

Explicit privacy deletion sets ``required``. It deletes the rebuildable
vector first so a later Firestore failure leaves the content row (and
therefore its retry identity) intact. Suppression/tombstones prevent
resurrection while the caller retries the failed request.

### `iter_all_live(self, uid: str, *, page_size: int = 500, device_scope_request: Optional[DeviceScopeRequest] = None, include_locked_content: bool = True) -> Iterator[HistoricalMemoryRecord]`

Stream every historical live row through stable dual-keyset scans.

### `all_live(self, uid: str, *, page_size: int = 500) -> List[HistoricalMemoryRecord]`

Enumerate historical live rows in bounded pages for explicit export only.

### `ids(uid: str, *, limit: Optional[int] = None, offset: int = 0, db_client: Any = None) -> List[str]`

`@staticmethod`

Return physical IDs without decrypting historical content.

Ordinary reads never call this seam. Explicit privacy operations may
request the complete ID inventory so delete-all/account deletion cannot
silently stop at an arbitrary compatibility cap.

### `cleanup_all(cls, uid: str, *, db_client: Any = None, required: bool = False) -> None`

`@classmethod`

Physically clean all historical rows after a canonical delete-all.

**Internal methods**

### `_firestore_kwargs(self) -> Dict[str, Any]`

### `_timestamp(memory: MemoryDB) -> datetime`

`@staticmethod`

### `_historical_memory(raw: MemoryPayload, *, include_locked_content: bool = False, uid: Optional[str] = None) -> MemoryDB`

`@staticmethod`

### `_adapt(cls, uid: str, raw: MemoryPayload, *, include_locked_content: bool = False) -> Optional[HistoricalMemoryRecord]`

`@classmethod`

### `_stub_from_index(self, uid: str, raw: Dict[str, Any]) -> Optional[HistoricalMemoryRecord]`

## class `_ScanRowBudget` *(internal)*

Bounds the rows and the seconds one ``read_page`` call may skip without emitting.

With a request ``parent`` (:class:`ListReadBudget`, #11831) every charged
row also charges the request budget and the walk sub-deadline never extends
past the request deadline. Sub-budget exhaustion still raises 503
``MEMORY_LIST_SCAN_BUDGET_DETAIL``. ``read_page`` catches that and returns
the prefix already walked with ``truncated=True`` — it does not fall
through to a full-collection read. Parent exhaustion raises
``ListReadBudgetExhausted``, which maps to the same truncated prefix.

### `__init__(self, limit: Optional[int] = None, *, deadline_seconds: Optional[float] = None, clock: Callable[[], float] = time.monotonic, parent: Optional[ListReadBudget] = None) -> None`

### `check(self, stream: MemoryBackingStoreStream = 'historical') -> None`

### `charge(self, stream: MemoryBackingStoreStream = 'historical') -> None`

## class `_HistoricalRawStream` *(internal)*

Peekable keyset stream over one historical Firestore order field.

### `__init__(self, *, service: 'MemoryService', uid: str, kind: str, scan: Optional[StreamKeyset], exhausted: bool, device_scope_request: Optional[DeviceScopeRequest], page_limit: int, budget: Optional[_ScanRowBudget] = None, rpc_budget: Optional[ListReadBudget] = None) -> None`

### `peek(self) -> Optional[MemoryDB]`

### `consume(self) -> None`

### `peek_keyset(self) -> Optional[StreamKeyset]`

`@property`

**Internal methods**

### `_ensure_slots(self) -> None`

### `_advance_raw_slot(self) -> None`

## class `_HistoricalCursorStream` *(internal)*

Merge updated_at-present and created_at-only historical keyset streams.

### `__init__(self, *, service: 'MemoryService', uid: str, after: Optional[StreamKeyset], updated_scan: Optional[StreamKeyset], created_scan: Optional[StreamKeyset], updated_exhausted: bool, created_exhausted: bool, device_scope_request: Optional[DeviceScopeRequest], page_limit: int, budget: Optional[_ScanRowBudget] = None, rpc_budget: Optional[ListReadBudget] = None) -> None`

### `updated_scan_keyset(self) -> Optional[StreamKeyset]`

`@property`

### `created_scan_keyset(self) -> Optional[StreamKeyset]`

`@property`

### `updated_exhausted(self) -> bool`

`@property`

### `created_exhausted(self) -> bool`

`@property`

### `exhausted(self) -> bool`

`@property`

### `identity_suppressed(self) -> int`

`@property`

### `state_suppressed(self) -> int`

`@property`

### `peek(self) -> Optional[MemoryDB]`

### `consume(self) -> None`

## class `_CanonicalCursorStream` *(internal)*

Peekable canonical stream over bounded Firestore keyset scan pages.

### `__init__(self, *, service: 'MemoryService', uid: str, emitted: Optional[StreamKeyset], scan: Optional[StreamKeyset], exhausted: bool, device_scope_request: Optional[DeviceScopeRequest], include_pending_processing: bool, include_archive: bool, now: Optional[datetime], page_limit: int, view: str = 'released', as_of: Optional[datetime] = None, budget: Optional[_ScanRowBudget] = None, rpc_budget: Optional[ListReadBudget] = None) -> None`

### `peek(self) -> Optional[MemoryDB]`

### `consume(self) -> None`

**Internal methods**

### `_ensure_slots(self) -> None`

### `_advance_raw_slot(self) -> None`

## class `MemoryService`

Universal memory authority for every authenticated UID.

``memory_system`` arguments remain on compatibility methods because released
callers still send them, but they are intentionally ignored.  Canonical
apply is the sole write authority; historical documents are a bounded,
protected read adapter and only a cleanup target after canonical commit.

- **`_memory_sort_key`** = `staticmethod(memory_sort_key)`

### `__init__(self, *, db_client: Any = None)`

### `ensure_canonical_mutation_ready(self, uid: str) -> None`

Enforce the deployment-wide intake fence without selecting users.

Reads and privacy deletes remain universal in every mode. ``off`` and
``shadow`` stop product-visible writes so operators can deploy the
dual-format reader to every instance before enabling canonical intake.

### `reopen_standalone_closed_ledger_fact(self, uid: str, memory_id: str, operation_id: str) -> MemoryDB`

Append one current tail from a standalone closed ledger fact.

### `revert_superseded_ledger_fact(self, uid: str, memory_id: str, operation_id: str) -> MemoryDB`

Restore a superseded fact by appending a fresh authoritative tail.

Historical rows remain immutable. The selected row must lead through a
single well-formed v1 fact chain to one current tail. A retry with the
same operation id returns its still-current append; it never creates a
second restore.

### `canonical_statuses(self, uid: str, memory_ids: List[str], *, budget: Optional[ListReadBudget] = None) -> Dict[str, MemoryItemStatus]`

Read canonical identity/suppression status in bounded batches.

Firestore's ``get_all`` gives mixed reads a bounded read surface instead
of one document RPC per historical row.  Small injected fakes used by
unit tests (and older Firestore clients without ``get_all``) retain the
single-ID fallback through ``_canonical_status``.

### `read(self, uid: str, *, limit: int = 100, offset: int = 0, device_scope_request: Optional[DeviceScopeRequest] = None, include_pending_processing: bool = False, include_archive: bool = False, now: Optional[datetime] = None, budget: Optional[ListReadBudget] = None, view: str = 'released', as_of: Optional[datetime] = None, authoritative: bool = False, category_filter: Optional[Set[str]] = None, reuse_compatibility_reads: bool = False) -> List[MemoryDB]`

`@resilient_memory_read`

### `memory_keyset(cls, memory: MemoryDB) -> StreamKeyset`

`@classmethod`

### `scan_cursor_to_stream_keyset(cls, scan_cursor: CanonicalScanCursor) -> StreamKeyset`

`@classmethod`

### `stream_keyset_to_scan_cursor(cls, keyset: StreamKeyset) -> CanonicalScanCursor`

`@classmethod`

### `keyset_sort_key(cls, keyset: StreamKeyset) -> Tuple[int, str]`

`@classmethod`

### `memory_cursor_sort_key(cls, memory: MemoryDB) -> Tuple[int, str]`

`@classmethod`

### `historical_suppression_reason(self, memory_id: str, *, statuses: Dict[str, MemoryItemStatus]) -> Optional[str]`

Classify historical suppression from batched canonical status alone.

Active canonical authority is ``canonical_identity``; terminal/hidden
ownership states are ``canonical_state``. A full visible-ID set is not
required — ``canonical_statuses`` already distinguishes identity.

### `read_mcp_filtered(self, uid: str, *, filters: Dict[str, Any], budget: Optional[ListReadBudget] = None, max_candidates: int = 5000) -> Tuple[List[Dict[str, Any]], int]`

`@resilient_memory_read`

Complete bounded MCP candidate read under the universal row policies.

### `read_page(self, uid: str, *, limit: int = 100, cursor: Optional[str] = None, device_scope_request: Optional[DeviceScopeRequest] = None, include_pending_processing: bool = False, include_archive: bool = False, now: Optional[datetime] = None, request_budget: Optional[ListReadBudget] = None, view: str = 'released', as_of: Optional[datetime] = None) -> UniversalMemoryListPage`

`@resilient_memory_read`

Merge bounded canonical/historical keysets under signed scope/archive claims.
Suppressed rows advance without emission; legacy offset paging stays on read.
Canonical continuation never reloads the full set.

### `read_pinned(self, uid: str, memory_system: MemorySystem, limit: int = 100, offset: int = 0, *, device_scope_request: Optional[DeviceScopeRequest] = None, include_pending_processing: bool = False, include_archive: bool = False, now: Optional[datetime] = None) -> List[MemoryDB]`

### `fetch(self, uid: str, memory_id: str, *, device_scope_request: Optional[DeviceScopeRequest] = None) -> MemoryDB`

### `search(self, uid: str, query: str, *, limit: int = 5, candidate_limit: Optional[int] = None, device_scope_request: Optional[DeviceScopeRequest] = None, canonical_item_filter: Optional[Callable[[MemoryItem], bool]] = None, result_filter: Optional[Callable[[MemoryDB], bool]] = None, ledger_kinds: Optional[Collection[str]] = None, view: str = 'released', as_of: Optional[datetime] = None, vector_only: bool = False, budget: Optional[ListReadBudget] = None, single_attempt: bool = False, owner_summary: bool = False) -> List[MemorySearchMatch]`

`@resilient_memory_read`

### `read_ledger_history_page(self, uid: str, *, limit: int = 100, offset: int = 0, start_after: Optional[Tuple[datetime, str]] = None, budget: Optional[ListReadBudget] = None) -> LedgerHistoryPage`

Read a bounded canonical history window with truncation truth.

This is deliberately separate from ``read``: default product reads
must continue to hide rejected and closed facts.  The history seam is
for a user's review/history surfaces and admits only canonical ledger
rows that are explicitly rejected, no longer current, or preserved
with ``legacy_migration`` provenance. It never exposes arbitrary
passive rows, tombstoned/hidden rows, or the legacy
``users/{uid}/memories`` collection.

### `read_ledger_history(self, uid: str, *, limit: int = 100, offset: int = 0, budget: Optional[ListReadBudget] = None) -> List[MemoryDB]`

Compatibility list wrapper over :meth:`read_ledger_history_page`.

### `search_ledger_history_page(self, uid: str, query: str, *, limit: int = 20, offset: int = 0, include_rejected: bool = False, budget: Optional[ListReadBudget] = None) -> LedgerHistorySearchPage`

Search one bounded canonical history provider window.

This is intentionally a deterministic local ranking over the
authoritative canonical window. It does not consult legacy vectors or
claim exhaustive historical retrieval; callers must surface
``truncated`` when the provider window or request budget is incomplete.
Offset pagination is deterministic for one live provider snapshot, but
concurrent history changes may shift later offsets and must be disclosed
by interactive callers.

### `search_mcp(self, uid: str, query: str, *, limit: int = 5) -> List[McpSearchPayload]`

### `default_product_search(self, uid: str, query: str, *, policy: MemoryAccessPolicy, now: Optional[datetime] = None, limit: int = 100, offset: int = 0, view: str = 'released', as_of: Optional[datetime] = None) -> Dict[str, Any]`

Return one default-memory product view across both physical origins.

This is the shared chat/developer/MCP read boundary.  Historical rows
are adapted in memory only; the read performs no materialization,
embedding, graph admission, or legacy mutation.  Canonical visibility,
lifecycle, processing, lineage, and tombstone rules are applied by
:meth:`read` before historical rows can join the result.

### `iter_export_memories(self, uid: str, *, include_archive: bool = True, page_size: int = 500, budget: Optional[ListReadBudget] = None) -> Iterator[MemoryDB]`

Stream each live logical memory once for compatibility consumers.

Yields without building one giant merged list. Canonical active rows are
emitted first; historical pages follow with per-page suppression checks.
No export read performs materialization, LLM work, embedding, or graph
admission.

### `iter_portability_export_memories(self, uid: str, *, include_archive: bool = True, page_size: int = 500, budget: Optional[ListReadBudget] = None) -> Iterator[MemoryDB]`

Stream owner-portable memories, including representable ledger history.

Compatibility readers and migration planning intentionally consume only
live rows through :meth:`iter_export_memories`. A user's data export has
a stronger preservation contract: superseded ledger rows and closed
``legacy_migration`` history and explicitly rejected/hidden audit rows
remain portable without becoming current prompt authority. Privacy
tombstones and source-purged content stay excluded, while owner-visible
locked or sensitive history is preserved.

### `export_memories(self, uid: str, *, include_archive: bool = True, page_size: int = 500) -> List[MemoryDB]`

Return each live logical memory once for account export.

Prefer ``iter_export_memories`` for large accounts so the response path
can stream. This list helper remains for callers that need a snapshot.

### `list_historical_memory_ids(self, uid: str, *, limit: Optional[int] = None, offset: int = 0) -> List[str]`

IDs-only compatibility seam for complete privacy operations.

### `write(self, uid: str, data: Dict[str, Any]) -> str`

### `write_batch(self, uid: str, items: List[Dict[str, Any]]) -> List[str]`

### `materialize_legacy_for_ledger_migration(self, uid: str, memory_id: str) -> MemoryItem`

Adopt one live historical row through the existing canonical seam.

The physical legacy row is preserved. A canonical active ownership
record suppresses it from default compatibility reads while explicit
historical export/query remains available; the migration sweep then
adapts that canonical item in place to the ledger schema.

### `update_content(self, uid: str, memory_id: str, content: str) -> MemoryDB`

### `refine(self, uid: str, memory_id: str, arg_changes: Dict[str, Any]) -> MemoryDB`

### `update_visibility(self, uid: str, memory_id: str, visibility: str) -> None`

### `review(self, uid: str, memory_id: str, value: bool) -> None`

### `update_product_fields(self, uid: str, memory_id: str, *, tags: Optional[List[str]] = None, category: Optional[str] = None, is_baseline: Optional[bool] = None, is_read: Optional[bool] = None, is_dismissed: Optional[bool] = None) -> MemoryDB`

### `update_read_status(self, uid: str, memory_id: str, *, is_read: Optional[bool] = None, is_dismissed: Optional[bool] = None) -> MemoryDB`

Persist durable UI read/dismiss state through canonical product metadata.

### `update_baseline(self, uid: str, memory_id: str, value: bool) -> MemoryDB`

Preserve the released baseline mutation through canonical metadata.

### `delete(self, uid: str, memory_id: str) -> None`

`@_legal_hold_gated_deletion`

### `delete_batch(self, uid: str, memory_ids: List[str]) -> None`

`@_legal_hold_gated_deletion`

Delete canonical and historical memories with all-or-nothing validation.

Every requested identity is resolved and its paid/locked state is checked
before any canonical write. Canonical rows are tombstoned transactionally;
historical-only rows receive durable canonical suppression records without
first creating active canonical items. Physical cleanup happens last.

### `delete_all(self, uid: str) -> None`

`@_legal_hold_gated_deletion`

### `delete_default(self, uid: str) -> None`

`@_legal_hold_gated_deletion`

### `retract_conversation_memories(self, uid: str, conversation_id: str, *, on_authoritative_commit: Optional[Callable[[], None]] = None, claim_destructive_gate: bool = True) -> Optional[Dict[str, Any]]`

`@_legal_hold_gated_deletion`

### `replace_conversation_memories(self, uid: str, conversation_id: str, items: List[Dict[str, Any]]) -> Dict[str, Any]`

### `create_external_memory(self, uid: str, memory_db: MemoryDB, *, memory_system: MemorySystem, consumer: str, operation: str, upsert_vector: bool = True, require_canonical_promotion: bool = True) -> MemoryDB`

### `create_external_memory_batch(self, uid: str, memory_dbs: List[MemoryDB], *, memory_system: MemorySystem, consumer: str, operation: str, upsert_vectors: bool = True, require_canonical_promotion: bool = True) -> List[MemoryDB]`

### `remove_chat_memory(self, uid: str, memory_id: str) -> MemoryItem`

Reversible owner-requested removal, distinct from privacy erasure.

Retains canonical history for undo and hides the item through the common
access policy. Existing privacy-purge deletion APIs remain destructive.

### `restore_chat_memory_removal(self, uid: str, memory_id: str, before: Dict[str, Any], expected: Dict[str, Any]) -> MemoryItem`

Restore exact product metadata through a new canonical audit revision.

### `delete_external_memory(self, uid: str, memory_id: str, *, memory_system: MemorySystem, consumer: str, operation: str, delete_vector: bool = True) -> None`

`@_legal_hold_gated_deletion`

### `update_external_memory_content(self, uid: str, memory_id: str, content: str, *, memory_system: MemorySystem, consumer: str, operation: str, upsert_vector: bool = True) -> MemoryDB`

**Internal methods**

### `_invalidate_prompt_cache(self, uid: str) -> None`

### `_present_item_status(self, snapshot: Any) -> MemoryItemStatus`

Parse a present canonical item. Unparseable present docs are 503, never override.

### `_present_override_status(self, snapshot: Any) -> MemoryItemStatus`

Parse a present historical override. Unparseable present docs are 503.

### `_canonical_status(self, uid: str, memory_id: str) -> Optional[MemoryItemStatus]`

Read one canonical status to suppress historical identity collisions.

A present item with a valid status is authority: do not read the override.
A present but unparseable item or override is 503 (historical is never
admitted). Both docs absent admits the historical row.

### `_canonical_item_for_lineage(self, uid: str, memory_id: str) -> Optional[MemoryItem]`

Read one identity-checked canonical row, including closed history.

### `_ledger_correction_action_id(item: MemoryItem, content: str) -> str`

`@staticmethod`

### `_retry_ledger_fact_correction(self, uid: str, prior: MemoryItem, content: str) -> Optional[MemoryDB]`

Return the exact prior correction on an HTTP retry, without rewriting history.

### `_is_exact_ledger_fact_correction(prior: MemoryItem, replacement: MemoryItem, content: str) -> bool`

`@staticmethod`

### `_correct_ledger_fact(self, uid: str, prior: MemoryItem, content: str) -> MemoryDB`

### `_normalized_revert_operation_id(operation_id: str) -> str`

`@staticmethod`

### `_ledger_revert_identity(item: MemoryItem) -> LedgerRevertIdentity`

`@staticmethod`

### `_validate_ledger_revert_item(item: MemoryItem, *, identity: LedgerRevertIdentity) -> None`

`@staticmethod`

### `_is_standalone_closed_ledger_fact(item: MemoryItem) -> bool`

`@staticmethod`

### `_is_exact_standalone_ledger_reopen(selected: MemoryItem, replacement: MemoryItem, *, evidence_id: str) -> bool`

`@staticmethod`

### `_is_exact_ledger_fact_revert(selected: MemoryItem, prior_tail: MemoryItem, replacement: MemoryItem, *, evidence_id: str) -> bool`

`@staticmethod`

### `_status_from_snapshot(snapshot: Any) -> Optional[MemoryItemStatus]`

`@staticmethod`

### `_canonical_statuses_by_query(self, uid: str, memory_ids: List[str], *, budget: Optional[ListReadBudget] = None) -> Dict[str, MemoryItemStatus]`

Amortize missing-document charges without retaining negative results.

Each document-name IN query has at most 30 alternatives (Firestore's
disjunction limit). An empty query bills one read for the whole batch,
instead of one NOT_FOUND read per ID. Both collections remain authority:
a missing item must still consult its historical suppression override.
No result survives this call, so mutations need no cache invalidation.

### `_snapshots_by_reference_path(snapshots: Any) -> Optional[Dict[str, Any]]`

`@staticmethod`

Map get_all results by document path. None means the client omitted identity.

### `_write_historical_override(self, uid: str, memory_id: str, status: MemoryItemStatus) -> None`

Persist one idempotent canonical suppression/ownership record.

### `_write_historical_overrides(self, uid: str, memory_ids: List[str], status: MemoryItemStatus, *, batch_size: int = 100) -> None`

Commit bounded idempotent override batches before legacy cleanup.

### `_canonical_read(self, uid: str, *, limit: int, offset: int, device_scope_request: Optional[DeviceScopeRequest], include_pending_processing: bool, include_archive: bool, now: Optional[datetime], budget: Optional[ListReadBudget] = None, view: str = 'released', as_of: Optional[datetime] = None, authoritative: bool = False) -> List[MemoryDB]`

### `_sort_memories(cls, memories: List[MemoryDB]) -> None`

`@classmethod`

### `_next_historical_scan_limit(current: int, *, step: int) -> int`

`@staticmethod`

### `_read_compatibility_window(self, uid: str, *, limit: int = 100, offset: int = 0, device_scope_request: Optional[DeviceScopeRequest] = None, include_pending_processing: bool = False, include_archive: bool = False, now: Optional[datetime] = None, budget: Optional[ListReadBudget] = None, view: str = 'released', as_of: Optional[datetime] = None, authoritative: bool = False, read_state: Optional[CompatibilityReadState] = None) -> List[MemoryDB]`

### `_hydrate_merged_historical_stubs(self, uid: str, page: List[MemoryDB], stub_ids: Set[str], budget: Optional[ListReadBudget] = None) -> List[MemoryDB]`

Replace mixed-list historical stubs with decrypted documents.

``stub_ids`` must be ids that were actually appended from historical,
not the suppressed prefix. Migrated memories share ids across stores;
hydrating every historical stub id would replace (or drop) the
canonical row that already won identity suppression.

### `_datetime_to_us(cls, value: datetime) -> int`

`@classmethod`

### `_us_to_datetime(cls, updated_at_us: int) -> datetime`

`@classmethod`

### `_is_ledger_history_item(item: MemoryItem, row: MemoryDB) -> bool`

`@staticmethod`

Compatibility wrapper for callers that patch the legacy seam.

### `_default_product_search_response(uid: str, query: str, items: List[Dict[str, Any]], *, limit: int, offset: int, total_count: Optional[int] = None) -> Dict[str, Any]`

`@staticmethod`

### `_is_portability_ledger_history(item: MemoryItem, row: MemoryDB) -> bool`

`@staticmethod`

### `_iter_export_memories(self, uid: str, *, include_archive: bool, page_size: int, include_ledger_history: bool, budget: Optional[ListReadBudget] = None) -> Iterator[MemoryDB]`

### `_export_unsuppressed_historical(self, uid: str, records: List[HistoricalMemoryRecord], *, budget: Optional[ListReadBudget] = None) -> Iterator[MemoryDB]`

### `_canonical_write(self, uid: str, data: Dict[str, Any], *, source_surface: str) -> MemoryDB`

### `_materialize_legacy(self, uid: str, memory_id: str) -> MemoryDB`

### `_ensure_canonical_target(self, uid: str, memory_id: str) -> bool`

## Functions

### `resolve_external_memory_write_context(uid: str, *, db_client: Any, memory_system: MemorySystem, consumer: str, operation: str) -> ExternalMemoryWriteContext`

### `raise_if_legacy_write_blocked(context: ExternalMemoryWriteContext) -> None`

### `truncate_locked_memory_preview(memory: MemoryDB) -> MemoryDB`

Truncate locked-memory content to the legacy 70-char preview.

### `fetch_memory_dict(uid: str, memory_id: str, *, db_client: Any) -> MemoryPayload`

Fetch through the universal repository, retaining the released dict shape.

## Internal functions

### `_revalidate_explicit_deletion(uid: str, *, db_client: Any) -> None`

### `_legal_hold_gated_deletion(method: Callable[..., Any]) -> Callable[..., Any]`

Hold one server-owned deletion gate across legacy and canonical layers.

### `_returned_lineage_ids(result: object, fallback: List[str]) -> List[str]`

Normalize the internal canonical deletion receipt for legacy test seams.

### `_purge_required_canonical_projections(uid: str, memory_ids: List[str], *, db_client: Any, reason: str, preserve_source_replacement_receipts: bool = False) -> None`

Map provider failures to the released fail-closed deletion contract.

### `_delete_historical_privacy_overrides(uid: str, memory_ids: List[str], *, db_client: Any) -> None`

Remove content-derived override paths after physical legacy cleanup.

### `_truncate_locked_preview_text(content: str) -> str`

### `_legacy_memorydb(value: MemoryDB | Dict[str, Any]) -> MemoryDB`

Normalize one legacy memory object so direct route serialization stays untiered.

### `_reject_legacy_device_scope(device_scope_request: Optional[DeviceScopeRequest]) -> None`

### `_validate_memory_list(memories: List[MemoryPayload]) -> List[MemoryDB]`

### `_legacy_read_memories(uid: str, *, limit: int = 100, offset: int = 0) -> List[MemoryDB]`

### `_memory_ids_and_scores(matches: List[MemoryPayload]) -> tuple[List[str], Dict[str, float]]`

### `_legacy_search_memories(uid: str, query: str, *, limit: int = 5) -> List[MemorySearchMatch]`

### `_evidence_identity_conflict_http() -> HTTPException`
