# `database.listen_batch_reconnect`

<small>`database/listen_batch_reconnect.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/listen_batch_reconnect.py)</small>

One fenced producer at a time; socket drain never closes the logical archive.

The parent conversation is the transaction conflict boundary shared with normal
finalization and deletion. No job, generation, transcript or billing is changed.

## Functions

### `claim(uid: str, conversation_id: str, recording_session_id: str, *, token: str, origin_id: str, source: str, device_id: str, now: datetime, timeout: int, firestore_client: Any = None) -> str`

### `renew(uid, conversation_id, recording_session_id, token, *, now, firestore_client = None) -> bool`

### `disconnect(uid, conversation_id, recording_session_id, token, *, disconnected_at, now, timeout, terminal = False, firestore_client = None) -> str`

Caller has sealed/drained its archive. Replays cannot extend the deadline.

### `end_disabled_hold(uid, conversation_id, *, now, firestore_client = None) -> bool`

Retire an already drained hold without taking over its producer or terminal data.

The caller rearms the existing quiet outbox due now. A crash before rearming
still has the previously indexed wake (at most 120 seconds after drain).

## Internal functions

### `_refs(client, uid, cid, sid)`

### `_open(row)`

### `_boundary(row, now, zone_name)`
