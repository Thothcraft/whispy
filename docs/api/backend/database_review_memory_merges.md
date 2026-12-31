# `database.review_memory_merges`

<small>`database/review_memory_merges.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/review_memory_merges.py)</small>

Recoverable duplicate-fact merge journal; undo appends two direct-user tails.

## Functions

### `record_merge(uid, change, edit, edit_key, *, expected_records = None)`

### `set_undone(uid, change_id, undone, data)`

## Internal functions

### `_merge(uid, rows, content, action_id)`
