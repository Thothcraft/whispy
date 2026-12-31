# `utils.task_intelligence.candidate_integration_sweeper`

<small>`utils/task_intelligence/candidate_integration_sweeper.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/task_intelligence/candidate_integration_sweeper.py)</small>

Bounded retry and stale-abandon pass for candidate_integration_outbox.

One invocation inspects at most ``MAX_ROWS`` collection-group rows and stops
at ``BUDGET_SECONDS``. Rows older than seven days (or older than seven days
since ``redriven_at``, when an operator redrive stamped one), missing
``created_at``, or on a previous account generation are dead-lettered with no
provider call. A failed row is retried only when its recorded provider outcome
is known to be pre-accept. Ambiguous creates are dead-lettered, or completed
from a recorded external id, and never posted again.

A ``processing`` row is reclaimed only when ``claimed_at`` is older than
``SWEEP_RECLAIM_AFTER`` (one hour). The claim protocol's 300s lease stays as
it is: an inline accept job can sit on the shared postprocess pool past those
300s and still own the row. That job re-stamps ``claimed_at`` when it starts,
and this pass's blocking dispatch does the same just before the provider call.

The scan orders each status by document name and continues from the previous
pass's cursor, so rows that stay in the same status do not pin the budget on
the same prefix. One invocation reads each status at most once. An empty page
after a cursor clears that cursor for the next invocation and moves on; it
does not reread the prefix in this pass.

**`MAX_ROWS`** = `200`

**`BUDGET_SECONDS`** = `50.0`

**`STALE_AFTER`** = `timedelta(days=7)`

**`PENDING_GRACE`** = `timedelta(minutes=10)`

**`SWEEP_RECLAIM_AFTER`** = `timedelta(hours=1)`

**`SCAN_STATUSES`** = `('failed', 'processing', 'pending')`


## Functions

### `async sweep_candidate_integrations(*, now: Optional[datetime] = None, max_rows: int = MAX_ROWS, budget_seconds: float = BUDGET_SECONDS, firestore_client: Any = None, monotonic: Optional[Callable[[], float]] = None) -> dict[str, int]`

One bounded pass. Counts are dispositions plus ``inspected``; no uid.

## Internal functions

### `_aware(value: datetime) -> datetime`

### `_bump(counts: dict[str, int], disposition: str) -> None`

### `_row_path(row: dict[str, Any]) -> str`

### `_lease_is_live(row: dict[str, Any], now: datetime) -> bool`

True while this pass must not reclaim or dead-letter the processing row.

### `_attempt_count(row: dict[str, Any]) -> int`

### `_external_task_id(row: dict[str, Any]) -> Optional[str]`

### `_provider_retry_allowed(row: dict[str, Any]) -> bool`

True only when this row is known not to have been accepted by the provider.

### `_load_sweep_state(firestore_client: Any) -> tuple[Any, dict[str, str]]`

### `async _generation(uid: str, cache: dict[str, int], firestore_client: Any) -> int`

### `async _abandon(uid: str, candidate_id: str, reason: str, now: datetime, firestore_client: Any) -> bool`

### `async _recover_recorded_export(row: dict[str, Any], *, external_id: str, now: datetime, counts: dict[str, int], firestore_client: Any) -> None`

Mark the local task exported from the recorded id. No provider call.

### `async _dispose(row: dict[str, Any], *, now: datetime, counts: dict[str, int], generations: dict[str, int], firestore_client: Any) -> None`

### `async _page(status: str, *, limit: int, start_after_path: Optional[str], firestore_client: Any) -> tuple[list[dict[str, Any]], bool]`
