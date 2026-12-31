# `database.conversations_v3_backfill_runs`

<small>`database/conversations_v3_backfill_runs.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/conversations_v3_backfill_runs.py)</small>

Per-owner v3 backfill run ledger. The run document holds counts, windows and outcomes only.

A live re-derive also keeps its undo priors (the touched rows' stored documents) in the run's
`priors` subcollection, at the same protection level as the rows they copy.

`users/{uid}/conversations_v3_backfill_runs/{run_id}` lives under the owner, so account deletion
erases it with the account. A run is a planned list of partitions (each a silence-bounded slice of
the window); the Cloud Tasks chain walks them in order and every step is recorded here, which makes
a run resumable, idempotent and the unit that undo targets.

**`COLLECTION`** = `'conversations_v3_backfill_runs'`

**`LIVE_MODE`** = `'rederive-live'`

**`FINISHED`** = `frozenset({'committed', 'blocked', 'undone'})`

**`STOPPED`** = `FINISHED | {'undoing'}`

**`STARTS`** = `'conversations_v3_backfill_starts'`

**`PRIORS`** = `'conversations_v3_rederive_priors'`

**`PRIORS_PAGE_BYTES`** = `4 * 1024 * 1024`

**`PRIORS_PAGE_DOCS`** = `100`

**`PRIORS_READ_PAGE`** = `200`


## Functions

### `run_ref(client, uid, run_id)`

### `create_run(uid, run_id, record, *, firestore_client = None)`

Create a planned run once; an existing run id is never overwritten.

### `get_run(uid, run_id, *, firestore_client = None)`

### `list_runs(uid, *, firestore_client = None)`

### `update_run(uid, run_id, *, status = None, partition = None, patch = None, expect = None, expected_drain_seq = None, firestore_client = None)`

Record one step. `partition` is (index, fields) merged into that partition's counts.

`expect` refuses the write unless the run is in one of those states, so a stopped run (undoing,
undone, blocked) cannot be advanced by a late task.
`expected_drain_seq` also requires the partition to still be in notes at the observed sequence.
Use it for every notes continuation and commit, even when the scan cursor did not move.

### `mark_start(uid, run_id, *, firestore_client = None)`

### `pending_starts(limit, *, firestore_client = None)`

### `clear_start(uid, run_id, *, firestore_client = None)`

### `save_priors(uid, run_id, entries, *, firestore_client = None)`

Record priors before the commit that changes their rows; a later attempt overwrites its own.

### `drop_priors(uid, run_id, conversation_ids, *, firestore_client = None)`

Delete these conversations' priors from one run (blind deletes, a page per transaction).

### `purge_conversation_priors(uid, conversation_ids, reason, *, firestore_client = None, keep_level = None)`

The owner deleted or re-protected these conversations: no undo copy of them is kept.

Each existing prior becomes a stub with no content (``purged``: reason), in every live re-derive
run of the owner, so that run's undo refuses as a whole rather than restoring around them. With
``keep_level``, copies already at that protection level, and copies of created rows (which hold no
row), are kept.

### `get_priors(uid, run_id, conversation_ids, *, firestore_client = None)`

The priors of these conversations in one run (by-id reads; missing ones are left out).

### `list_priors(uid, run_id, *, firestore_client = None)`

Every prior of one run, in id-ordered pages.

## Internal functions

### `_starts(client, uid)`

### `_priors(client, uid, run_id)`

### `_live_run_ids(uid, *, firestore_client = None)`

Every live re-derive run of an owner, in id-ordered pages (no cap on how many runs).
