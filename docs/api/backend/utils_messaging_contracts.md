# `utils.messaging.contracts`

<small>`utils/messaging/contracts.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/messaging/contracts.py)</small>

Channel-neutral contracts. Provider credentials and SDK objects stay in adapters.

## class `Artifact`

Decorators: `dataclass(frozen=True)`

- **`file_store_ref`** = `str`
- **`mime_type`** = `str`
- **`size`** = `int`
- **`name`** = `str`

### `__post_init__(self)`

## class `InboundAttachment`

Verified provider reference; never a model-supplied fetch authority.

Decorators: `dataclass(frozen=True)`

- **`reference`** = `str`
- **`name`** = `str`
- **`mime_type`** = `str`
- **`size`** = `int`
- **`voice`** = `bool`
- **`duration_seconds`** = `float`

## class `ChannelMessage`

Decorators: `dataclass(frozen=True)`

- **`channel`** = `str`
- **`provider`** = `str`
- **`external_user_id`** = `str`
- **`external_chat_id`** = `str`
- **`provider_message_id`** = `str`
- **`text`** = `str`
- **`received_at`** = `datetime`
- **`media`** = `tuple[Artifact, ...]`
- **`reply_to`** = `str | None`
- **`link_proof`** = `str | None`
- **`unlink`** = `bool`
- **`command`** = `str | None`
- **`attachments`** = `tuple[InboundAttachment, ...]`
- **`display_name`** = `str | None`
- **`callback_id`** = `str | None`
- **`undo_receipt_id`** = `str | None`
- **`forwarded`** = `bool`
- **`media_group_id`** = `str | None`
- **`quoted_text`** = `str | None`
- **`quoted_message_id`** = `str | None`

### `__post_init__(self)`

## class `ActionReceipt`

Confirmed shared-tool write, using the in-app taskCard/memoryLink vocabulary.

Decorators: `dataclass(frozen=True)`

- **`id`** = `str`
- **`content_block`** = `Mapping[str, Any]`
- **`text`** = `str`
- **`reversible`** = `bool`

## class `UndoResult`

Decorators: `dataclass(frozen=True)`

- **`status`** = `Literal['undone', 'already_undone', 'unavailable']`
- **`text`** = `str`
- **`bubble_id`** = `str | None`
- **`bubble_text`** = `str | None`

## class `ChannelCapabilities`

Decorators: `dataclass(frozen=True)`

- **`streaming`** = `Literal['draft', 'edit', 'none']`
- **`typing`** = `bool`
- **`reactions`** = `bool`
- **`max_text_len`** = `int`
- **`markdown_dialect`** = `str`
- **`media_in`** = `tuple[str, ...]`
- **`media_out`** = `tuple[str, ...]`
- **`user_must_initiate`** = `bool`
- **`free_reply_window`** = `timedelta | None`
- **`outbound_template_required`** = `bool`
- **`rate_limits`** = `Mapping[str, int]`

### `__post_init__(self)`

### `skill(self) -> str`

## class `Principal`

Server-created authority, never accepted from unverified HTTP JSON.

Decorators: `dataclass(frozen=True)`

- **`uid`** = `str`
- **`allowed_tools`** = `frozenset[str] | None`
- **`expires_at`** = `datetime | None`
- **`task_id`** = `str | None`

### `__post_init__(self)`

### `authorize(self, uid: str, tool: str | None = None, *, now: datetime | None = None)`

## class `ReentryEvent`

Decorators: `dataclass(frozen=True)`

- **`event_id`** = `str`
- **`text`** = `str`
- **`task_id`** = `str`
- **`artifacts`** = `tuple[Artifact, ...]`

## class `ReplySink(Protocol)`

### `async text(self, delta: str) -> None`

### `async artifact(self, artifact: Artifact) -> None`

### `async finish(self, text: str) -> None`

## class `Adapter(Protocol)`

- **`channel`** = `str`
- **`provider`** = `str`
- **`capabilities`** = `ChannelCapabilities`

### `verify_webhook(self, body: bytes, headers: Mapping[str, str]) -> bool`

### `parse(self, body: bytes) -> tuple[ChannelMessage, ...]`

### `render(self, text: str) -> tuple[str, ...]`

### `tools(self, sink: ReplySink) -> tuple[Any, ...]`

### `async send(self, message: ChannelMessage, *, text: str | None = None, artifact: Artifact | None = None, draft: bool = False) -> str | None`
