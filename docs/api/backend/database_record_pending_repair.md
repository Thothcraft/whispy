# `database.record_pending_repair`

<small>`database/record_pending_repair.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/record_pending_repair.py)</small>

Revocation-only exit for aged pending records whose conversation is absent.

## Functions

### `cancel_missing(store, uid, cid, *, now, preview = False)`

Re-read absence, identity, age and privacy in one transaction; retain audio.

Like cancel_fenced_recovery, a privacy rejection permits only revocation of
work. Erasure retains ownership of deleting documents and stored artifacts.
