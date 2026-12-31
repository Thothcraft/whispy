# `database.advice`

<small>`database/advice.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/advice.py)</small>

Advice — proactive coaching items.

Collection: users/{uid}/advice

**`BATCH_LIMIT`** = `500`


## Functions

### `create_advice(uid: str, content: str, category: str = 'other', **kwargs: Any) -> Dict[str, Any]`

### `get_advice(uid: str, category: Optional[str] = None, limit: int = 50, offset: int = 0, include_dismissed: bool = False) -> List[Advice]`

### `update_advice(uid: str, advice_id: str, is_read: Optional[bool] = None, is_dismissed: Optional[bool] = None) -> Optional[Advice]`

### `delete_advice(uid: str, advice_id: str) -> bool`

### `mark_all_advice_read(uid: str) -> int`

## Internal functions

### `_user_col(uid: str, collection: str) -> Any`

Shorthand for users/{uid}/{collection}.
