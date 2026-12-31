# `database.chat_context_reads`

<small>`database/chat_context_reads.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/chat_context_reads.py)</small>

Cache-aligned visibility window reader, shared by app and channel chat.

**`ACTIVITY_READ_SECONDS`** = `1.0`


## Functions

### `get_cache_aligned_messages(uid: str, *, app_id: Optional[str] = None, chat_session_id: Optional[str] = None) -> List[Dict[str, Any]]`

Read a cache-aligned, scope-safe chat history in newest-first order.

Count the same visibility predicate as the page reader, preserving the
append epoch when historical automatic rows are present. Provenance can be
serialized JSON, so aggregates cannot express this exclusion: project only
visibility fields, without loading message text or attachments.

### `get_recent_activity(uid, since = '', exclude_session = None)`
