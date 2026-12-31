# `database.action_items`

<small>`database/action_items.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/action_items.py)</small>

Action-item document persistence: generation-fenced creation, completion
state, chat-edit compare-and-swap updates, and paged reads for list/sync.

Task edits carry an expected chat state so a whole-object edit, duplicate tap or
sync replay cannot clobber a concurrent change, writes mark Dream dirty, and
this store owns documents only -- list-shaping policy lives at the callers
(backend/database/ARCHITECTURE.md).

**`TASK_INTELLIGENCE_CONTROL_COLLECTION`** = `'task_intelligence_control'`

**`TASK_INTELLIGENCE_CONTROL_DOCUMENT`** = `'state'`

**`_ACTION_ITEM_SCAN_PAGE_SIZE`** = `500`

**`_ACTION_ITEMS_LIST_HARD_MAX`** = `2000`

**`_ACTION_ITEMS_LIST_DELETED_SLACK`** = `32`

**`ACTION_ITEMS_LIST_SELECT_FIELDS`** = `('description', 'status', 'completed', 'deleted', 'goal_id', 'workstream_id', 'owner', 'due_at', 'due_confidence', 'sour`


## class `_BatchUpdateEntry(Protocol)` *(internal)*

Structural type for batch update entries (matches BatchUpdateActionItemEntry).

- **`id`** = `str`
- **`sort_order`** = `Optional[int]`
- **`indent_level`** = `Optional[int]`

## class `BatchMutationResult`

Outcome for partial batch mutations where missing ids must be explicit.

Decorators: `dataclass`

- **`updated_ids`** = `List[str]`
- **`missing_ids`** = `List[str]`
- **`noop_ids`** = `List[str]`

### `updated_count(self) -> int`

`@property`

### `model(self) -> Dict[str, Any]`

## class `_LegacyCompletionProbe` *(internal)*

Decorators: `dataclass(frozen=True)`

- **`has_legacy_rows`** = `bool`
- **`billed_reads`** = `int`

## class `_LegacyCompletionProbeLedger` *(internal)*

Decorators: `dataclass`

- **`billed_reads`** = `int`

## class `FirestoreActionItems`

### `__init__(self, space_id: str, *, firestore_client: Any = None, transaction: Any = None)`

### `create_document(self, action_item_data: Dict[str, Any], idempotency_key: Optional[str] = None, *, document_id: Optional[str] = None, reuse_finished: bool = True, check_undo_removals: bool = False) -> str`

### `create_documents(self, action_items_data: List[Dict[str, Any]], *, document_ids: Optional[List[Optional[str]]] = None, check_undo_removals: bool = False) -> List[str]`

### `update_document(self, action_item_id: str, update_data: Dict[str, Any], *, expected_chat_state: Optional[Dict[str, Any]] = None) -> bool`

### `restore_channel_document(self, action_item_id: str, expected: Dict[str, Any], before: Optional[Dict[str, Any]]) -> bool`

### `update_documents(self, items: Iterable[_BatchUpdateEntry]) -> BatchMutationResult`

### `delete_document(self, action_item_id: str) -> bool`

### `delete_documents(self, action_item_ids: List[str]) -> List[str]`

### `delete_conversation_documents(self, conversation_id: str) -> int`

### `retire_conversation_documents(self, conversation_id: str, *, active_ids: List[str], replacements: Optional[Dict[str, str]] = None) -> int`

### `request_sync_documents(self, item_ids: List[str]) -> None`

### `sync_update_documents(self, updates: List[Dict[str, Any]]) -> BatchMutationResult`

### `read_control(self) -> dict[str, Any]`

### `validate_task_relationship(self, rule: TaskRelationshipRule) -> None`

### `create(self, draft: ActionItemDraft, *, idempotency_key: str | None = None, document_id: str | None = None, reuse_finished: bool = True, mutation_id: str | None = None) -> str`

### `create_batch(self, drafts: List[ActionItemDraft], *, document_ids: List[str | None] | None = None) -> List[str]`

### `update(self, action_item_id: str, patch: dict[str, Any], *, expected_chat_state: dict[str, Any] | None = None, expected_revision: int | None = None, mutation_id: str | None = None) -> bool`

### `delete(self, action_item_id: str) -> bool`

### `delete_batch(self, ids: List[str]) -> List[str]`

### `retire_for_conversation(self, conversation_id: str, *, active_ids: List[str], replacements: dict[str, str] | None = None) -> int`

### `get(self, action_item_id: str) -> ActionItemEntity | None`

### `get_by_ids(self, ids: List[str]) -> List[ActionItemEntity]`

### `iter_all(self) -> Iterator[ActionItemEntity]`

### `list(self, *, conversation_id: str | None = None, completed: bool | None = None, start_date: datetime | None = None, end_date: datetime | None = None, due_start_date: datetime | None = None, due_end_date: datetime | None = None, limit: int | None = None, cursor: str | None = None) -> Page[ActionItemEntity]`

### `find_active_by_description(self, description: str) -> ActionItemEntity | None`

### `list_ids(self, *, completed: bool | None = None) -> List[str]`

### `purge(self, space_id: str) -> int`

### `stage_write(self, operation: str, action_item_id: str, payload: dict[str, Any]) -> None`

Stage an already-read, validated task in an externally owned transaction.

Candidates/refresh/workstream coordinators own all reads before writes;
performing another control read here would violate SDK ordering.

### `read_snapshot(self, action_item_id: str)`

### `sync_page(self, *, updated_since: datetime | None = None, limit: int = 100, cursor: str | None = None) -> Page[ActionItemEntity]`

**Internal methods**

### `_read(self, ref)`

### `_stream(self, query)`

### `_post_commit(self, callback)`

### `_check_bulk_transaction_budget(self, count: int) -> None`

### `_transaction_write(self, transaction, operation, ref, *args, **kwargs)`

### `_document_write(self, ref, operation, *args, **kwargs)`

### `_batch(self)`

### `_commit_batch(self, batch)`

### `_run_contention(self, factory, fn, *, operation_name)`

### `_touch(self)`

### `_fence(self)`

### `_mutation(self, method, operation, payload, mutation_id, *args, **kwargs)`

### `_save_receipt(self, owner, mutation_id, digest, result)`

## Functions

### `validate_task_relationship_in_transaction(uid: str, *, goal_id: Optional[str], workstream_id: Optional[str], transaction: Any, firestore_client: Any = None, allow_ended_goal: bool = False, account_generation: Optional[int] = None) -> None`

### `typed_doc(doc: Any) -> Dict[str, Any]`

Typed adapter for a Firestore DocumentSnapshot.to_dict() result.
Returns an empty dict when the document has no fields (None payload),
so callers can safely mutate the result without None checks.

### `get_action_item_ids(uid: str, *, firestore_client: Any = None, budget: Optional[ListReadBudget] = None) -> List[str]`

Return all action item document IDs for a user (IDs-only projection, no field reads).

Used for bulk operations like account deletion (e.g. to purge derived Pinecone vectors).

### `iter_all_action_items(uid: str, *, firestore_client: Any = None) -> Iterable[Dict[str, Any]]`

Stream every non-deleted action item, including fields the list reader omits.

Account export must not page ``get_action_items``. That reader caps at
``_ACTION_ITEMS_LIST_HARD_MAX`` and its projection leaves ``provenance`` out.

### `get_visible_action_item_ids(uid: str, *, completed: bool, firestore_client: Any = None, budget: Optional[ListReadBudget] = None) -> List[str]`

Return IDs in one visible Tasks status bucket.

The account-wide ID census intentionally includes every document for reconciliation
and account deletion. UI Select All needs a narrower contract: exclude soft-deleted
rows and include only rows that the explicit ``completed`` list filter can render.

The ``completed`` filter is pushed server-side via ``FieldFilter`` so Firestore only
streams (and bills) documents in the requested bucket, instead of the whole collection.
Firestore equality does not match documents where the field is absent and does not
conflate 1/0 with booleans, so this is equivalent to the old Python identity check
(``completed_value is completed``) for every doc the query now returns.

``deleted`` is deliberately NOT pushed into the query as
``.where('deleted', '==', False)``: Firestore equality filters never match documents
where the field is absent, and most rows have no ``deleted`` field at all (it is only
set on soft-deleted rows). A server-side filter on it would silently drop every
undeleted row. Keep this check in Python instead.

### `create_action_item(uid: str, action_item_data: Dict[str, Any], idempotency_key: Optional[str] = None, *, document_id: Optional[str] = None, reuse_finished: bool = True, check_undo_removals: bool = False) -> str`

`@after_write('action_items')`

Create a new action item for a user.

Args:
    uid: User ID
    action_item_data: Action item data including description, dates, etc.
    idempotency_key: Optional opaque key. When supplied, the function looks
        for an existing action_item with the same key (any state) and returns
        its id without creating a new document. This makes the call safe to
        retry on flaky networks or duplicate event delivery — the previous
        behaviour silently allocated a fresh Firestore id on every call,
        producing user-visible duplicates. The key is stored on the
        document so future calls can find it. Pass a per-attempt client
        key (for example an ``Idempotency-Key`` header), not a hash of
        the description: task titles are not unique.
    document_id: Optional caller-reserved Firestore document id. Reusing
        the id returns the existing document without rewriting it, making
        a crash-retried create deterministic.
    reuse_finished: False skips completed, cancelled and superseded matches. Pass it when
        the key is derived from the task text: later tasks with the same title share that
        key, so a finished match is an earlier task, not a retry.

Returns:
    The ID of the created (or pre-existing, when idempotency_key matches)
    action item.

### `create_action_items_batch(uid: str, action_items_data: List[Dict[str, Any]], *, document_ids: Optional[List[Optional[str]]] = None, check_undo_removals: bool = False) -> List[str]`

`@after_write('action_items')`

Create multiple action items in a batch operation.

Args:
    uid: User ID
    action_items_data: List of action item data dictionaries
    document_ids: Optional per-item ids; a None entry gets a fresh Firestore id

Returns:
    List of created action item IDs

### `get_action_item(uid: str, action_item_id: str) -> Optional[Dict[str, Any]]`

Get a single action item by ID.

Args:
    uid: User ID
    action_item_id: Action item ID

Returns:
    Action item data or None if not found

### `get_action_items(uid: str, conversation_id: Optional[str] = None, completed: Optional[bool] = None, start_date: Optional[datetime] = None, end_date: Optional[datetime] = None, due_start_date: Optional[datetime] = None, due_end_date: Optional[datetime] = None, limit: Optional[int] = None, offset: int = 0, budget: Optional[ListReadBudget] = None, extra_fields: tuple[str, ...] = (), probe_filtered_legacy: bool = False) -> List[Dict[str, Any]]`

Get action items for a user with optional filters.

Default (completed=None) lists preserve active-first product order by reading the
incomplete bucket first, then the completed bucket — never a full-collection stream.
Legacy documents with missing/null ``completed`` are harvested via a separate bounded
unfiltered scan and treated as active after ``prepare_action_item_for_read``.
All paths are hard-capped so GET /v1/action-items cannot unbounded-scan under
HTTP_GET_TIMEOUT. Pagination is applied after the product sort. When
``completed`` is set, the scan budget is the page plus deleted slack
(not 2× the page). Offset is a live-item slice after that sort so it stays
aligned with Windows ``offset += items.length`` — Firestore ``offset``
counts deleted documents and would skip/duplicate across pages.
With a request ``budget`` the active, legacy, and completed queries share
that one budget — every fetched document charges it and every stream runs
under its per-RPC timeout — so the aggregate read cannot outlive the
request (#11831). Budget exhaustion stops at a bucket boundary and the
route reports ``truncated``/``has_more`` honestly.

### `normalize_action_item_description(description: str) -> str`

Public normalization seam for cross-source idempotency keys.

### `get_active_action_item_by_description(uid: str, description: str) -> Optional[Dict[str, Any]]`

Find an active (not completed, not deleted) action_item with a matching
description for the given user, or return None.

Match is case-insensitive and ignores ``[screen]`` markers and surrounding
whitespace, mirroring ``database.staged_tasks.create_staged_task``'s
dedup logic so that the staged → action_item promotion path can avoid
creating semantic duplicates.

Streams active items (typically a small bounded set per user) rather than
relying on a Firestore equality filter, because Firestore cannot do
case-insensitive matching natively without a normalized companion field.

### `get_action_items_by_conversation(uid: str, conversation_id: str, *, extra_fields: tuple[str, ...] = ()) -> List[Dict[str, Any]]`

A conversation's live action items; ``extra_fields`` widens the projection of its bucket reads.

Legacy rows harvested for a missing ``completed`` keep the plain list projection.

### `get_action_items_count_by_conversation(uid: str, conversation_id: str) -> Dict[str, int]`

Return total / completed / incomplete action-item counts for one conversation.

Uses Firestore count() aggregation with the same conversation_id predicate as
get_action_items_by_conversation, so a client can render a task-progress badge
(e.g. 2 of 3 done) without paging the items. Soft-retired items (``deleted: true``)
are hidden from the list/read paths, so they are excluded here too; otherwise the
badge would drift from what the client can list. incomplete = total - completed,
clamped at 0 so the three values stay internally consistent.

### `get_action_items_by_ids(uid: str, action_item_ids: List[str]) -> List[Dict[str, Any]]`

Get multiple action items by their IDs in a single batch operation.

Args:
    uid: User ID
    action_item_ids: List of action item IDs

Returns:
    List of action items (only those that exist), in the same order as the input IDs

### `update_action_item(uid: str, action_item_id: str, update_data: Dict[str, Any], *, expected_chat_state: Optional[Dict[str, Any]] = None) -> bool`

`@after_write('action_items')`

Update an action item.

Args:
    uid: User ID
    action_item_id: Action item ID
    update_data: Fields to update

Returns:
    True if updated successfully, False otherwise

### `restore_channel_write(uid: str, action_item_id: str, expected: Dict[str, Any], before: Optional[Dict[str, Any]]) -> bool`

`@after_write('action_items')`

Undo a channel task write only if the complete observed row is unchanged.

### `batch_update_action_items(uid: str, items: Iterable[_BatchUpdateEntry]) -> BatchMutationResult`

Missing IDs are returned explicitly. Each document update is applied
independently so a concurrent delete cannot make Firestore reject an entire
mutation after an earlier existence pre-read succeeded.

### `mark_action_item_completed(uid: str, action_item_id: str, completed: bool = True) -> bool`

Mark an action item as completed or uncompleted.

Args:
    uid: User ID
    action_item_id: Action item ID
    completed: Completion status

Returns:
    True if updated successfully, False otherwise

### `delete_action_item(uid: str, action_item_id: str) -> bool`

Delete an action item.

Args:
    uid: User ID
    action_item_id: Action item ID

Returns:
    True if deleted successfully, False otherwise

### `delete_action_items_batch(uid: str, action_item_ids: List[str]) -> List[str]`

Delete multiple action items by id, chunking into 500-op Firestore batches.

Skips per-id existence reads: batch.delete() is a no-op for missing
docs, and downstream vector + FCM cleanup are both idempotent for
unknown ids.

### `delete_action_items_for_conversation(uid: str, conversation_id: str) -> int`

Delete all action items for a specific conversation.

Args:
    uid: User ID
    conversation_id: Conversation ID

Returns:
    Number of deleted items

### `retire_action_items_for_conversation(uid: str, conversation_id: str, *, active_ids: List[str], replacements: Optional[Dict[str, str]] = None) -> int`

Soft-retire removed write-mode projections so accepted Candidate receipts keep a target.

### `batch_set_sync_requested(uid: str, item_ids: List[str]) -> None`

Mark multiple action items as sync_requested in a single batch write.

### `get_pending_apple_reminders_sync(uid: str) -> Dict[str, Any]`

Get items needing Apple Reminders sync:
- pending_export: sync_requested=True but not yet exported (FCM missed items)
- synced_items: exported to apple_reminders with apple_reminder_id (for bidirectional sync)

### `batch_sync_update_action_items(uid: str, updates: List[Dict[str, Any]]) -> BatchMutationResult`

Batch update action items during reminders sync.

Missing IDs are returned explicitly; each document update is applied
independently so a concurrent delete cannot fail the whole request after an
existence pre-read. Callers should use only updated_ids for downstream
vector/cache work.

### `unlock_all_action_items(uid: str, *, limit: Optional[int] = None) -> int`

Unlock all locked rows, or one bounded page when limit is supplied.

### `get_daily_score(uid: str, date: Optional[str] = None, tz: tzinfo = timezone.utc) -> Dict[str, Any]`

Compute productivity score for a single day from action_items.

### `get_scores(uid: str, date: Optional[str] = None, *, firestore_client: Any = None, tz: tzinfo = timezone.utc) -> Dict[str, Any]`

Compute daily, weekly, and overall scores (matching Rust backend behavior).

Takes a single date (or defaults to today) and returns:
  daily  — tasks due on that date
  weekly — tasks due in the 7 days ending on that date
  overall — all non-deleted tasks

## Internal functions

### `_check_undo_removals(user_ref: firestore.DocumentReference, items: Iterable[Dict[str, Any]], transaction: firestore.Transaction) -> None`

Fence the task association with removal of its conversation in another transaction.

### `_iter_query_pages(query: Any, *, page_size: int = _ACTION_ITEM_SCAN_PAGE_SIZE, budget: Optional[ListReadBudget] = None, transaction: Any = None) -> Iterable[Any]`

Yield a complete query result through bounded snapshot-cursor pages.

With ``transaction``, every page is read inside that transaction instead of under ``budget``.

### `_list_scan_budget(row_budget: int) -> int`

Docs to pull for one page: the page itself plus deleted slack, never 2× the page.

### `_coerce_item_datetime(val: Any, default: datetime) -> datetime`

`@overload`

### `_coerce_item_datetime(val: Any, default: None) -> Optional[datetime]`

`@overload`

### `_coerce_item_datetime(val: Any, default: Optional[datetime]) -> Optional[datetime]`

### `_action_item_list_sort_key(item: Dict[str, Any]) -> tuple`

Active-first product order (see get_action_items).

### `_stream_action_items_bounded(query: Any, *, max_docs: int, budget: Optional[ListReadBudget] = None, extra_fields: tuple[str, ...] = ()) -> tuple[List[Dict[str, Any]], int]`

Stream at most max_docs Firestore documents; skip soft-deleted rows.

Applies a field projection and a Firestore ``limit`` so the backend process
never downloads full documents past the page budget (Python ``break`` alone
still lets the client library buffer the rest of the stream). With a
request ``budget`` the stream runs under its per-RPC timeout and charges
every fetched document; budget exhaustion stops the read and the partial
bucket is returned so the route can answer truncated (#11831).

### `_apply_action_item_date_filters(query: Any, *, start_date: Optional[datetime], end_date: Optional[datetime], due_start_date: Optional[datetime], due_end_date: Optional[datetime]) -> Any`

### `_count_query(query: Any, *, budget: Optional[ListReadBudget], ledger: Optional[_LegacyCompletionProbeLedger] = None) -> tuple[int, int]`

Return an aggregation count and its Firestore read charge.

Firestore bills count aggregations at one document read per batch of up to
1,000 matching index entries, with a one-read minimum. The request budget
and the existing family metric must include those reads even though no
document snapshot crosses the wire.

### `_probe_legacy_completion_rows(query: Any, *, budget: Optional[ListReadBudget], ledger: Optional[_LegacyCompletionProbeLedger] = None) -> _LegacyCompletionProbe`

Cheaply determine whether the default list needs its compatibility scan.

Current writers stamp ``completed`` as a concrete bool. Legacy/partial rows
may omit it or store null, and Firestore equality filters exclude both. A
broad compatibility scan used to run whenever the active bucket did not
fill the requested page, even when every row was canonical.

Count the bool-valued index entries first, then the whole collection. If the
counts differ, the old scan remains authoritative. Canonical-first ordering
is deliberate: a concurrent insert between the counts can only cause an
unnecessary scan, not suppress a pre-existing legacy row.

### `_harvest_legacy_docs(base_query_fn, budget, need, seen, active, can_probe_legacy, probe_query_fn = None)`

### `_normalize_description(desc: Optional[str]) -> str`

Normalize a task description for case-insensitive duplicate matching.

Strips whitespace + the legacy ``[screen]`` prefix/suffix marker that the
AI promotion pipeline used to add to AI-generated tasks (still appears in
historical data and on tasks that round-tripped through ``migrate_ai_tasks``).

### `_unchanged_action_item_patch(current: Dict[str, Any], patch: Dict[str, Any]) -> bool`

Use only an already-required read; absent fields still need a write.

Structured values, untrusted subclasses, explicit timestamp touches,
transforms and conditional chat edits keep the ordinary write path. Python
collection equality can conflate nested bool/int values; do not trust it.
Only a current-derived SDK completion timestamp may match by identity.
SDK invalidation remains mandatory for every commit.

### `_purge_proactivity_source(uid: str, item_id: str) -> None`

### `_record_followup_completion(uid: str, task_id: str) -> None`
