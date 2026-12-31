# `aiagent.functions.schema.list_file`

<small>`aiagent/functions/schema/list_file.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/aiagent/functions/schema/list_file.py)</small>

## Functions

### `list_file(user_id: int) -> Dict[str, Any]`

`@function_schema(name='list_file', description='List files for a user directly from the database.', required_params=['user_id'], optional_params=[])`

List files for the given user from the DB, including timestamps.

Args:
    user_id: The user's ID (int or coercible string like 'user-1234').

Returns:
    Dict with keys: status, files (list), count.

## Internal functions

### `_coerce_user_id(uid) -> int`

Coerce a user identifier to an integer.
- Accepts int directly.
- Converts pure digit strings (e.g., "1234").
- Extracts trailing digits from mixed strings (e.g., "user-1234" -> 1234).
