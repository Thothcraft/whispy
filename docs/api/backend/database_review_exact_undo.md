# `database.review_exact_undo`

<small>`database/review_exact_undo.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/review_exact_undo.py)</small>

Exact row and generation fences for reversible soft cleanup, never hard deletion.

## Functions

### `patched_row(row, patch)`

### `restored_row(row, fields)`

### `journal_fences(edits, rows, expected_records, witnesses = None, *, uid = None)`

### `validate_generation(uid, tx, journal)`

### `validate_row(journal, collection, key, current, expected)`

### `witness_snapshot(uid, path, raw)`
