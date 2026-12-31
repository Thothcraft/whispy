# `database.pipeline_ledger_census`

<small>`database/pipeline_ledger_census.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/pipeline_ledger_census.py)</small>

Aggregate-only census over the C1 in-flight ledger.

Reads the ledger's ``admitted_at`` collection-group window (the index the C1 PR
retained for the global aggregate), joins each row to its conversation row for
the Home-visible predicate, and reduces every row to counts, shares, ages and
quantiles. No uid, conversation id, title, transcript or audio path leaves this
module. The Home classifier is the product :func:`home_step.classify`; this
module does not fork it.

The per-owner ``explain`` read uses the C1 ``ledger_ref`` and is owner-scoped.

**`SCHEMA_VERSION`** = `1`

**`MIN_END_TYPE_SAMPLE`** = `20`

**`STUCK_STAGES`** = `('capturing', 'sealed', 'transcribed', 'noted')`

**`END_TYPES`** = `('user_initiated', 'jev_initiated', 'silence_backstop', 'unknown')`

**`NEW_STUCK_WINDOW_SECONDS`** = `3600`

**`COVERAGE_SETTLE_SECONDS`** = `300`

**`CONVERSATION_FIELDS`** = `('status', 'created_at', 'started_at', 'finished_at', 'structured.title', 'structured.overview', 'structured.title_prove`


## class `CensusSchemaMismatch(RuntimeError)`

A ledger row is not the schema this census understands; fail closed.

## Functions

### `census(start: Any, end: Any, *, now: float | None = None, firestore_client: Any = None, limit: int = pipeline_ledger.DEFAULT_WINDOW_LIMIT) -> dict[str, Any]`

Exact fleet aggregates for the ledger window ``[start, end)``.

### `explain(uid: str, conversation_id: str, *, firestore_client: Any = None) -> dict[str, Any] | None`

One conversation's ledger transition list, owner-scoped and content-free.

## Internal functions

### `_global_window(start: Any, end: Any, *, limit: int, firestore_client: Any) -> Iterator[dict[str, Any]]`

Yield ledger rows across owners with ``admitted_at`` in ``[start, end)``.

Reads through the C1 :func:`pipeline_ledger.iter_global_window` helper, the
documented fleet-global exception to the owner-scoped read. The owner id is
attached only to join the conversation row; it is never returned.

### `_conversation(client: Any, uid: str | None, conversation_id: str) -> dict[str, Any] | None`

### `_capture_creates(client: Any, start_epoch: float | None, end_epoch: float | None) -> int | None`

Exact count of conversations created in the window (the coverage denominator).

### `_home_visible(row: Mapping[str, Any] | None, now: float) -> tuple[bool, str | None]`

The product Home predicate, or ``(False, None)`` when the row is missing.

### `_km_quantiles(observations: list[tuple[float | None, float | None, bool]], quantiles = (0.5, 0.9)) -> dict`

Kaplan-Meier quantiles; ``(event seconds, censor seconds, is_event)``.
