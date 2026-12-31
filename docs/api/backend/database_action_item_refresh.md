# `database.action_item_refresh`

<small>`database/action_item_refresh.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/action_item_refresh.py)</small>

Preserve automatic-refresh tasks and atomically carry exact donor completion.

Bounded IDs-only query plus full document reads includes soft deletions, unlike
list APIs. The conversation receipt serializes refreshes and retains identities
of subsequently hard-deleted rows. Source revision and account generation fence
stale work. Any error aborts; callers must not fall through to destructive replace.

## class `RefreshRevisionChanged(ValueError)`

The conversation's sync content revision moved after the caller's snapshot; no task writes ran.

### `__init__(self) -> None`

## class `RefreshConversationUnavailable(ValueError)`

The transaction rejected a stale target before any task writes.

### `__init__(self, successor_id: str | None = None) -> None`

## Functions

### `task_refs(user: Any, conversation_id: str, transaction: Any) -> list[Any]`

Bounded complete conversation membership, including deleted rows; overflow fails closed.

### `reconcile(uid: str, conversation_id: str, items: list[dict], *, expected_revision: int | None, donor_id: str | None = None, firestore_client: Any = None) -> dict | None`

### `claim_delivery(uid: str, conversation_id: str, task_ids: list[str], *, firestore_client: Any = None) -> list[dict]`

At most one submission per new ID; ambiguous external delivery is never blindly retried.

A crash after claim can leave an undelivered task. Exactly-once provider creation
requires provider idempotency/reconciliation, outside this preservation change.

### `pending_rows(uid: str, conversation_id: str, task_ids: list[str], *, firestore_client: Any = None) -> list[dict]`

Current payloads for derived vectors; delivery subsequently rechecks authoritative rows.
