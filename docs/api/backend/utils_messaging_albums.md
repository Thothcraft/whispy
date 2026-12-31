# `utils.messaging.albums`

<small>`utils/messaging/albums.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/messaging/albums.py)</small>

Durable album merge rules; request admission never waits for the debounce.

**`ALBUM_DEBOUNCE_SECONDS`** = `1.2`

**`ALBUM_MAX_WAIT_SECONDS`** = `3`


## Functions

### `album_ready_at(row, now)`

### `merge_album(prior, current)`
