# `database.transcript_search`

<small>`database/transcript_search.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/transcript_search.py)</small>

Bounded, owner/query-bound pages of authoritative saved transcripts.

No derived index or offset is required. Invisible records still advance the
bookmark, so a page of tombstones cannot hide the rest of a user's history.

**`TRANSCRIPT_PAGE_SIZE`** = `50`


## class `InvalidTranscriptCursor(ValueError)`

A bad bookmark must never silently restart or widen a transcript search.

## class `TranscriptScanRow`

Decorators: `dataclass(frozen=True)`

- **`conversation`** = `dict[str, Any] | None`
- **`cursor`** = `str`

## class `TranscriptScanPage`

Decorators: `dataclass(frozen=True)`

- **`rows`** = `list[TranscriptScanRow]`
- **`exhausted`** = `bool`
- **`unreadable`** = `int`

## Functions

### `read_transcript_search_page(uid: str, query: str, *, cursor: str | None = None, start_date: datetime | None = None, end_date: datetime | None = None, budget: ListReadBudget, firestore_client: Any = None) -> TranscriptScanPage`

Read at most fifty raw records; signing is independent of rollout levers.
