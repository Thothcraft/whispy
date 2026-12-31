# `utils.conversations.processing_metrics`

<small>`utils/conversations/processing_metrics.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/processing_metrics.py)</small>

Bounded metrics for retryable synchronous conversation failures.

**`RETRYABLE_PROCESSING_FAILURE_CLASSES`** = `frozenset({'timeout', 'transport', 'provider_status'})`

**`RETRYABLE_PROCESSING_ROUTES`** = `frozenset({'conversation_processing', 'conversation_processing/app_result'})`

**`RETRYABLE_PROCESSING_RESPONSES_TOTAL`** = `Counter('omi_conversation_processing_retryable_responses_total', 'Synchronous conversation processing failures answered `


## Functions

### `record_retryable_processing_response(failure_class: str, route: str) -> None`
