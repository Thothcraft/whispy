# `database.durable_queue_age`

<small>`database/durable_queue_age.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/durable_queue_age.py)</small>

Store-wide oldest-ready age samples. Kept off ``durable_queue.py`` so isolated
tests can load policy/redrive without the Firestore SDK.

**`_STORE_WIDE_PAGE`** = `200`

**`_STORE_WIDE_MAX_PAGES`** = `5`

**`_ALERT_AGE_SECONDS`** = `21600`

**`QUEUE_AGE_BUDGET_EVENTS`** = `Counter('omi_queue_age_budget_events_total', 'Budgeted queue-age publisher outcomes.', ['outcome'])`

**`QUEUE_AGE_SAMPLE_TIMESTAMP`** = `Gauge('omi_queue_age_sample_timestamp_seconds', 'Unix time of the last fresh budgeted queue-age scan; cache hits do not `


## Functions

### `sample_store_wide_oldest_ready_ages(*, now: Optional[datetime] = None, firestore_client: Any = None, finalization_summary: Optional[Mapping[str, Any]] = None) -> Dict[str, Optional[float]]`

Store-wide oldest-ready age per queue. Missing key = unknown; the publisher removes stale age and marks unknown.

``None`` values prove no ready item after exhausting all status queries.
Every capped scan omits the key, even if it found some ready work. With the
sample budget enabled, ages above the alert threshold may be lower bounds.

### `publish_all_queue_oldest_ready_ages(*, now: Optional[datetime] = None, firestore_client: Any = None, finalization_summary: Optional[Mapping[str, Any]] = None) -> None`

Periodic publisher. Call from the service metrics tick only, never a request path.

### `withdraw_queue_oldest_ready_ages() -> None`

A former publisher must not leave stale gauges on a still-scraped pod.

## Internal functions

### `_sample_budget_enabled() -> bool`

### `_min_publish_seconds() -> float`

### `_utc_timestamp(value: Any) -> Optional[datetime]`

### `_created_ats_from_page(snapshots: Iterable[Any], *, created_at_field: str, event_type: Optional[str] = None, age_fallback_fields: Iterable[str] = (), now: Optional[datetime] = None, failures: Optional[List[bool]] = None) -> List[datetime]`

### `_sample_status_page(client: Any, spec: Mapping[str, Any], *, now: datetime) -> Optional[List[datetime]]`

### `_publish_queue_ages(*, now: Optional[datetime], firestore_client: Any, finalization_summary: Optional[Mapping[str, Any]], budget_enabled: bool = False) -> None`
