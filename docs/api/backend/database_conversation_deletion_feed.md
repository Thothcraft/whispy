# `database.conversation_deletion_feed`

<small>`database/conversation_deletion_feed.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/conversation_deletion_feed.py)</small>

Conversation deletions in ``(deleted_at ASC, __name__ ASC)`` order, for agents that keep copies.

Every user deletion already writes a content-free tombstone to
``users/{uid}/deleted_conversations`` (``database.conversation_tombstones``) with
a real ``deleted_at``. Nothing read them by time, so an agent syncing Omi into
its own store could never learn what to drop. This is the same keyset contract
as the action-item feed (``database.action_item_sync``): ``limit + 1``
lookahead, resume at the last emitted row.

Only ``deleted_at`` is read; the id is the document name. Tombstones without a
timestamp ``deleted_at`` (absent or null) cannot be ordered and do not appear:
the range filter is always applied, and Firestore range filters match only
values of the filter's type.

**`_EPOCH`** = `datetime(1970, 1, 1, tzinfo=timezone.utc)`


## Functions

### `get_deleted_conversations_page(uid: str, *, deleted_since: Any = None, after: Optional[Tuple[Any, Any]] = None, limit: int, firestore_client: Any = None) -> Tuple[List[Dict[str, Any]], Optional[Tuple[Any, str]]]`

Return ``([{id, deleted_at}], resume)``; ``resume`` is set only when another row exists.
