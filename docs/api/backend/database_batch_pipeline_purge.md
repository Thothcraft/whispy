# `database.batch_pipeline_purge`

<small>`database/batch_pipeline_purge.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/batch_pipeline_purge.py)</small>

Bounded, retryable erasure of top-level batch state and referenced objects.

**`NAMESPACES`** = `('batch_pipeline_prod', 'batch_pipeline_dev')`

**`PAGE_SIZE`** = `100`


## Functions

### `result_document(client: Any, namespace: str, segment_id: str) -> Any`

### `purge_batch_owner(uid: str, *, firestore_client: Any = None, conversation_id: str | None = None, reason: str = 'deleted', protection_generation: int | None = None, namespaces: Iterable[str] = NAMESPACES, delete_uri: Callable[[str, str], None] | None = None) -> int`

Fence first; erase objects before metadata so partial failures can retry.

Conversation callers persist intent first. Account/protection changes
advance generation before scanning. Never clear physical GPU reservations:
lease loss does not prove inference idle. Purge both stage namespaces on
the customer data plane even when admission is off. Synthetic namespaces
require a loopback emulator client.

## Internal functions

### `_belongs(data: dict, conversation_id: str | None) -> bool`

### `_references(data: dict) -> set[str]`

### `_delete_job(client: Any, namespace: str, snapshot: Any, *, retain_ordering: bool, fence: Callable[[Any], None] | None = None) -> None`

Unlink one job while contending on scheduler control/queue fences.

``fence`` re-proves the caller's deletion authority inside this same
transaction, so the erase cannot commit after that authority is lost.

### `_erase_artifact(uid: str, namespace: str, snapshot: Any, data: dict[str, Any], delete_uri: Callable[[str, str], None], fence: Callable[[Any], None] | None = None, client: Any = None) -> bool`

Erase an artifact, returning whether its upload receipt had to stay.

### `_purge_owner_fairness(client: Any, namespace: str, key: str) -> None`

### `_write_erased_result(transaction: Any, result_ref: Any, result: dict, owner_ref: Any, owner: dict) -> None`

Retain only the ordering edge; no body, source identity, or reference.

``log_sequence`` (a log position) keeps an erased projection watermark
usable for the merge's catch-up depth.

### `_erase_result(client: Any, namespace: str, snapshot: Any, fence: Callable[[Any], None] | None = None) -> None`
