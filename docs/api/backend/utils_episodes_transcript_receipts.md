# `utils.episodes.transcript_receipts`

<small>`utils/episodes/transcript_receipts.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/episodes/transcript_receipts.py)</small>

Content-free projection handoff; imports and producers use only the standard library.

The composer task drains this bounded process-local queue. Assignment remains
the durable authority; existing member metadata/Home recovery covers a restart
or overflow, as it does for the composer's process-local settle queue.

**`MAX_PENDING`** = `10000`


## Functions

### `enqueue(uid: str, row: Mapping[str, Any], *, firestore_client: Any = None) -> bool`

Coalesce IDs only. No reads, provider calls, threads or composer imports.

### `take(limit: int = 32) -> list[tuple[str, str, Any]]`

Transfer a bounded batch to the composer's worker, never the projection thread.

### `take_dropped() -> int`
