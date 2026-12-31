# `database.stale_conversation_recovery`

<small>`database/stale_conversation_recovery.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/stale_conversation_recovery.py)</small>

Bounded, rotating reconnect recovery; cursor state never changes user content.

**`PAGE_SIZE`** = `10`

**`PAGE_BACKOFF`** = `timedelta(minutes=1)`

**`HEAD_CLAIM_INTERVAL`** = `3`


## Functions

### `get_stale_recovery_page(uid: str, *, cutoff: datetime, now: datetime | None = None, firestore_client: Any = None) -> list[dict[str, Any]]`

Claim at most ten rows, newest eligible first, resuming past prior attempts.

Read at most three bounded pages in shadow (tail, wrap and head probe),
plus cursor state and the deletion marker. A transaction CAS
advances the cursor *before* processing, so refusals, errors, cancellations,
or a worker dying cannot pin the head. A short/empty tail wraps on the next
claim. No snapshot lookup is needed for the cursor: deleted rows still make
valid value cursors. One minute between claims bounds reconnect storms.
The cursor and erasure marker use the same authoritative customer data
plane. Finalization's normal idempotency/privacy fences remain authoritative.

## Internal functions

### `_claim_page_txn(transaction, state_ref, revision, next_cursor, now, *, deletion_ref)`

CAS prevents concurrent reconnects from spending the same page budget.
