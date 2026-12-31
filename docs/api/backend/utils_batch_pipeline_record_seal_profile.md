# `utils.batch_pipeline.record_seal_profile`

<small>`utils/batch_pipeline/record_seal_profile.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/record_seal_profile.py)</small>

Row-local, counts-only telemetry. Inactive outside the isolated repair child.

**`STAGES`** = `('startup', 'clients', 'proof', 'list', 'walk', 'apply')`


## class `RowProfile`

### `__init__(self, started, progress = lambda _: None, clock = time.monotonic)`

### `snapshot(self)`

### `enter(self, stage)`

### `install(self)`

`@contextmanager`

## Functions

### `enter(stage)`

### `received(size)`

### `metadata_reload()`
