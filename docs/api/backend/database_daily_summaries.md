# `database.daily_summaries`

<small>`database/daily_summaries.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/daily_summaries.py)</small>

**`DAILY_SUMMARIES_COLLECTION`** = `'daily_summaries'`

**`DESKTOP_DAILY_USAGE_COLLECTION`** = `'desktop_daily_usage'`

**`DESKTOP_DAILY_USAGE_COUNTER_FIELDS`** = `('watching_seconds', 'listening_seconds', 'proactive_cards_shown', 'proactive_cards_acted', 'ptt_turns')`


## Functions

### `upsert_desktop_daily_usage(uid: object, date: str, timezone_name: str, client_device_id: str, counters: Mapping[str, object]) -> None`

Atomically merge one device's running daily counters by maximum value.

### `get_desktop_daily_usage(uid: str, date: str) -> Dict[str, int]`

Sum every device's counters for one local calendar date.

A date with no usage documents returns every counter as zero.

### `create_daily_summary(uid: str, summary_data: Dict[str, Any]) -> str`

Create a new daily summary document.

Args:
    uid: User ID
    summary_data: Dictionary containing the summary data

Returns:
    The summary ID

### `get_daily_summary(uid: str, summary_id: str) -> Optional[Dict[str, Any]]`

Get a single daily summary by ID.

Args:
    uid: User ID
    summary_id: Summary document ID

Returns:
    Summary data dict or None if not found

### `get_daily_summary_by_date(uid: str, date: str) -> Optional[Dict[str, Any]]`

Get a daily summary by date (YYYY-MM-DD format).

Args:
    uid: User ID
    date: Date string in YYYY-MM-DD format

Returns:
    Summary data dict or None if not found

### `get_daily_summaries(uid: str, limit: int = 30, offset: int = 0, start_date: Optional[str] = None, end_date: Optional[str] = None, *, record_filter: Optional[Callable[[Dict[str, Any]], bool]] = None, read_budget: Optional[ListReadBudget] = None) -> List[Dict[str, Any]]`

Get list of daily summaries for a user, ordered by date descending.

Args:
    uid: User ID
    limit: Maximum number of summaries to return
    offset: Number of summaries to skip
    start_date: Filter summaries from this date (YYYY-MM-DD)
    end_date: Filter summaries until this date (YYYY-MM-DD)
    record_filter: Optional response predicate, applied before the returned-row offset/limit.
    read_budget: Bounds the filtered scan's time and total documents, including skipped rows.

Returns:
    List of summary data dicts

### `update_daily_summary(uid: str, summary_id: str, summary_data: Dict[str, Any]) -> None`

Overwrite an existing daily summary in place, preserving the original id.

Used by the regenerate flow so that re-running generation replaces the
contents of the summary the user is looking at instead of spawning a
duplicate doc for the same date.

### `mark_daily_summary_delivery_completed(uid: str, summary_id: str, *, firestore_client: Any = None) -> bool`

Record completed push handling independently of backfill/webhook work.

Patch only delivery metadata, preserving concurrent edits to the recap.
A tokenless recap also completes push handling without sending anything.

### `delete_daily_summary(uid: str, summary_id: str) -> bool`

Delete a daily summary.

Args:
    uid: User ID
    summary_id: Summary document ID

Returns:
    True if deleted successfully

### `set_daily_summary_visibility(uid: str, summary_id: str, visibility: str, *, firestore_client: Any = None) -> bool`

### `get_summaries_count(uid: str) -> int`

Get total count of daily summaries for a user.

Args:
    uid: User ID

Returns:
    Count of summaries

### `get_day_recording_count(uid: str, start: datetime, end: datetime, *, firestore_client: Any = None) -> int`

Aggregate all non-discarded recordings by started_at, independent of list caps.

### `get_daily_summary_generation_status(uid: str, date: str, *, firestore_client: Any = None) -> Optional[dict]`

### `set_daily_summary_generation_status(uid: str, date: str, status: str, *, firestore_client: Any = None) -> None`
