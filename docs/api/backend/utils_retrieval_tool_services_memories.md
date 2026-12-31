# `utils.retrieval.tool_services.memories`

<small>`utils/retrieval/tool_services/memories.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/retrieval/tool_services/memories.py)</small>

Shared service functions for memory retrieval.
Used by both LangChain tools (mobile chat) and REST router (desktop/web).

**`_MEMORY_TRUNCATION_RESERVE`** = `256`


## Functions

### `get_memories_text(uid: str, limit: int = 50, offset: int = 0, start_date: Optional[str] = None, end_date: Optional[str] = None, view: Optional[str] = None, as_of: Optional[datetime] = None, now: Optional[datetime] = None, source_sink: Optional[List[dict[str, Any]]] = None) -> str`

Fetch user memories/facts and format as LLM-ready text.

### `search_memories_text(uid: str, query: str, limit: int = 5, view: Optional[str] = None, as_of: Optional[datetime] = None, source_sink: Optional[List[dict[str, Any]]] = None) -> str`

Semantic vector search for memories, formatted as LLM-ready text.

## Internal functions

### `_memory_truncation_suffix(shown: int) -> str`

### `_memory_read_date(memory: object) -> Optional[datetime]`

Use the creation clock for memory citations and date filters.
