# `utils.batch_pipeline.artifact_reads`

<small>`utils/batch_pipeline/artifact_reads.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/artifact_reads.py)</small>

Invocation-scoped limits shared by staged objects and manifest source reads.

## class `ArtifactReadLimit(RuntimeError)`

## class `ArtifactReadBudget`

Decorators: `dataclass`

- **`deadline`** = `float`
- **`max_bytes`** = `int`
- **`max_objects`** = `int`
- **`downloaded_bytes`** = `int`
- **`objects`** = `int`
- **`received_bytes`** = `int`

### `timeout(self, ceiling)`

### `begin(self)`

### `reserve(self, size)`
