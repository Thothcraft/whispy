# `utils.conversations.memories`

<small>`utils/conversations/memories.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/memories.py)</small>

## Functions

### `process_external_integration_memory(uid: str, memory_data: ExternalIntegrationCreateMemory, app_id: str) -> List[MemoryDB]`

### `process_twitter_memories(uid: str, tweets_text: str, persona_id: str) -> List[MemoryDB]`

## Internal functions

### `_stable_source_id(*parts: str) -> str`

### `_artifact_ref(*, kind: str, source_label: Optional[str] = None, source_id: Optional[str] = None, source_url: Optional[str] = None, extra: Optional[Dict[str, Any]] = None) -> Dict[str, Any]`

### `_capture_external_memory_write(uid: str, *, source: str, memories: List[MemoryDB]) -> None`
