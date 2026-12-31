# `routers.action_items`

<small>`routers/action_items.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/action_items.py)</small>

## class `ActionItemIdsResponse(BaseModel)`

- **`ids`** = `List[str]`
- **`completed_scope`** = `Optional[bool]`

## class `BatchMutationResponse(BaseModel)`

- **`status`** = `str`
- **`updated_count`** = `int`
- **`updated_ids`** = `Optional[List[str]]`
- **`missing_ids`** = `Optional[List[str]]`
- **`noop_ids`** = `Optional[List[str]]`
- **`locked_ids`** = `Optional[List[str]]`

## class `BatchDeleteActionItemsResponse(BaseModel)`

- **`status`** = `str`
- **`deleted_count`** = `int`
- **`deleted_ids`** = `List[str]`

## class `BatchCreateActionItemsResponse(BaseModel)`

- **`action_items`** = `List[ActionItemResponse]`
- **`created_count`** = `int`

## class `ShareActionItemsResponse(BaseModel)`

- **`url`** = `str`
- **`token`** = `str`

## class `SharedActionItemPreview(BaseModel)`

- **`description`** = `str`
- **`due_at`** = `Optional[datetime]`

## class `SharedActionItemsResponse(BaseModel)`

- **`sender_name`** = `str`
- **`tasks`** = `List[SharedActionItemPreview]`
- **`count`** = `int`

## class `AcceptSharedActionItemsResponse(BaseModel)`

- **`created`** = `List[str]`
- **`count`** = `int`

## class `BatchUpdateActionItemEntry(BaseModel)`

- **`id`** = `str`
- **`sort_order`** = `Optional[int]`
- **`indent_level`** = `Optional[int]`

## class `BatchUpdateActionItemsRequest(BaseModel)`

- **`items`** = `List[BatchUpdateActionItemEntry]`

## class `SyncBatchItem(BaseModel)`

- **`id`** = `str`
- **`description`** = `Optional[str]`
- **`completed`** = `Optional[bool]`
- **`due_at`** = `Optional[datetime]`
- **`exported`** = `Optional[bool]`
- **`export_platform`** = `Optional[str]`
- **`apple_reminder_id`** = `Optional[str]`

## class `SyncBatchRequest(BaseModel)`

- **`items`** = `List[SyncBatchItem]`

## class `BatchDeleteActionItemsRequest(BaseModel)`

- **`ids`** = `List[str]`

## class `ConversationActionItemsCountResponse(BaseModel)`

- **`total`** = `int`
- **`completed`** = `int`
- **`incomplete`** = `int`

## class `ConversationActionItemsDeleteResponse(BaseModel)`

- **`status`** = `str`
- **`deleted_count`** = `int`

## class `ShareTasksRequest(BaseModel)`

- **`task_ids`** = `List[str]`

## class `AcceptSharedTasksRequest(BaseModel)`

- **`token`** = `str`

## Functions

### `batch_update_action_items(request: BatchUpdateActionItemsRequest, uid: str = Depends(auth.get_current_user_uid))`

`@router.patch('/v1/action-items/batch', response_model=BatchMutationResponse, response_model_exclude_none=True, tags=['action-items'])`

Batch update sort_order and indent_level for multiple action items.

### `get_pending_sync_items(platform: str = Query('apple_reminders', description='Sync platform'), uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/action-items/pending-sync', response_model=PendingSyncResponse, tags=['action-items'])`

Get action items that need sync: pending export + already synced items for bidirectional sync.

### `sync_batch_update(request: SyncBatchRequest, uid: str = Depends(auth.get_current_user_uid))`

`@router.patch('/v1/action-items/sync-batch', response_model=BatchMutationResponse, response_model_exclude_none=True, tags=['action-items'])`

Batch update action items during reminders sync. Single Firestore batch commit.

### `create_action_item(request: ActionItemCreateRequest, uid: str = Depends(auth.get_current_user_uid), idempotency_key: Annotated[Optional[str], Header(alias='Idempotency-Key', max_length=256)] = None, http_request: Request = None)`

`@router.post('/v1/action-items', response_model=ActionItemResponse, tags=['action-items'])`

Create a new action item.

Idempotent only when the client sends ``Idempotency-Key``. Two creates
with the same description (and different keys, or no key) are two tasks.

### `get_action_items(request: Request = None, response: Response = None, limit: int = Query(50, ge=1, le=500, description='Maximum number of action items to return'), offset: int = Query(0, ge=0, description='Number of action items to skip'), completed: Optional[bool] = Query(None, description='Filter by completion status'), conversation_id: Optional[str] = Query(None, description='Filter by conversation ID'), start_date: Optional[datetime] = Query(None, description='Filter by creation start date (inclusive)'), end_date: Optional[datetime] = Query(None, description='Filter by creation end date (inclusive)'), due_start_date: Optional[datetime] = Query(None, description='Filter by due start date (inclusive)'), due_end_date: Optional[datetime] = Query(None, description='Filter by due end date (inclusive)'), uid: str = Depends(auth.with_rate_limit(auth.get_current_user_uid, 'action_items:list')))`

`@router.get('/v1/action-items', response_model=ActionItemsResponse, tags=['action-items'])`

Get action items for the current user.

Large accounts can outrun the request budget; such reads return the honest
partial page with ``truncated=true``, ``has_more=true``, and the
``X-Omi-List-Truncated: true`` header instead of a bare middleware 504
(#11831).

### `search_action_items(query: str = Query(..., min_length=1, description='Search query'), limit: int = Query(10, ge=1, le=50, description='Maximum results'), uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/action-items/search', response_model=ActionItemsSearchResponse, tags=['action-items'])`

Semantic search across action items using vector similarity.

### `list_action_item_ids(completed: Optional[bool] = Query(None, description='When present, return only non-deleted IDs in this completion bucket'), uid: str = Depends(auth.get_current_user_uid), request: Request = None, response: Response = None)`

`@router.get('/v1/action-items/ids', response_model=ActionItemIdsResponse, tags=['action-items'])`

Return the user's action-item IDs (lightweight reconciliation).

Without ``completed``: returns every ID with no field reads — the cheapest
way for a client to know which tasks it has without paging the full list.

With ``completed``: returns only non-deleted IDs in the requested bucket. The
``completed`` bucket is filtered server-side; only documents in that bucket are
streamed (a two-field ``completed``, ``deleted`` projection), and the ``deleted``
exclusion is still applied in Python since Firestore equality filters would drop
undeleted rows that have no ``deleted`` field.

Declared before /v1/action-items/{action_item_id} so the static path is not
captured as an action item id.

### `get_action_item(action_item_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/action-items/{action_item_id}', response_model=ActionItemResponse, tags=['action-items'])`

Get a specific action item by ID.

### `update_action_item(action_item_id: str, request: ActionItemUpdateRequest, uid: str = Depends(auth.get_current_user_uid), http_request: Request = None)`

`@router.patch('/v1/action-items/{action_item_id}', response_model=ActionItemResponse, tags=['action-items'])`

Update an action item.

### `toggle_action_item_completion(action_item_id: str, completed: bool = Query(description='Whether to mark as completed or not'), uid: str = Depends(auth.get_current_user_uid), http_request: Request = None)`

`@router.patch('/v1/action-items/{action_item_id}/completed', response_model=ActionItemResponse, tags=['action-items'])`

Mark an action item as completed or uncompleted.

### `delete_action_item(action_item_id: str, uid: str = Depends(auth.get_current_user_uid), http_request: Request = None)`

`@router.delete('/v1/action-items/{action_item_id}', status_code=204, tags=['action-items'])`

Delete an action item.

### `batch_delete_action_items(request: BatchDeleteActionItemsRequest, uid: str = Depends(auth.get_current_user_uid), http_request: Request = None)`

`@router.post('/v1/action-items/batch-delete', response_model=BatchDeleteActionItemsResponse, tags=['action-items'])`

Delete multiple action items in one request.

Firestore deletes go through chunked batched commits in the DB layer; the
vector store delete and the FCM cancellation message both use their batch
helpers — no per-id loop on this hot path.

### `get_conversation_action_items(conversation_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/conversations/{conversation_id}/action-items', response_model=ConversationActionItemsResponse, tags=['action-items'])`

Get all action items for a specific conversation.

### `get_conversation_action_items_count(conversation_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/conversations/{conversation_id}/action-items/count', response_model=ConversationActionItemsCountResponse, tags=['action-items'])`

Return total / completed / incomplete action-item counts for one conversation.

A task-progress badge (e.g. 2 of 3 done) for a conversation without paging its items.

### `delete_conversation_action_items(conversation_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.delete('/v1/conversations/{conversation_id}/action-items', response_model=ConversationActionItemsDeleteResponse, tags=['action-items'])`

Delete all action items for a specific conversation.

### `create_action_items_batch(action_items: List[ActionItemCreateRequest], uid: str = Depends(auth.get_current_user_uid), http_request: Request = None)`

`@router.post('/v1/action-items/batch', response_model=BatchCreateActionItemsResponse, tags=['action-items'])`

Create multiple action items in a batch.

### `share_action_items(request: ShareTasksRequest, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/action-items/share', response_model=ShareActionItemsResponse, tags=['action-items'])`

Create a shareable link for selected action items.

### `get_shared_action_items(token: str)`

`@router.get('/v1/action-items/shared/{token}', response_model=SharedActionItemsResponse, tags=['action-items'])`

Public endpoint — get shared task preview (no auth required).

### `accept_shared_action_items(request: AcceptSharedTasksRequest, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/action-items/accept', response_model=AcceptSharedActionItemsResponse, tags=['action-items'])`

Save shared tasks to the recipient's task list.

## Internal functions

### `_batch_mutation_response(result, *, locked_ids: Optional[set[str]] = None) -> dict`

Preserve legacy success shape unless there is partial-outcome detail.

Mobile clients historically treat batch endpoints as boolean success paths,
and the hermetic e2e harness pins that happy-path contract. Missing/no-op
details are only emitted when they carry actionable information.

### `_safe_action_item_responses(items, *, uid: str = '', context: str = '') -> List[ActionItemResponse]`

Build ActionItemResponse objects from raw records, skipping any that fail
validation so one malformed or legacy item cannot 500 a whole list endpoint.

### `_schedule_action_item_reminder(uid: str, action_item_id: str, description: str, due_at: datetime, *, completed: bool = False, status: Optional[str] = None, deleted: bool = False) -> None`

### `_get_valid_action_item(uid: str, action_item_id: str) -> dict`

### `_client_idempotency_key(raw: Optional[str]) -> Optional[str]`

Return a caller-supplied retry key, or None to always insert.

Task titles are not unique: hashing the description treated a second
"Buy milk" as a retry of the first and returned the existing document
(same due date, gone after reload). Real retries must send their own
``Idempotency-Key``.

### `_ensure_aware(value: datetime) -> datetime`

### `_action_items_list_cache_params(*, uid: str = '', limit: int, offset: int, completed: Optional[bool], conversation_id: Optional[str], start_date: Optional[datetime], end_date: Optional[datetime], due_start_date: Optional[datetime], due_end_date: Optional[datetime]) -> Optional[dict]`

Cacheable request shape, or None when this request must not be cached.

The default path caches only the unfiltered listing (98.6% of the older
measured traffic was ``limit=500&offset=0&completed=true|false``). The
action_items_page cohort also caches exact date/conversation predicates;
every page shares the existing write-bumped invalidation version.

### `_serve_action_items_list_from_cache(uid: str, *, request: Optional[Request], limit: int, offset: int, completed: Optional[bool], conversation_id: Optional[str], start_date: Optional[datetime], end_date: Optional[datetime], due_start_date: Optional[datetime], due_end_date: Optional[datetime])`

Return a 304 or a cached 200 when one is available, else None.

Both return paths read **zero** Firestore documents — that is the entire
point of this function and what the ``omi_action_items_list_cache_total``
counter proves after a deploy.

### `_store_action_items_list_in_cache(uid: str, body: dict, *, etag: str, expected_version: Optional[int] = None, limit: int, offset: int, completed: Optional[bool], conversation_id: Optional[str], start_date: Optional[datetime], end_date: Optional[datetime], due_start_date: Optional[datetime], due_end_date: Optional[datetime]) -> None`
