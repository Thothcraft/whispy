# `routers.pending_work`

<small>`routers/pending_work.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/pending_work.py)</small>

Filter-independent processing projection and owner-only recovery endpoints.

## Functions

### `pending_work(uid: str = Depends(auth.get_current_user_uid), channel: Optional[str] = Header(None, alias=APP_CHANNEL_HEADER), home_ownership: Optional[str] = Header(None, alias=home_processing.OWNERSHIP_HEADER))`

`@router.get('/v1/pending-work', response_model=PendingWorkSnapshot, response_model_exclude_unset=True)`

### `attention_items(uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/attention-items', response_model=AttentionItemsPage)`

### `retry_all(request: RetryAllRequest, background_tasks: BackgroundTasks, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/attention-items/retry-all', response_model=AttentionRetryAllResponse)`

### `seen(request: SeenRequest, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/attention-items/seen', status_code=204, response_class=Response, response_model=None)`

### `retry(item_id: str, background_tasks: BackgroundTasks, uid: str = Depends(auth.get_current_user_uid), idempotency_key: str | None = Header(default=None, alias='Idempotency-Key'))`

`@router.post('/v1/attention-items/{item_id}/retry', response_model=AttentionRetryResponse)`

### `dismiss(item_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/attention-items/{item_id}/dismiss', status_code=204, response_class=Response, response_model=None)`

## Internal functions

### `_operation_response(operation: dict[str, Any]) -> dict[str, Any]`

### `_run(uid: str, item_id: str, operation: dict[str, Any], background_tasks: BackgroundTasks) -> None`

### `_claim_item(uid: str, item_id: str, idempotency_key: str | None = None) -> tuple[dict[str, Any], bool]`
