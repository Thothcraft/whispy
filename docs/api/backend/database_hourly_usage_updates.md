# `database.hourly_usage_updates`

<small>`database/hourly_usage_updates.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/hourly_usage_updates.py)</small>

Shared hourly usage increments, plan attribution, and shadow metadata.

## Functions

### `prepare_hourly_usage_updates(date: datetime, updates: Dict[str, Any], plan_key: str | None, *, cost_usd: float | None = None, cost_status: str = 'missing', cost_exclusion: str | None = None, usage_metadata: Mapping[str, Any] | None = None) -> Dict[str, Any]`
