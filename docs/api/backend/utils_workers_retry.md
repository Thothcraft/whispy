# `utils.workers.retry`

<small>`utils/workers/retry.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/workers/retry.py)</small>

The only allowed response shape for an expected retry from a task target (contract (d)).

A Cloud Tasks or Cloud Scheduler target returns 2xx when the delivery is consumed, 409
``{"status": "retry", "reason": <RetryReason>}`` for every expected condition, 400 for a malformed task,
and 500 only for an unexpected exception. Never 429 or 503: Cloud Tasks ignores ``Retry-After`` and
system-throttles a queue that sees fast 5xx (10-18 18:14Z and 10-19 04:52Z stalls).

Imports only ``utils.observability.reasons`` and FastAPI.

**`RETRY_STATUS_CODE`** = `409`


## class `ExpectedRetry(Exception)`

Raised by a handler for an expected, transient condition; the route answers ``retry_response``.

- **`reason`** = `RetryReason`

### `__init__(self, reason: RetryReason)`

## Functions

### `retry_response(reason: RetryReason) -> JSONResponse`

409 {"status": "retry", "reason": "<reason>"}. The only allowed shape for an expected retry.
