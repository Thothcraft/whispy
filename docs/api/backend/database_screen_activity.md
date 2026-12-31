# `database.screen_activity`

<small>`database/screen_activity.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/screen_activity.py)</small>

**`SCREEN_ACTIVITY_COLLECTION`** = `'screen_activity'`

**`USERS_COLLECTION`** = `'users'`

**`SCREEN_ACTIVITY_SUMMARY_ROW_LIMIT`** = `5000`


## Functions

### `normalize_screen_activity_timestamp(value: DateInput, *, end_of_second: bool = False) -> str`

Return the one lexicographically sortable timestamp representation stored in Firestore.

### `get_screen_activity_ids(uid: str) -> List[str]`

Return all screen activity document IDs for a user (IDs-only projection).

Used for bulk operations like account deletion (e.g. to purge derived Pinecone vectors).

### `upsert_screen_activity(uid: str, rows: List[Dict[str, Any]]) -> int`

Batch write screen activity rows to Firestore users/{uid}/screen_activity/{id}.

### `get_screen_activity(uid: str, start_date: Optional[DateInput] = None, end_date: Optional[DateInput] = None, app_filter: Optional[str] = None, limit: int = 500) -> List[Dict[str, Any]]`

Query screen activity by date range with optional app filter.

### `get_screen_activity_page(uid: str, *, start_date: Optional[DateInput] = None, end_date: Optional[DateInput] = None, app_filter: Optional[str] = None, limit: int = 500, after: Optional[Tuple[str, str]] = None) -> Tuple[List[Dict[str, Any]], bool]`

Keyset-paginated screen activity ordered by (timestamp, doc id) ascending.

``after`` is the ``(timestamp, doc_id)`` pair of the last row from the
prior page; ordering by ``__name__`` makes resume positions stable even
when many rows share one timestamp. The app-filtered shape is served by
the existing ``screen_activity_app_timestamp`` composite index, and the
unfiltered shape by the automatic single-field timestamp index — both
index families store ``__name__`` as their final key.

Fetches ``limit + 1`` rows and returns ``(rows[:limit], has_more)`` so the
caller can emit a next_cursor only when another row actually exists.

### `observed_device_coverage(rows: List[Dict[str, Any]]) -> List[Dict[str, Any]]`

Observed bounds are not acknowledgements of complete capture or sync.

### `get_screen_activity_summary(uid: str, start_date: Optional[DateInput] = None, end_date: Optional[DateInput] = None) -> Dict[str, Any]`

Summarize the earliest synced observations, with explicit query coverage.

OCR gating, deduplication and sync compaction make counts unsuitable for
estimating elapsed usage. One lookahead row detects a truncated query;
it never contributes to the aggregate or its observation bounds.
