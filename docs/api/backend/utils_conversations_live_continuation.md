# `utils.conversations.live_continuation`

<small>`utils/conversations/live_continuation.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/live_continuation.py)</small>

Continuation admission through the existing live lifecycle and content fences.

## Functions

### `resolve_live_continuation(uid: str, origin_id: str, *, source: str, device_id: str | None, now: datetime, timeout: int, proposed: dict[str, str] | None = None, firestore_client: Any = None, language: str | None = None, allow_server_batch: bool = True) -> dict[str, str] | None`
