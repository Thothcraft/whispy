# `utils.llms.memory`

<small>`utils/llms/memory.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llms/memory.py)</small>

**`PROMPT_MEMORY_LIMIT`** = `1000`

**`_PROMPT_DATA_CACHE_MAX_SIZE`** = `1024`

**`_PROMPT_DATA_CACHE_TTL_SECONDS`** = `30`


## Functions

### `clear_prompt_data_cache(uid: Optional[str] = None) -> None`

Drop cached prompt context for one user (or all users when uid is None).

### `get_prompt_memories(uid: str) -> Tuple[Any, str]`

### `safe_create_memory(memory_data: Dict[str, Any]) -> MemoryDB`

Safely create a MemoryDB instance handling legacy categories

### `get_prompt_data(uid: str) -> Tuple[Optional[str], List[MemoryDB], List[MemoryDB], List[MemoryDB]]`

## Internal functions

### `_render_legacy_prompt_context(user_name: Optional[str], baseline_memories: List[MemoryDB], user_made_memories: List[MemoryDB], generated_memories: List[MemoryDB]) -> str`

### `_render_ledger_prompt_context(user_name: Optional[str], rows: List[MemoryDB]) -> str`

Render current slotted self-facts.
