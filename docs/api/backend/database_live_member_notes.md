# `database.live_member_notes`

<small>`database/live_member_notes.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/live_member_notes.py)</small>

One automatic live-member fallback attempt per finalization/content revision.

The permit is consumed before paid work. A crash or provider failure cannot buy
it again; episode closure or explicit user processing exits this extra budget.

## Functions

### `claim(uid, conversation_id, fence, revision, *, firestore_client = None)`

## Internal functions

### `_claim(transaction, job_ref, conversation_ref, fence, revision, now)`
