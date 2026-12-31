# `utils.conversations.screen_content_window`

<small>`utils/conversations/screen_content_window.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/screen_content_window.py)</small>

The trusted content window of a conversation and its selection fingerprint.

One definition shared by the adjudication route (which stamps the fingerprint of
the window a pass covered) and the notes finalizer (which waits for a pass over
the conversation's current window). Pure: no I/O.

**`CONTENT_WINDOW_POLICY`** = `'meeting-content-v1'`

**`LEGACY_CONTENT_WINDOW_TOLERANCE_SECONDS`** = `30`

**`LEGACY_LIFECYCLE_FINGERPRINT`** = `'legacy-lifecycle-v1'`


## Functions

### `ensure_aware(value: datetime) -> datetime`

### `selection_fingerprint(lower: datetime, upper: datetime) -> str`

### `trusted_content_window(conversation: Dict[str, Any]) -> tuple[datetime, datetime] | None`

Project transcript offsets only when their wall-clock origin is trustworthy.

Legacy listen rows can preserve a socket-first-audio ``started_at`` across a rollover, while
their transcript offsets restart at zero. In that shape, the projection disagrees with
``finished_at`` and must not be used to retrieve screen content.
