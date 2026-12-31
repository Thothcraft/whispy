# `utils.mcp_server.handlers.conversations`

<small>`utils/mcp_server/handlers/conversations.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/mcp_server/handlers/conversations.py)</small>

Conversation tool handlers for the hosted MCP server.

## class `ConversationSearchHits`

Decorators: `dataclass(frozen=True)`

- **`conversations`** = `List[Dict[str, Any]]`
- **`vector_ids`** = `List[str]`
- **`keyword_ids`** = `List[str]`
- **`vectors_ok`** = `bool`
- **`keyword_ok`** = `bool`

## class `_VectorIndexUnconfigured(RuntimeError)` *(internal)*

## Functions

### `conversation_cards_page_core(uid: str, *, limit: int, offset: int = 0, cursor_token: Optional[str] = None, start_dt: Optional[Any] = None, end_dt: Optional[Any] = None, categories: Optional[List[str]] = None, cursor_kind: str, extra_field_paths: Optional[List[str]] = None, budget: Optional[ListReadBudget] = None) -> tuple[List[Dict[str, Any]], Optional[str]]`

Shared card page for the MCP ``get_conversations`` tool and REST list.

``cursor_kind`` binds the opaque cursor to the calling surface (tool name
or REST route) so tokens minted on one surface cannot resume the other.
Returns ``(card dicts, next_cursor)``; the cursor is opaque and carries
the validated filter fingerprint.

### `is_safe_conversation_id(raw_id: Any) -> bool`

Reject ids Firestore itself refuses — ``.``, ``..``, ``__*__``
reserved ids and any ``/`` — before they reach a document read.

### `fetch_conversation_for_detail(uid: str, conversation_id: Any, *, extra_field_paths: Optional[List[str]] = None) -> Optional[Dict[str, Any]]`

Shared bounded detail read (card+transcript projection, no photos).

### `get_conversations(uid: str, arguments: Dict[str, Any], auth_context: Optional[ProductAuthorizationContext] = None) -> Dict[str, Any]`

### `get_conversation_by_id(uid: str, arguments: Dict[str, Any], auth_context: Optional[ProductAuthorizationContext] = None) -> Dict[str, Any]`

### `get_conversations_by_ids(uid: str, arguments: Dict[str, Any], auth_context: Optional[ProductAuthorizationContext] = None) -> Dict[str, Any]`

Fetch up to twenty details with per-item bounds and explicit omissions.

Each item contains one nested detail, plus its stable id.
Missing, locked, clipped and omitted records are accounted independently.

### `search_conversations_core(uid: str, query: Any, *, limit: int, start_dt: Optional[Any], end_dt: Optional[Any], extra_field_paths: Optional[List[str]] = None, include_transcript: bool = True) -> List[Dict[str, Any]]`

Shared hybrid search + batch-read for MCP ``search_conversations`` and REST search.

Dates arrive already parsed; the caller applies its own input convention
(date-only end-of-day for the tool, exact instants for REST).

### `search_conversation_hits(uid: str, query: Any, *, limit: int, start_dt: Optional[Any], end_dt: Optional[Any], extra_field_paths: Optional[List[str]] = None, include_transcript: bool = True) -> ConversationSearchHits`

Ask summary vectors and the keyword index, merge, and hydrate once.

Keyword hits are no longer only a zero-result fallback: one semantic hit
used to hide every exact title or overview match.

### `search_conversations(uid: str, arguments: Dict[str, Any], auth_context: Optional[ProductAuthorizationContext] = None) -> Dict[str, Any]`

## Internal functions

### `_utc_search_window(start_dt: Any, end_dt: Any) -> tuple`

### `_detail_filters(arguments: Dict[str, Any], conversation_id: str, max_segments: int, max_chars: int) -> Dict[str, Any]`

### `_format_filter(arguments: Dict[str, Any]) -> Dict[str, Any]`

The cursor filters name the format only when it is not the default.

Detail cursors authenticate their filters, so a default read keeps the same
fingerprint as before ``format`` existed and in-flight cursors still decode.

### `_conversation_detail_page(uid: str, conversation: Dict[str, Any], filters: Dict[str, Any], *, position: Optional[Dict[str, int]] = None, page_segments: Optional[int] = None, page_chars: Optional[int] = None, card: Optional[Dict[str, Any]] = None) -> Dict[str, Any]`

### `_conversation_fetch_bounds(arguments: Dict[str, Any]) -> tuple[int, int]`

Parse the shared max_segments/max_chars bounds used by transcript reads.

### `_query_configured_vectors(*args: Any, **kwargs: Any) -> List[str]`
