# `database.episode_attach_memo`

<small>`database/episode_attach_memo.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/episode_attach_memo.py)</small>

A completed attach/recovery memo. No episode queries or reads on a hit.

## Functions

### `current_key(uid, row)`

### `matches(uid, cid, row, *, firestore_client = None, finalized = False)`

### `stamp(transaction, client, uid, cid, key, owner_id)`

Existing attach transaction, after all reads. Completion is separate.

The caller verified its semantic inputs against the transaction's row. The
stamp is deliberately not skippable until notes recovery has succeeded.

### `complete(uid, cid, row, owner, *, firestore_client = None, finalized = False)`
