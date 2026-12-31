# `utils.observability.langsmith`

<small>`utils/observability/langsmith.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/observability/langsmith.py)</small>

LangSmith observability configuration and status logging.

This module provides utilities for checking and logging LangSmith tracing status
at application startup, creating per-request tracers for scoped tracing,
and for submitting feedback to LangSmith.

## Functions

### `is_langsmith_enabled() -> bool`

Check if LangSmith tracing is enabled via environment variables.

Checks both new (LANGSMITH_*) and legacy (LANGCHAIN_*) env var formats.

Returns:
    True if tracing is enabled, False otherwise

### `get_langsmith_project() -> str`

Get the configured LangSmith project name.

Returns:
    Project name or "default" if not set

### `get_langsmith_endpoint() -> str`

Get the configured LangSmith API endpoint.

Returns:
    Endpoint URL or default LangSmith endpoint

### `has_langsmith_api_key() -> bool`

Check if a LangSmith API key is configured.

Returns:
    True if an API key is set (doesn't validate the key)

### `log_langsmith_status() -> None`

Log the current LangSmith tracing configuration status.

This should be called at application startup to provide visibility
into whether tracing is properly configured.

### `get_chat_tracer_callbacks(run_id: Optional[str] = None, run_name: Optional[str] = None, tags: Optional[List[str]] = None, metadata: Optional[Dict[str, Any]] = None) -> List[Any]`

Create LangSmith tracer callbacks for per-request tracing.

This enables tracing for specific requests (e.g., chat) without enabling
global tracing. Returns an empty list if API key is not configured.

Args:
    run_id: Optional explicit run ID for the trace (for feedback attachment)
    run_name: Optional name for the run (e.g., "chat.agentic.stream")
    tags: Optional tags for the run (e.g., ["chat", "agentic"])
    metadata: Optional metadata dict for the run

Returns:
    List containing LangChainTracer callback if API key is set, else empty list

### `submit_langsmith_feedback(run_id: str, score: float, key: str = 'user_feedback', comment: Optional[str] = None) -> bool`

Submit feedback to LangSmith for a specific run.

Args:
    run_id: The LangSmith run ID to attach feedback to
    score: Feedback score (typically 0.0 for negative, 1.0 for positive)
    key: Feedback key/category (default: "user_feedback")
    comment: Optional comment/reason for the feedback

Returns:
    True if feedback was successfully submitted, False otherwise

Note: Feedback submission only requires an API key, not global tracing.
The run_id must be from a traced run (e.g., chat requests with per-request tracing).
