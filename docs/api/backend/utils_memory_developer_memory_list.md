# `utils.memory.developer_memory_list`

<small>`utils/memory/developer_memory_list.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/developer_memory_list.py)</small>

Developer API memory list reads under the request list-read budget.

## Functions

### `read_developer_memories(service: Any, uid: str, *, limit: int, offset: int, allowed: Optional[set], budget: ListReadBudget, response_model: Any, logger: Any) -> list`

Fetch the developer memory page, honoring the request's list-read budget.

## Internal functions

### `_validated_memories(memories: List[Any], response_model: Any, logger: Any) -> list`
