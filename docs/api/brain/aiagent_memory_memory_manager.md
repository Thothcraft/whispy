# `aiagent.memory.memory_manager`

<small>`aiagent/memory/memory_manager.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/aiagent/memory/memory_manager.py)</small>

## class `BaseMemoryManager`

Abstract base class for memory management.

### `__init__(self, memory_content: Optional[Dict] = None)`

### `load(self) -> Dict`

### `save(self, memory_content: Optional[Dict] = None) -> None`

### `memory_type(self) -> str`

`@property`

### `set(self, key: str, value: Any) -> None`

Set a specific field in memory.

### `get(self, key: str) -> Optional[Any]`

Get a specific field from memory.

## class `ShortTermMemoryManager(BaseMemoryManager)`

Manages short-term memory operations.

Short-term memory stores recent user interactions, current context,
active URLs, and conversation history. This memory is more volatile
and focuses on the immediate context of user interactions.

Attributes:
    memory_content (Dict): The content of the short-term memory.

### `__init__(self, memory_content: Optional[Dict] = None)`

### `memory_type(self) -> str`

`@property`

### `update_active_url(self, url: str, title: str) -> None`

Update the active URL in short-term memory.

### `get_recent_conversations(self, limit: int = 10) -> List[Dict]`

**Internal methods**

### `_get_timestamp(self) -> str`

## class `LongTermMemoryManager(BaseMemoryManager)`

### `get_content(self) -> Dict`

Get the entire memory content.

### `get_memory_content(self) -> Dict`

Alias for get_content to maintain backward compatibility.

Returns:
    Dict: The entire memory content

### `__init__(self, memory_content: Optional[Dict] = None)`

### `memory_type(self) -> str`

`@property`

**Internal methods**

### `_get_timestamp(self) -> str`

Get current timestamp.
