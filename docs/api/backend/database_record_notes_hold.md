# `database.record_notes_hold`

<small>`database/record_notes_hold.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/record_notes_hold.py)</small>

Delivery-only producer fence for completion-owned recording notes.

**`RETRY_SECONDS`** = `120`


## Functions

### `inspect(client, uid, producers)`

Read current custody, including upload revision, before a paid callback.

### `deadline(row)`

### `record_timeout(client, uid, blocked, *, now)`

After the real outbox park commits, record its fenced lifecycle outcome.

### `merge_producers(existing, incoming)`

### `admit(row, client, *, now)`

Mutate a due row only when custody refuses; shared by both delivery adapters.
