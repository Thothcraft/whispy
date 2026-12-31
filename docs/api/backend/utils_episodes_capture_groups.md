# `utils.episodes.capture_groups`

<small>`utils/episodes/capture_groups.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/episodes/capture_groups.py)</small>

Canonical episode membership for confirmed copies of the same captured speech.

## Functions

### `primary_id(row: Mapping[str, Any]) -> Optional[str]`

### `canonical_row(uid, conversation_id, row, *, firestore_client = None)`

### `join_duplicates(uid: str, owner: Mapping[str, Any], cid: str, row: Mapping[str, Any], *, firestore_client: Any = None)`

### `calendar_identity(row: Mapping[str, Any]) -> Optional[str]`
