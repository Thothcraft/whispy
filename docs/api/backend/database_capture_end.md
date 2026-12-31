# `database.capture_end`

<small>`database/capture_end.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/capture_end.py)</small>

Stores the phone's end-of-recording marker on its recording-session document.

Owns one field, ``capture_end``, on ``users/{uid}/recording_sessions/{id}``. The
session document stays the single authority for the recording's identity; this
module never creates one, never changes the binding, and stores only numbers
and closed labels.
Seal proofs read, never write, the capture's ``pipeline_ledger`` document.

**`RECORDING_SESSIONS_COLLECTION`** = `'recording_sessions'`

**`PIPELINE_LEDGER_COLLECTION`** = `'pipeline_ledger'`


## Functions

### `store(uid: str, recording_session_id: str, marker: Mapping[str, Any], *, firestore_client: Any = None) -> tuple[str, str | None]`

Write ``marker`` unless a later end is already stored.

Returns ``(outcome, conversation_id)``: ``stored``, ``duplicate`` (the same
end decision with the same pending count), ``stale`` (an older decision), or
``unbound`` when no session document exists for this owner.

### `load(uid: str, recording_session_id: str, *, firestore_client: Any = None) -> dict[str, Any] | None`

One document read; ``None`` when the session or its marker is absent.

### `load_ledger(uid: str, capture_id: str, *, firestore_client: Any = None) -> dict[str, Any] | None`

The capture's lifecycle-ledger document, or ``None``. One document read.

### `sealed(uid: str, conversation_data: Mapping[str, Any], *, firestore_client: Any = None) -> bool`

Whether the server's own seal proves this batch-owned live row ended with all its text landed.

The row decides first with no read (``policy.seal_barrier``); only a row
that passes reads its ledger document once, unless projection already
stamped every unit landed or held for recovery on the row. A read failure
is "not proven".

### `proven(uid: str, conversation_data: Mapping[str, Any], *, firestore_client: Any = None) -> bool`

Whether this row's recording is proven ended with its speech landed.

Asked by hold admission only when it would otherwise wait, outside any
transaction. A batch-owned live record is proven by the server's own seal
once every unit of its transcript has landed (``sealed``). Otherwise the
phone's marker decides: one session document read, and only for a row that
carries a recording session id. Any failure is "not proven"; the quiet rule
is the fallback, never an error.

## Internal functions

### `_client(firestore_client: Any) -> Any`

### `_ref(client: Any, uid: str, recording_session_id: str) -> Any`
