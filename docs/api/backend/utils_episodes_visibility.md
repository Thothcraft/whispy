# `utils.episodes.visibility`

<small>`utils/episodes/visibility.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/episodes/visibility.py)</small>

Read projection: hidden conversations cannot leave an empty episode row.

**`VISIBILITY_FIELDS`** = `['recording', 'discarded', 'deleted', 'sync_merged_into', 'relevance_decision', 'sync_relevance_user_kept', 'has_photos'`

**`_VISIBLE_EPISODE_FIELDS`** = `[*VISIBILITY_FIELDS, *SETTLING_FIELDS, 'status', 'started_at', 'finished_at', 'structured']`


## Functions

### `hidden_member(row: dict[str, Any]) -> bool`

### `hidden_conversation(uid: str, conversation_id: str, *, firestore_client: Any = None) -> bool`

### `visible_episode(uid: str, episode: Optional[dict[str, Any]], *, firestore_client: Any = None) -> Optional[dict[str, Any]]`
