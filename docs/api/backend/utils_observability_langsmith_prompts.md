# `utils.observability.langsmith_prompts`

<small>`utils/observability/langsmith_prompts.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/observability/langsmith_prompts.py)</small>

LangSmith prompt management with caching and versioning.

This module provides utilities for fetching prompts from LangSmith with:
- TTL-based caching to avoid per-request API calls
- Version tracking (prompt_name, prompt_commit) for traceability
- Safe fallback to hardcoded prompts if LangSmith is unavailable

**`DEFAULT_CACHE_TTL_SECONDS`** = `300`


## class `CachedPrompt`

Cached prompt template with metadata.

Decorators: `dataclass`

- **`template_text`** = `str`
- **`prompt_name`** = `str`
- **`prompt_commit`** = `Optional[str]`
- **`fetched_at`** = `float`
- **`source`** = `str`

## Functions

### `get_agentic_system_prompt_template() -> CachedPrompt`

Get the agentic system prompt template with caching.

Returns a CachedPrompt with template_text and metadata.
Falls back to hardcoded prompt if LangSmith is unavailable.

### `render_prompt(template_text: str, variables: Dict[str, Any]) -> str`

Render a prompt template with the given variables.

Uses str.format_map for safe substitution.
Missing variables will raise KeyError.

Args:
    template_text: Template string with {variable} placeholders
    variables: Dictionary of variable name -> value

Returns:
    Rendered prompt string

### `get_prompt_metadata() -> Tuple[str, Optional[str], str]`

Get current prompt metadata without re-fetching if cached.

Returns:
    Tuple of (prompt_name, prompt_commit, source)

### `clear_prompt_cache()`

Clear the prompt cache (useful for testing).

## Internal functions

### `_get_cache_ttl() -> int`

Get cache TTL from env or use default.

### `_get_agentic_prompt_name() -> str`

Get the LangSmith prompt name for the agentic system prompt.

### `_is_cache_valid(cached: CachedPrompt) -> bool`

Check if cached prompt is still valid based on TTL.

### `_fetch_prompt_from_langsmith(prompt_name: str) -> Optional[CachedPrompt]`

Fetch a prompt from LangSmith by name.

Returns CachedPrompt if successful, None if failed.

Note: Prompt fetching only requires an API key, not tracing to be enabled.
This allows prompt versioning to work even when global tracing is disabled.

### `_get_fallback_agentic_prompt_template() -> str`

Return the hardcoded fallback template for the agentic system prompt.

This matches the template format expected by LangSmith with {variable} placeholders.
