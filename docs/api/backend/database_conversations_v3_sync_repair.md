# `database.conversations_v3_sync_repair`

<small>`database/conversations_v3_sync_repair.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/conversations_v3_sync_repair.py)</small>

Version-fenced operational repair for one explicitly nominated redirect chain.

**`COLLECTION`** = `'conversations_v3_sync_custody_repairs'`


## Functions

### `repair(client, uid, donor_id, *, mode = 'preview', receipt = None)`

## Internal functions

### `_valid_id(value)`

### `_digest(value)`

### `_version(snapshot)`

### `_write_patch(tx, ref, patch)`
