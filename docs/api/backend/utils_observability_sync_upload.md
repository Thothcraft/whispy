# `utils.observability.sync_upload`

<small>`utils/observability/sync_upload.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/observability/sync_upload.py)</small>

Measure server-observed upload admission without reading bodies or changing sync.

**`UPLOAD_PATHS`** = `frozenset({'/v1/sync-local-files', '/v2/sync-local-files'})`


## class `SyncUploadMetricsMiddleware`

### `__init__(self, app)`

### `async __call__(self, scope, receive, send)`
