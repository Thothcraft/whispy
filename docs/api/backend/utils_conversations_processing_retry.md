# `utils.conversations.processing_retry`

<small>`utils/conversations/processing_retry.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/processing_retry.py)</small>

Failure policy at the processing boundary; never classify by exception text.

## Functions

### `processing_failure_code(error: BaseException) -> str`

Unwrap composition errors before deciding whether another burst can help.

A processing HTTP 500 with no provider cause is a failed processing seam,
not evidence of a transient provider outage. SDK timeouts/connections and
provider 429/5xx retain bounded recovery. The explicit cause is authoritative
even when an SDK rollback error masks it via __context__. Every generic
processing_failed wrapper must enter this classifier, including one with
only __context__ (even suppressed context). Missing or cyclic chains are
not proven transient: they use the deterministic bounded-then-terminal
policy and cannot receive a delayed second budget.

### `retryable_provider_failure_class(error: BaseException) -> str | None`

Return a bounded provider/transport class for synchronous HTTP recovery.

The durable finalization lane deliberately has a broader classifier because
it can retry transient Firestore failures too. The request/response boundary
only turns provider or HTTP transport failures into the caller's retryable
contract; local database faults stay on the generic processing error path.

## Internal functions

### `_provider_exception_types(*names: str) -> tuple[type[BaseException], ...]`

Return available SDK exception classes, tolerating intentionally small stubs.
