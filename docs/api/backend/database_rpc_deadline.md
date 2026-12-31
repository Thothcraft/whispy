# `database.rpc_deadline`

<small>`database/rpc_deadline.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/rpc_deadline.py)</small>

A wall-clock deadline for every RPC made inside a bounded destructive unit or run.

Per-request ``timeout`` arguments do not bound SDK-internal retries (the GCS
generation-match policy retries for 120 s) or calls the caller never sees
(transaction begin/commit/rollback). Inside ``rpc_deadline`` each call on a
bound Firestore or storage client runs once, with no SDK retry, and with a
timeout no longer than the time left; past the deadline it raises before
sending. This bounds latency only: a request already sent can still take
effect remotely after its client-side timeout, which is why remote erasures
are tracked as in flight on the account gate (``legal_holds``).
Outside the scope a bound client behaves exactly as before.

**`_MARK`** = `'_omi_rpc_deadline_bound'`

**`_FIRESTORE_METHODS`** = `('batch_get_documents', 'batch_write', 'begin_transaction', 'commit', 'create_document', 'delete_document', 'get_documen`

**`ROLLBACK_GRACE_SECONDS`** = `1.0`


## class `RpcDeadlineExceeded(TimeoutError)`

The unit's deadline passed; the call was not sent.

## Functions

### `now() -> float`

### `remaining() -> float | None`

### `rpc_deadline(at: float) -> Iterator[None]`

`@contextmanager`

Bound every RPC on bound clients in this context by monotonic time ``at`` (nested scopes only tighten).

### `override(at: float) -> Iterator[None]`

`@contextmanager`

Replace the current deadline with ``at``; callers cap ``at`` by any deadline they must still honour.

### `current() -> float | None`

### `bind_firestore_client(client: Any) -> Any`

Make ``client``'s RPCs honour ``rpc_deadline``; idempotent, a no-op for non-SDK clients.

### `bind_storage_client(client: Any) -> Any`

Cap ``client``'s HTTP timeouts by ``rpc_deadline`` and refuse to send past it; idempotent.

## Internal functions

### `_left_or_raise(name: str) -> float | None`

### `_bounded_gapic(name: str, call: Callable[..., Any]) -> Callable[..., Any]`
