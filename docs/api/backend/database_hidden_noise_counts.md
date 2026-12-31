# `database.hidden_noise_counts`

<small>`database/hidden_noise_counts.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/hidden_noise_counts.py)</small>

Bounded, content-free counts of noise/media captures hidden from Home.

**`HIDDEN_NOISE_ROW_CAP`** = `1000`

**`HIDDEN_NOISE_FIELDS`** = `('created_at', 'discarded', 'content_kind', 'sync_relevance_user_kept', 'deleted', 'sync_merged_into', 'status')`


## Functions

### `count_hidden_noise_by_day(uid: str, start_date: datetime, end_date: datetime, tz: ZoneInfo, *, firestore_client = None) -> dict`

Read at most 1000 discarded rows; counts are lower bounds when truncated.

Dream duplicates count: the include_discarded list that reveals a day shows
them too, and the badge must match that reveal.

No MEDIA_NOISE_MODE gate: previously hidden rows remain countable after the
mode is disabled. Locked rows remain eligible, just as on the Home list.
The descending order reuses the existing conversations_discarded_created index.
