# `utils.conversations.v3.service`

<small>`utils/conversations/v3/service.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/v3/service.py)</small>

One named task and one renewable transaction lease per owner.

Markers are durable obligations. Dispatch failure never clears one; the sweeper
retries it. Switching admission off does not stop existing obligations.

**`RACES`** = `frozenset({'source_changed', 'lease_lost'})`

**`RACE_RETRY`** = `timedelta(minutes=1)`

**`BLOCKED`** = `frozenset({'target_exists', 'target_deleted', 'multiple_open_conversations', 'v3_source_closure_budget', 'v3_derived_bud`

**`NO_DRAIN`** = `frozenset({'account_deletion'})`

**`BACKFILL_NOTES_CONCURRENCY`** = `4`

**`BACKFILL_NOTES_ATTEMPTS`** = `3`

**`BACKFILL_SCAN_MAX_PAGES`** = `8`


## Functions

### `owner_tag(uid)`

### `redacted_cause(error)`

The blocking error's cause: its type, plus the size limit and byte counts for a Firestore size error.

Never the raw message: Firestore names the document path (owner and conversation ids).

### `recording_short_path(fn)`

### `historical_stretches(eligible, now, *, since, until, internal_end = False)`

Build settled stretches and verify the partition edge using actual speech bounds.

### `async reconcile(uid, *, on_open = False, conversation_id = None, derive = False, since = None, until = None, run_id = None, rederive = False, live = False, historical_timing = None, internal_end = False, report = None, _pass = 0)`

One builder pass. ``derive`` is one planned backfill partition ([since, until), one owner).

A derive pass applies every live planning, visibility and notes rule; it differs only in its
inputs (legacy donors instead of v3_pending recordings), in stamping rows ``backfilled`` and in
queueing notes on its own marker, drained by the backfill task instead of the live queue.
``live`` (with ``derive``) replans the owner's finished live windows from their sealed sources:
see rederive_store.load_live_rederive and _live_outcome. An explicit historical timing
receipt opts that repair into the serving sit-down profile.

### `async drain_processing(uid)`

### `pending_processing(uid)`

### `async sweep()`

### `async drain_backfill(uid, *, deadline, after = None, keep_going = None, concurrency = BACKFILL_NOTES_CONCURRENCY)`

Notes for backfilled rows, through the same _process as live, a few at a time until deadline.

Returns counts; ``remaining`` > 0 asks the caller for a continuation task. ``keep_going`` is
checked before each chunk so an undo stops new notes work.

### `purge_audio(uid, rid)`

### `async measure_legacy_users()`

### `has_pending(uid: str, deferred: Collection[str] = ()) -> bool`

## Internal functions

### `async _drain_blocked(uid, reason)`

### `_match(window, existing, used, *, preferred = None)`

### `_backfill_runs(window, recordings)`

The backfill runs whose donors contributed this window (live builder passes included), in line order.

### `_held_claims(recordings, cid)`

(recording id, list position, claim) for every claim the loaded sources hold for one row.

### `_speech(row)`

### `_spoken(row)`

Each stored segment of a row by recorded clock: (segment id, text, absolute start to 10 ms).

### `_same_window(row, original, held)`

The rebuilt window has the stored row's speech, bounds, claims and Home decision: leave it alone.

### `_survivor(original, planned)`

The rebuilt window that absorbed most of a retired row's time (earliest on a tie), if any.

### `_stored_bytes(value)`

Mirrors rederive_store.stored_bytes, kept here so the async reconcile path stays pure.

### `_retire_patch(survivor, run_id, prior)`

A retired live row becomes a sync bridge to the window that absorbed it.

Deleted and discarded hide it everywhere a merged-away conversation is hidden, reads by id follow
``sync_merged_into`` to the survivor, and dropping ``v3_derived`` keeps every v3 planning read
(closure claims, time queries, adoption) from treating it as a deletion tombstone.

### `_live_outcome(rows, existing, recordings, *, since, until, run_id)`

Turn a live re-derive's planned rows into what it writes, retires and records for undo.

Protected rows are never written. A rebuilt window equal to its stored row is not written (no
notes re-run). A rebuilt window keeps the id of the earliest row it absorbs (service._match);
every other eligible row it absorbs is retired into it. Returns (rows to write, retire patches,
touched row ids, recordings to commit, undo priors, ledger counts).

### `_commit(uid, token, recordings, existing, rows, cache, *, clear_pending = True, remove = (), retire = None, key = 'builder')`

### `async _process_leased(uid, row, token)`

### `_process(uid, row, token)`
