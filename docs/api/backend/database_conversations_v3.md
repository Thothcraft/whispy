# `database.conversations_v3`

<small>`database/conversations_v3.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/conversations_v3.py)</small>

Bounded v3 reads and transaction-fenced leases/claims.

Only lifecycle calls commit_projection. Speech uses the existing conversation
codec; cached outlines are encrypted. Nothing is cleared after a lost race.

**`LIMIT`** = `128`

**`DERIVED_LIMIT`** = `_env_int('CONVERSATIONS_V3_DERIVED_LIMIT', 1024)`

**`DERIVED_BYTES`** = `_env_int('CONVERSATIONS_V3_DERIVED_BYTES', 16 * 1024 * 1024)`

**`SOURCE_LIMIT`** = `_env_int('CONVERSATIONS_V3_SOURCE_LIMIT', 400)`

**`CLAIM_READ_CHUNK`** = `100`

**`BACKFILL_LEASE`** = `'backfill-builder'`

**`SOURCE_FENCE_FIELDS`** = `('recording', 'deleted', 'deleted_spans', 'sync_merged_into', 'data_protection_level', 'is_locked', 'started_at', 'claim`

**`BLOCKED_BACKOFF_MAX`** = `timedelta(hours=1)`

**`SUCCESSOR_FIELDS`** = `['started_at', 'created_at', 'finished_at', 'status', 'recording', 'deleted', 'sync_merged_into', 'data_protection_level`

**`DOCUMENT_TOO_LARGE`** = `'exceeds the maximum allowed size'`

**`REQUEST_TOO_LARGE`** = `'Request payload size exceeds the limit'`

**`BATCH_ROW_BYTES`** = `2 * 1024 * 1024`

**`BATCH_WRITE_BYTES`** = `8 * 1024 * 1024`

**`BATCH_MAX_WRITES`** = `450`

**`BACKFILL_TRACKED`** = `('recording', 'claims', 'v3_pending', 'v3_pending_since', 'v3_audio_purge_pending', 'v3_audio_purge_retry_after', 'v3_au`

**`BACKFILL_SOURCES`** = `frozenset({'omi', 'phone'})`

**`BACKFILL_WINDOW_MAX`** = `10000`

**`BACKFILL_UNDO_PAGE`** = `100`


## Functions

### `closure_by_claims()`

### `user_conversations(client, uid)`

### `merge_donors_have_tasks(uid, donor_ids, *, firestore_client = None, transaction = None)`

Preserve standalone task links by checking the donor IDs without loading item content.

### `decode_row(uid, snapshot, *, data = None) -> dict[str, Any] | None`

### `source_fence(raw)`

### `recording_input(uid, snapshot)`

### `speech_moved(recording, current)`

True when a loaded source recording changed only by receiving more speech.

### `speech_end(row)`

Late text on a completed recording appends segments without moving finished_at.

### `adoptable(uid, ids, *, firestore_client = None)`

Derived rows that already own a planned id but were outside the loaded closure.

Only live derived rows qualify: a deleted or tombstoned target keeps raising, so a rebuild can
never resurrect a window the user deleted.

### `save_outline(uid, token, fingerprint, entries, *, key = 'builder', preview = None, firestore_client = None)`

Keep a paid outline even when this pass's projection commit later conflicts.

### `record_blocked(uid, token, reason, *, firestore_client = None)`

Deterministic conflicts back off per owner instead of retrying through the shared queue.

Fenced by the builder token: a stale pass must not park an owner after a successor committed.

### `backoff_until(uid, *, firestore_client = None)`

### `backoff_state(uid, *, firestore_client = None)`

(v3_backoff_until, v3_blocked_reason) from the owner's builder lease doc.

### `load(uid, *, conversation_id = None, firestore_client = None)`

### `unique_claims(claims)`

Identical claims (same conversation, same span) are one claim; order of first appearance is kept.

### `size_error(error)`

'document' or 'request' when a Firestore InvalidArgument is a size limit, else None.

### `fixed_write_bytes(recordings, rows, encrypted_cache)`

Estimated bytes every batch writes besides its rows: each source's claim update and the lease.

### `log_largest_write(staged, *, batch, batches)`

Name the largest document the failed transaction staged: kind and estimated bytes, never ids or content.

### `mark_pending(uid, cid, *, manual_end = False, firestore_client = None)`

### `commit_projection(uid, token, recordings, existing, rows, cache, *, clear_pending = True, remove = (), retire = None, key = 'builder', firestore_client = None)`

Commit derived rows and source claims; returns the ids of source recordings that kept moving.

``retire`` (live re-derive only) maps a row id to the soft-retirement patch the final batch applies:
its claims leave every loaded recording with the same commit that writes the rows absorbing them.

A recording that only received more speech during the pass does not fail the commit (a live
wearer would otherwise starve every pass): the windows planned from the loaded snapshot commit,
its claims merge onto the re-read document and it stays v3_pending so the next pass reads the
new speech. Derived rows and any other source change keep the strict source_changed fence.

### `release_claims(uid, row, *, firestore_client = None)`

Idempotent claim release after durable delete intent, before hard erasure.

A purge obligation lives on the recording. Live/pending recordings are never
eligible for reclaim. The builder sees the deleted interval even after the
conversation document has gone.

### `backfill_legacy_source(raw)`

A completed legacy pendant/phone conversation the v3 backfill may re-derive.

### `legacy_manual_end(raw)`

Legacy rows keep the trigger that closed them only in their relevance audit record.

### `backfill_conversion(recording)`

Source patch for a backfill donor: hidden as a recording, its notes and summary untouched.

### `load_derive(uid, *, since, until, run_id, rederive = False, firestore_client = None)`

One planned backfill partition: legacy donors, this run's converted donors and derived rows.

The operator plans partitions at five-minute silence gaps, so a stretch never spans two loads.
Overflow is a blocked partition, never a partial conversion. Unreadable or private legacy rows
stay ordinary visible conversations.

### `backfill_window_metadata(uid, since, until, *, firestore_client = None)`

Metadata only (no transcript decode) for planning an owner's window; refuses a truncated read.

### `pending_backfill_processing(uid, *, after = None, deadline = float('inf'), firestore_client = None)`

Read one backfill page and its next cursor. None means the budget expired.

### `backfill_run_documents(uid, run_id, *, firestore_client = None)`

Every document one backfill run stamped: converted donors and derived rows (ids and flags only).

### `deleted_after_backfill(donor)`

The owner deleted a backfilled copy of this donor: restoring it would resurrect what they deleted.

A delete releases the copy's claim and records its interval in deleted_spans. A converted donor
always has a claim, so no claim left also means every copy that covered it was deleted.

### `restore_backfill_donors(uid, token, ids, *, firestore_client = None)`

Undo one page of donors exactly: every tracked field returns to its pre-backfill value.

A donor whose backfilled copy the owner deleted stays converted (hidden), so the deletion holds;
returns (restored, kept ids).

### `delete_backfill_rows(uid, token, ids, *, firestore_client = None)`

Remove one page of backfill-derived rows. No tombstone: they were never the user's conversations.

### `claim_audio_purge(uid, rid, *, firestore_client = None)`

Close the owner before prefix deletion so late sync cannot reuse it.

### `transfer_claims(uid, sources, target, *, firestore_client = None)`

Replace source claims with the durable merged window before source erase.

### `outline_attempt(uid, token, fingerprint, *, key = 'builder', firestore_client = None)`

## Internal functions

### `_env_int(name, default)`

### `_mark_successor_pending(coll, recordings)`

Keep the latest stretch open while the recording after a rotation is captured or transcribed.

Batch recordings get no transcript until they seal. Only a recording that listen rotation
sealed carries the cap stamp; every other stretch keeps the plain five-minute rule.

### `_encoded_bytes(value)`

### `_rederive_prior(row)`

A previously derived backfill row offered to the planner as an open window with the same id.

The planner then rebuilds its boundaries, text and notes from the sources (an id is reused, never
deleted and recreated); edits made to the backfilled copy are not retained.
