# `utils.memory.v3.keyset_datetime`

<small>`utils/memory/v3/keyset_datetime.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/v3/keyset_datetime.py)</small>

Encode and decode V3 keyset cursor timestamps with explicit time units.

**`_EPOCH_UTC`** = `datetime(1970, 1, 1, tzinfo=timezone.utc)`


## class `KeysetTimeUnit(Enum)`

- **`MILLISECONDS`** = `'milliseconds'`
- **`MICROSECONDS`** = `'microseconds'`

## Functions

### `encode_keyset_time(value: datetime, unit: KeysetTimeUnit) -> int`

Encode a timezone-aware datetime as integer keyset time in ``unit``.

### `decode_keyset_time(value: int, unit: KeysetTimeUnit) -> datetime`

Decode integer keyset time in ``unit`` to a UTC-aware datetime.

## Internal functions

### `_require_timezone_aware_utc(value: datetime) -> datetime`
