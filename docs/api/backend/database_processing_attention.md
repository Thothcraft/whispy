# `database.processing_attention`

<small>`database/processing_attention.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/processing_attention.py)</small>

Owner-scoped attention ledger and generation-fenced user retry claims.

**`LIMIT`** = `100`

**`SCAN_LIMIT`** = `500`

**`NON_RETRYABLE_ITEM_TTL`** = `timedelta(days=7)`

**`PERMANENTLY_NON_RETRYABLE_FAILURE_CODES`** = `frozenset({'recovery_structure_unavailable'})`

**`RETRY_LEASE_SECONDS`** = `1800`


## class `ClaimRejected(ValueError)`

## Functions

### `non_retryable_expiry_enabled() -> bool`

### `expired_non_retryable(item: dict[str, Any], now: datetime) -> bool`

### `expire_in_transaction(transaction: Any, observed: Any, now: datetime) -> bool`

Expire only the exact observed version; retries and deletes win over a stale poll.

### `items_ref(uid: str, *, firestore_client: Any | None = None) -> Any`

### `generation(row: dict[str, Any]) -> str`

### `item_id(conversation_id: str, row: dict[str, Any]) -> str`

### `timing(row: dict[str, Any]) -> dict[str, Any]`

### `create_in_transaction(transaction: Any, uid: str, conversation_ref: Any, row: dict[str, Any], updates: dict[str, Any], failure_code: str, now: datetime) -> None`

Call before ANY writes, after photo reads. The job's fence prevents duplicate terminals.

### `unresolved(row: dict[str, Any] | None) -> bool`

### `list_items(uid: str, limit: int | None = None, start_after: Any | None = None, *, firestore_client: Any | None = None) -> list[dict[str, Any]]`

### `now_utc() -> datetime`

### `claim_id(conversation_id: str, revision: str) -> str`

### `lease_live(operation: dict[str, Any], now: datetime) -> bool`

### `claim_in_transaction(transaction: Any, conv_ref: Any, uid: str, attention_ref: Any = None, expected_generation: str | None = None, staged_writes: list[Any] | None = None, idempotency_key: str | None = None, restart_succeeded: bool = False) -> tuple[dict[str, Any], bool]`

One current lease per input generation, immutable attempt/key identities.

All reads precede writes, including when retry-all stages multiple claims.
Keys joining a running attempt remain pinned to that attempt after failure
or abandonment. Attention keys always replay; explicit reprocess may admit
a fresh attempt after success, while still sharing the active writer.

### `claim(uid: str, conversation_id: str, attention_id: str | None = None, expected_generation: str | None = None, idempotency_key: str | None = None, restart_succeeded: bool = False) -> tuple[dict[str, Any], bool]`

### `owns_live_claim(uid: str, operation: dict[str, Any]) -> bool`

Check ownership immediately before paid work, including delayed batch entries.

### `finish_in_transaction(transaction: Any, conv_ref: Any, operation: dict[str, Any], state: str, attention_ref: Any = None) -> bool`

### `finish(uid: str, operation: dict[str, Any], state: str, attention_id: str | None = None) -> bool`

### `pending_conversations(uid: str, *, exclude: Callable[[dict[str, Any]], bool] | None = None) -> list[dict[str, Any]]`

Filter-independent pending Home rows, without deciding the viewer's local day.

Single-field indexes bound each candidate page; no account-history scan.
Debt timestamps are cleared by successful summary processing. Supplemental
captures use Home classification; its deadline never completes a stored job.

## Internal functions

### `_scan_pages(uid: str, start_after: Any | None, *, firestore_client: Any | None = None)`

Yield active items in bounded pages, advancing on the last scanned document.
