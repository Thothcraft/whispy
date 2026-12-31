# `utils.mcp_data`

<small>`utils/mcp_data.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/mcp_data.py)</small>

Shared response shaping for the MCP data surface.

These helpers normalize Firestore documents into the lean shapes returned by
both the REST endpoints (``routers/mcp.py``) and the MCP tools
(``routers/mcp_sse.py``). They live in ``utils`` so both routers reuse the
exact same shapes without cross-importing each other (routers must never
import from other routers).

## Functions

### `parse_date_only_utc(value: str) -> datetime`

Parse a YYYY-MM-DD string into a UTC-anchored datetime (start-of-day).

Conversation vectors are stored with a UTC epoch ``created_at`` and Firestore
conversation/action-item timestamps are timezone-aware UTC, so a date-only
filter must be anchored to UTC — a naive ``datetime.strptime(...)`` would be
interpreted in the server's local timezone and shift the window by the UTC
offset. Callers apply the end-of-day increment (``end_of_day_utc``) when the
bound must include the full end day.

### `end_of_day_utc(dt: datetime) -> datetime`

Return the inclusive end of the day for a UTC-anchored boundary.

Matches the integration-router convention: an end date covers the full day
through 23:59:59.999999 UTC, not just up to its midnight.

### `date_only_to_utc_epoch(value: str, *, end_of_day: bool = False) -> float`

Parse a YYYY-MM-DD string into a UTC epoch seconds boundary.

Returns the UTC start-of-day (or inclusive end-of-day when ``end_of_day`` is
true) as epoch seconds, for comparison against the vector index's UTC epoch
``created_at``.

### `clean_action_item(item: Dict[str, Any]) -> Dict[str, Any]`

Shape an action_item doc for MCP output (locked descriptions truncated).

### `clean_chat_message(message: Dict[str, Any]) -> Dict[str, Any]`

Shape a chat message doc (drops file/conversation join noise).

### `clean_person(person: Dict[str, Any]) -> Dict[str, Any]`

Shape a person/contact doc.

Drops raw speech-sample audio URLs and speaker embeddings (not useful to an
AI and high-sensitivity); keeps a capped sample of transcripts so the model
can recognize how the person speaks.

### `clean_screen_activity_row(row: Dict[str, Any]) -> Dict[str, Any]`

Shape a screen_activity doc into snake_case fields.

### `action_item_source(item: Dict[str, Any]) -> str`
