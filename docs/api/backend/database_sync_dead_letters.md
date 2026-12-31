# `database.sync_dead_letters`

<small>`database/sync_dead_letters.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/sync_dead_letters.py)</small>

Durable dead-letter ledger for terminal backfill sync failures.

One document per job in ``sync_dead_letters/{job_id}`` carrying only bounded
operational fields — uid, job_id, an optional assigned conversation_id,
``lane='backfill'``, ``status='pending'|'dead_letter'``, a closed
``failure_code`` vocabulary, ``attempt_count``, ``created_at``, and
``dead_lettered_at`` once confirmed. No raw error strings, file paths,
transcript, or audio bytes may ever land here.

The Redis sync job is the client-visible truth and keeps its existing
``failed``/``partial_failure`` contract; this ledger is the durable diagnosis
that survives the 24h Redis TTL. A terminal publisher must write the pending
record *before* the Redis terminal transition and confirm it afterwards, so a
crash anywhere in the sequence leaves at most a pending doc — durable enough
for the terminal-delivery path to confirm before ACK/cleanup, and never a
double client-visible status.

**`DEAD_LETTERS_COLLECTION`** = `'sync_dead_letters'`

**`DEAD_LETTER_LANE`** = `'backfill'`

**`STATUS_PENDING`** = `'pending'`

**`STATUS_DEAD_LETTER`** = `'dead_letter'`

**`FAILURE_CODES`** = `frozenset({'speaker_embedding_unconfigured', 'speaker_embedding_failed', 'typesense_projection_failed', 'stt_failed', 'l`


## Functions

### `dead_letter_failure_code(reason: Any) -> str`

Map any reason/error code into the closed ledger vocabulary.

### `record_dead_letter_pending(*, job_id: str, uid: Any, conversation_id: Any = None, failure_code: str = 'unknown', firestore_client: Any = None) -> dict[str, Any]`

Write the pending ledger record a backfill terminal publish requires.

Idempotent on the ``job_id`` document id: repeat terminal attempts only
increment ``attempt_count`` and keep the original ``created_at``. A doc
already confirmed stays ``dead_letter`` — confirmation never regresses.
Raises on Firestore failure; callers must let that fail the publish closed
rather than terminalizing Redis without the durable record.

### `get_dead_letter(job_id: str, *, firestore_client: Any = None) -> Optional[dict[str, Any]]`

Return the ledger doc for ``job_id`` or ``None`` when it does not exist.

### `confirm_dead_letter(job_id: str, *, firestore_client: Any = None) -> Optional[dict[str, Any]]`

Flip a pending record to ``dead_letter``; ``None`` when the doc is missing.

The ``sync_backfill_dead_letter`` event is emitted only when the
transaction's winning attempt performed the ``pending -> dead_letter``
write itself — a retried attempt that observes an already-confirmed doc
returns ``did_transition=False``, so redeliveries and transaction retries
cannot double-count the confirmed cohort.

### `ensure_dead_letter_confirmed(job_id: str, *, uid: Any = None, conversation_id: Any = None, failure_code: str = 'unknown', firestore_client: Any = None) -> dict[str, Any]`

Confirm the ledger doc, writing the pending record first when absent.

The terminal-delivery path uses this before ACK/cleanup: a worker that won
the Redis terminal CAS but crashed before confirming leaves a pending doc
this call closes out, and a doc that never landed (older code, wedge) is
created and confirmed in the same pass — but only when the caller supplies
a uid, so a fabricated replacement can never pass for the real record. Any
identity mismatch fails closed instead of confirming someone else's doc.

## Internal functions

### `_client(firestore_client: Any = None) -> Any`

### `_doc_ref(client: Any, job_id: str) -> Any`

### `_emit_confirmed(doc: dict[str, Any]) -> None`

### `_validate_dead_letter_identity(doc: dict[str, Any], job_id: str, uid: Any) -> None`

Fail closed when a ledger doc does not belong to this job/uid pair.
