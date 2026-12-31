# `database.conversations_v3_live`

<small>`database/conversations_v3_live.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/conversations_v3_live.py)</small>

Indexed read of a user's recent v3 windows for GET /v1/conversations/live.

It uses the existing ``v3_derived, finished_at, started_at`` index (the derived-window
read in ``conversations_v3``), so legacy in-progress rows never enter the scan however many
exist. The field mask is unconditional and carries no transcript: the live tile needs only
its identity, title, times, state and the visibility flags.

**`LIVE_FIELDS`** = `['id', 'structured', 'user_title', 'data_protection_level', 'started_at', 'created_at', 'finished_at', 'status', 'tile_s`

**`RECENT_BAND`** = `timedelta(minutes=10)`

**`PAGE`** = `50`

**`READ_CAP`** = `200`

**`START_SKEW`** = `timedelta(minutes=5)`


## Functions

### `recent_windows(uid: str, *, now: datetime, max_idle: timedelta, finished_before: Optional[datetime] = None, max_rows: int = READ_CAP, firestore_client: Any = None) -> Tuple[List[Dict[str, Any]], int]`

v3 windows whose last speech is inside ``max_idle``, projected to the live fields.

``finished_before`` excludes windows whose last speech is at or after it, so a wider band
does not re-read a narrower one. Returns the prepared rows and the number of
documents read (at most ``max_rows``).

### `live_window(uid: str, *, now: datetime, max_idle: timedelta, pick: Callable[[Sequence[Mapping[str, Any]], datetime], Optional[Mapping[str, Any]]], firestore_client: Any = None) -> Optional[Mapping[str, Any]]`

The window ``pick`` chooses, reading the recent band first and widening only if needed.
