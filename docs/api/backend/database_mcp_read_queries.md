# `database.mcp_read_queries`

<small>`database/mcp_read_queries.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/mcp_read_queries.py)</small>

Owned MCP card projections and query/index contracts.

**`MCP_CONVERSATION_CARD_FIELD_PATHS`** = `('recording', 'id', 'status', 'discarded', 'deleted', 'dream_duplicate_of', 'sync_bridge_pending', 'relevance_decision',`

**`MCP_CONVERSATION_TRANSCRIPT_FIELD_PATHS`** = `MCP_CONVERSATION_CARD_FIELD_PATHS + ('transcript_segments', 'transcript_segments_compressed', 'has_transcript_correction`

**`MCP_DAILY_RECORDINGS_QUERY`** = `FirestoreQuerySpec(identifier='mcp_daily_recordings_count', collection_group='conversations', query_scope='COLLECTION', `

**`MCP_MEMORY_FILTER_QUERIES`** = `{}`


## Internal functions

### `_asc(path: str) -> FirestoreIndexField`

### `_desc(path: str) -> FirestoreIndexField`
