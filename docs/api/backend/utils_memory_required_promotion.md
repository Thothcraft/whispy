# `utils.memory.required_promotion`

<small>`utils/memory/required_promotion.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/required_promotion.py)</small>

Required-processing helpers for explicit canonical memory submissions.

Explicit ``create_memory`` calls retain their durable product contract, but the
submitted text must be processed before it becomes eligible for Long-term.  The
submission itself always enters the canonical system as Short-term.

**`REQUIRED_PROMOTION_REASON_MANUAL`** = `'manual_user_assertion'`

**`REQUIRED_PROMOTION_STATUS_PENDING`** = `'pending'`

**`REQUIRED_PROMOTION_STATUS_PROMOTED`** = `'promoted'`

**`REQUIRED_PROMOTION_STATUS_FAILED_RETRYABLE`** = `'failed_retryable'`

**`REQUIRED_PROCESSING_STATUS_PENDING`** = `'pending_processing'`

**`REQUIRED_PROCESSING_STATUS_PROCESSED`** = `'processed'`

**`REQUIRED_PROCESSING_STATUS_FAILED_RETRYABLE`** = `'processing_failed_retryable'`

**`REQUIRED_PROCESSING_STATUS_REJECTED`** = `'processing_rejected'`

**`ADMISSION_CANDIDATE_STATUS_PENDING`** = `'pending_admission'`

**`REQUIRED_PROMOTION_STATUSES`** = `{REQUIRED_PROMOTION_STATUS_PENDING, REQUIRED_PROMOTION_STATUS_FAILED_RETRYABLE}`


## Functions

### `required_processing_payload(data: Dict[str, Any], *, source_surface: str) -> Dict[str, Any]`

Create a readable Short-term submission that requires durable processing.

``required`` means the processor must eventually produce a durable outcome;
it no longer means that the raw submitted text is immediately promotable.

## Internal functions

### `_first_evidence(data: Dict[str, Any]) -> Dict[str, Any]`

### `_content_hash(data: Dict[str, Any]) -> str`
