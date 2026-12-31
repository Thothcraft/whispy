# `utils.daily_summary_read_contract`

<small>`utils/daily_summary_read_contract.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/daily_summary_read_contract.py)</small>

Deterministic daily-summary metrics and explicit legacy coverage.

## Functions

### `union_interval_minutes(intervals: list[tuple[datetime, datetime]], start: datetime, end: datetime) -> int`

Elapsed minutes in the clipped union, including overlap across devices.

### `screen_observation_minutes(rows: list[dict], start: datetime, end: datetime) -> int`

Union bounded gaps between captures per device, not inferred screen usage.

### `summary_read_payload(row: dict) -> dict`

Keep stored totals while declaring review/subset coverage on legacy rows.
