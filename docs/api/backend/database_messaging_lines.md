# `database.messaging_lines`

<small>`database/messaging_lines.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/messaging_lines.py)</small>

Which phone line a new link texts: the one with the most room, read in small random samples.

A line's room is its tighter limit: new people in the last 24 hours, or people linked. Each
line row holds `users` and `starts`, a map of hashed uid to {at, linked}. Starts drop out of the
map after 24 hours, or after the proof's lifetime if nobody texted, so the map stays small and
an abandoned connect sheet gives its slot back.

**`_DAY`** = `timedelta(hours=24)`

**`_SAMPLE`** = `8`


## Functions

### `assign_line(db, uid, channel, lines, *, now, hold)`

The address this person should text, or None when no line has room.

Someone who has linked keeps their line even past `max_users`, because their conversation is
already there and Keiki advises against moving people. A new code while one is pending keeps
the same line and slot.

### `read_line(db, tx, channel, address)`

### `record_link(db, tx, uid, channel, address, ref, row, now)`

Count the person on the line. Call after every read in the transaction.

### `release_link(tx, ref, row)`

A slot in the last 24 hours stays spent: the line has still opened that conversation.

## Internal functions

### `_line_ref(db, channel, address)`

### `_placement_ref(db, uid, channel)`

### `_live_starts(row, now, hold)`

### `_room(line, row, starts, who, now)`

Fraction of the tighter limit still free for this person; 0 means the line is full.
