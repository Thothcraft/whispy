# `database.recurring_voice_privacy`

<small>`database/recurring_voice_privacy.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/recurring_voice_privacy.py)</small>

Recurring transcript IDs are revocable pointers; opt-out erases stored pointers.

**`SCRUB_PAGE_SIZE`** = `100`


## Functions

### `filter_processing_write(transaction, user, data)`

Fence a late processing save against opt-out and profile revocation.

The owner/profile reads share the transcript write's transaction. Either
the save wins and the opt-out scrub erases it, or the save observes revoked
authority (including on retry) and cannot restore a scrubbed pointer.

### `filter_segments(uid, segments, *, firestore_client = None)`

Read boundary: never expose a stale, expired or rejected recurring link.

### `scrub_transcripts(uid, *, firestore_client)`

Opt-out cleanup: page IDs, then re-read/write one bounded document per transaction.

Retries start from the beginning and are idempotent. A concurrent edit is
re-read rather than overwritten; a wipe fences the write. Consent/profile
readers revoke links immediately, including while this sweep is running.
Processing saves validate authority in their write transaction, so a save
after this scan passed its document cannot put the pointer back.
