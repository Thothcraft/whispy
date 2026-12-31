# `utils.batch_pipeline.record_wal_erasure`

<small>`utils/batch_pipeline/record_wal_erasure.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/record_wal_erasure.py)</small>

Erase WAL crash orphans without importing sync serving/provider machinery.

## Functions

### `conversation_objects(uid: str, conversation_id: str, *, limit: int = 10) -> list[str]`

One bounded page, every generation, from the handoff's sole write bucket.

Delete each URI through the conversation purge's existing fenced remote
erasure units; a restart re-lists the first page, including crash orphans.

### `purge_record_wal_owner(uid: str, conversation_id: str | None = None) -> None`

Privacy-only sweep of every generation, including unreceipted writes.

## Internal functions

### `_prefix(uid: str, conversation_id: str | None = None) -> str`
