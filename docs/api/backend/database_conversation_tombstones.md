# `database.conversation_tombstones`

<small>`database/conversation_tombstones.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/conversation_tombstones.py)</small>

Content-free user deletion intent, independent of hard-delete/processing rollback.

**`COLLECTION`** = `'deleted_conversations'`


## Functions

### `is_deleted(uid: str, conversation_id: str) -> bool`

### `defer_batch_purges(uid: str) -> Iterator[List[str]]`

`@contextmanager`

Arm a durable purge obligation instead of running the purge inside ``record_deletion``.

The per-conversation purge scans every batch-pipeline row the owner has, so
its cost grows with account history (minutes for heavy owners). Inside this
scope ``record_deletion`` writes the obligation in the same commit as the
tombstone; the backend-sync reconciler owns dispatching it.

### `accept_deletion(uid: str, conversation_id: str, *, firestore_client: Any = None, legal_hold_deferred: bool = False, arm_erasure: bool = True) -> None`

`@cache_writer('tombstone_negative_cache')`

Accept a delete without the account gate: hide it now, owe its erasure durably.

One transaction writes the tombstone (kept if a retry already wrote it), marks
the row ``deleted`` so every product read drops it at once, and arms the
erasure obligation; its runner performs the request's cascade under the gate,
which also arms the batch purge. Nothing is erased here. An active legal hold
rejects the request as before; a hold placed after this commit stops the
erasure and the conversation stays hidden but retained.

``legal_hold_deferred`` is the held-account path (P7 Decision 4: a hold
blocks physical disposal, never product access): the caller has confirmed
an active hold, so the delete is accepted, hidden and retained instead of
rejected. The tombstone records it so release can account for it. With
``arm_erasure=False`` (a non-cascade delete) no cascade obligation is
armed, because the runner's erasure is a cascade the user did not ask for.

### `clear_legal_hold_deferral(uid: str, conversation_id: str, *, firestore_client: Any = None) -> None`

The held accept fell through to a normal delete: release follow-up no longer owes it.

### `record_deletion(uid: str, conversation_id: str) -> None`

`@cache_writer('tombstone_negative_cache')`

## Internal functions

### `_tombstone_payload(conversation_id: str, row: dict) -> dict`

### `_in_transaction(client: Any, body: Any) -> Any`
