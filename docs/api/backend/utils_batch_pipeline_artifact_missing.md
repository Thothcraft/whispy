# `utils.batch_pipeline.artifact_missing`

<small>`utils/batch_pipeline/artifact_missing.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/artifact_missing.py)</small>

Closed outcome for a staged batch object that is already gone.

**`ARTIFACT_MISSING`** = `Counter('omi_batch_artifact_missing_total', 'Batch staged artifact reads that found the object gone; the step closes ins`


## Functions

### `record(site: str) -> None`

A generation-pinned object that is gone cannot come back; no retry can restore it.
