# `utils.scopes`

<small>`utils/scopes.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/scopes.py)</small>

**`AVAILABLE_SCOPES`** = `[Scopes.CONVERSATIONS_READ, Scopes.CONVERSATIONS_WRITE, Scopes.MEMORIES_READ, Scopes.MEMORIES_WRITE, Scopes.ACTION_ITEMS`

**`READ_ONLY_SCOPES`** = `[Scopes.CONVERSATIONS_READ, Scopes.MEMORIES_READ, Scopes.ACTION_ITEMS_READ, Scopes.GOALS_READ]`


## class `Scopes`

- **`CONVERSATIONS_READ`** = `'conversations:read'`
- **`CONVERSATIONS_WRITE`** = `'conversations:write'`
- **`MEMORIES_READ`** = `'memories:read'`
- **`MEMORIES_WRITE`** = `'memories:write'`
- **`ACTION_ITEMS_READ`** = `'action_items:read'`
- **`ACTION_ITEMS_WRITE`** = `'action_items:write'`
- **`GOALS_READ`** = `'goals:read'`
- **`GOALS_WRITE`** = `'goals:write'`
- **`PEOPLE_READ`** = `'people:read'`
- **`PROFILE_READ`** = `'profile:read'`
- **`SCREEN_ACTIVITY_READ`** = `'screen_activity:read'`

## Functions

### `validate_scopes(scopes: List[str]) -> bool`

Validate that all scopes are valid

### `has_scope(user_scopes: Optional[List[str]], required_scope: str) -> bool`

Check if user has required scope. None scopes are treated as read-only.
