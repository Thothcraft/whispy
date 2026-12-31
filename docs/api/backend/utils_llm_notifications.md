# `utils.llm.notifications`

<small>`utils/llm/notifications.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/notifications.py)</small>

## class `AsyncLlm(Protocol)`

### `async ainvoke(self, input: object) -> object`

## Functions

### `async get_relevant_memories(uid: str, limit: int = 100) -> List[MemoryRecord]`

Get recent relevant memories to personalize notifications.

### `async generate_notification_message(uid: str, name: str, plan_type: str = 'basic') -> Tuple[str, str]`

Generate a personalized notification message using LLM and user memories.

### `async generate_credit_limit_notification(uid: str, name: str) -> Tuple[str, str]`

Generate a personalized notification when user hits transcription credit limits.

### `generate_silent_user_notification(name: str) -> Tuple[str, str]`

Generate a funny notification for a user who has been silent for a while.

## Internal functions

### `_response_text(response: object) -> str`

### `_memory_content(memory: MemoryRecord) -> str`
