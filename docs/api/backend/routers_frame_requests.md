# `routers.frame_requests`

<small>`routers/frame_requests.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/frame_requests.py)</small>

Authenticated, fail-closed frame-request queue endpoints.

The queue delivers metadata only. A desktop device receives bounded requests
through screen sync, claims them, and uploads pixels through the owner-fenced
multipart route; conversation deletion owns permanent attached evidence.

**`_ALLOWED_IMAGE_FORMATS`** = `{'JPEG': 'image/jpeg', 'PNG': 'image/png', 'WEBP': 'image/webp'}`

**`_MAX_IMAGE_PIXELS`** = `25000000`

**`_MAX_EGRESS_DIMENSION`** = `1920`

**`_MAX_EGRESS_PIXELS`** = `2500000`


## Functions

### `get_conversation_photo_image(conversation_id: str, photo_id: str, uid: str = Depends(with_rate_limit(get_current_user_uid, 'frame_requests:read'))) -> Response`

`@router.get('/v1/conversations/{conversation_id}/photos/{photo_id}/image', response_class=Response, tags=['conversations'], responses={200: {'content': {'image/jpeg': {'schema': {'type': 'string', 'format': 'binary'}}, 'image/png': {'schema': {'type': 'string', 'format': 'binary'}}, 'image/webp': {'schema': {'type': 'string', 'format': 'binary'}}}}})`

Serve owner-authorized frame evidence from conversation-lifetime storage.

### `async create_frame_request(request: CreateFrameRequest, uid: str = Depends(with_rate_limit(get_current_user_uid, 'frame_requests:write'))) -> FrameRequestEnvelope`

`@router.post('/v1/frame-requests', response_model=FrameRequestEnvelope)`

### `async get_frame_request_status(request_id: str, account_generation: int = Query(default=0, ge=0), uid: str = Depends(with_rate_limit(get_current_user_uid, 'frame_requests:read'))) -> FrameRequestEnvelope`

`@router.get('/v1/frame-requests/status/{request_id}', response_model=FrameRequestEnvelope)`

Return honest owner-scoped lifecycle state without exposing pixels.

### `async get_pending_frame_requests(device_id: str = Query(min_length=1, max_length=256), account_generation: int = Query(default=0, ge=0), limit: int = Query(default=32, ge=1, le=32), uid: str = Depends(with_rate_limit(get_current_user_uid, 'frame_requests:read'))) -> FrameRequestBatch`

`@router.get('/v1/frame-requests/pending', response_model=FrameRequestBatch)`

### `async update_frame_request_state(request_id: str, update: FrameRequestStateUpdate, uid: str = Depends(with_rate_limit(get_current_user_uid, 'frame_requests:write'))) -> FrameRequestEnvelope`

`@router.post('/v1/frame-requests/{request_id}/state', response_model=FrameRequestEnvelope)`

### `async upload_frame_request(request_id: str, device_id: str, account_generation: int, file: UploadFile = File(...), uid: str = Depends(with_rate_limit(get_current_user_uid, 'frame_requests:upload'))) -> FrameRequestEnvelope`

`@router.post('/v1/frame-requests/{request_id}/upload', response_model=FrameRequestEnvelope)`

Store an owner-authorized pixel and then commit its bounded metadata.

### `async promote_frame_request(request_id: str, promotion: FrameRequestPromotion, uid: str = Depends(with_rate_limit(get_current_user_uid, 'frame_requests:write'))) -> FrameRequestEnvelope`

`@router.post('/v1/frame-requests/{request_id}/promote', response_model=FrameRequestEnvelope)`

Promote uploaded pixels into conversation-lifetime photo evidence.

## Internal functions

### `_sanitize_frame_request_error(exc: Exception, fallback: str) -> str`

### `_validated_image_content_type(payload: bytes) -> str`

Decode enough image structure to reject spoofed or decompression-bomb uploads.

### `_canonicalize_frame_image(payload: bytes) -> bytes`

Strip metadata and bound the exact bytes persisted and sent to vision.

### `_record_frame_lifecycle(uid: str, event: str, *, state: FrameRequestState, started: float, byte_count: int = 0) -> None`

Emit content-free bounded outcome/latency telemetry.

### `async _authorize(uid: str, account_generation: int) -> None`

### `async _reconcile_uploaded_object(uid: str, request_id: str, *, device_id: str, account_generation: int, storage_id: str, byte_count: int, content_type: str | None) -> FrameRequest | None`
