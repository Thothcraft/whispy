# `utils.llm.usage_tracker`

<small>`utils/llm/usage_tracker.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/usage_tracker.py)</small>

LLM Usage Tracker - Feature-level token usage tracking.

Uses LangChain callbacks and contextvars to track which features consume LLM tokens.

## class `UsageContext`

Context for LLM usage tracking.

Decorators: `dataclass(frozen=True)`

- **`uid`** = `str`
- **`feature`** = `str`
- **`surface`** = `str | None`
- **`turn_id`** = `str | None`

## class `UsageRecord`

A single usage record.

Decorators: `dataclass`

- **`uid`** = `str`
- **`feature`** = `str`
- **`model`** = `str`
- **`input_tokens`** = `int`
- **`output_tokens`** = `int`
- **`timestamp`** = `datetime`

## class `UsageWriter(Protocol)`

Usage sink accepting basic counts and optional chat cache/surface attribution.

### `__call__(self, uid: str, feature: str, model: str, input_tokens: int, output_tokens: int, *, cache_read_tokens: int = 0, cache_write_tokens: int = 0, surface: str | None = None, turn_id: str | None = None) -> None`

## class `LLMUsageCallback(BaseCallbackHandler)`

LangChain callback handler for tracking LLM token usage by feature.

### `__init__(self, flush_fn: Optional[UsageWriter] = None) -> None`

Initialize the callback.

Args:
    flush_fn: Optional function to call for each usage record.
              Basic counts plus optional keyword-only cache/surface/turn attribution.

### `on_llm_error(self, error: BaseException, **kwargs: Any) -> None`

### `on_llm_end(self, response: LLMResult, **kwargs: Any) -> None`

Called when LLM call ends. Records token usage.

## class `Features`

- **`CHAT`** = `'chat'`
- **`CONVERSATION_PROCESSING`** = `'conversation_processing'`
- **`RAG`** = `'rag'`
- **`NOTIFICATIONS`** = `'notifications'`
- **`APP_INTEGRATIONS`** = `'app_integrations'`
- **`GOALS`** = `'goals'`
- **`TRENDS`** = `'trends'`
- **`PERSONA`** = `'persona'`
- **`MEMORIES`** = `'memories'`
- **`TRANSCRIBE`** = `'transcribe'`
- **`REALTIME_INTEGRATIONS`** = `'realtime_integrations'`
- **`DAILY_SUMMARY`** = `'daily_summary'`
- **`SUBSCRIPTION_NOTIFICATION`** = `'subscription_notification'`
- **`KNOWLEDGE_GRAPH`** = `'knowledge_graph'`
- **`OTHER`** = `'other'`
- **`PROACTIVE_NOTIFICATION`** = `'proactive_notification'`
- **`FOLLOWUP`** = `'followup'`
- **`OPENGLASS`** = `'openglass'`
- **`APP_GENERATOR`** = `'app_generator'`
- **`ONBOARDING`** = `'onboarding'`
- **`SCREEN_FRAME_JUDGE`** = `'screen_frame_judge'`
- **`CONVERSATION_DISCARD`** = `'conv_discard'`
- **`CONVERSATION_STRUCTURE`** = `'conv_structure'`
- **`CONVERSATION_ACTION_ITEMS`** = `'conv_action_items'`
- **`WAKE_WORD_ADJUDICATION`** = `'wake_word_adjudication'`
- **`CONVERSATION_FOLDER`** = `'conv_folder'`
- **`HISTORICAL_SUMMARY`** = `'historical_summary'`
- **`CONVERSATION_APPS`** = `'conv_apps'`
- **`OPEN_LOOP_CARD`** = `'open_loop_card'`
- **`OPEN_LOOP_DAILY`** = `'open_loop_daily'`

## Functions

### `get_and_clear_buffer() -> Dict[str, Dict[str, int]]`

Get buffered usage data and clear the buffer.

### `track_usage(uid: str, feature: str) -> Iterator[UsageContext]`

`@contextmanager`

Context manager to track LLM usage for a specific feature.

Usage:
    with track_usage(uid, "chat"):
        response = llm.invoke(prompt)

Args:
    uid: User ID
    feature: Feature name (e.g., "chat", "conversation_processing", "rag")

### `set_usage_context(uid: str, feature: str, *, surface: str | None = None, turn_id: str | None = None) -> UsageContextToken`

Set the usage context manually (for cases where context manager isn't suitable).

Returns a token that should be used with reset_usage_context().

### `reset_usage_context(token: UsageContextToken) -> None`

Reset the usage context using the token from set_usage_context().

### `get_current_context() -> Optional[UsageContext]`

Get the current usage context, if any.

### `get_usage_callback() -> LLMUsageCallback`

Get the singleton usage callback instance.

## Internal functions

### `_mapping_or_empty(value: object) -> Mapping[str, object]`

### `_string_or_default(value: object, default: str) -> str`

### `_int_or_zero(value: object) -> int`

### `_buffer_usage(uid: str, feature: str, model: str, input_tokens: int, output_tokens: int) -> None`

Buffer usage data for batch writing.
