# `utils.conversations.datetime_utils`

<small>`utils/conversations/datetime_utils.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/datetime_utils.py)</small>

## Functions

### `coerce_utc_datetime(value: Any) -> datetime | None`

Coerce a datetime/ISO timestamp to a timezone-aware UTC datetime.

Returns None for missing or malformed values so callers can retain records
while emitting domain-specific metrics instead of crashing on mixed timestamp
shapes.
