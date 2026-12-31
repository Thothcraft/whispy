# `utils.retrieval.safety`

<small>`utils/retrieval/safety.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/retrieval/safety.py)</small>

Safety guards for agentic chat system.

Prevents infinite loops, context overflow, and excessive tool usage.

**`MAX_CHAT_INPUT_TOKENS`** = `_int_from_env('MAX_CHAT_INPUT_TOKENS', 120000)`

**`INPUT_TOO_LONG_MESSAGE`** = `'That message is too long for me to process in one go. Please shorten it or split it into a few smaller messages and sen`

**`TRANSIENT_PROVIDER_ERROR_NAMES`** = `frozenset({'APIConnectionError', 'APITimeoutError', 'ConnectError', 'ConnectTimeout', 'InternalServerError', 'PoolTimeou`

**`TRANSIENT_PROVIDER_STATUS_CODES`** = `frozenset({500, 502, 503, 504, 529})`

**`_TIMEOUT_ERROR_NAMES`** = `frozenset({'APITimeoutError', 'ConnectTimeout', 'PoolTimeout', 'ReadTimeout', 'WriteTimeout'})`


## class `SafetyGuardError(Exception)`

Raised when a safety limit is exceeded.

## class `CollectedContextReady(Exception)`

Identical tool call after retrieval already collected context.

The agent should stop the tool loop and answer from collected results
instead of emitting the canned stuck message.

## class `AgentSafetyGuard`

Safety guard for ReAct agents to prevent:
- Tool call loops (repeated calls with same parameters)
- Excessive tool calls (max 25 per query)
- Context overflow (max 500K tokens)
- Suspicious parameter patterns

### `__init__(self, max_tool_calls: int = 25, max_context_tokens: int = 500000)`

### `validate_tool_call(self, tool_name: str, params: Dict[str, Any], *, collected_results: Any = None) -> None`

Validate a tool call before execution.

Args:
    tool_name: Name of the tool being called
    params: Parameters for the tool call
    collected_results: Conversations (or equivalent) already gathered this turn.
        A loop after a non-empty collection must not emit the stuck message.

Raises:
    SafetyGuardError: If a hard safety limit is exceeded
    CollectedContextReady: Exact-duplicate tool call after useful results exist

### `estimate_response_tokens(self, response: str) -> int`

Estimate token count for a response.
Uses rough heuristic: ~4 characters per token for English text.

Args:
    response: The response text

Returns:
    Estimated token count

### `check_context_size(self, new_data: str) -> None`

Check if adding new data would exceed context limit.

Args:
    new_data: The new data being added to context

Raises:
    SafetyGuardError: If context limit would be exceeded

### `get_stats(self) -> Dict[str, Any]`

Get statistics about the current session.

Returns:
    Dictionary with session statistics

### `should_warn_user(self) -> Optional[str]`

Check if user should be warned about approaching limits.

Returns:
    Warning message if applicable, None otherwise

**Internal methods**

### `_is_loop_detected(self, tool_name: str, params: Dict[str, Any]) -> bool`

Detect an exact ``(tool_name, canonical params)`` repeat in the recent window.

Shared defaults must not trip the gate: two ``search_conversations`` calls that
differ only in ``query`` are not a loop. A second call with identical params is.

### `_params_similar(self, params1: Dict[str, Any], params2: Dict[str, Any], threshold: float = 0.8) -> bool`

Exact canonical match. Shared defaults plus a different query are not similar.

``threshold`` is retained for call-site compatibility and ignored: key-overlap
ratios treated ``query`` as one of N keys and aborted David's recall searches.

## Functions

### `safe_isoformat(value: Any) -> Optional[str]`

Return a bounded ISO-like timestamp suitable for untrusted tool-source metadata.

### `message_text(content: Any) -> str`

Best-effort plain text of a message's content.

Handles a plain string, an Anthropic-style list of content blocks (dicts with a ``text``
field, e.g. ``{"type": "text", "text": ...}``), or a bare list of strings. Non-text blocks
(images, tool results) contribute nothing to the text token estimate.

### `fit_within_budget(items: Sequence[Any], text_of: Callable[[Any], str], counter: Callable[[str], int], limit: int = MAX_CHAT_INPUT_TOKENS) -> Tuple[list, bool]`

Trim the oldest items so the cumulative token estimate fits within ``limit``.

Keeps the most recent items and always preserves the final (current) item. ``text_of`` maps
an item to its text and ``counter`` estimates that text's token count.

Returns ``(kept_items, newest_exceeds_limit)``. When the newest item alone is over ``limit``
the input cannot fit the context window, so this returns ``([], True)`` and the caller should
reject with a clear message rather than call the model. Otherwise ``newest_exceeds_limit`` is
``False`` and ``kept_items`` is the trimmed, in-order list to send.

### `is_transient_provider_error(error: BaseException) -> bool`

Whether ``error`` is a transport-class provider failure worth re-issuing.

A status-carrying error is judged by its status alone: a 4xx describes the request we just
sent, so repeating it cannot help.

### `provider_fallback_reason(error: BaseException) -> str`

Map a provider exception onto the bounded ``record_fallback`` reason set.

### `should_retry_provider_error(error: BaseException, *, attempts_made: int, max_attempts: int, text_already_streamed: bool, seconds_remaining: float, min_headroom_seconds: float) -> bool`

Whether the agent's streaming model call may be re-issued after ``error``.

Safe only while nothing from this attempt has reached the user: streamed text cannot be
un-sent, and tool calls run after a stream closes cleanly, so a failed attempt leaves
nothing to undo. A retry with less than ``min_headroom_seconds`` of the request budget left
would be cancelled mid-flight, so it is not started.

## Internal functions

### `_canonical_params(params: Dict[str, Any]) -> tuple`

Stable comparable form. Missing keys and None are equivalent.

### `_canonical_value(value: Any) -> Any`

### `_has_collected_results(collected_results: Any) -> bool`

### `_int_from_env(name: str, default: int) -> int`

Read a positive int from the environment, falling back to ``default``.

### `_provider_status_code(error: BaseException) -> Optional[int]`

HTTP status carried by a provider exception, if it has one.
