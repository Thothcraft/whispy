# `utils.conversations.home_latency`

<small>`utils/conversations/home_latency.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/home_latency.py)</small>

Observe the first Home-readable notes revision seen by this process, without IO.

**`NOTES_TO_HOME`** = `Histogram('omi_record_notes_to_home_read_seconds', 'Recent recording post-end notes write to first Home-ready row observ`

**`_LOCK`** = `Lock()`

**`_LIMIT`** = `8192`


## Functions

### `observe(row: dict, *, now: float | None = None) -> None`

No identifiers in metrics; bounded local dedupe, no database reads or writes.
