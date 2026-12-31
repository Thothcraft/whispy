# `database.usage_units`

<small>`database/usage_units.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/usage_units.py)</small>

Hourly shadow-unit projection piggybacked on existing durable writes.

**`FEATURES`** = `('transcription', 'conversation_extraction', 'chat', 'proactive', 'screen', 'realtime_voice', 'web_search', 'mcp_api', '`

**`STATUSES`** = `('complete', 'estimated', 'provisional', 'missing')`

**`COVERAGE_GAPS`** = `('mcp_api_request_quantities_not_persisted', 'stt_paths_without_hourly_writers', 'direct_llm_without_attempts', 'gateway`


## Functions

### `feature_class(raw: Any) -> str`

### `hourly_shadow(updates: Mapping[str, Any], metadata: Mapping[str, Any] | None = None) -> dict[str, Any]`

### `gateway_shadow(data: Mapping[str, Any]) -> tuple[dict[str, Any], dict[str, Any]]`

### `normalize_plan_usage(data: Mapping[str, Any]) -> dict[str, Any]`

Add disjoint old literal dotted increments to new nested attribution.

### `summarize_usage(hourly, days, entitlements, enforcing, read_versions = None)`

### `read_usage_month(uid, period, client, entitlements)`

### `get_usage_units(uid: str, period: datetime, *, firestore_client: Any | None = None, entitlements: Mapping[str, Any] | None = None, session_cache: Any | None = None, rate_card_version: str | None = None) -> dict[str, Any]`

Read one UTC calendar month; annual plans still use monthly budgets.

period selects the month. Uses one existing year/month query and at most
two day-rollups per elapsed day in one batched RPC, without immutable attempt
scans. Missing records and known producer gaps make this a lower-bound shadow total.
Standalone reads retain recorded shadow units; independent funded admission
owns its conservative estimates and session cache.

## Internal functions

### `_safe_price(fn: Any, *args: Any, **kwargs: Any) -> dict[str, Any]`

### `_price_hourly_transcription(seconds: Any, *, provider: str, funding: str, accepted: bool, rate_card_version: str) -> dict[str, Any]`

### `_leaf(priced: Mapping[str, Any], *, provider: str = 'unknown', source: str = 'unknown', rate_card_version: str) -> dict[str, Any]`

### `_historical_quantity(leaf, quantity)`

### `_ambiguous_quantity(leaf, quantity)`

### `_covered_quantity(leaf, funding, quantity, unpriced, enforcing)`

### `_shadow_maps(data, versions)`

### `_render_usage(summary, entitlements, enforcing, *, rate_card_version: str = 'v1')`
