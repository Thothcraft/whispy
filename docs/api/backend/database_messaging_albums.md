# `database.messaging_albums`

<small>`database/messaging_albums.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/messaging_albums.py)</small>

Album admission and generation CAS, under the existing encrypted inbox transaction.

## class `AlbumBatch`

Decorators: `dataclass`

- **`root`** = `Any`
- **`tail`** = `Any`
- **`row`** = `dict | None`
- **`sequence`** = `int`
- **`total`** = `int`

## Functions

### `read_album(tx, identity, message)`

### `append_album(tx, batch: AlbumBatch, part, payload, identity_id, now, channel, provider)`

### `seal_album(db, path, attachment_count, *, stale_seconds)`

Seal only the exact prepared snapshot. Admission contends on this same row.
