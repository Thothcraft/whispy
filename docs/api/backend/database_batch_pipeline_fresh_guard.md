# `database.batch_pipeline_fresh_guard`

<small>`database/batch_pipeline_fresh_guard.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/batch_pipeline_fresh_guard.py)</small>

Metadata-only fresh delivery cohort; no document or content reads.

## Functions

### `fresh_committed_counts(client, namespace: str, now: float) -> tuple[int, int]`

Two count aggregations over the same closed 10–20 minute commit window.
