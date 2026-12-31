# `database.google_calendar_preferences`

<small>`database/google_calendar_preferences.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/google_calendar_preferences.py)</small>

Read preferences, scoped to the Omi owner and verified Google primary calendar.

Kept on the user document so disconnect/reconnect retains preferences, while
account deletion removes them with the user. Tokens never live here.

**`FIELD`** = `'google_calendar_read_selections'`


## Functions

### `get_selections(uid: str, *, firestore_client: Any = None) -> dict`

### `save_selection(uid: str, primary_calendar_id: str, ids: list[str], *, firestore_client: Any = None) -> None`
