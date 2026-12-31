# `database.episode_receipts`

<small>`database/episode_receipts.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/episode_receipts.py)</small>

Per-conversation receipts of episode-consumed unplaced and recovered segments.

An unplaced segment (``audio_alignment=unplaced``, sentinel ``-1`` offsets)
has no ordering cursor the notes pipeline could advance, so its id is kept
after the episode consumes it: a retry, a later repaired placement and the
conversation's finalization tail must never feed the same speech into the
running notes twice (``utils/episodes/service.py``).

Live and recovered WAL speech share content hashes under the additional
``content-v1:{conversation_id}`` receipt key in the same store. A live moment
records content proof only when its rendered input is complete. Recovery can
then skip live words while retaining an earlier gap or in-place text extension
that a placed cursor cannot classify. Recovery reads all shards and records a
receipt only for the bounded text batch the notes update consumed. Repointing
a donor transfers both receipt namespaces with the membership CAS.

The receipts belong to the conversation, not to one episode: a conversation
spans episode boundaries (an idle close, the hard cap) and its finalization
tail still dedupes against everything consumed live. They must also never
bound the episode document's size, so they live under
``users/{uid}/episode_segment_receipts/{conversation_id}``:

- the base document holds the most recent ``SHARD_SIZE`` ids, oldest first;
- older ids roll into immutable archive documents ``s/{index}`` holding at
  most ``SHARD_SIZE`` ids each, so no document grows with the conversation.

A live moment dedupes against the base document alone (its segments are
recent: the tracker buffers at most ``MAX_BUFFERED_SEGMENTS``); the
finalization tail, which replays the whole stored transcript, also reads the
archives. Receipt writes join the episode compare-and-swap transaction
(``database.episodes``), so a receipt exists exactly when the state that
consumed the segment was stored. The account-deletion purge removes the whole
``users/{uid}`` subtree with them.

**`SHARD_SIZE`** = `2000`

**`_BASE_COLLECTION`** = `'episode_segment_receipts'`

**`_ARCHIVE_COLLECTION`** = `'s'`


## Functions

### `base_ref(client: Any, uid: str, conversation_id: str) -> Any`

### `archive_ref(client: Any, uid: str, conversation_id: str, index: int) -> Any`

### `get_consumed_ids(uid: str, conversation_id: str, *, all_shards: bool, firestore_client: Any = None) -> tuple[set[str], bool]`

The consumed ids for one conversation, and whether receipts exist yet.

``all_shards`` (the finalization tail) also reads the immutable archives;
otherwise only the base document's recent window is read.

### `plan_write(existing: Optional[Mapping[str, Any]], add_ids: Iterable[str], *, now: Optional[datetime] = None) -> tuple[dict[str, Any], list[tuple[int, list[str]]]]`

The base-document payload and archive writes that record ``add_ids``.

Pure: the caller applies both inside the episode transaction. ``ids`` is
ordered oldest-first: the stored order is preserved and new ids append in
the order given, so only the oldest ids spill into the next archive
indices and the base document always keeps the most recent ``SHARD_SIZE``
window. The live tracker re-presents buffered segments (at most
``MAX_BUFFERED_SEGMENTS``), all far newer than that window.

## Internal functions

### `_client(firestore_client: Any = None) -> Any`

### `_receipts(client: Any, uid: str) -> Any`
