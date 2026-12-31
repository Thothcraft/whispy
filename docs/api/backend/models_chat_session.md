# `models.chat_session`

<small>`models/chat_session.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/chat_session.py)</small>

Chat sessions (v2) — response wire shapes.

Source of truth for the response schema of ``routers.chat_sessions``. The dict
shapes mirror what ``database.chat`` returns:

* Chat sessions (v2) carry ``title``, ``preview``, ``message_count``,
  ``starred`` and ``updated_at``. This is distinct from the legacy v1
  ``models.chat.ChatSession`` (``message_ids`` / ``file_ids``), so the v2
  shape gets its own model.
* ``save_message`` returns a small ack-shaped dict (``id`` / ``created_at`` as
  an ISO string / ``session_id`` / ``created``), not a full ``Message``.

Collection: users/{uid}/chat_sessions and users/{uid}/messages.

## class `ChatSessionResponse(BaseModel)`

A v2 chat session (multi-session chat with title, preview, starring).

- **`id`** = `str`
- **`title`** = `str`
- **`preview`** = `Optional[str]`
- **`created_at`** = `datetime`
- **`updated_at`** = `datetime`
- **`app_id`** = `Optional[str]`
- **`plugin_id`** = `Optional[str]`
- **`message_count`** = `int`
- **`starred`** = `bool`
- **`channel`** = `Optional[str]`
- **`channel_link_id`** = `Optional[str]`
- **`surface`** = `Optional[str]`

**Internal methods**

### `_repair_legacy_session_shape(cls, data: Any) -> Any`

`@model_validator(mode='before')` `@classmethod`

## class `SaveMessageResponse(BaseModel)`

Ack for ``POST /v2/desktop/messages``.

``created_at`` is an ISO-8601 string (the persistence layer calls
``datetime.isoformat()``), not a ``datetime``. ``created`` is False for
idempotent retries of an existing ``client_message_id``.

- **`id`** = `str`
- **`created_at`** = `str`
- **`session_id`** = `Optional[str]`
- **`created`** = `bool`
- **`updated`** = `bool`
- **`journal_revision`** = `Optional[int]`

## class `DeleteMessagesResponse(BaseModel)`

Ack for ``DELETE /v2/desktop/messages`` — carries the deleted count.

- **`status`** = `str`
- **`deleted_count`** = `int`

## class `InitialMessageResponse(BaseModel)`

Response for ``POST /v2/chat/initial-message``.

- **`message`** = `str`
- **`message_id`** = `str`

## class `GenerateTitleResponse(BaseModel)`

Response for ``POST /v2/chat/generate-title``.

- **`title`** = `str`
