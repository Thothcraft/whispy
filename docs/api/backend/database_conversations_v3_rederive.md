# `database.conversations_v3_rederive`

<small>`database/conversations_v3_rederive.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/conversations_v3_rederive.py)</small>

Live re-derive reads and undo for the per-owner v3 repair tool (utils/conversations/v3/backfill.py).

One owner's finished live v3 windows in [since, until) are replanned from their source recordings by
the live planner after a planner fix. Only rows nobody else owns are offered as open priors; every
other row the loaded sources touch is offered as a published finished row, so its speech, claims and
audio stay exactly where they are, and it is never written. The projection commit itself stays in
database/conversations_v3.py (commit_projection's ``retire``). Runbook: docs/runbooks/conversations-v3.md.

**`REDERIVE_LIVE_LIMIT`** = `256`

**`SOURCE_MAX_BYTES`** = `1000000`

**`CLAIM_BYTES`** = `120`

**`OWNER_EDIT_FIELDS`** = `('user_title', 'user_overview', 'user_corrections', 'has_transcript_corrections', 'transcript_correction_overlay', 'manu`

**`OWNER_SURFACE_FIELDS`** = `(*OWNER_EDIT_FIELDS, 'data_protection_level', 'visibility', 'is_locked', 'deleted', 'discarded', 'sync_merged_into', 'fo`

**`CHANGED_BEFORE_SETTLE`** = `'changed_before_settle'`

**`PURGED_REASONS`** = `{'deleted': 'owner_deleted_rebuilt_row', 'protection': 'owner_edited_rebuilt_row'}`

**`UNDO_GROUP_BYTES`** = `8000000`

**`SOURCE_CLAIMS_BYTES`** = `64000`


## Functions

### `stored_bytes(value)`

The projection's JSON size estimate (database.conversations_v3 size log) for a stored value.

### `live_row_protection(raw, *, since, until, run_id = None)`

Why a live v3 row must stay exactly as it is during a re-derive (None: it may be rebuilt).

### `summary_edited(raw)`

The owner rewrote the summary: the summary edit endpoint deletes generated sections.

Older edits carry no separate marker, so a written card with an overview and no sections is
treated as edited (the rule refinement applies to locked cards).

### `live_source_block(raw)`

Why a source recording must not be replanned now (None: it is sealed and settled).

### `load_live_rederive(uid, *, since, until, run_id, firestore_client = None)`

One live re-derive partition: sealed sources, their rows and every row their claims name.

Returns (recordings, existing, cache, counts). ``existing`` holds eligible rows as open priors
and protected rows (``_v3_protected``: reason) as finished published rows; ``counts`` is the
ledger's skipped/blocked tally. Overflow blocks the partition, never a partial replan.

### `owner_surface(row)`

A digest of the owner-changeable surface of a stored row (never content in the ledger).

### `owner_changed(row, entry)`

The owner (or a merge) acted on a row the run wrote, created or retired, after the run.

Once the run's partition settled its notes, the row's owner surface is compared with the digest
recorded then (``baseline``). Before that, the fields the run itself never sets are compared with
the prior document, and a retired row must still be the run's bridge to its survivor.

### `already_undone(row, entry, run_id)`

This run's undo already handled the row: restored to its prior, or hidden awaiting erasure.

The Firestore commit hook stamps home feed versions onto every conversation write, so a restored
row equals its prior apart from those fields.

### `purged_reason(entries)`

### `record_baselines(uid, run_id, ids = None, *, firestore_client = None)`

After a partition settles its notes, digest the owner surface of every row the run stamped.

``ids`` are the partition's copies (every copy of the run when None). A row the owner already
changed between the commit and now (checked against the prior, as before a baseline exists)
gets a baseline that never matches, so undo keeps refusing it.

### `undo_group_fits(entries)`

One undo group's restore (rows, their sources and the lease reads) fits one transaction.

### `drop_unwritten_priors(uid, run_id, entries, *, firestore_client = None)`

Keep copies only of rows a run has stamped since the copy; drop the rest.

A row no run stamped after its copy (its stamp is still the copy's) was never written by this
run, or was already restored by its undo; a row that is gone has nothing to restore. So every
kept copy belongs to a row a run stamped, which the deletion and protection paths reach, and a
row a newer run restamped keeps its copy, so undo still waits for that run.

### `drop_stale_priors(uid, run_id, ids = None, *, firestore_client = None)`

Before an attempt or an undo: drop this run's copies of rows it never stamped.

A process that stopped between recording copies and stamping their rows leaves such copies;
undo never restores an unstamped row, so they are only ever retained content. A partition's
attempt checks the rows it loaded (``ids``); resume and undo check every copy of the run.

### `live_undo_blocker(uid, run_id, entries, *, firestore_client = None)`

Checked before any group restores, so a refusal leaves the run whole (each group re-checks).

### `undo_live_rederive(uid, held_leases, run_id, entries, *, firestore_client = None)`

Restore one source-connected group of a live re-derive exactly, in one transaction.

``entries`` are the run's priors: ``raw`` (the row as stored before the run), or ``created`` for a
row the run made, plus ``claims`` (each claim the row held, with its source and list position).
Only rows still stamped by this run are restored; their sources get back exactly the claims they
had, in place. A created row is hidden here (retired, with no claims) and returns its id in
``created`` for the caller to erase with the conversation deletion helper, which also removes its
child collections. Refuses when a newer run restamped a row, or the owner deleted or edited one.

## Internal functions

### `_rederive_live_prior(row, raw)`

A live row offered to the planner as an open window that keeps its id (legacy re-derive's reset).

Its sources are recomputed from the lines it receives, and the stored document is kept verbatim
(``_v3_raw``) for the undo ledger and for the unchanged-window check.

### `_unstamped(row)`

### `_run_priors(uid, run_id, ids, client)`

A partition's own copies by id, so a long run reads each copy a bounded number of times.
