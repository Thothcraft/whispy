# `models.user_usage`

<small>`models/user_usage.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/user_usage.py)</small>

## class `UsageStats(BaseModel)`

Represents a set of usage metrics for a period.

- **`transcription_seconds`** = `int`
- **`words_transcribed`** = `int`
- **`insights_gained`** = `int`
- **`memories_created`** = `int`
- **`speech_seconds`** = `int`

## class `UsagePeriod(str, Enum)`

- **`TODAY`** = `'today'`
- **`MONTHLY`** = `'monthly'`
- **`YEARLY`** = `'yearly'`
- **`ALL_TIME`** = `'all_time'`

## class `UsageHistoryPoint(UsageStats)`

- **`date`** = `str`

## class `UserUsageResponse(BaseModel)`

The response model for the user usage API endpoint.

- **`today`** = `Optional[UsageStats]`
- **`monthly`** = `Optional[UsageStats]`
- **`yearly`** = `Optional[UsageStats]`
- **`all_time`** = `Optional[UsageStats]`
- **`history`** = `Optional[List[UsageHistoryPoint]]`

## class `HourlyUsage(UsageStats)`

Represents the hourly usage data stored in the database.

- **`uid`** = `str`
- **`year`** = `int`
- **`month`** = `int`
- **`day`** = `int`
- **`hour`** = `int`
- **`last_updated`** = `datetime`

## Internal functions

### `_utc_now() -> datetime`
