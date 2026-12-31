# `database.proactivity_producers`

<small>`database/proactivity_producers.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/proactivity_producers.py)</small>

Bounded producer history/outcome lookups on the existing item authority.

## Functions

### `mentor_history_query(client: Any, uid: str) -> Any`

### `recent_mentor_query(client: Any, uid: str, since: Any) -> Any`

### `task_items_query(client: Any, uid: str, task_id: str) -> Any`

### `delivered_mentor_items(uid: str, *, firestore_client: Any = None) -> list[dict]`

### `record_mentor_reply(uid: str, *, firestore_client: Any = None) -> None`

Map replies only to persisted mentor messages or independently exposed items.

### `record_task_completion(uid: str, task_id: str, *, firestore_client: Any = None) -> None`
