# `utils.sync.cap_hold_erasure`

<small>`utils/sync/cap_hold_erasure.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/cap_hold_erasure.py)</small>

Erase held content, retaining only allowlisted v4 publication/audit evidence.

## Functions

### `terminal_receipts(row: dict) -> dict`

No paths, provider results, transcripts, or encrypted metadata survive.

Piece names can be file paths, so retain only their opaque digest. Source
seconds (rather than charged seconds) also describe settled empty pieces.
This map shares the existing v4 tombstone's lifetime and owner erasure.

### `erase(uid: str, snapshot: Any, row: dict[str, Any]) -> None`

## Internal functions

### `_destinations(record: dict) -> set[str]`

### `_erase_objects(uid: str, snapshot: Any, row: dict[str, Any]) -> None`
