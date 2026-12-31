# `utils.mcp_dates`

<small>`utils/mcp_dates.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/mcp_dates.py)</small>

Timezone-aware date windows and wire timestamps for external reads.

Omitted timezone preserves the released UTC-day contract. ``profile`` resolves
an owner's configured zone; an explicit IANA zone avoids profile reads.

## Functions

### `resolve_timezone(uid: str, name: Optional[str] = None) -> ZoneInfo`

### `local_date_window(uid: str, start: Optional[str], end: Optional[str], name: Optional[str] = None)`

### `offset_timestamp(value: Any, zone: ZoneInfo) -> Any`

### `localize_timestamps(value: Any, zone: ZoneInfo) -> Any`

Only timestamp-named fields; date labels and prose remain untouched.

### `rest_datetime_window(uid: str, start: Optional[datetime], end: Optional[datetime], name: Optional[str])`
