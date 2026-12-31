# `database.mcp_memory_queries`

<small>`database/mcp_memory_queries.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/mcp_memory_queries.py)</small>

Candidate-only MCP memory reads. MemoryService policies remain authoritative.

**`MCP_FILTER_SCAN_LIMIT`** = `5000`


## Functions

### `read_mcp_memory_candidates(uid: str, *, origin: str, filters: dict, firestore_client: Any = None, budget: Optional[ListReadBudget] = None, max_candidates: int = MCP_FILTER_SCAN_LIMIT) -> list[Any]`

Read a complete bounded candidate window, never a success-shaped prefix.

The strongest safe predicate is indexed. Missing legacy booleans/category
are coalesced by the adapter, so false/default filters stay post-read.
Fallback uses the automatic updated_at index and retains the date bound;
the caller checks the cap before applying policy or claiming exhaustion.
