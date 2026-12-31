# `database.memories`

<small>`database/memories.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/memories.py)</small>

**`BATCH_LIMIT`** = `500`

**`_MEMORY_LIST_INDEX_FIELDS`** = `('updated_at', 'created_at', 'user_review', 'invalid_at', 'visibility', 'capture_device_ids')`

**`_MEMORY_LIST_CANDIDATE_WINDOW_MAX`** = `5000`

**`_MEMORY_SCORING_VISIBLE_PAGE_SCAN_SLACK`** = `2000`

**`_HISTORICAL_SCAN_PAGE_MAX`** = `500`


## class `_HistoricalScanMemo` *(internal)*

### `__init__(self, uid: str) -> None`

### `clear(self) -> None`

## class `MemoryDoc(TypedDict)`

Firestore `users/{uid}/memories/{memory_id}` document contract.

All fields are optional at the document level (``total=False``) because legacy
memories predate several columns and Firestore reads must tolerate their
absence. Values typed ``Any`` are SDK-returned (datetime / nested dict / list)
and are narrowed by callers via ``isinstance`` checks.

- **`id`** = `str`
- **`uid`** = `str`
- **`content`** = `Any`
- **`title`** = `str`
- **`headline`** = `Optional[str]`
- **`arguments`** = `Dict[str, Any]`
- **`structured`** = `Dict[str, Any]`
- **`category`** = `str`
- **`visibility`** = `str`
- **`created_at`** = `Any`
- **`updated_at`** = `Any`
- **`invalid_at`** = `Any`
- **`scoring`** = `float`
- **`user_review`** = `Optional[bool]`
- **`reviewed`** = `bool`
- **`edited`** = `bool`
- **`is_locked`** = `bool`
- **`kg_extracted`** = `bool`
- **`app_id`** = `Optional[str]`
- **`memory_id`** = `Optional[str]`
- **`topic`** = `str`
- **`subtopics`** = `List[str]`
- **`plugin_id`** = `Optional[str]`
- **`language`** = `Optional[str]`
- **`subject_attribution`** = `str`
- **`capture_confidence`** = `Optional[float]`
- **`data_protection_level`** = `str`
- **`superseded_by`** = `Optional[str]`
- **`redaction_status`** = `str`
- **`evidence`** = `List[Dict[str, Any]]`
- **`to_sha256`** = `Optional[str]`

## class `MemoryUnlockCount(int)`

Sum of unlocked memory rows, plus whether either bounded page filled up.

- **`page_saturated`** = `bool`

### `__new__(cls, total: int, *, page_saturated: bool) -> 'MemoryUnlockCount'`

## Functions

### `historical_scan_memo_scope(uid: str) -> Iterator[None]`

`@contextmanager`

Wrap exactly one sync-task attempt; never initialize implicitly on a read.

Explicitly copied executor contexts may participate in this attempt. A
different asyncio task cannot reuse the owner's entries, and a context
retained after scope exit sees a closed memo. Each retry needs a fresh scope.
No scope (or lever off) preserves the original Firestore path.

### `historical_scan_memo_suspended() -> Iterator[None]`

`@contextmanager`

Read fresh pages: a scan that builds the source index must postdate its epoch read.

Reads only. A write inside this block would not fence the outer memo.

### `get_memory_ids(uid: str, *, firestore_client: Any = None) -> List[str]`

Return all memory document IDs for a user without decrypting any fields (IDs-only projection).

Used for bulk operations like account deletion (e.g. to purge derived Pinecone vectors).

### `prepare_memory_for_read(memory_data: Optional[Dict[str, Any]], uid: str) -> Optional[Dict[str, Any]]`

Decrypt one historical memory document for non-decorated readers.

### `list_memory_updated_or_created_index(uid: str, limit: int = 100, offset: int = 0, categories: List[str] = [], start_date: Optional[datetime] = None, end_date: Optional[datetime] = None, include_invalidated: bool = False, *, firestore_client: Any = None, budget: Optional[ListReadBudget] = None, index_state: Optional[MemoryListIndexState] = None) -> List[Dict[str, Any]]`

Newest-first historical index rows without content or decrypt.

Streams two candidate windows of ``min(limit+offset, 5000)`` metadata
documents (``updated_at`` DESC and ``created_at`` DESC), merges them, and
returns the requested slice. A window that hidden rows leave short of
``limit+offset`` visible rows grows to double size via snapshot seeks, by at most the
scoring scan's flat slack beyond the rows the page needs.
Callers hydrate only the page they will emit.
With a ``budget`` both windows charge their fetched rows and each stream
gets the budget's per-RPC timeout (#11831).

### `scan_memory_list_index_window(uid: str, *, order_field: str, limit: int, cursor: Optional[str] = None, firestore_client: Any = None, budget: Optional[ListReadBudget] = None) -> tuple[list[dict[str, Any]], list[tuple[datetime, str]], bool]`

Public storage seam for one raw cursor window, preserving exact timestamps.

### `get_memories(uid: str, limit: int = 100, offset: int = 0, categories: List[str] = [], start_date: Optional[datetime] = None, end_date: Optional[datetime] = None, include_invalidated: bool = False, sort: str = 'scoring_desc', *, firestore_client: Any = None) -> List[Dict[str, Any]]`

`@prepare_for_read(decrypt_func=cast(_DecryptFunc, _prepare_memory_for_read))`

### `count_memories_created(uid: str, start_date: datetime, end_date: datetime, *, firestore_client: Any = None) -> int`

Count canonical memory items with legacy compatibility, deduplicated by stable id.

Do not add independent collection ``count()`` results: dual-store IDs would
be double-counted. When one store is empty, aggregation count on the other
is exact. When both have rows, stream the date-bounded ID union.

### `count_default_visible_memories(uid: str, *, firestore_client: Any = None) -> int`

Cheap approximation of how many memories the default ``/v3/memories`` list shows.

Uses at most two single-field ``count()`` aggregations and no new index:

* Canonical store first: ``memory_items`` with ``status == 'active'``. This
  drops superseded, hidden, and tombstoned items like the default list, but
  still counts Archive-tier items (hidden unless ``include_archive``) and does
  not apply short-term expiry or device-scope filtering, which only run in
  Python after the read.
* An account with no active canonical item falls back to the whole legacy
  ``memories`` collection. User-rejected or invalidated legacy rows cannot be
  excluded server-side (see ``_memory_passes_list_visibility``), so they are
  counted.

The two stores are never summed: dual-store ids would be double-counted
(see ``count_memories_created``).

### `scan_memories_updated_at_page(uid: str, *, limit: int = 100, start_after: Optional[HistoricalScanCursor] = None, firestore_client: Any = None, budget: Optional[ListReadBudget] = None) -> tuple[list[dict[str, Any]], list[HistoricalScanCursor], bool]`

Bounded updated_at-present historical keyset page (updated_at DESC, __name__ ASC).

### `scan_memories_created_at_page(uid: str, *, limit: int = 100, start_after: Optional[HistoricalScanCursor] = None, firestore_client: Any = None, budget: Optional[ListReadBudget] = None) -> tuple[list[dict[str, Any]], list[HistoricalScanCursor], bool]`

Bounded created_at historical keyset page with updated_at-present rows filtered by the caller.

### `get_user_public_memories(uid: str, limit: int = 100, offset: int = 0, *, firestore_client: Any = None) -> List[Dict[str, Any]]`

`@prepare_for_read(decrypt_func=cast(_DecryptFunc, _prepare_memory_for_read))`

### `get_non_filtered_memories(uid: str, limit: int = 100, offset: int = 0, *, firestore_client: Any = None) -> List[Dict[str, Any]]`

`@prepare_for_read(decrypt_func=cast(_DecryptFunc, _prepare_memory_for_read))`

### `create_memory(uid: str, data: Dict[str, Any], *, firestore_client: Any = None) -> Dict[str, Any]`

`@set_data_protection_level(data_arg_name='data')` `@prepare_for_write(data_arg_name='data', prepare_func=_prepare_data_for_write)` `@after_write('memories')` `@_historical_scan_write`

### `save_memories(uid: str, data: List[Dict[str, Any]], *, firestore_client: Any = None) -> Optional[Dict[str, Any]]`

`@set_data_protection_level(data_arg_name='data')` `@prepare_for_write(data_arg_name='data', prepare_func=_prepare_data_for_write)` `@after_write('memories')` `@_historical_scan_write`

### `delete_memories(uid: str, *, firestore_client: Any = None) -> None`

`@_historical_scan_write_without_new_sources`

### `get_memory(uid: str, memory_id: str, *, firestore_client: Any = None) -> Optional[Dict[str, Any]]`

`@prepare_for_read(decrypt_func=cast(_DecryptFunc, _prepare_memory_for_read))`

### `get_memories_by_ids(uid: str, memory_ids: List[str], *, firestore_client: Any = None, budget: Optional[ListReadBudget] = None) -> List[Dict[str, Any]]`

Batch fetch multiple memories by their IDs.
Uses Firestore's get_all for efficient batch retrieval.

### `review_memory(uid: str, memory_id: str, value: bool, *, firestore_client: Any = None) -> None`

`@_historical_scan_write`

### `set_memory_kg_extracted(uid: str, memory_id: str, *, firestore_client: Any = None) -> None`

### `change_memory_visibility(uid: str, memory_id: str, value: str, *, firestore_client: Any = None) -> None`

`@_historical_scan_write`

### `update_memory_fields(uid: str, memory_id: str, data: Dict[str, Any], *, firestore_client: Any = None) -> None`

`@after_write('memories')` `@_historical_scan_write`

Updates specified fields for a memory and sets the updated_at timestamp.

### `add_evidence(uid: str, memory_id: str, evidence: Dict[str, Any], *, firestore_client: Any = None) -> None`

`@_historical_scan_write`

Append one provenance Evidence row to a memory if it is not already present.

### `recompute_evidence(uid: str, memory_id: str, *, firestore_client: Any = None) -> List[Dict[str, Any]]`

Placeholder hook for later veracity/tombstone recomputation tickets.

### `edit_memory(uid: str, memory_id: str, value: str, *, firestore_client: Any = None) -> Optional[Dict[str, Any]]`

`@_historical_scan_write`

### `refine_memory(uid: str, memory_id: str, arg_changes: Dict[str, Any], *, firestore_client: Any = None) -> Optional[Dict[str, Any]]`

`@_historical_scan_write`

### `merge_contradict_memory(uid: str, new_memory: Dict[str, Any], superseded_ids: List[str], valid_interval: Optional[Dict[str, Any]] = None, *, firestore_client: Any = None) -> Dict[str, Any]`

`@set_data_protection_level(data_arg_name='new_memory')` `@prepare_for_write(data_arg_name='new_memory', prepare_func=_prepare_data_for_write)` `@_historical_scan_write`

### `projection_update_for_refine(memory_data: Dict[str, Any], arg_changes: Dict[str, Any], updated_at: datetime) -> Dict[str, Any]`

### `invalidate_memory(uid: str, memory_id: str, superseded_by: Optional[str] = None, invalid_at: Optional[datetime] = None, *, firestore_client: Any = None) -> Optional[Dict[str, Any]]`

`@_historical_scan_write_without_new_sources`

Soft-invalidate a memory that has been superseded or retracted.

Unlike delete_memory this keeps the document (history) but stamps invalid_at so
every retrieval path excludes it — the "constantly updated brain" stops surfacing
a fact the moment it stops being true. Callers should also drop the Pinecone vector
so the memory disappears from semantic search too.

### `delete_memory(uid: str, memory_id: str, *, firestore_client: Any = None) -> None`

`@_historical_scan_write_without_new_sources`

### `delete_memories_batch(uid: str, memory_ids: List[str], *, firestore_client: Any = None) -> None`

`@_historical_scan_write_without_new_sources`

Delete multiple memories in a single batched Firestore write.

The router caps a batch-delete request at MEMORIES_BATCH_MAX (100), well under
Firestore's 500-writes-per-batch limit, but this helper mirrors the chunking in
delete_all_memories so it stays correct if it is ever reused for larger sets.

### `delete_all_memories(uid: str, *, firestore_client: Any = None) -> None`

`@_historical_scan_write_without_new_sources`

### `ripple_source_deletion(uid: str, source_id: str, *, firestore_client: Any = None) -> Dict[str, Any]`

`@_historical_scan_write`

### `tombstone_evidence_for_source(evidence: List[Dict[str, Any]], source_id: str, tombstoned_at: datetime) -> List[Dict[str, Any]]`

### `active_evidence_items(evidence: List[Dict[str, Any]]) -> List[Dict[str, Any]]`

### `get_memory_ids_for_conversation(uid: str, conversation_id: str, *, firestore_client: Any = None) -> List[str]`

Get all memory IDs associated with a conversation.

### `delete_memories_for_conversation(uid: str, memory_id: str, *, firestore_client: Any = None) -> Dict[str, Any]`

### `unlock_all_memories(uid: str, *, firestore_client: Any = None, limit: Optional[int] = None) -> int`

`@_account_write_gated` `@_historical_scan_write_without_new_sources`

Unlock both released legacy rows and canonical product-memory rows.

The numeric value is ``legacy_count + canonical_count``. When ``limit`` is
set, ``page_saturated`` is true if either collection returned a full page.
A 60 + 60 pair is drained; callers must not treat the sum as one page.

### `get_memories_to_migrate(uid: str, target_level: str, *, firestore_client: Any = None) -> List[Dict[str, Any]]`

Finds all memories that are not at the target protection level by fetching all documents
and filtering them in memory. This simplifies the code but may be less performant for
users with a very large number of documents.

### `migrate_memories_level_batch(uid: str, memory_ids: List[str], target_level: str, *, firestore_client: Any = None) -> None`

`@_account_write_gated` `@_historical_scan_write_without_new_sources`

Migrates a batch of memories to the target protection level.

### `migrate_memories(prev_uid: str, new_uid: str, app_id: Optional[str] = None, *, firestore_client: Any = None) -> int`

`@_destination_account_write_gated`

Migrate memories from one user to another.
If app_id is provided, only migrate memories related to that app.

## Internal functions

### `_historical_scan_memo_cap(name: str, default: int) -> int`

### `_historical_scan_memo_bytes(value: Any) -> int`

Recursively size retained Firestore payload containers, counting shared objects once.

### `_historical_scan_task() -> Any`

### `_active_historical_scan_memo(uid: str) -> Optional[_HistoricalScanMemo]`

### `_historical_scan_write(function: Callable[..., Any]) -> Callable[..., Any]`

Fence the complete synchronous write, including transaction callbacks/retries.

Also invalidates the owner's historical source index around the write. Use
``_historical_scan_write_without_new_sources`` only for a write that can
never add a conversation reference, make a hidden row live again, or move
a row that stays live in the scan's ``updated_at``/``created_at`` order.

### `_historical_scan_write_without_new_sources(function: Callable[..., Any]) -> Callable[..., Any]`

Memo fence only: deletes, invalidation, unlocks, re-encryption and flags.

These shrink (or keep) the set of conversation ids live historical rows
name and leave every still-live row's timestamps alone, so a concurrent
scan cannot miss a row and a stored index stays a valid superset.

### `_historical_scan_transaction_write(function: Callable[..., Any]) -> Callable[..., Any]`

Wrap outside @transactional so the fence covers commit and retries too.

### `_historical_scan_mutation(memo: _HistoricalScanMemo) -> Iterator[None]`

`@contextmanager`

### `_account_write_gated(function: Callable[..., Any]) -> Callable[..., Any]`

### `_destination_account_write_gated(function: Callable[..., Any]) -> Callable[..., Any]`

### `_typed_doc(doc: Any) -> Dict[str, Any]`

Narrow a Firestore snapshot to a :class:`MemoryDoc`-shaped ``dict``.

Firestore ships no type stubs; ``doc.to_dict()`` is untyped. We ``isinstance``
the raw payload to a ``dict`` and cast it so every downstream ``.get(...)`` is
statically keyed. Callers that want typed key access can ``cast(MemoryDoc, …)``
on the result; the helper returns ``Dict[str, Any]`` so it flows freely into
the module's ``Dict[str, Any]``-typed APIs (a ``TypedDict`` is invariant with
``Dict[str, Any]`` in pyright and cannot be assigned directly).

### `_get_db(firestore_client: Any = None) -> Any`

### `_update_memory_if_exists(uid: str, memory_id: str, update_payload: Dict[str, Any], operation: str, *, firestore_client: Any = None) -> bool`

`@_historical_scan_write_without_new_sources`

### `_encrypt_memory_data(memory_data: Dict[str, Any], uid: str) -> Dict[str, Any]`

### `_decrypt_memory_data(memory_data: Dict[str, Any], uid: str) -> Dict[str, Any]`

### `_prepare_data_for_write(data: Dict[str, Any], uid: str, level: str) -> Dict[str, Any]`

### `_prepare_memory_for_read(memory_data: Optional[Dict[str, Any]], uid: str) -> Optional[Dict[str, Any]]`

### `_stream_memory_list_index_window(memories_ref: Any, order_field: str, candidate_limit: int, *, budget: Optional[ListReadBudget] = None, cursor_snapshot: Any = None, uid: Optional[str] = None, cursor: Optional[str] = None, full_documents: bool = False) -> List[Any]`

### `_merge_memory_list_index_docs(candidate_docs: List[Any], *, include_invalidated: bool) -> List[Dict[str, Any]]`

### `_fetch_memory_docs_by_ids(uid: str, memory_ids: List[str], *, firestore_client: Any = None, budget: Optional[ListReadBudget] = None) -> Dict[str, Dict[str, Any]]`

Batch-get full historical docs. Does not decrypt — callers that need
plaintext go through ``prepare_for_read`` or ``_prepare_memory_for_read``.

### `_query_has_any(query: Any) -> bool`

### `_aggregation_count(query: Any) -> Optional[int]`

### `_id_union(canonical_query: Any, legacy_query: Any) -> int`

### `_coerce_historical_scan_time(value: datetime) -> datetime`

### `_historical_scan_page(uid: str, *, order_field: str, query_spec: Any, limit: int, start_after: Optional[HistoricalScanCursor], firestore_client: Any, budget: Optional[ListReadBudget] = None) -> tuple[list[dict[str, Any]], list[HistoricalScanCursor], bool]`

Shared bounded keyset scan for one historical order field.

Returns payloads (snapshot.id as ``id`` authority), the raw scan
cursors aligned 1:1 with those payloads, and whether the underlying query
is exhausted. Callers filter duplicates / visibility into None slots and
decrypt only rows they may emit — decrypting the skipped prefix here is
what left first-page ``read_page`` with no time for the offset fallback.
With a ``budget`` the page's stream gets the per-RPC timeout and its rows
are charged (#11831).

### `_set_memory_transaction(transaction: Any, uid: str, memory_ref: Any, memory: Dict[str, Any]) -> None`

`@_historical_scan_transaction_write` `@transactional`

### `_set_memories_transaction(transaction: Any, uid: str, refs_and_data: List[tuple[Any, Dict[str, Any]]]) -> None`

`@_historical_scan_transaction_write` `@transactional`

### `_merge_memory_for_write(uid: str, existing_data: Optional[Dict[str, Any]], incoming_data: Dict[str, Any]) -> Dict[str, Any]`

Merge additive provenance when a deterministic memory id already exists.

### `_coalesce_memory_writes(uid: str, memories: List[Dict[str, Any]]) -> List[Dict[str, Any]]`

### `_merge_evidence(existing: List[Dict[str, Any]], incoming: List[Dict[str, Any]]) -> List[Dict[str, Any]]`

### `_source_survival_update(memory: Dict[str, Any], tombstoned_evidence: List[Dict[str, Any]], active_evidence: List[Dict[str, Any]], updated_at: datetime) -> Dict[str, Any]`

### `_payload_tombstone_update(tombstoned_evidence: List[Dict[str, Any]], updated_at: datetime) -> Dict[str, Any]`

### `_evidence_has_source(evidence: List[Dict[str, Any]], source_id: str) -> bool`

### `_evidence_for_source_ripple(memory: Dict[str, Any], source_id: str, memory_id: str) -> List[Dict[str, Any]]`
