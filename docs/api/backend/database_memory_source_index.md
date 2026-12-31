# `database.memory_source_index`

<small>`database/memory_source_index.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/memory_source_index.py)</small>

Per-owner historical source index: lets conversation retraction skip the legacy scan.

One content-free document per owner (``users/{uid}/memory_state/historical_source_index``)
holds short hashes of every conversation id that a live historical row references
(``conversation_id`` or a conversation evidence ``source_id``). Conversation
retraction checks it and skips the full dual-keyset scan of ``users/{uid}/memories``
when the donor is absent.

Every write that could add a reference, or move a live row in the scan's keyset
order, holds ``fence``: it bumps ``epoch`` and holds ``writers`` above zero for its
duration (``database/memories.py`` decorators, ``entities.reassign_fact_subject``).
An index is trusted only when ``indexed_epoch == epoch`` and no writer is in flight,
and is stored only under a last-update-time precondition from before its scan. A
writer that dies or fails to release leaves ``writers`` raised; that owner then keeps
the full scan (the pre-index behaviour) until an operator deletes the document,
because no clock can tell a lost release from a long write that is still moving rows.

``MEMORY_HISTORICAL_SOURCE_INDEX=off`` is the kill switch for readers and builders;
writers always bump so re-enabling never trusts a stale index.

**`ENV`** = `'MEMORY_HISTORICAL_SOURCE_INDEX'`

**`DOC`** = `'historical_source_index'`

**`MAX_KEYS`** = `40000`

**`_OFF_VALUES`** = `frozenset({'off', 'false', '0', 'no', 'disabled'})`

**`EVENTS`** = `Counter('omi_memory_historical_source_index_events_total', 'Historical source index: retraction scans skipped or run, in`


## class `Snapshot`

One read of the index document, kept as the precondition for a rebuild.

### `__init__(self, *, exists: bool, update_time: Any, epoch: Any, keys: Optional[frozenset[str]], writers: int = 0) -> None`

### `excludes(self, conversation_id: str) -> bool`

True only when a current index proves no live historical row names the id.

## Functions

### `enabled() -> bool`

### `source_key(conversation_id: str) -> str`

### `bump(uid: str, firestore_client: Any, writers: int) -> None`

### `fence(uid: str, firestore_client: Any = None) -> Iterator[None]`

`@contextmanager`

Hold around a legacy-row write; no such writer may bypass it.

### `read(uid: str, *, firestore_client: Any = None) -> Snapshot`

### `store(uid: str, observed: Snapshot, conversation_ids: Iterable[str], *, firestore_client: Any = None) -> str`

Store the index for a scan that began after ``observed`` was read.

Returns a bounded outcome. Any writer bump since ``observed`` fails the
precondition, so the index never claims a scan that missed a later write.

### `retraction_historical_ids(uid: str, conversation_id: str, *, scan: Callable[[], Sequence[Any]], fresh_pages: Callable[[], ContextManager[Any]], firestore_client: Any = None) -> list[str]`

Live historical row ids that name ``conversation_id``.

``scan`` is the full live historical scan, which may replay the task memo.
A scan that rebuilds the index runs inside ``fresh_pages`` so it describes
rows read after the index's epoch read.

## Internal functions

### `_db(firestore_client: Any) -> Any`

### `_ref(database: Any, uid: str) -> Any`

### `_conversation_sources(record: Any) -> Iterator[str]`

Every conversation id ``_names`` can match for this historical record.

### `_names(record: Any, conversation_id: str) -> bool`
