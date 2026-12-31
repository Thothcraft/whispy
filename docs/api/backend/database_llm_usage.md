# `database.llm_usage`

<small>`database/llm_usage.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/llm_usage.py)</small>

LLM Usage Database Operations.

Stores and queries LLM token usage by feature in Firestore.
Schema: users/{uid}/llm_usage/{date} -> {feature -> {model -> {input_tokens, output_tokens}}}

**`_UNATTRIBUTED_PLAN`** = `'_unattributed'`

**`_COST_STATUSES`** = `{'complete', 'partial', 'missing', 'excluded'}`


## Functions

### `resolve_usage_plan_id(uid: str, *, firestore_client: Any | None = None) -> str | None`

Resolve the server-owned catalog plan used for a usage event.

A missing or unreadable subscription is deliberately returned as ``None``.
It must become an explicitly unattributed report row, never an assumed
``basic`` row: otherwise a read failure would move paid cost into the free
plan and make the resulting COGS report look complete.

### `nest_usage_fields(update: Dict[str, Any]) -> Dict[str, Any]`

Expand dotted field paths into nested maps, for writes that use ``set(..., merge=True)``.

Firestore treats a dot as a field PATH in ``update()`` but as a literal character in ``set()``. These
usage documents are written with ``set(merge=True)`` because they must be created on first use, so a
key like ``chat.gpt-4o.input_tokens`` lands as ONE top-level field whose name contains dots — the
counter still increments correctly, but nothing is nested, and every reader that walks
``feature -> model -> counter`` (``get_usage_summary``, ``_aggregate_summary``,
``get_plan_usage_report``) skips it and reports empty usage.

Every dot in these keys is a separator by construction: the model name, the cost-exclusion label and
the plan id are each sanitised of ``.`` before being interpolated, and the remaining segments are
literals in this module.

### `record_llm_usage(uid: str, feature: str, model: str, input_tokens: int, output_tokens: int, *, cache_read_tokens: int = 0, cache_write_tokens: int = 0, surface: str | None = None, turn_id: str | None = None, cost_usd: float | None = None, cost_status: str = 'missing', cost_exclusion: str | None = None, firestore_client: Any | None = None) -> None`

Record LLM token usage for a user and feature.

Uses Firestore atomic increments for safe concurrent updates.

Args:
    uid: User ID
    feature: Feature name (e.g., "chat", "rag", "conversation_processing")
    model: Model name (e.g., "gpt-x-luna", "gpt-5-nano")
    input_tokens: Number of input/prompt tokens
    output_tokens: Number of output/completion tokens

### `record_chat_quota_question(uid: str, idempotency_key: str, source: str, message_id: Optional[str] = None, chat_session_id: Optional[str] = None, platform: Optional[str] = None, *, firestore_client: Any | None = None, usage_update_for: Callable[[str, str], Dict[str, Any]] | None = None) -> bool`

Record one accepted visible backend chat question exactly once.

This is the product-boundary quota counter for mobile/backend chat. It is
intentionally separate from ``chat.*.call_count``, which is LLM telemetry
and can vary with implementation details.

``usage_update_for(plan_key, day)`` returns token/cost telemetry (see
:func:`usage_bucket_update`) that must be recorded exactly when the question
is, in the same transaction and on the same day and plan — the realtime hub
uses it so a retried usage report records neither a second question nor a
second cost, and never one without the other.

### `release_chat_quota_question(uid: str, idempotency_key: str, *, firestore_client: Any | None = None) -> bool`

Release one question previously recorded by :func:`record_chat_quota_question`.

Called when the billable turn failed terminally after the question was
charged — the user should not pay quota for a failed answer. Idempotent:
keyed on the same ``uid:idempotency_key`` event doc, marked ``released`` in
the same transaction as the decrement.

### `get_daily_usage(uid: str, date: Optional[datetime] = None) -> Dict[str, Any]`

Get LLM usage for a specific day.

Args:
    uid: User ID
    date: Date to query (defaults to today)

Returns:
    Dict with usage data by feature and model

### `get_usage_summary(uid: str, days: int = 30) -> Dict[str, Dict[str, int]]`

Get aggregated LLM usage summary for the last N days.

Args:
    uid: User ID
    days: Number of days to aggregate

Returns:
    Dict with total usage by feature

### `get_top_features(uid: str, days: int = 30, limit: int = 3) -> List[Dict[str, Any]]`

Get top features by total token usage.

Args:
    uid: User ID
    days: Number of days to aggregate
    limit: Number of top features to return

Returns:
    List of dicts with feature name and total tokens, sorted by usage

### `get_global_top_features(days: int = 30, limit: int = 3) -> List[Dict[str, Any]]`

Get top features across all users by total token usage.

Args:
    days: Number of days to aggregate
    limit: Number of top features to return

Returns:
    List of dicts with feature name and total tokens

### `record_llm_usage_bucket(uid: str, input_tokens: int, output_tokens: int, cache_read_tokens: int = 0, cache_write_tokens: int = 0, total_tokens: int = 0, cost_usd: float | None = None, bucket: str = 'desktop_chat', account: str = 'omi', *, cost_status: str = 'missing', cost_exclusion: str | None = None, quota_questions: int = 0, count_call: bool = True, firestore_client: Any | None = None) -> None`

Record LLM token usage into a flat bucket with atomic increments.

Dual-writes to both the primary bucket and a per-account alias
(``{bucket}_{account}``) for per-account breakdown.

### `usage_bucket_update(uid: str, *, input_tokens: int, output_tokens: int, cache_read_tokens: int = 0, cache_write_tokens: int = 0, total_tokens: int = 0, cost_usd: float | None = None, bucket: str = 'desktop_chat', account: str = 'omi', cost_status: str = 'missing', cost_exclusion: str | None = None, quota_questions: int = 0, count_call: bool = True, firestore_client: Any | None = None, plan_key: str | None = None, today: str | None = None) -> Dict[str, Any]`

The dotted-path increments :func:`record_llm_usage_bucket` writes, without writing them.

Pure apart from the plan lookup, so a caller can fold the same telemetry
into its own transaction (see :func:`record_chat_quota_question`); that
caller passes the transaction's own ``plan_key`` and ``today`` so the
telemetry cannot land on a different day or plan than the question.

### `record_llm_cost_exclusion(uid: str, *, bucket: str = 'desktop_chat', account: str = 'omi', cost_exclusion: str, firestore_client: Any | None = None) -> None`

Record a non-OMI or otherwise excluded cost without fake usage/cost.

### `get_plan_usage_report(uid: str, days: int = 30) -> Dict[str, Dict[str, Any]]`

Return usage/cost rows keyed by catalog plan without zero-filling cost.

Legacy rows that predate plan attribution are retained under
``_unattributed``. A missing cost field is represented by ``None`` and a
status, so a real zero and an unmeasured cost cannot be confused.

### `get_total_llm_cost(uid: str, bucket: str = 'desktop_chat') -> float`

Sum cost_usd from the given bucket.

When the bucket dual-writes to both ``{bucket}`` and ``{bucket}_{account}``,
this reads only the primary bucket to avoid double-counting.

## Internal functions

### `_usage_client(firestore_client: Any | None) -> Any`

### `_typed_doc(doc: Any) -> Dict[str, Any]`

### `_canonical_plan_id(value: object) -> str | None`

Return a catalog plan id, or ``None`` for an unknown wire value.

### `_plan_key(uid: str, firestore_client: Any | None) -> str`

### `_record_plan_metadata(update: Dict[str, Any], plan_key: str, *, cost_status: str, cost_exclusion: str | None = None) -> None`

Add auditable status counters without fabricating a cost value.

### `_record_plan_bucket(update: Dict[str, Any], plan_key: str, bucket: str, *, input_tokens: int = 0, output_tokens: int = 0, cache_read_tokens: int = 0, cache_write_tokens: int = 0, total_tokens: int = 0, quota_questions: int = 0, cost_usd: float | None = None, count_call: bool = True) -> None`

### `_record_chat_quota_question_transaction(transaction: Any, usage_ref: Any, event_ref: Any, event_data: Dict[str, Any], doc_id: str, plan_key: str, usage_update_for: Callable[[str, str], Dict[str, Any]] | None = None) -> bool`

`@transactional`

### `_release_chat_quota_question_transaction(transaction: Any, usage_ref: Any, event_ref: Any, doc_id: str) -> bool`

`@transactional`

Give back one recorded question, exactly once.

Returns False when the event was never recorded (nothing charged) or was
already released — a retried failure path must not double-refund. The
decrement lands in the plan bucket the question was attributed to, read
from the stored event rather than re-resolved, so a plan change between
the charge and the release cannot leak the refund into the wrong bucket.

### `_aggregate_summary(data: Dict[str, Any]) -> Dict[str, Dict[str, int]]`

### `_features_from_summary(summary: Dict[str, Dict[str, int]], limit: int) -> List[Dict[str, Any]]`

### `_merge_cost_status(existing: str | None, observed: str) -> str`

### `_accumulate_plan_data(row: Dict[str, Any], value: Dict[str, Any]) -> None`

Collect metrics from both bucket and feature/model plan layouts.
