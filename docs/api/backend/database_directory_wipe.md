# `database.directory.wipe`

<small>`database/directory/wipe.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/directory/wipe.py)</small>

Required, retry-safe owner purge with admission fencing and writer drain.

## Functions

### `purge_owner_planes(uid: str, *, now: float | None = None) -> dict`

Zero IO without a directory binding; required erasure in every routing mode.
