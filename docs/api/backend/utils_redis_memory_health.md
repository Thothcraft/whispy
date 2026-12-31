# `utils.redis_memory_health`

<small>`utils/redis_memory_health.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/redis_memory_health.py)</small>

Read-only prod Redis used_memory probe for Cloud Monitoring.

Redis Cloud Essentials omits ``maxmemory`` from INFO. Compare against the
known 12 GiB SKU ceiling. Fail-open: never fail notifications-job.

**`REDIS_CLOUD_MAXMEMORY_BYTES`** = `12 * 1024 ** 3`

**`THRESHOLD_RATIO`** = `0.9`

**`HEALTH_LOG_MARKER`** = `'redis_memory_threshold'`


## Functions

### `used_memory_ratio(used: int, cap: int = REDIS_CLOUD_MAXMEMORY_BYTES) -> float`

### `run_scheduled_check(*, redis_client: Any = None) -> None`
