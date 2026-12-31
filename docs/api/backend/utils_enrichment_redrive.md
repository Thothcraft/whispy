# `utils.enrichment.redrive`

<small>`utils/enrichment/redrive.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/enrichment/redrive.py)</small>

Scoped operator re-wake of overdue, committed batch summary debt.

No transcription, conversation edit, task deletion or processing runs here.
The ordinary enrichment worker retains all publication and paid-work fences.

## Functions

### `refusal(row: dict, conversation: dict, jobs: list[dict], *, now: float) -> str | None`

### `prepare(client: Any, document_id: str, run_id: str, *, now: float, apply: bool) -> tuple[str, dict | None]`

Revalidate custody, current batch state and privacy in the write transaction.

A stable run id retries a failed/lost enqueue ACK with the SAME repair name.
It never rotates task_token or changes acceptance/deadline/content metadata.

### `redrive(client: Any, document_id: str, run_id: str, *, now: float, apply: bool = False) -> str`
