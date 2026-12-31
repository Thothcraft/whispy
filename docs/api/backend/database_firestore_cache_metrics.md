# `database.firestore_cache_metrics`

<small>`database/firestore_cache_metrics.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/firestore_cache_metrics.py)</small>

Low-cardinality metrics for Firestore read-through caches.

This module intentionally lives under ``database/`` so database modules can
record metrics without importing upward from ``utils``. ``prometheus_client``
uses a global registry, so these metrics are exported automatically by the
existing /metrics endpoint.

**`FIRESTORE_CACHE_REQUESTS`** = `Counter('firestore_cache_requests_total', 'Firestore cache requests by namespace and result', ['namespace', 'result'])`

**`FIRESTORE_CACHE_FETCH_SECONDS`** = `Histogram('firestore_cache_fetch_seconds', 'Time spent fetching Firestore cache misses from the source of truth', ['name`

**`FIRESTORE_CACHE_PAYLOAD_BYTES`** = `Histogram('firestore_cache_payload_bytes', 'Serialized Firestore cache payload size in bytes', ['namespace'], buckets=(1`


## Functions

### `record_request(namespace: str, result: str) -> None`

### `observe_fetch(namespace: str, seconds: float) -> None`

### `observe_payload(namespace: str, payload_bytes: int) -> None`
