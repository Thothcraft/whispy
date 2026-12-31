# `database.conversation_visibility_counts`

<small>`database/conversation_visibility_counts.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/conversation_visibility_counts.py)</small>

Counts exclude tombstones, duplicate-capture links and unexpired live-bridge holds.

## Functions

### `matches_list_predicates(data: Mapping[str, Any], *, include_discarded: bool, statuses: Optional[List[str]] = None, sources: Optional[List[str]] = None, start_date: Optional[datetime] = None, end_date: Optional[datetime] = None, categories: Optional[List[str]] = None, folder_id: Optional[str] = None, starred: Optional[bool] = None, date_field: str = 'created_at') -> bool`

### `count_hidden(collection: Any, *, include_discarded: bool, statuses: Optional[List[str]] = None, sources: Optional[List[str]] = None, start_date: Optional[datetime] = None, end_date: Optional[datetime] = None, categories: Optional[List[str]] = None, folder_id: Optional[str] = None, starred: Optional[bool] = None, hide_home: bool = False, include_recordings: bool = False) -> int`

Count hidden rows that would otherwise match the list query.

Equality on `deleted` only matches documents that have the field, so
pre-#15193 conversations (no `deleted` field) are not subtracted. Tombstones
per user are few. Pending holds use a single-field deadline range and are
deduplicated against tombstones/duplicate links, without a new composite index.
