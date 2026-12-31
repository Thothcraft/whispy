# `routers.spaces`

<small>`routers/spaces.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/spaces.py)</small>

Default-off HTTP transport for space-scoped cell synchronization.

## class `_EnabledSpaceRoute(APIRoute)` *(internal)*

### `get_route_handler(self)`

## Functions

### `changes(sid: str, cursor: int = Query(0, ge=0), limit: int = Query(200, ge=1, le=500), uid: str = Depends(auth.with_rate_limit(auth.get_current_user_uid, 'spaces:changes')))`

`@router.get('/v1/spaces/{sid}/changes', tags=['spaces'], response_model=SpaceChangesResponse)`

### `snapshot(sid: str, limit: int = Query(200, ge=1, le=500), since: int = Query(0, ge=0), page_token: str | None = None, uid: str = Depends(_snapshot_uid))`

`@router.get('/v1/spaces/{sid}/snapshot', tags=['spaces'], response_model=SpaceSnapshotResponse)`

Set the post-snapshot cursor to page 1's head, never the last page's head.
Restart the snapshot if epoch changes between pages; then pull from that
first head to catch concurrent updates, including rows on earlier pages.
Apply rows and deletion entries on every page, including snapshot?since.

### `mutations(sid: str, request: SpaceMutationRequest, http_request: Request, uid: str = Depends(auth.with_rate_limit(auth.get_current_user_uid, 'spaces:mutations')))`

`@router.post('/v1/spaces/{sid}/mutations', tags=['spaces'], response_model=SpaceMutationResponse, responses={409: {'model': SpaceMutationConflictResponse}})`

### `cursors(sid: str, request: SpaceCursorRequest, uid: str = Depends(auth.with_rate_limit(auth.get_current_user_uid, 'spaces:cursors')))`

`@router.post('/v1/spaces/{sid}/cursors', tags=['spaces'], response_model=SpaceCursorResponse)`

## Internal functions

### `_require_enabled()`

### `_directory_unavailable()`

### `_serving_space(sid: str, uid: str)`

### `_cell_errors()`

`@contextmanager`

### `_page_signature(sid: str, since: int, after: list[str]) -> str`

### `_encode_page_token(token: str, sid: str, since: int) -> str`

### `_decode_page_token(token: str | None, sid: str, since: int) -> tuple[str, str] | None`

### `_snapshot_uid(sid: str, since: int = Query(0, ge=0), page_token: str | None = None, uid: str = Depends(auth.get_current_user_uid)) -> str`
