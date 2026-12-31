# `database.episode_empty_members`

<small>`database/episode_empty_members.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/episode_empty_members.py)</small>

Detach only a conversation already authorized for empty-live deletion.

Prepare performs reads only. Apply is called inside the owning deletion
transaction after every session/episode read, so deletion and detach commit
atomically and Firestore's read-before-write rule is preserved.

**`_LISTS`** = `('conversation_ids', 'recovered_conversation_ids', 'discarded_conversation_ids', 'duplicate_conversation_ids')`

**`_MAPS`** = `('recorded_members', 'member_activity', 'parallel_content_spans', 'applied', 'applied_segment_ids')`


## Functions

### `prepare(transaction: Any, client: Any, uid: str, cid: str, conversation: Mapping[str, Any]) -> list`

### `apply(transaction: Any, writes: list) -> None`

### `preserve_registered_audio(conversation: Mapping[str, Any]) -> bool`

The episode cleanup repair never authorizes deleting a registered recording.
