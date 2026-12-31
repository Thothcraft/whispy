# `database.record_wal_handoff`

<small>`database/record_wal_handoff.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/record_wal_handoff.py)</small>

Non-expiring, all-file WAL custody under the existing native record owner.

This protocol never enrolls a provider job. Per-file pending work and its wake
are committed with the bundle, and survive admission rollback and phone loss.

**`SCHEMA`** = `'record_wal_handoff_v1'`

**`VERSION`** = `1`

**`JOB_PREFIX`** = `'bp_wh_'`

**`BUNDLE_KIND`** = `'record_wal_bundle'`

**`FILE_KIND`** = `'record_wal_file'`

**`PENDING_REASON`** = `'source_alignment_pending'`

**`FENCE_SECONDS`** = `600`


## class `HandoffConflict(RuntimeError)`

Unresolved ownership or lost exact-request fence; keep the phone copy.

## Functions

### `identity(value)`

### `bundle_id(uid, cid, files)`

### `intake_collection(client, namespace)`

### `check_owner_authority(client, tx, uid, cid, source, device, expected_generation = None, *, sampling_read_budget = None)`

### `has_receipts(uid, cid, *, firestore_client = None)`

### `begin(client, namespace, uid, cid, files, source, device)`

A scoped fence independent of RECORD_TOKEN_LEASE_MODE (including off).

### `commit(client, namespace, fence, receipts)`

CAS owner/privacy/fence; commit every original, work, wake and revision.

### `check_fence(client, namespace, fence)`

### `status(receipt)`

### `read_status(client, namespace, uid, job_id)`

### `pending_sample(client, namespace)`

`@read_origin('job:record_wal_handoff:pending_sample')`

Indexed work discovery, independent of phones, producer switch and TTL.

## Internal functions

### `_ref(client, namespace, key)`

### `_file_ref(client, namespace, file_id)`
