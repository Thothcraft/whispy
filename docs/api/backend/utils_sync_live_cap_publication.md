# `utils.sync.live_cap_publication`

<small>`utils/sync/live_cap_publication.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/live_cap_publication.py)</small>

One-use, process-owned source identity; retries cannot masquerade as fresh.

**`UNRECOVERED`** = `_Unrecovered()`


## class `_Unrecovered` *(internal)*

Sentinel: the publication error still has to surface.

## class `Publication`

### `__init__(self, uid: str, *, identity: str | None = None) -> None`

### `uid(self) -> str`

`@property`

### `identity(self) -> str`

`@property`

### `is_retry(self, uid: str) -> bool`

## Functions

### `retry_sleep(delay: float) -> None`

Backoff hook. Publication callers sleep only after releasing their lock.

### `commit_publication(client: Any, transactional_fn: Callable[..., Any], *, recover: Callable[[BaseException], Any] | None = None) -> Any`

Run one idempotent publication transaction with bounded fresh-transaction retries.

The callable must re-read before it writes. Backoff happens in
``run_transactional``, so the callable has to drop any session lock before
returning or raising. ``recover`` runs only after the error is final; return
``UNRECOVERED`` to keep today's failure, or a value to treat the audio as
durable and let the socket stay up.
