# `database.jobstore.codec`

<small>`database/jobstore/codec.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/jobstore/codec.py)</small>

jsonb codec for Firestore-shaped documents.

Batch documents carry Firestore-native values that JSON cannot hold (``datetime`` for TTL / audit stamps,
``bytes``). They are stored as one-key tagged objects and restored on read, so a document round-trips with
the types the store code wrote. ``$datetime`` and ``$bytes`` are reserved key names. Datetimes keep
microseconds and their offset; Firestore's nanosecond remainder is not representable in ``datetime``.

**`_DATETIME`** = `'$datetime'`

**`_BYTES`** = `'$bytes'`


## Functions

### `dumps(value: Any) -> str`

### `loads(text: str | bytes) -> Any`

### `canonical(value: Any) -> str`

Key-order-independent encoding, for comparing a Firestore document with its Postgres copy.

## Internal functions

### `_default(value: Any) -> Any`

### `_hook(obj: dict) -> Any`
