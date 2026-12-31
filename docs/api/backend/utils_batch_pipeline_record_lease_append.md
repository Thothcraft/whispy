# `utils.batch_pipeline.record_lease_append`

<small>`utils/batch_pipeline/record_lease_append.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/record_lease_append.py)</small>

Retain an owner's late WAL holes for the existing partial continuation.

Unlike tail-only gap fill this uses actual retained sample coverage, so a
partial record and interior gaps are supported. Writes remain create-only.

## Functions

### `retention_window(row)`

Only sealed/partial records have a server-clock interval to fill.

### `retain(uid, cid, row, paths)`

### `wake_partial(store, uid, cid, now)`

No revision bump on a refused request; force a new inventory comparison.

Changing partial_run also fences an in-flight old-audio CAS. Stored chunks
remain discoverable even when the HTTP route conservatively keeps the WAL.

### `async rearm_partial(uid, cid, row, store)`

The partial-continuation wake, without the retained-copy work.

``retain_upload`` issues this even when the copy itself fails or is
unnecessary: forcing a new inventory comparison is what lets the record
discover already-durable chunks. A coverage memo hit still wants it, so the
wake is reachable on its own.

### `async retain_upload(uid, cid, row, paths, store)`
