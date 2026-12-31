# `routers.listen.parity_pack_export`

<small>`routers/listen/parity_pack_export.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/listen/parity_pack_export.py)</small>

Fail-open durable export of dev-only parity-pack cassettes to GCS.

Local emptyDir capture remains the source of truth inside the pod. This module
best-effort mirrors `cassettes/*.json` to a private development bucket so
operators can download packs for offline replay after the pod is gone.

Export never raises into the listen path. GCS outages only log + optional
fallback telemetry.

**`_DEFAULT_EXPORT_INTERVAL_SECONDS`** = `3600`


## Functions

### `resolve_export_target(environ: Mapping[str, str] | None = None) -> tuple[str, str] | None`

Return (bucket, object_prefix) when durable export is configured.

### `export_cassette_file(local_path: Path, *, environ: Mapping[str, str] | None = None) -> bool`

Upload one local cassette JSON. Returns True on success. Fail-open.

### `reconcile_local_cassettes(*, environ: Mapping[str, str] | None = None) -> int`

Best-effort upload of every local cassette under ROOT/cassettes.

### `ensure_reconcile_loop(*, environ: Mapping[str, str] | None = None) -> None`

Start a single daemon thread that periodically re-exports local cassettes.

## Internal functions

### `_parse_gcs_uri(uri: str) -> tuple[str, str] | None`

### `_object_name(prefix: str, local_path: Path, root: Path) -> str`

### `_storage_client()`

Lazy GCS client using the same credential sources as backend storage.

### `_record_export_failure(*, reason: str) -> None`

### `_export_interval_seconds(environ: Mapping[str, str]) -> int`
