# `routers.listen.preview_custody`

<small>`routers/listen/preview_custody.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/listen/preview_custody.py)</small>

Promote unexpected local-preview audio before committing its original pack.

**`OMI_LISTEN_PREVIEW_BATCH_CUSTODY_TOTAL`** = `Counter('omi_listen_preview_batch_custody_total', 'Local-preview audio custody promotion attempts by bounded outcome', [`


## Functions

### `async claim_preview_batch_custody(receiver) -> bool`

Once per recording, before the first original pack can commit.

### `async archive_preview_frame(receiver, *args, **kwargs) -> bool`

Join the first-frame handoff even if its receive owner is cancelled.

Return cancellation to the caller, which synchronously enqueues the decoded
frame before re-raising it. The local reference is always joined; session
drain_all must not cancel a half-completed ownership/archive transfer.
Firestore SDK RPC deadlines/retry limits and archive I/O bounds still apply.

## Internal functions

### `_needs_claim(receiver) -> bool`
