# `utils.llm.byok_errors`

<small>`utils/llm/byok_errors.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/byok_errors.py)</small>

**`_PERMANENT_FAILURE_CODES`** = `frozenset({'UNREGISTERED', 'INVALID_REGISTRATION_TOKEN', 'NOT_FOUND'})`

**`_QUOTA_ERROR_NAMES`** = `frozenset({'RateLimitError'})`

**`_ANTHROPIC_QUOTA_MARKERS`** = `('credit balance is too low', 'reached your specified api usage limits')`

**`_OPENROUTER_CREDIT_MARKERS`** = `('requires more credits', 'openrouter_credits')`

**`_FCM_SEND_EACH_LIMIT`** = `500`


## Functions

### `get_llm_error_source(provider: Optional[str]) -> str`

Return platform/byok for the current request and provider.

### `classify_byok_llm_error(error: Exception) -> Optional[str]`

Classify user-actionable BYOK failures for structured logging.

### `handle_llm_error(error: Exception, provider: Optional[str], feature: Optional[str] = None, model: Optional[str] = None, operation: str = 'chat') -> None`

Log LLM failures with source context.

### `async handle_llm_error_async(error: Exception, provider: Optional[str], feature: Optional[str] = None, model: Optional[str] = None, operation: str = 'chat') -> None`

Run LLM error handling off the event loop while preserving BYOK context.

## Internal functions

### `_get_status_code(error: Exception) -> Optional[int]`

### `_release_byok_llm_error_lock(uid: str, provider: str, reason: str) -> None`

Best-effort release of the dedupe lock; never raise from the error path.

### `_send_byok_llm_error_notification(uid: str, provider: str, reason: str) -> None`
