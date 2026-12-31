# `utils.mcp_memory_reads`

<small>`utils/mcp_memory_reads.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/mcp_memory_reads.py)</small>

Complete bounded filtered reads using the existing mixed-memory policies.

## Functions

### `collect_filtered_mcp_memories(service: Any, uid: str, *, filters: dict, budget: Optional[ListReadBudget] = None, max_candidates: int = MCP_FILTER_SCAN_LIMIT) -> tuple[list[dict], int]`
