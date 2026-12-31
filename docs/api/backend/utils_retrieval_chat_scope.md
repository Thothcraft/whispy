# `utils.retrieval.chat_scope`

<small>`utils/retrieval/chat_scope.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/retrieval/chat_scope.py)</small>

Hard-scope chat retrieval to a conversation and/or timeframe (#4515).

PageContext used to be a soft prompt hint only. When the client sends a conversation
id and/or start/end dates, tools must fail-closed so answers cannot escape that window.

## Functions

### `build_chat_scope(context: Optional[PageContext]) -> Optional[Dict[str, Any]]`

Return a tool-facing scope dict, or None when the client did not request hard scope.

### `render_chat_scope(scope: Optional[Dict[str, Any]]) -> str`

Server-authored attachment routing; quoted labels never become instructions.

### `apply_chat_scope_dates(scope: Optional[Dict[str, Any]], start_date: Optional[str], end_date: Optional[str]) -> Tuple[Optional[str], Optional[str], Optional[str]]`

Intersect tool dates with chat_scope dates.

Returns ``(start_date, end_date, error)``. Scope wins when the tool omits a bound;
when both are set, the intersection is used (max start, min end).

### `chat_scope_from_config(configurable: Any) -> Optional[Dict[str, Any]]`

## Internal functions

### `_parse_iso_dt(value: Optional[str]) -> Tuple[Optional[datetime], Optional[str]]`
