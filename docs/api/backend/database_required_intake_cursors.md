# `database.required_intake_cursors`

<small>`database/required_intake_cursors.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/required_intake_cursors.py)</small>

Bounded required-intake scans rotate without creating a second work queue.

## Functions

### `load(uid, phase, *, db_client)`

### `finish(uid, phase, before, after, generation, *, db_client)`

## Internal functions

### `_ref(uid, phase, client)`
