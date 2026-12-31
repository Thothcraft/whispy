# `utils.conversations.quiet_finalization`

<small>`utils/conversations/quiet_finalization.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/quiet_finalization.py)</small>

Ship-on durable pendant/phone disconnect and crash recovery.

**`DOCUMENT_SIZE_LIMIT`** = `'document_size_limit'`


## class `EmptyExitChanged(RuntimeError)`

Custody changed between evaluation and fenced deletion.

## Functions

### `arm(uid: str, conversation_id: str, timeout: float, *, requires_byok: bool = False, firestore_client: Any = None) -> bool`

Return whether a durable quiet check now owns this conversation's finalization.

### `run(job_id: str, generation: int, *, firestore_client: Any = None) -> str`

## Internal functions

### `_dispatch(check: dict[str, Any]) -> None`

### `_empty_storage_proof(transaction: Any, uid: str, cid: str, *, firestore_client: Any = None) -> bool`
