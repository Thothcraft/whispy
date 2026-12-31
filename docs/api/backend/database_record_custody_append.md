# `database.record_custody_append`

<small>`database/record_custody_append.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/record_custody_append.py)</small>

Exact upload fences: acquire before storage, revise only after acceptance.

## class `RecordCustodyFenceLost(RuntimeError)`

No successful ACK until this upload's own fence can be finalized.

## Functions

### `resolve_target(uid, cid, recording_session_id = None, *, firestore_client = None)`

Resolve the same user-scoped target before custody and record admission.

### `begin(uid, cid, session, *, firestore_client = None)`

### `finish(uid, cid, session, *, accepted, late_observed: bool = False, firestore_client = None)`

### `recover_committed(uid, cid, session, *, firestore_client = None)`

Finalize accepted bytes after a lost fence; persist an exact-request receipt.

Only the request that acquired serve custody calls this after durable storage
and an accepted response. The receipt makes retries of this recovery no-ops.
It contains metadata only; original audio and work remain immutable.

## Internal functions

### `_receipt(ref, session)`
