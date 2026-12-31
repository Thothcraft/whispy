# `utils.conversation_helpers`

<small>`utils/conversation_helpers.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversation_helpers.py)</small>

Lightweight helpers for conversation data that avoid importing models.conversation.

## Functions

### `extract_memory_ids(memories: List[Any], limit: int = 5) -> List[str]`

Extract IDs from a list of memories (may be dicts or objects).

Used by chat routers to get conversation IDs without importing Conversation.
