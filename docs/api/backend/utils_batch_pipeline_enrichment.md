# `utils.batch_pipeline.enrichment`

<small>`utils/batch_pipeline/enrichment.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/enrichment.py)</small>

Task adapter for the coalesced enrichment outbox (``utils.enrichment``).

## Functions

### `run_enrichment(document_id: str, task_token: str, *, now: float | None = None, process: Callable | None = None) -> str`
