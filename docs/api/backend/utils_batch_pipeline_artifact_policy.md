# `utils.batch_pipeline.artifact_policy`

<small>`utils/batch_pipeline/artifact_policy.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/artifact_policy.py)</small>

Explicit production adapter composition, also usable with loopback emulators.

## Functions

### `artifacts_for(store: Any, *, storage_client: Any = None) -> ArtifactStore`

Shared IO composition; readers must not import admission or GPU stages.

### `create_artifact_store(store: Any, storage_client: Any, bucket: str, master_secret: bytes) -> ArtifactStore`

### `shadow_result(store, item, payload, *, projection = None)`

## Internal functions

### `_shadow_projection_client()`

`@lru_cache(maxsize=1)`

Reuse the existing process-config adapter and its cached OIDC client.
