# `utils.durable_queue_metrics`

<small>`utils/durable_queue_metrics.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/durable_queue_metrics.py)</small>

Prometheus observation for durable-queue age.

Oldest-ready age is store-wide per queue and is published from one periodic tick
per service, never from a request path or from the items a drain happened to
lease this tick. ``None`` from a successful sample proves all status queries
were exhausted with no ready work and is published as 0. An unknown sample
removes the age series and marks the bounded companion gauge as unknown.

## Functions

### `observe_oldest_ready_age(queue: str, age_seconds: Optional[float]) -> None`

### `publish_sampled_queue_oldest_ready_ages(ages: Mapping[str, Optional[float]]) -> None`

Write already-sampled store-wide ages. Missing keys invalidate previous observations.
