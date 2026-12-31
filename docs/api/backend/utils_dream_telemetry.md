# `utils.dream_telemetry`

<small>`utils/dream_telemetry.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/dream_telemetry.py)</small>

One structured record per Dream pass and per sweep; never raises into either.

Dream runs on Cloud Run, which Prometheus does not scrape, so these JSON log
lines are the source for log-based metrics and offline analysis. Every value is
a count, a duration, a uuid4 run/sweep id, or a label from an allowlist or a
bare identifier: no uid, ref, record text or exception message is ever logged.

**`ERRORS`** = `PromCounter('omi_dream_telemetry_error_total', 'Dream telemetry records that failed to emit', ['record'])`

**`STATUSES`** = `('complete', 'failed', 'not_admitted', 'waiting', 'deadline')`

**`VALUE_WEIGHTS`** = `{'merge_conversations': 5, 'merge_people': 4, 'merge_memories': 4, 'resolve_required_memory': 4, 'memory': 3, 'retire_me`

**`_MAX_LABEL`** = `64`

**`OUTCOME_DECISIONS`** = `frozenset({'undo', 'redo', 'accept', 'dismiss'})`

**`_JUDGE_KEYS`** = `('kind', 'stratum', 'verdict', 'grounded', 'owner_appropriate', 'useful')`


## Functions

### `value(outcomes: Iterable[Any] | None) -> int`

Impact-weighted count of applied edits.

### `outcome_payload(kind: Any, decision: Any, *, applied_at: Any = None, now: datetime | None = None) -> dict[str, Any]`

### `record_outcome(kind: Any, decision: Any, *, applied_at: Any = None) -> None`

One owner decision on a Dream edit: Undo, Redo, or a Review accept/dismiss. Never raises.

### `change_kind(data: Any) -> str | None`

Policy kind of a journaled Dream change: its edit_kind, else its key segment.

Accepted proposals are re-keyed ``agent:user:<uuid>`` and memory-target
spelling keys use ``memory``; both keep the real kind in ``edit_kind``.

### `dream_kind(edit_key: Any) -> str | None`

The kind of a Dream-authored edit key (``dream:<kind>:…``), else None.

### `pass_payload(report: dict[str, Any]) -> dict[str, Any]`

### `record_judgment(row: dict[str, Any]) -> None`

One content-free value-judge record (scores are -1 when unjudged).

### `record_pass(report: dict[str, Any]) -> None`

### `sweep_payload(sweep: dict[str, Any], reports: list[dict[str, Any]]) -> dict[str, Any]`

### `record_sweep(sweep: dict[str, Any], reports: list[dict[str, Any]]) -> None`

## Internal functions

### `_label(value: Any) -> str`

A short bare identifier passes; anything else is 'other' (or 'none' when empty).

### `_uuid(value: Any) -> str`

Only a canonical uuid (minted by Dream, never derived from a uid) passes.

### `_timestamp(value: Any) -> str | None`

An RFC 3339 instant from the Scheduler header, or None.

### `_int(value: Any) -> int`

### `_kind(value: Any) -> str`

### `_age(applied_at: Any, now: datetime) -> str`

### `_counts(values: Iterable[Any]) -> dict[str, int]`

### `_emit(record: str, payload: dict[str, Any]) -> None`
