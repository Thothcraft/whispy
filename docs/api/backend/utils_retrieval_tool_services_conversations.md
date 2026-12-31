# `utils.retrieval.tool_services.conversations`

<small>`utils/retrieval/tool_services/conversations.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/retrieval/tool_services/conversations.py)</small>

Shared service functions for conversation retrieval.
Used by both LangChain tools (mobile chat) and REST router (desktop/web).

## Functions

### `parse_iso_date(date_str: str, param_name: str) -> datetime`

Parse ISO date string with timezone. Raises ValueError on bad format.

### `get_conversations_text(uid: str, start_date: Optional[str] = None, end_date: Optional[str] = None, limit: int = 20, offset: int = 0, include_discarded: bool = False, statuses: Optional[str] = 'processing,completed', max_transcript_segments: int = 0, include_transcript: bool = True, include_timestamps: bool = False, source_sink: Optional[List[dict[str, Any]]] = None) -> str`

Fetch conversations and format as LLM-ready text.

### `search_conversations_text(uid: str, query: str, start_date: Optional[str] = None, end_date: Optional[str] = None, limit: int = 5, max_transcript_segments: int = 0, include_transcript: bool = True, include_timestamps: bool = False, source_sink: Optional[List[dict[str, Any]]] = None, transcript_query: Optional[str] = None, transcript_cursor: Optional[str] = None) -> str`

Hybrid keyword + semantic vector search for conversations, formatted as LLM-ready text.

## Internal functions

### `_date_scope(start_dt: Optional[datetime], end_dt: Optional[datetime], clock: DisplayClock) -> str`

### `_withheld_notes(locked: int = 0, discarded: int = 0) -> str`

### `_owner_safe_rows(rows: list[dict[str, Any]]) -> tuple[list[dict[str, Any]], dict[str, str]]`

### `_append_conversation_source(source_sink: Optional[List[dict[str, Any]]], conversation: Conversation, *, excerpt: Optional[str] = None) -> None`
