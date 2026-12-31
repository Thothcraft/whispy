# `database.focus_sessions`

<small>`database/focus_sessions.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/focus_sessions.py)</small>

**`_MAX_FOCUS_SESSION_SCAN_ROWS`** = `5000`


## Functions

### `create_focus_session(uid: str, status: str, app_or_site: str, description: str, **kwargs: Any) -> Dict[str, Any]`

### `get_focus_sessions(uid: str, date: Optional[str] = None, limit: int = 100, offset: int = 0) -> List[Dict[str, Any]]`

### `delete_focus_session(uid: str, session_id: str, *, client: Any = None) -> bool`

### `get_focus_stats(uid: str, date: Optional[str] = None) -> Dict[str, Any]`

## Internal functions

### `_user_col(uid: str, collection: str, *, client: Any = None) -> Any`

Shorthand for users/{uid}/{collection}.

### `_typed_doc(doc: Any) -> Optional[Dict[str, Any]]`

### `_normalize_duration_seconds(value: Any) -> Optional[int]`

### `_normalize_created_at(value: Any) -> datetime`

### `_normalize_focus_session_doc(doc_id: str, data: Dict[str, Any]) -> Dict[str, Any]`
