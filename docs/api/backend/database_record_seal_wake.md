# `database.record_seal_wake`

<small>`database/record_seal_wake.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/record_seal_wake.py)</small>

Prepare an atomic native-seal wake without cancelling an intake claim.

The retry-marker rule matches Q12-B's 17298c5201d7. A future unmarked clock
may belong to an older intake binary's claim and must survive a seal.

## Functions

### `prepare_native_wake(client, tx, uid, cid, row)`
