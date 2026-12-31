# `database.user_usage`

<small>`database/user_usage.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/user_usage.py)</small>

**`_DOCUMENT_ID_FIELD`** = `'__name__'`

**`_UNATTRIBUTED_PLAN`** = `'_unattributed'`


## Functions

### `get_monthly_bucket_call_count(uid: str, bucket: str, now: Optional[datetime] = None, *, firestore_client: Any | None = None) -> int`

Sum one bucket's ``call_count`` over the current month's ``llm_usage`` docs.

Bounded like :func:`get_monthly_chat_usage` (and recorded under its own
``FirestoreReadFamily`` so the read stays visible in the read metrics).
Used by the realtime relay to bound how many Omi-paid provider responses a
user may take in a month independently of the question counter, which only
the chat request advances.

### `get_monthly_chat_usage(uid: str, now: Optional[datetime] = None, *, firestore_client: Any | None = None) -> Dict[str, Any]`

Sum current-month chat usage from `users/{uid}/llm_usage/{YYYY-MM-DD}` docs.

Returns keys:
  - questions: total user-initiated chat calls (desktop/backend quota counters + legacy backend `chat.*`)
  - cost_usd:  legacy total desktop_chat* cost_usd for existing quota callers
  - usage_by_plan: catalog-plan rows; missing cost is ``None``, never a fake zero
  - reset_at:  unix seconds of the start of next UTC month (when the bucket resets)

Proactive, memory-extraction, knowledge-graph, conversation-processing etc. are
excluded on purpose — those are company-driven, not user-initiated questions.

### `get_usage_by_plan(uid: str, now: Optional[datetime] = None, *, firestore_client: Any | None = None) -> Dict[str, Dict[str, Any]]`

Join current-month chat and hourly usage under server-resolved plans.

Rows are safe to join to the catalog by key. Historical rows without a
plan snapshot use ``_unattributed`` and retain ``None`` for unmeasured
cost, so this report cannot turn missing COGS into a free-looking zero.

### `update_hourly_usage(uid: str, date: datetime, updates: Dict[str, Any], platform: Optional[str] = None, *, cost_usd: float | None = None, cost_status: str = 'missing', cost_exclusion: str | None = None, usage_metadata: Mapping[str, Any] | None = None, firestore_client: Any | None = None) -> None`

`@cache_writer('usage_month_cache')`

Updates or creates usage stats for a specific hour using Firestore atomic increments.

Optional `platform` ('desktop' | 'mobile') is accumulated as an
ArrayUnion so a single `hourly_usage/{date-hour}` doc can record activity
from both platforms in the same hour without double-writing.

### `update_hourly_usage_once(uid: str, date: datetime, updates: Dict[str, Any], idempotency_key: str, *, cost_usd: float | None = None, cost_status: str = 'missing', cost_exclusion: str | None = None, usage_metadata: Mapping[str, Any] | None = None, firestore_client: Any | None = None) -> bool`

`@cache_writer('usage_month_cache')`

Atomically increment hourly usage once for a stable sync content key.

### `batch_update_hourly_usage(uid: str, hourly_updates: Dict[datetime, Dict[str, Any]]) -> None`

`@cache_writer('usage_month_cache')`

Batch updates or creates usage stats for multiple hours.

### `get_today_usage_stats(uid: str, start: datetime, end: datetime) -> Dict[str, Any]`

Aggregates hourly usage stats for the UTC bucket range [start, end).

The range may span two UTC calendar days when it represents the caller's
local "today" rather than a UTC day (see get_current_user_usage) — hourly
docs are written keyed by UTC date, so a user whose local midnight doesn't
land on a UTC midnight has their day's buckets split across two UTC dates.

### `get_monthly_usage_stats(uid: str, date: datetime) -> Dict[str, Any]`

`@_s4_month_cache()`

Aggregates hourly usage stats for a given month from Firestore.

### `get_monthly_usage_stats_since(uid: str, date: datetime, start_date: datetime) -> Dict[str, Any]`

`@_s4_month_cache(since=True)`

Aggregates hourly usage stats for a given month from Firestore, starting from a specific date.

### `get_ready_monthly_usage_stats_since(uid: str, date: datetime, start_date: datetime) -> dict | None`

### `get_yearly_usage_stats(uid: str, date: datetime) -> Dict[str, Any]`

Aggregates hourly usage stats for a given year from Firestore.

### `get_all_time_usage_stats(uid: str) -> Dict[str, Any]`

Aggregates all hourly usage stats for a user from Firestore.

### `get_hourly_history_for_today(uid: str, start: datetime, end: datetime) -> List[Dict[str, Any]]`

Gets hourly usage for a specific day by aggregating hourly data.

### `get_daily_history_for_month(uid: str, date: datetime) -> List[Dict[str, Any]]`

Gets daily usage for a specific month by aggregating hourly data.

### `get_monthly_history_for_year(uid: str, date: datetime) -> List[Dict[str, Any]]`

Gets monthly usage for a specific year by aggregating hourly data.

### `get_yearly_history(uid: str) -> List[Dict[str, Any]]`

Gets yearly usage for all time by aggregating hourly data.

### `get_current_user_usage(uid: str, period: str, tz_name: Optional[str] = None, now: Optional[datetime] = None) -> Dict[str, Any]`

Gets usage for the current user for a specific period from Firestore.

``tz_name`` anchors today, month, and year to the user's calendar. All-time
remains UTC-yearly because it scans the full history once and has no local
period boundary to constrain an additional read.

## Internal functions

### `_typed_doc(doc: Any) -> Dict[str, Any]`

Typed adapter for a Firestore snapshot's `to_dict()` (SDK stub gap).

### `_next_month(now: datetime) -> Tuple[int, int]`

(year, month) of the UTC month after ``now`` — the quota bucket boundary.

### `_current_month_llm_usage_docs(llm_usage_ref: Any, now: datetime) -> Iterable[Any]`

Stream only the current month's `llm_usage/{YYYY-MM-DD}` docs.

Bounded by document id, so the read stays at "days elapsed this month"
regardless of how long the account has existed. Listing the whole
collection and fetching the in-month days one at a time grew both the read
count and the round-trips with account age, on the path every chat request
takes through ``enforce_chat_quota``.

### `_merge_cost_status(existing: str | None, observed: str) -> str`

### `_plan_usage_row() -> Dict[str, Any]`

### `_plan_data_questions(value: Dict[str, Any]) -> int`

Questions a plan_usage subtree accounts for.

Writers store questions at ``plan_usage.{plan}.{bucket}.quota_questions`` (and one
level deeper for feature/model layouts). There is no top-level ``questions`` field,
so this must recurse exactly like ``_accumulate_plan_data`` -- reading a flat
``questions`` key yields 0 for every real document and makes the residual below the
document's entire count.

### `_accumulate_plan_data(row: Dict[str, Any], value: Dict[str, Any]) -> None`

Collect metrics from both flat bucket and feature/model plan layouts.

### `_update_hourly_usage_once_transaction(transaction: Any, marker_ref: Any, usage_ref: Any, update_doc: Dict[str, Any], *, firestore_client: Any) -> bool`

`@firestore.transactional`

### `_aggregate_stats(query: Any) -> Dict[str, Any]`

### `_aggregate_stats_from_docs(docs: Iterable[Any]) -> Dict[str, Any]`

### `_aggregate_stats_with_count(docs: Iterable[Any]) -> Tuple[Dict[str, Any], int]`

### `_s4_valid_month_stats(value) -> bool`

### `_s4_month_cache(since = False)`

### `_fresh_month_stats(uid, date, start_date, timeout, *, firestore_client = None)`

### `_local_boundary_utc(user_tz: Any, local_boundary: datetime) -> datetime`

Resolve a local period boundary to its first possible UTC instant.

A repeated midnight begins at its DST occurrence. A skipped midnight
begins at the first valid wall time after the gap.

### `_local_period_usage(uid: str, now: datetime, user_tz: Any, period: str) -> Tuple[Dict[str, Any], List[Dict[str, Any]]]`

Read the UTC period plus at most two boundary days, then bucket locally.

Hourly documents are UTC keyed. The adjacent day reads cover time zone
offsets without scanning adjacent whole months or years.

### `_read_all_time_usage(uid: str) -> Tuple[Dict[str, Any], List[Dict[str, Any]]]`

Read hourly usage once while building both the total and yearly history.
