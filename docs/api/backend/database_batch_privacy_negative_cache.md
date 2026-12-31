# `database.batch_privacy_negative_cache`

<small>`database/batch_privacy_negative_cache.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/batch_privacy_negative_cache.py)</small>

Process-local NOT_FOUND hints certified by a transaction's WQ26 token.

Never stores snapshots, positive rows, Redis results or authorization decisions.
The token includes the server revision (including nanoseconds), preventing ABA.
Writers rotate it in the same Commit; the reader's token read enrolls that
authority in the transaction conflict set even when a document read is skipped.

**`LOOKUPS`** = `BoundedTTLCache()`

**`_NOT_FOUND`** = `_NotFound()`


## class `_NotFound` *(internal)*

- **`exists`** = `False`

### `to_dict(self)`

## Functions

### `read(client, uid, reference, collection, version, live_read, *, shadow, started)`

Only called after THIS transaction's uncached token read; None fails closed.

``started`` precedes the absence read, bounding even a slow authority walk.
A shadow hit always reads live, counts any newly existing doc as a mismatch,
and invalidates the hint. No TTL grace exempts a privacy mismatch.
