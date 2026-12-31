# `utils.other.lake_wipe`

<small>`utils/other/lake_wipe.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/other/lake_wipe.py)</small>

Required lake erasure steps, outside database transactions and behind owner fences.

## Functions

### `purge_owner_lake_content(uid: str) -> dict`

Fence owner writes, then purge with verified absence.

### `destroy_owner_lake_keys(uid: str) -> dict`

LAST destructive wipe step, including when bucket configuration is absent.

### `purge_conversation_lake_objects(uid: str, conversation_id: str, source_ids = ()) -> int`

Purge the conversation and merge donors before deleting their documents.

## Internal functions

### `_fence_conversation_uploads(uid: str, conversation_id: str) -> None`
