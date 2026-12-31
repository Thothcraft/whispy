# `database.frame_requests`

<small>`database/frame_requests.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/frame_requests.py)</small>

Firestore adapter for the bounded frame-request queue.

All documents live under the authenticated user's namespace.  The adapter
stores frame metadata and upload references only; it never accepts or emits
pixel bytes.  The pure policy module owns lifecycle and quota rules.

**`USERS_COLLECTION`** = `'users'`

**`FRAME_REQUESTS_COLLECTION`** = `'frame_requests'`

**`FRAME_UPLOAD_ORPHANS_COLLECTION`** = `'frame_upload_orphans'`

**`FRAME_DELETION_OUTBOX_COLLECTION`** = `'frame_deletion_outbox'`

**`FRAME_VISION_RECEIPTS_COLLECTION`** = `'frame_vision_receipts'`


## class `FrameRequestQuotaExceeded(ValueError)`

Enqueue refused because the device's pending work is at quota.

## class `FrameCleanupPage`

Decorators: `dataclass(frozen=True)`

- **`processed`** = `int`
- **`cleaned`** = `int`

## Functions

### `persist_conversation_frame_deletion_outbox(uid: str, conversation_id: str, storage_ids: list[str], *, now: datetime | None = None, firestore_client: Any | None = None) -> None`

Durably record every object before its owning conversation is removed.

### `acknowledge_conversation_frame_deletion(uid: str, conversation_id: str, storage_id: str, *, firestore_client: Any | None = None) -> None`

### `cleanup_conversation_frame_deletion_outbox(uid: str, *, delete_storage: Callable[[str], None], now: datetime | None = None, limit: int = FRAME_REQUEST_MAX_BATCH, firestore_client: Any | None = None, report_page: bool = False) -> int | FrameCleanupPage`

Retry conversation-owned object deletion after the conversation is gone.

### `get_frame_request(uid: str, request_id: str, *, firestore_client: Any | None = None) -> FrameRequest`

Read one owner-scoped queue row without exposing another account.

### `list_attached_frame_requests(uid: str, conversation_id: str, *, firestore_client: Any | None = None, limit: int = 2) -> list[FrameRequest]`

Return the bounded set used to enforce one permanent keyframe.

### `attach_frame_request_to_conversation(uid: str, request_id: str, *, device_id: str, account_generation: int, conversation_id: str, permanent_storage_id: str, now: datetime | None = None, firestore_client: Any | None = None) -> FrameRequest`

Atomically attach one uploaded frame and its permanent photo metadata.

The row, photo subcollection document, conversation marker, and one-photo
invariant are committed in a single transaction. A retry after a committed
response/transport ambiguity returns the already-attached row without
touching the permanent object.

### `reserve_frame_promotion_copy(uid: str, request_id: str, permanent_storage_id: str, *, now: datetime | None = None, firestore_client: Any | None = None) -> None`

Persist a cleanup receipt before copying into the no-expiry bucket.

Successful attachment deletes the receipt in the same transaction as the
permanent reference. A failed/ambiguous promotion therefore leaves either
a referenced permanent object or a discoverable object due for cleanup.

### `reserve_frame_storage_cleanup(uid: str, request_id: str, storage_id: str, *, now: datetime | None = None, firestore_client: Any | None = None) -> None`

Persist an independently retryable cleanup receipt for a displaced object.

### `acknowledge_frame_storage_cleanup(uid: str, storage_id: str, *, firestore_client: Any | None = None) -> None`

### `enqueue_frame_request(uid: str, *, device_id: str, dedupe_key: str, conversation_id: str | None = None, screenshot_id: str | None = None, account_generation: int = 0, requested_ttl_seconds: int | None = None, device_retention_seconds: int | None = None, now: datetime | None = None, firestore_client: Any | None = None) -> tuple[FrameRequest, bool]`

Create one idempotent request; return ``(request, deduplicated)``.

The dedupe key is the document id, so retries need one transactional read
and cannot enqueue duplicate work even when two requests race.

### `list_pending_frame_requests(uid: str, *, device_id: str, account_generation: int, now: datetime | None = None, limit: int = FRAME_REQUEST_MAX_BATCH, firestore_client: Any | None = None, cleanup_storage: Callable[[str], None] | None = None) -> list[FrameRequest]`

Return only current-owner requests routed to this exact device.

### `list_recoverable_frame_requests(uid: str, *, device_id: str, account_generation: int, now: datetime | None = None, limit: int = FRAME_REQUEST_MAX_BATCH, firestore_client: Any | None = None) -> list[FrameRequest]`

Prune expired work and return live rows for in-flight device recovery.

### `transition_frame_request(uid: str, request_id: str, *, next_state: FrameRequestState, device_id: str, account_generation: int, terminal_reason: str | None = None, storage_id: str | None = None, byte_count: int = 0, content_type: str | None = None, now: datetime | None = None, firestore_client: Any | None = None, cleanup_storage: Callable[[str], None] | None = None) -> FrameRequest`

Apply one owner-fenced lifecycle transition transactionally.

### `reconcile_ambiguous_frame_upload(uid: str, request_id: str, *, device_id: str, account_generation: int, storage_id: str, byte_count: int, content_type: str | None, now: datetime | None = None, firestore_client: Any | None = None) -> FrameRequest | None`

Resolve an uncertain upload commit without losing an object reference.

If the upload transition committed, return the uploaded/attached row. If a
strongly consistent read does not find that exact reference, persist an
independent owner-scoped orphan receipt for the newly uploaded object. The
existing request reference is never overwritten, and the object is never
deleted in this ambiguity path.

### `cleanup_ambiguous_frame_upload_pixels(uid: str, *, delete_storage: Callable[[str], None], now: datetime | None = None, limit: int = FRAME_REQUEST_MAX_BATCH, firestore_client: Any | None = None, report_page: bool = False) -> int | FrameCleanupPage`

Converge durable ambiguous-upload receipts independently of request rows.

### `prune_expired_frame_requests(uid: str, *, account_generation: int | None = None, now: datetime | None = None, limit: int = FRAME_REQUEST_MAX_BATCH, firestore_client: Any | None = None, cleanup_storage: Callable[[str], None] | None = None) -> int`

Mark stale unbound requests pruned and optionally delete their pixels.

### `cleanup_frame_request_pixels(uid: str, *, delete_storage: Callable[[str], None], now: datetime | None = None, limit: int = FRAME_REQUEST_MAX_BATCH, firestore_client: Any | None = None, report_page: bool = False) -> int | FrameCleanupPage`

Retry external deletion independently of queue delivery or lifecycle state.

A failed GCS delete never reopens or hides the terminal Firestore row. The
retry state is deliberately content-free and bounded, so a scheduled job
can converge even when no device calls the pending endpoint.

### `cleanup_expired_frame_vision_outputs(uid: str, *, now: datetime | None = None, limit: int = FRAME_REQUEST_MAX_BATCH, firestore_client: Any | None = None, report_page: bool = False) -> int | FrameCleanupPage`

Strip expired derived descriptions while preserving at-most-once authority.

The surviving receipt is deliberately content-free and non-expiring. A
crash after provider egress must never turn retention cleanup into
permission to invoke the provider again.

### `delete_expired_frame_request_metadata(uid: str, *, now: datetime | None = None, limit: int = FRAME_REQUEST_MAX_BATCH, firestore_client: Any | None = None, report_page: bool = False) -> int | FrameCleanupPage`

Delete expired unattached metadata only after pixel cleanup converges.

### `delete_frame_requests_for_conversation(uid: str, conversation_id: str, *, firestore_client: Any | None = None, batch_size: int = 450) -> int`

Delete queue metadata and attached-frame references with its conversation.

Conversation images are permanent for the conversation lifetime, but that
lifetime ends on an owner-authorized conversation deletion. This helper is
bounded and never deletes another conversation's rows.

### `list_frame_request_storage_ids(uid: str, *, conversation_id: str | None = None, firestore_client: Any | None = None, limit: int = 5000) -> list[str]`

Return only opaque object references for an owner-scoped cleanup.

### `list_all_frame_request_storage_ids(uid: str, *, conversation_id: str | None = None, firestore_client: Any | None = None, page_size: int = 500, max_pages: int = 1000) -> list[str]`

Exhaustively enumerate opaque storage IDs with a truncation fence.

### `list_all_frame_upload_orphan_storage_ids(uid: str, *, firestore_client: Any | None = None, page_size: int = 500, max_pages: int = 1000) -> list[str]`

Exhaustively enumerate ambiguous-upload objects for account deletion.

### `list_all_frame_deletion_outbox_storage_ids(uid: str, *, firestore_client: Any | None = None, page_size: int = 500, max_pages: int = 1000) -> list[str]`

Exhaustively enumerate durable conversation-deletion receipts.

## Internal functions

### `_get_client(firestore_client: Any | None) -> Any`

Resolve the production client at the call boundary.

Keeping the injectable client keyword-only makes queue policy tests and the
Firestore emulator independent from ambient ADC while avoiding construction
of a customer-data client during module import.

### `_collection(uid: str, *, firestore_client: Any | None = None) -> Any`

### `_orphan_collection(uid: str, *, firestore_client: Any | None = None) -> Any`

### `_deletion_outbox_collection(uid: str, *, firestore_client: Any | None = None) -> Any`

### `_deletion_receipt_id(conversation_id: str, storage_id: str) -> str`

### `_request_from_snapshot(snapshot: Any) -> FrameRequest`

### `_request_from_payload(payload: dict[str, Any], *, document_path: str) -> FrameRequest`

### `_request_path(uid: str, request_id: str) -> str`

### `_request_data(request: FrameRequest) -> dict[str, Any]`

### `_utc(value: datetime) -> datetime`
