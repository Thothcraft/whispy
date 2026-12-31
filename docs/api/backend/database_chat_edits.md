# `database.chat_edits`

<small>`database/chat_edits.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/chat_edits.py)</small>

Owner-scoped field snapshots for exact chat undo, with concurrency fences.

**`COLLECTIONS`** = `{'conversation': 'conversations', 'person': 'people', 'task': 'action_items'}`

**`FIELDS`** = `{'conversation': ('structured', 'user_title', 'user_overview', 'user_corrections', 'user_corrections_compressed'), 'pers`


## Functions

### `envelope(snapshot, summary)`

### `encode(value)`

### `decode(value)`

### `snapshot(uid, kind, target_id, *, firestore_client = None)`

### `restore(uid, kind, target_id, expected, previous, *, firestore_client = None)`

### `apply_update(uid, kind, target_id, expected, updates, *, firestore_client = None)`

Commit an owned domain's prepared fields, fencing the observed before state.

## Internal functions

### `_ref(uid, kind, target_id, client)`
