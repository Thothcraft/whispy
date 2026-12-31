# `utils.mcp_server.handlers.transcripts`

<small>`utils/mcp_server/handlers/transcripts.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/mcp_server/handlers/transcripts.py)</small>

``search_transcripts``: literal words in saved transcripts, located to the segment.

Reuses the bounded owner/query-bound scan that chat transcript recall uses
(``database.transcript_search``): no derived index, fifty records per call,
newest first, and a signed cursor that resumes after the last record examined,
including invisible ones. Hits carry ``segment_index`` so an agent can read
around them with ``get_conversation_by_id`` ``offset``.

**`_HIT_FIELDS`** = `('segment_index', 'segment_id', 'start', 'end', 'speaker_key', 'speaker_label', 'text')`

**`_MATCH_SECONDS`** = `2.0`

**`_RESPONSE_BUDGET_CHARS`** = `MCP_CONVERSATION_BATCH_RESPONSE_MAX_CHARS - 4000`


## Functions

### `search_transcripts(uid: str, arguments: Dict[str, Any], auth_context: Optional[ProductAuthorizationContext] = None) -> Dict[str, Any]`

## Internal functions

### `_record_partial(reason: str) -> None`

### `_serialized_chars(matches: List[Dict[str, Any]]) -> int`

### `_searchable(row: Optional[Dict[str, Any]], start_ts: Optional[float], end_ts: Optional[float], *, scoped: bool)`

### `_conversation_match(row: Dict[str, Any], query: str) -> Optional[Dict[str, Any]]`
