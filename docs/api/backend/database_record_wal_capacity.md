# `database.record_wal_capacity`

<small>`database/record_wal_capacity.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/record_wal_capacity.py)</small>

Transactional WAL storage reservations, shared by both stage namespaces.

Reservations precede object writes and never expire: a crashed request may own
an original even without a receipt. Only completed privacy erasure releases it.

**`NAMESPACE`** = `'batch_pipeline_prod'`

**`SCHEMA`** = `'record_wal_capacity_v1'`

**`RESERVATION_KIND`** = `'record_wal_reservation'`

**`ENCRYPTION_OVERHEAD`** = `32`


## class `CapacityExceeded(RuntimeError)`

### `__init__(self, scope)`

## Functions

### `reserve(client, tx, uid, entries)`

Called after all file reads, before any writes in the admitting transaction.

### `sample(client)`

`@read_origin('job:record_wal_handoff:capacity_sample')`

Exact reserved volume, including object-only crashes; no owner labels.

### `erase_file(client, reference, uid, *, fence = None)`

Release once, atomically with metadata deletion, after media erasure.

The caller owns the deletion tombstone/account gate and has swept originals
(including crash orphans). Quota rows have no owner_key and generic purge
discovery cannot erase their accounting before this transaction.

## Internal functions

### `_refs(client, uid)`

### `_counts(data)`
