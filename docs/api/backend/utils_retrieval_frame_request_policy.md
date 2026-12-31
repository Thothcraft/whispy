# `utils.retrieval.frame_request_policy`

<small>`utils/retrieval/frame_request_policy.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/retrieval/frame_request_policy.py)</small>

Pure policy for authenticated, bounded just-in-time frame requests.

This module is deliberately independent of Firestore, HTTP, and image
decoding.  It is the common authority used by the queue adapter and tests:
owner/account-generation fencing, deduplication, bounded expiry, quota, and
the distinction between temporary requested frames and conversation evidence.

**`FRAME_REQUEST_MAX_TTL_SECONDS`** = `6 * 24 * 60 * 60`

**`FRAME_REQUEST_MAX_BYTES`** = `10 * 1024 * 1024`

**`FRAME_REQUEST_MAX_BATCH`** = `32`

**`FRAME_REQUEST_MAX_PENDING_PER_DEVICE`** = `8`

**`FRAME_REQUEST_MAX_BYTES_PER_DEVICE`** = `50 * 1024 * 1024`

**`FRAME_REQUEST_DEDUPE_WINDOW_SECONDS`** = `60`

**`FRAME_REQUEST_MAX_ATTACHED_PER_CONVERSATION`** = `1`

**`FRAME_REQUEST_MAX_BYTES_PER_CONVERSATION`** = `10 * 1024 * 1024`


## class `QuotaDecision`

Decorators: `dataclass(frozen=True)`

- **`allowed`** = `bool`
- **`reason`** = `str`
- **`pending_count`** = `int`
- **`pending_bytes`** = `int`

## Functions

### `explicit_frame_requests_enabled(configurable: Mapping[str, Any] | None = None) -> bool`

Fail closed unless a request-scoped, authenticated decision is present.

The environment variable remains a local development seam only.  A caller
must provide a non-empty ``uid`` and explicit boolean decision; clients
cannot opt themselves into the production queue through this helper.

### `canonical_dedupe_key(*, uid: str, device_id: str, screenshot_id: str | None, conversation_id: str | None, intent_key: str, account_generation: int = 0) -> str`

Return a non-reversible request identity without logging user content.

### `request_expiry(*, created_at: datetime, requested_ttl_seconds: int | None, device_retention_seconds: int | None) -> datetime`

Bound temporary frame expiry by both the product and device windows.

### `conversation_lifetime_expiry(created_at: datetime) -> datetime`

Represent conversation-lifetime retention without a far-future date.

### `is_expired(request: FrameRequest, *, now: datetime) -> bool`

Temporary rows expire at the effective device/product boundary only.

### `device_may_claim(request: FrameRequest, *, uid: str, device_id: str, account_generation: int) -> bool`

Only the current owner/device generation can claim a pending request.

### `validate_transition(request: FrameRequest, *, next_state: FrameRequestState, uid: str, device_id: str, account_generation: int, now: datetime) -> None`

Raise on an unauthorized or impossible state transition.

### `check_device_quota(requests: list[FrameRequest], *, uid: str, device_id: str, now: datetime, additional_bytes: int = 0) -> QuotaDecision`

Bound queued work before a request is persisted or claimed.

## Internal functions

### `_utc(value: datetime) -> datetime`
