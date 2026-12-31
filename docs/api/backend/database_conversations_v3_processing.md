# `database.conversations_v3_processing`

<small>`database/conversations_v3_processing.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/conversations_v3_processing.py)</small>

Conversation summary persistence and content-scoped retry fences.

**`_LIVE_INPUT_SCOPE`** = `('id', 'created_at', 'started_at', 'v3_recording_ids', 'kind', 'language', 'uses_custom_stt', 'source', 'data_protection`

**`CREATED_CLAIM`** = `timedelta(minutes=5)`

**`CREATED_MAX_ATTEMPTS`** = `5`

**`CREATED_PAGE`** = `8`

**`TERMINAL`** = `_Terminal()`


## class `_Terminal` *(internal)*

Falsy outcome: the row's processing obligation is already terminally failed.

Falsy so a caller that only asks "did this pass begin?" still stops, while the push path can
tell a settled terminal row from an unavailable one and acknowledge it instead of raising.

### `__bool__(self)`

## Functions

### `read_live_summary(uid, row, *, exact = False)`

### `store_summary(uid, cid, token, revision, structured, covers, *, live_input = None, firestore_client = None)`

### `settle_processing(uid, cid, token, revision, covers, *, skipped = False, notes = False, content_hash = None, word_floor_outcomes: tuple[bool, bool] | None = None, firestore_client = None)`

Settle one processing attempt; `notes` marks a completed notes write (arms the created delivery).

A settle is not a failure, so it clears the content-scoped attempt budget: the budget counts
consecutive failures, and a later pass on unchanged content must start from zero instead of
inheriting attempts that already succeeded. Returns True when this settle armed the
conversation-created delivery obligation.

### `pending_created(uid, *, firestore_client = None)`

Owed conversation-created deliveries for one owner (collection-scoped, bounded).

### `claim_created(uid, cid, *, firestore_client = None)`

Claim one owed delivery for a bounded lease; returns the attempt number or None.

A row that stopped qualifying (deleted, hidden, locked, discarded, already delivered) drops the
obligation instead of delivering. A live claim held by another worker is left alone.

### `finish_created(uid, cid, attempt, *, delivered, dropped = False, firestore_client = None)`

Record the delivery, drop an obligation the row no longer qualifies for, or release the claim.

Fenced by the attempt number so a superseded claimant cannot settle a successor's attempt.

### `processing_hash(row)`

### `begin_processing(uid, row, token, *, force = False, firestore_client = None)`

Claim one processing pass: True when it began, TERMINAL when the row is already exhausted.

False means the row cannot be processed right now (missing, deleted or locked). The budget
counts consecutive attempts on one content fingerprint: `settle_processing` clears it on
success, so only a run of failures can reach the terminal outcome.

### `failure_patch(*, retryable = True, reason = 'processing')`

### `fail_processing(uid, cid, token, revision, *, content_hash = None, retryable = True, firestore_client = None)`

### `settle_backfill_processing(uid, cid, *, failed, max_attempts, firestore_client = None)`

Clear the backfill notes marker once the live processing writer settled the row.

A raised attempt parks the row (never left on the live sweep's v3_process_pending) and retries
on the next backfill drain; after max_attempts it fails like a live exhausted row.

## Internal functions

### `_live_scope(row)`

### `_live_summary_fingerprint(row)`

### `_strict_live_append(frozen, current)`
