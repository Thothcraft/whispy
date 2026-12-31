# `models.recorded_span`

<small>`models/recorded_span.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/recorded_span.py)</small>

Recorded coordinates and their provenance, independent of server arrival.

## class `RecordedClock(str, Enum)`

- **`device`** = `'device'`
- **`estimated_device`** = `'estimated_device'`
- **`frame`** = `'frame'`
- **`live_capture`** = `'live_capture'`
- **`imported`** = `'imported'`
- **`legacy`** = `'legacy'`

## class `RecordedSpan(BaseModel)`

- **`recorded_start`** = `datetime`
- **`recorded_end`** = `datetime`
- **`arrival_at`** = `datetime | None`
- **`clock`** = `RecordedClock`

### `ordered(self)`

`@model_validator(mode='after')`
