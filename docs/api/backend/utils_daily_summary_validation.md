# `utils.daily_summary_validation`

<small>`utils/daily_summary_validation.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/daily_summary_validation.py)</small>

Recap read/candidate validation without mutating stored data or source conversations.

## class `DailySummaryUnavailable(Exception)`

Stored or generated recap data cannot be represented by the released response schema.

## Functions

### `require_daily_summary(record: Any, *, uid: str, operation: str) -> DailySummaryResponse`

### `validate_daily_summaries(records: list[Any], *, uid: str, operation: str) -> list[DailySummaryResponse]`

### `read_daily_summary_page(uid: str, *, limit: int, offset: int, start_date: str | None = None, end_date: str | None = None, request: Any = None) -> list[DailySummaryResponse]`

## Internal functions

### `_parse(record: Any, uid: str) -> DailySummaryResponse`

### `_invalid_read(uid: str, operation: str, count: int, *, partial: bool) -> None`
