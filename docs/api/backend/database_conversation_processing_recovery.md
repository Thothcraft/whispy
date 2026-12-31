# `database.conversation_processing_recovery`

<small>`database/conversation_processing_recovery.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/conversation_processing_recovery.py)</small>

Age-bounded processing orphan recovery, fenced against every active job owner.

## Functions

### `stamp_processing_admission_if_absent(uid: str, conversation_id: str, *, firestore_client: Any = None) -> bool`

Stamp the authoritative admission fence on a legacy processing conversation.

### `complete_unstampable_orphan_conversation(uid: str, conversation_id: str, *, stale_after: timedelta, firestore_client: Any = None) -> bool`

`@refresh_terminal_visibility_after_commit`

Terminalize a legacy orphan that is too large to accept the admission fence.

### `complete_orphan_conversation(uid: str, conversation_id: str, *, expected_admitted_at: datetime | None, firestore_client: Any = None) -> bool`

`@refresh_terminal_visibility_after_commit`

Close one crash orphan through the generation/ownership fence.

## Internal functions

### `_has_active_processing_job(transaction: Any, data: dict, job_ref_for_id: Callable | None) -> bool`

### `_stamp_processing_admission_if_absent_txn(transaction: Any, conversation_ref: Any, now: datetime, job_ref_for_id: Callable | None = None) -> bool`

Server-owned migration: stamp the admission fence on a legacy processing row.

Returns ``True`` only when a bare ``processing`` row lacking a valid
``processing_admitted_at`` was stamped with ``now``. A row already stamped, in
any other lifecycle state, or absent is left untouched. The stamp is the sole
authority the orphan sweep trusts; it never terminalizes a row here.

### `_complete_unstampable_orphan_conversation_txn(transaction: Any, conversation_ref: Any, stale_before: datetime, job_ref_for_id: Callable | None = None) -> bool`

Terminalize a legacy orphan whose admission fence can never be stamped.

A conversation sitting at Firestore's 1 MiB document ceiling rejects every
growing write, so ``stamp_processing_admission_if_absent`` can never migrate
it: the row would stay ``processing`` for good while the sweep retries it
forever. The snapshot's server-owned ``update_time`` stands in for the fence
the document cannot carry — only a row no writer (including a live processor,
which is equally unable to write to it) has touched since ``stale_before`` is
terminalized. Every other ownership fence still applies, and the terminal
write only shrinks the document, so it fits where the stamp did not.

### `_complete_orphan_conversation_txn(transaction: Any, conversation_ref: Any, expected_admitted_at: datetime | None, now: datetime, uid: str | None = None, time_zone_for_uid: Callable[[str], str | None] | None = None, job_ref_for_id: Callable | None = None) -> bool`

Terminalize exactly the scanned orphan generation, fencing every live owner.

Verified immediately before the write, inside the transaction:
* still ``processing`` (not already completed/discarded/merging),
* not ``deferred`` (a desktop lazy row that intentionally stays on processing),
* no active durable job (a terminal job cannot own processing), and
* ``processing_admitted_at`` still equals the scanned generation (the processor
  has not renewed its lease or been re-admitted).

Only when every assumption still holds is the row moved to ``completed``. Any
divergence is an expected CAS fencing (``False``), never a terminalization of
live or durable-owned work. An untitled row also gets its deterministic title
(``kept_row_terminal_update``) so it never lands in the list untitled.
