# `utils.llm.goals`

<small>`utils/llm/goals.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/goals.py)</small>

LLM utilities for goal tracking.
Handles AI-powered goal suggestions, advice generation, and progress extraction.

## Functions

### `suggest_goal(uid: str) -> Dict[str, Any]`

Generate an AI-suggested goal based on user's memories and conversations.

### `get_goal_advice(uid: str, goal_id: str) -> str`

Get AI-generated actionable advice for achieving a goal.
Uses hybrid retrieval: vector search + recent context + chat history.

### `extract_and_update_goal_progress(uid: str, text: str, *, idempotency_key_prefix: Optional[str] = None, account_generation: Optional[int] = None) -> Optional[Dict[str, Any]]`

Extract goal progress from text and update if found.
Checks all active goals in a SINGLE LLM call. Returns dict with update info if successful, None otherwise.

## Internal functions

### `_get_goal_context(uid: str, goal_title: str) -> Dict[str, str]`

Get rich context for goal advice using hybrid retrieval:
1. Vector search for goal-relevant conversations
2. Recent conversations (last 7 days)
3. Recent chat messages
4. User memories/facts

Returns dict with conversation_context, chat_context, memory_context

### `_safe_float(val: Any, default: float) -> float`

### `_safe_optional_float(val: Any) -> Optional[float]`

### `_safe_float_field(value: Any, default: float) -> float`

Coerce an individual suggestion numeric field to float, falling back per-field.

### `_parse_json_array(text: str) -> Optional[List[Any]]`

Extract and parse the first JSON array from LLM response text.
