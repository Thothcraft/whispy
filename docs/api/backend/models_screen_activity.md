# `models.screen_activity`

<small>`models/screen_activity.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/screen_activity.py)</small>

Read-time coverage of synced screen observations, independent of semantic memory.

## class `ScreenDeviceCoverage(BaseModel)`

- **`device_id`** = `str`
- **`first_observed_at`** = `str`
- **`last_observed_at`** = `str`
- **`synced_through`** = `Optional[str]`

## class `ScreenActivityCoverage(BaseModel)`

- **`source`** = `Literal['synced_screen_activity']`
- **`row_limit`** = `int`
- **`truncated`** = `bool`
- **`first_observed_at`** = `Optional[str]`
- **`last_observed_at`** = `Optional[str]`
- **`capture_completeness`** = `Literal['unknown']`
- **`devices`** = `list[ScreenDeviceCoverage]`
