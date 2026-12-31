# `routers.memories`

<small>`routers/memories.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/memories.py)</small>

**`MEMORIES_BATCH_MAX`** = `100`

**`MEMORIES_BATCH_DELETE_MAX`** = `100`

**`_MEMORY_CANONICAL_LIFECYCLE_EXPOSED_HEADER`** = `'X-Omi-Memory-Canonical-Lifecycle-Exposed'`

**`_MEMORY_DEVICE_SCOPE_SUPPORTED_HEADER`** = `'X-Omi-Memory-Device-Scope-Supported'`

**`_MEMORY_DEFAULT_DELETE_SUPPORTED_HEADER`** = `'X-Omi-Memory-Default-Delete-Supported'`

**`_MEMORY_NEXT_CURSOR_HEADER`** = `'X-Omi-Memory-Next-Cursor'`

**`_LEDGER_HISTORY_CURSOR_PREFIX`** = `'umh'`

**`_LEDGER_HISTORY_CURSOR_VERSION`** = `1`

**`MAX_EXTRACT_TEXT_CHARS`** = `40000`

**`MAX_EXISTING_MEMORY_CHARS`** = `1000`


## class `MemoriesRoute(APIRoute)`

Log every handler-emitted 503, including cursor and mutation paths.

### `__init__(self, path: str, endpoint: Callable[..., Any], **kwargs: Any) -> None`

## class `MemoryMutationResponse(BaseModel)`

- **`status`** = `str`

## class `MemoryEditResponse(MemoryMutationResponse)`

Additive authoritative readback for edits that replace a ledger row.

- **`memory`** = `Optional[MemoryDB]`

## class `MemoryValueRequest(BaseModel)`

Canonical body for single-value memory mutations.

- **`model_config`** = `{'extra': 'forbid'}`
- **`value`** = `str`

## class `MemoryRevertRequest(BaseModel)`

Retry-stable client intent for one append-only history restore.

- **`model_config`** = `{'extra': 'forbid'}`
- **`operation_id`** = `uuid.UUID`

## class `MemoryReadStatusRequest(BaseModel)`

Durable UI read/dismiss mutation for a single memory.

- **`model_config`** = `{'extra': 'forbid'}`
- **`is_read`** = `Optional[bool]`
- **`is_dismissed`** = `Optional[bool]`

## class `ReviewResolutionResponse(BaseModel)`

- **`model_config`** = `{'extra': 'allow'}`
- **`status`** = `str`

## class `BatchMemoriesRequest(BaseModel)`

- **`memories`** = `List[Memory]`

## class `BatchMemoriesResponse(BaseModel)`

- **`memories`** = `List[MemoryDB]`
- **`created_count`** = `int`

## class `BatchDeleteMemoriesRequest(BaseModel)`

- **`memory_ids`** = `List[str]`

## class `ReviewResolutionRequest(BaseModel)`

- **`decision`** = `str`
- **`correction`** = `Optional[Dict[str, Any]]`
- **`reason`** = `str`
- **`current_veracity`** = `Optional[float]`

## class `ExtractMemoryLogRequest(BaseModel)`

- **`model_config`** = `{'extra': 'forbid'}`
- **`text`** = `str`
- **`text_source`** = `str`
- **`existing_memories`** = `List[str]`

## class `ExtractMemoryLogResponse(BaseModel)`

- **`model_config`** = `{'extra': 'forbid'}`
- **`memories`** = `List[str]`
- **`profile`** = `str`

## class `MemoryReviewItemResponse(BaseModel)`

- **`model_config`** = `{'extra': 'allow'}`
- **`review_id`** = `str`
- **`status`** = `str`

## Functions

### `async extract_memory_log(body: ExtractMemoryLogRequest, uid: str = Depends(cast(Callable[..., str], _auth_module.with_rate_limit(auth.get_current_user_uid, 'memories:extract'))), http_request: Request = None)`

`@router.post('/v1/memories/extract', tags=['memories'], response_model=ExtractMemoryLogResponse)`

Return-only memory-log extraction through the managed memories feature (OpenRouter Luna).

Does not write Firestore. Desktop onboarding/import should call this instead of inventing
memories via Anthropic Haiku chat completions, then persist via the normal memory write APIs.

### `async create_memory(request: Request, memory: Memory, uid: str = Depends(cast(Callable[..., str], _auth_module.with_rate_limit(auth.get_current_user_uid, 'memories:create'))))`

`@router.post('/v3/memories', tags=['memories'], response_model=MemoryDB)`

### `async create_memories_batch(request_context: Request, request: BatchMemoriesRequest, uid: str = Depends(cast(Callable[..., str], _auth_module.with_rate_limit(auth.get_current_user_uid, 'memories:batch'))))`

`@router.post('/v3/memories/batch', tags=['memories'], response_model=BatchMemoriesResponse)`

### `async create_memory_import_batch(request: MemoryImportBatchRequest, uid: str = Depends(cast(Callable[..., str], _auth_module.with_rate_limit(auth.get_current_user_uid, 'memory_imports:batch'))), http_request: Request = None)`

`@router.post('/v3/memory-imports/batch', tags=['memories'], response_model=MemoryImportBatchResponse)`

Ingest imported source artifacts without creating product memories.

Importers produce durable evidence. Candidate extraction, acceptance,
promotion, vector sync, keyword sync, and KG extraction are backend-owned
later stages.

### `get_memories(response: Response, request: Request = None, limit: int = 100, offset: int = 0, cursor: Optional[str] = None, include_archive: bool = Query(False, description='When true, include Archive-tier memories that are otherwise excluded from default reads.'), device_scope: str = Query('all'), client_device_id: Optional[str] = Query(None), view: str = 'released', as_of: Optional[datetime] = None, uid: str = Depends(auth.get_current_user_uid), x_app_platform: str = Header(None, alias='X-App-Platform'), x_device_id_hash: str = Header(None, alias='X-Device-Id-Hash'))`

`@router.get('/v3/memories', tags=['memories'], response_model=List[MemoryDB])`

List memories, newest first, as a bare JSON array.

Large accounts can outrun the request budget; such reads return an honest
partial array with the ``X-Omi-List-Truncated: true`` header and no
``X-Omi-Memory-Next-Cursor`` instead of a bare middleware 504 (#11831).

### `get_ledger_history(response: Response, request: Request = None, limit: int = 100, offset: int = 0, cursor: Optional[str] = None, uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v3/memories/ledger-history', tags=['memories'], response_model=List[MemoryDB])`

Return explicit owner-scoped rejected and closed ledger rows.

``GET /v3/memories`` remains the current product view and continues to
filter these rows.  This history endpoint is intentionally read-only and
canonical-only; it returns rows newest-first by ``updated_at`` then
``memory_id`` (``limit`` is capped at 500 and the compatibility
``offset + limit`` window at 5000).  The provider window is bounded to 500
rows plus one sentinel.  When available, the sentinel becomes an
owner-bound signed keyset cursor in ``X-Omi-Memory-Next-Cursor``; an
incomplete provider/budget window is also marked with
``X-Omi-List-Truncated: true``.  Tombstoned and hidden rows are never
resurrected for history UI.

### `list_memory_review_queue(status: str = Query('pending'), limit: int = Query(100, ge=1, le=500), uid: str = Depends(cast(Callable[..., str], _auth_module.with_rate_limit(auth.get_current_user_uid, 'memories:review'))))`

`@router.get('/v3/memories/review-queue', tags=['memories'], response_model=List[Dict[str, Any]])`

### `get_memory_review_item(review_id: str, uid: str = Depends(auth.with_rate_limit(auth.get_current_user_uid, 'memories:review')))`

`@router.get('/v3/memories/review-queue/{review_id}', response_model=MemoryReviewItemResponse, tags=['memories'])`

Fetch a single memory review conflict by id.

The list endpoint only returns conflicts in the 'pending' status, so once a conflict is
resolved it can no longer be retrieved. This fetches any of the user's review conflicts
by id regardless of status, returning 404 if it does not exist.

### `resolve_memory_review_item(review_id: str, request: ReviewResolutionRequest, uid: str = Depends(cast(Callable[..., str], _auth_module.with_rate_limit(auth.get_current_user_uid, 'memories:review'))))`

`@router.post('/v3/memories/review-queue/{review_id}/resolve', tags=['memories'], response_model=ReviewResolutionResponse)`

### `delete_memories_batch(data: BatchDeleteMemoriesRequest, uid: str = Depends(cast(Callable[..., str], _auth_module.with_rate_limit(auth.get_current_user_uid, 'memories:delete_batch'))), http_request: Request = None)`

`@router.delete('/v3/memories/batch', tags=['memories'], response_model=MemoryMutationResponse)`

Delete up to MEMORIES_BATCH_MAX memories in one request.

Replaces the N concurrent DELETE /v3/memories/{id} calls the web UI used to fan out
on bulk selection, which blew through the per-UID rate limiter and 429'd.

Authorization parity with DELETE /v3/memories/{memory_id}: every requested id is
validated with the SAME business rules as the single-delete path. Validation is
all-or-nothing — if any id fails, nothing is deleted, so the batch route can never
bypass the single-delete guardrails (missing/not-owned -> 404, locked paid-plan
memory -> 402).

### `delete_memory(memory_id: str, uid: str = Depends(cast(Callable[..., str], _auth_module.with_rate_limit(auth.get_current_user_uid, 'memories:delete'))), http_request: Request = None)`

`@router.delete('/v3/memories/{memory_id}', tags=['memories'], response_model=MemoryMutationResponse)`

### `delete_memories(scope: Literal['all', 'default'] = Query('all', description='Delete all memories or only default-access Short-term and Long-term memories.'), uid: str = Depends(cast(Callable[..., str], _auth_module.with_rate_limit(auth.get_current_user_uid, 'memories:delete_all'))), http_request: Request = None)`

`@router.delete('/v3/memories', tags=['memories'], response_model=MemoryMutationResponse)`

### `review_memory(memory_id: str, value: bool, uid: str = Depends(cast(Callable[..., str], _auth_module.with_rate_limit(auth.get_current_user_uid, 'memories:modify'))), http_request: Request = None)`

`@router.post('/v3/memories/{memory_id}/review', tags=['memories'], response_model=MemoryMutationResponse)`

### `revert_memory(memory_id: str, request: MemoryRevertRequest, response: Response, uid: str = Depends(cast(Callable[..., str], _auth_module.with_rate_limit(auth.get_current_user_uid, 'memories:modify'))))`

`@router.post('/v3/memories/{memory_id}/revert', tags=['memories'], response_model=MemoryEditResponse)`

Append a fresh current fact from one closed ledger history row.

### `edit_memory(memory_id: str, request: Optional[MemoryValueRequest] = Body(default=None), value: Optional[str] = Query(default=None, deprecated=True, description="Deprecated; send JSON body {'value': ...} instead"), uid: str = Depends(cast(Callable[..., str], _auth_module.with_rate_limit(auth.get_current_user_uid, 'memories:modify'))), http_request: Request = None)`

`@router.patch('/v3/memories/{memory_id}', tags=['memories'], response_model=MemoryEditResponse, response_model_exclude_none=True)`

### `update_memory_visibility(memory_id: str, request: Optional[MemoryValueRequest] = Body(default=None), value: Optional[str] = Query(default=None, deprecated=True, description="Deprecated; send JSON body {'value': ...} instead"), uid: str = Depends(cast(Callable[..., str], _auth_module.with_rate_limit(auth.get_current_user_uid, 'memories:modify'))), http_request: Request = None)`

`@router.patch('/v3/memories/{memory_id}/visibility', tags=['memories'], response_model=MemoryMutationResponse)`

### `update_memory_read_status(memory_id: str, request: MemoryReadStatusRequest, uid: str = Depends(cast(Callable[..., str], _auth_module.with_rate_limit(auth.get_current_user_uid, 'memories:modify'))), http_request: Request = None)`

`@router.patch('/v3/memories/{memory_id}/read', tags=['memories'], response_model=MemoryDB)`

Persist durable insight/memory read and dismiss state for desktop clients.

### `update_memory_baseline(memory_id: str, value: bool, uid: str = Depends(auth.with_rate_limit(auth.get_current_user_uid, 'memories:modify')), http_request: Request = None)`

`@router.patch('/v3/memories/{memory_id}/baseline', tags=['memories'], response_model=MemoryMutationResponse)`

Preserve the released baseline flag through universal memory authority.

## Internal functions

### `_sanitize_memories_error(exc: Exception, fallback: str) -> str`

Sanitize query parameter and temporal view error details while preserving debug logging.

### `_normalize_memory_list_cursor(cursor: Optional[str]) -> Optional[str]`

Treat missing/blank cursor as first-page so ``?cursor=`` cannot skip the fallback.

### `_encode_ledger_history_cursor(uid: str, start_after: tuple[datetime, str]) -> Optional[str]`

Sign a bounded canonical-history provider keyset for UI continuation.

### `_decode_ledger_history_cursor(cursor: str, uid: str) -> tuple[datetime, str]`

Validate one owner-bound history provider keyset cursor.

### `_parity_memory_payload(memories: List[MemoryDB]) -> list[dict[str, Any]]`

Small, redaction-ready accepted-memory view for restricted dev cassettes.

### `_start_memory_parity_capture(uid: str, *, source: str, session_id: str, memories: List[MemoryDB]) -> SurfaceParityCapture`

### `_finish_memory_parity_capture(capture: SurfaceParityCapture, memories: List[MemoryDB]) -> None`

### `async _guard_import_memory_write(request: Request, *, endpoint: str, uid: str) -> None`

### `_memory_response(memory: MemoryDB) -> JSONResponse`

Serialize the universal memory contract for released clients.

### `_resolve_get_memories_device_scope(device_scope: str, client_device_id: Optional[str], *, x_app_platform: Optional[str], x_device_id_hash: Optional[str]) -> DeviceScopeRequest`

### `_validate_device_scope_request(device_scope: str, resolved_device_id: Optional[str]) -> None`

Fail closed at the HTTP boundary when scoped filtering lacks a device id.

Agents and API clients get an explicit 400 (not silent unfiltered data) so they
can supply X-App-Platform / X-Device-Id-Hash or client_device_id as needed.

### `_set_device_scope_capability_header(http_response: Response, *, supported: bool) -> None`

### `_set_canonical_lifecycle_exposure_header(http_response: Response, *, exposed: bool) -> None`

### `_set_default_delete_capability_header(http_response: Response, *, supported: bool) -> None`

### `_validate_mutable_memory(uid: str, memory_id: str, *, db_client: Any) -> MemoryPayload`
