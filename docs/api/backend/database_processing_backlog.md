# `database.processing_backlog`

<small>`database/processing_backlog.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/processing_backlog.py)</small>

Metadata-only backlog totals, intent and transaction hooks. No transcript scans.

**`COLLECTION`** = `'processing_backlog_items'`

**`SUMMARY`** = `'processing_backlog'`


## Functions

### `get_firestore_client()`

### `external_write_fence(uid: str, *, firestore_client, transaction = None)`

### `summary_ref(uid: str, *, firestore_client = None)`

### `items(uid: str, *, firestore_client = None)`

### `read_processing_backlog_summary(uid: str) -> dict`

Deferred-processing summary document.

Module-level so the Firestore read probe attributes the get to this
function rather than a lambda or the request-memo wrapper.

### `read(uid: str) -> dict`

### `stage_transition(tx: Any, uid: str, conversation_id: str, existing: dict, incoming: dict, *, firestore_client = None) -> bool`

Stage a summary mutation in the caller's transaction.

Returns whether this attempt changed the summary. The caller drops the
request memo only after that transaction commits. Clearing it here would
let a concurrent reader refill the memo with the pre-commit document.

### `start(uid: str, *, period: str, remaining: float | None, cutoff: float, request_key: str, automatic: bool = False, begin: bool = True, trial: bool = False, priority_units: float = 0.0) -> dict`

Idempotent while active; every run is fenced to its chosen month and cutoff.

### `roll(uid: str, *, period: str, cutoff: float) -> dict | None`

Carry an owner's own earlier-month choice into ``period``; never creates one.

The caller has just confirmed the owner's recovery spends no finite
allowance, or that this is a trial grant. A manual choice rolls with a new
cutoff. A trial grant keeps its remaining hours, cutoff and cursors. A
conversion intent never rolls. Each gets a new token (fencing out any worker
of the old month) and the new period. A reservation carries over to finish
under its source's idempotent claim and receipts.

### `claim(uid: str, token: str, period: str) -> str | None`

### `checkpoint(uid: str, token: str, lease: str, updates: dict) -> bool`

### `release_undispatched_reservation(uid: str, token: str, lease: str, period: str, reserved: dict, *, audio_manifest: dict | None = None) -> dict | None`

Refund only a never-started excluded estimate, under choice/source fences.

Audio provenance was decrypted by the caller; compare its entire manifest
inside this transaction so a changed origin, lease or intent invalidates it.
Text claim history (even expired) is ambiguous and cannot be refunded.
Missing/legacy source shapes retain their reservation. This changes neither
usage-ledger spend nor the source, which remains discoverable for widening.

### `finish(uid: str, token: str, lease: str, period: str) -> bool`

Finish one choice and consume an already-authorized same-month upgrade.

Returns true only when a new fenced run needs scheduling. This transaction
serializes with upgrade arrival; the old worker can never overwrite its job.
Query/allowance failures use this same authority only when unreserved.

### `remove(uid: str, identity: str) -> None`

### `claim_item(uid: str, identity: str) -> str | None`

### `release_item(uid: str, identity: str, lease: str) -> None`

## Internal functions

### `_request_memo()`

Load the request memo only when a backlog read or committed write needs it.

Importing it registers Prometheus series. A fresh import of this module,
such as the archive-filter seam, must not register those series again.
