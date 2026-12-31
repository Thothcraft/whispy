# `utils.conversations.live_content`

<small>`utils/conversations/live_content.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/live_content.py)</small>

Recover a fenced live-content write by moving once to a fresh generation.

## Functions

### `async retry_fenced_live_content_once(*, write_current: Callable[[], ContentWrite | None], rollover: Callable[[], Awaitable[None]], write_fresh: Callable[[], ContentWrite | None]) -> tuple[ContentWrite | None, bool]`

Write content once, rolling over only when cleanup fenced that write.

A missing parent is a terminal durable outcome for its recording session;
recreating that parent would violate the lifecycle fence.  The caller must
instead open a fresh session/conversation generation and replay its still
buffered content exactly once.
