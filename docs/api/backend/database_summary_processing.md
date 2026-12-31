# `database.summary_processing`

<small>`database/summary_processing.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/summary_processing.py)</small>

First-summary worker fence using the conversation snapshot already loaded.

One conditional claim write, zero extra reads. The request heartbeats its
outbox lease; only a replacement owner fences the lifecycle writer.

**`MAX_EMPTY_FAILURES`** = `3`


## class `EmptyFailureOutcome(Enum)`

- **`RETRY`** = `'retry'`
- **`BLOCKED`** = `'blocked'`
- **`OWNER_MISMATCH`** = `'owner_mismatch'`
- **`STALE`** = `'stale'`
- **`UNAVAILABLE`** = `'unavailable'`

## Functions

### `claim_from_snapshot(client: Any, uid: str, conversation_id: str, row: dict[str, Any]) -> bool`

### `record_empty_failure(client: Any, collection: str, document_id: str, owner: str, token: str) -> EmptyFailureOutcome`

Cap empty-output retries and remove terminal debt atomically.

Never touch structured content, including a summary committed before a
lost acknowledgement. All reads precede writes, and both owner and task
token must still match before this attempt can record a failure.
