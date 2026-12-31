# `utils.other.notifications`

<small>`utils/other/notifications.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/other/notifications.py)</small>

**`_DAILY_SUMMARY_BACKFILL_DAYS`** = `7`

**`_DAILY_SUMMARY_BACKFILL_GENERATE_CAP`** = `3`

**`_DECLINE_LOCKED`** = `'locked'`

**`_DECLINE_NO_CONVERSATIONS`** = `'no_conversations'`

**`_DECLINE_USAGE_BUDGET`** = `'usage_budget_exhausted'`

**`_DECLINE_NOTHING_TO_SUMMARIZE`** = `'nothing_to_summarize'`

**`DAILY_SUMMARY_DECLINE_LOCKED`** = `_DECLINE_LOCKED`

**`DAILY_SUMMARY_DECLINE_NO_CONVERSATIONS`** = `_DECLINE_NO_CONVERSATIONS`

**`DAILY_SUMMARY_DECLINE_NOTHING_TO_SUMMARIZE`** = `_DECLINE_NOTHING_TO_SUMMARIZE`

**`DAILY_SUMMARY_JOB_BUDGET_SECONDS`** = `_env_float('DAILY_SUMMARY_JOB_BUDGET_SECONDS', 480.0)`

**`DAILY_SUMMARY_USER_BUDGET_SECONDS`** = `_env_float('DAILY_SUMMARY_USER_BUDGET_SECONDS', 90.0)`

**`DAILY_SUMMARY_WEBHOOK_BUDGET_SECONDS`** = `_env_float('DAILY_SUMMARY_WEBHOOK_BUDGET_SECONDS', 20.0)`

**`OPEN_LOOPS_PASS_BUDGET_SECONDS`** = `_env_float('OPEN_LOOPS_PASS_BUDGET_SECONDS', 45.0)`

**`OPEN_LOOPS_PASS_CONCURRENCY`** = `4`

**`OPEN_LOOPS_DRAIN_BUDGET_SECONDS`** = `_env_float('OPEN_LOOPS_DRAIN_BUDGET_SECONDS', 240.0)`

**`DAILY_SUMMARY_MAX_HISTORY_CHARS`** = `_env_int('DAILY_SUMMARY_MAX_HISTORY_CHARS', summary_budget.DEFAULT_MAX_HISTORY_CHARS)`

**`DAILY_SUMMARY_MAX_ABANDONED_USERS`** = `_env_int('DAILY_SUMMARY_MAX_ABANDONED_USERS', 12)`

**`_BATCH_SIZE`** = `8`

**`_FALLBACK_COMPONENT`** = `'daily_summary'`


## class `DailySummaryJobStats`

Per-execution accounting, emitted as one job-end line.

Decorators: `dataclass`

- **`groups_attempted`** = `int`
- **`groups_failed`** = `int`
- **`attempted`** = `int`
- **`succeeded`** = `int`
- **`failed`** = `int`
- **`timed_out`** = `int`
- **`skipped_for_budget`** = `int`
- **`recipient_docs_selected`** = `int`
- **`recipient_queries`** = `int`
- **`retry_recipients`** = `Dict[str, bool]`
- **`retry_hour`** = `Optional[int]`
- **`retry_uid`** = `Optional[str]`
- **`prior_retry_uids`** = `frozenset`
- **`retry_pending`** = `int`
- **`retries_exhausted`** = `int`
- **`walk_incomplete`** = `bool`

### `as_log(self) -> str`

## class `DailySummaryCronOutcome`

Decorators: `dataclass(frozen=True)`

- **`ok`** = `bool`
- **`error_text`** = `Optional[str]`
- **`complete`** = `bool`

## class `DailySummaryDeliveryError(RuntimeError)`

A durable recap exists but its push failed before delivery completed.

## class `_OpenLoopPassQueue` *(internal)*

Decorators: `dataclass`

- **`loop`** = `Any`
- **`slots`** = `asyncio.Semaphore`
- **`tasks`** = `List['asyncio.Task[None]']`

## Functions

### `local_day_bounds_utc(display_date, tz_name: Optional[str])`

Midnight-to-midnight of ``display_date`` in the user's timezone, as UTC datetimes.

Same conversion the cron uses. An unusable timezone name falls back to UTC.

### `generate_and_store_daily_summary(uid, date_str, start_date_utc, end_date_utc) -> Optional[dict]`

Generate one day's summary, or return the one already stored.

Legacy guard order is the existing contract and must not be reordered:

1. best-effort Redis lock
2. durable by-date idempotency (existing record → return it, no LLM)
3. conversations exist in the window and are not ``is_locked``
4. at least one non-discarded conversation has ``transcript_segments``
5. the bounded day carries more than titles for the prompt: some
   conversation has a non-empty ``structured.overview``, a first app
   result, action items, or events — the body fields the recap renderer
   shows
6. LLM generate → persist

Serving recap revisions/states live in daily_recap. User-initiated partial-day
generation is explicit through generate_daily_summary_on_demand.

Returns the stored record (or the pre-existing one), or ``None`` when a guard declined.

### `generate_daily_summary_on_demand(uid, date_str, start_date_utc, end_date_utc) -> Tuple[Optional[dict], Optional[str]]`

``generate_and_store_daily_summary`` plus the reason it declined.

A caller with a user waiting on the other end has to tell "you have nothing recorded for
this day" apart from "another writer is mid-generation" — the first is the answer, the
second is a retry.

### `bound_daily_summary_conversations(uid: str, date_str: str, conversations: List[Any]) -> List[Any]`

### `should_run_job() -> bool`

Check if the notification cron job should run.
Always returns True since we now handle all hours dynamically.

### `async start_cron_job() -> None`

Main cron job entry point. Runs every 15 minutes for local-hour delivery.

### `async send_daily_summary_notification() -> DailySummaryCronOutcome`

Run the due cohorts, then drain their open-loops passes once.

### `should_send_wear_device_reminder() -> bool`

Daily "wear your Omi" blast.

Issue #3328: current devices record onboard when BLE drops, so a morning
wear/disconnect nag does not recover lost audio and causes notification
fatigue. Keep the helper so the cron can be re-enabled without hunting
copy. Wear FCM is skipped unless the job run lock was acquired, and
capped at one send per uid per UTC day even if this flag is re-enabled.

### `async send_daily_notification() -> None`

## Internal functions

### `_display_date_for_now(tz_name: Optional[str], at: Optional[datetime] = None)`

Calendar day the cron summarizes at this instant (noon split, then UTC fallback).

### `_conversation_has_summary_content(conversation: Any) -> bool`

True when the recap renderer would show more than this conversation's title.

Reads the content fields ``conversations_to_string(use_transcript=False)``
renders as the body — the canonical primary summary projection, plus
``structured.action_items`` and ``structured.events`` — so the pre-LLM
decline guard cannot drift from what the model would actually see.

Attendee names are rendered too, but deliberately do not count: they are
presence labels attached to the conversation, not summary content, and a
day that renders as titles plus a list of names is still the degenerate
F-12 shape this gate exists to decline.

### `_generate_and_store_daily_summary(uid, date_str, start_date_utc, end_date_utc, *, prepare_delivery = None, user_initiated = False)`

### `_legacy_generate_and_store_daily_summary(uid, date_str, start_date_utc, end_date_utc, *, prepare_delivery: Optional[Callable[[], None]] = None) -> Tuple[Optional[dict], bool, Optional[str]]`

Like ``generate_and_store_daily_summary``, plus whether this call persisted a new record
and, when it declined, which guard declined it.

**Nothing happens before the lock.** A tick that loses the lock must not read conversations:
another worker is already doing exactly that work, and probing anyway doubles the read load
on precisely the contended user.

**A decline before the LLM call releases the lock.** The lock's job is to stop two workers
spending tokens on the same day, and a guard that declines has spent none. Holding it for
the full 2h TTL instead barred the day: the on-demand button poisoned the very day it was
pressed on — press it at 21:30 on a quiet day and the 22:00 cron tick lost the lock and
the day never got a recap at all.

### `_record_summary_generation_status(uid: str, date: str, status: str) -> None`

### `_env_float(name: str, default: float) -> float`

### `_env_int(name: str, default: int) -> int`

### `_record_daily_summary_fallback(*, from_mode: str, to_mode: str, reason: str, outcome: str) -> None`

Emit the shared fallback counter for a daily-summary fail-open branch.

Imported lazily so loading this module in a test harness does not drag in
the Prometheus registry.

### `async _send_daily_summary_cohorts() -> DailySummaryCronOutcome`

Resume the original due cohort before selecting the current local hours.

A cursor without its UTC selection instant only reorders *today's* query;
after an hour rollover it cannot reach the owners deferred yesterday's tick.
Preserve the instant through selection and generation (including the noon
date split), then run the current cohort if the saved one completes.

### `async _send_daily_summary_cohort(cohort_utc: datetime, cursor: Optional[dict], *, cursor_age_seconds: float = 0.0) -> DailySummaryCronOutcome`

Send daily summary notifications to users based on their local hour preference.

Groups timezones by their current local hour, then for each hour group,
queries users in those timezones who have that hour preference.
Survivability contract (#12530). This runs as a Cloud Run Job with a hard
600s task timeout, over tens of thousands of users:

* **Nothing aborts the whole run.** One hour group's Firestore read or one
  user's provider error is caught where it happens; the run continues.
* **The run has its own budget**, below the task timeout, so it ends by
  *deciding* to stop rather than by being killed mid-batch.
* **Progress is checkpointed** in Redis and the next execution rotates the
  work to start at the unfinished tail. Before this, every execution
  restarted at the head and died in the same place, so the users after that
  point were never reached on any run — a permanent, silent tail loss.
* **The run reports itself**: a structured line per failed user and one
  job-end line with attempted/succeeded/failed/skipped counts.

### `_resume_user(users: List[Tuple[Any, ...]], resume_uid: Optional[str]) -> Optional[Tuple[Any, ...]]`

Map a checkpointed uid back onto this run's user tuple, if still present.

### `async _checkpoint(cursor_key: str, target_hour: Optional[int], uid: Optional[str], cohort_utc: Optional[datetime] = None, retry_recipients: Optional[Dict[str, bool]] = None, *, retry_only: bool = False) -> None`

### `async _query_daily_summary_chunks(selector: Any, timezone_chunks: List[List[str]], target_hour: int)`

### `_reduce_daily_summary_chunks(chunk_results: List[Any], target_hour: int) -> Tuple[List[Tuple[str, Any, Any]], Optional[BaseException], bool]`

### `async _get_users_for_daily_summary(timezones, target_hour)`

### `async _legacy_get_users_for_daily_summary(timezones: List[str], target_hour: int) -> Tuple[List[Tuple[str, Any, Any]], Optional[BaseException], bool]`

Read one hour group's users.

Returns ``(users, query_error, every_chunk_read)``. A dropped chunk is a
*partial* read, and a caller that cannot tell the difference finishes the
hour, clears the checkpoint, and permanently retires users it never listed.
Serving the chunks that did read is still right — the flag only stops the
run from calling itself complete.

### `_get_timezones_grouped_by_hour(at: Optional[datetime] = None) -> Dict[int, List[str]]`

Group all timezones by their current local hour.

### `_deliver_current_day_summary(uid, date_str: str, summary_data: dict, tokens) -> None`

Push + webhook for a newly generated *current* day. Backfilled days never call this.

### `_deliver_day_summary_webhook(uid, summary_data: dict) -> None`

Send the developer webhook for a freshly generated day.

Runs inline rather than submitted (#12530). The old
``postprocess_executor.submit(asyncio.run, ...)`` had two defects:
``_send_summary_notification`` is already executing *on* postprocess_executor
(dispatched through ``run_blocking``), so the submit made the function its own
child on that pool -- the arrangement backend/AGENTS.md forbids -- and nothing
owned the result, so a webhook still queued when the Cloud Run Job exited was
never scheduled at all. That is the "coroutine 'day_summary_webhook' was never
awaited" logged immediately before container exit in #12530's evidence.

Called *after* the backfill walk, and last in the per-user budget. Inline
execution moved the webhook's cost onto the user, and this function shares the
90s ``DAILY_SUMMARY_USER_BUDGET_SECONDS`` with the owner's own work. Running it
before the backfill let a slow receiver spend seconds the owner's missing days
needed, which is the opposite of the rule this fix exists to uphold: a
developer webhook must never cost the owner their recap. Last means it can only
ever spend budget nobody else still wants.

Bounded, contained and logged for the same reason. day_summary_webhook handles
its own HTTP failures but not the work around them (URL assembly, the
webhook-status reads); left bare, one of those would propagate out of a user
whose push had already been delivered and count them as failed. The discarded
Future used to provide that containment by accident -- this makes it a decision,
and reports it, where the old path reported nothing at all.

``summary`` is the legacy str(...) form, kept for backward compatibility;
``summary_json`` carries the same payload as a real JSON object.

### `_backfill_recent_daily_summaries(uid, display_date, tz_name: Optional[str]) -> None`

Fill holes behind the current day, without sending a notification for any of them.

### `_run_open_loops_daily_pass(uid, date_str, start_date_utc, end_date_utc, tz_name) -> None`

The open-loops daily pass as a sibling step of the recap (fail-open).

One structured result per user per local day, dispatched only after the
recap's own work for that user fully finished (see
``_start_open_loops_passes``): it reuses the recap's conversation
render, updates the loop store and stores the day's Review cards (not
served in this PR). Its own guards — ``OPEN_LOOPS_ENABLED``, the per-day
claim/cards marker and the no-signal cost check — decide whether the model
call happens at all. A user whose recap was budget-declined spends nothing
here either; a locked day belongs to the worker that holds the lock, and
that worker runs the pass. Every failure is contained — including the pass
module's own import — the recap must never notice this step.

### `_current_open_loop_pass_queue() -> _OpenLoopPassQueue`

### `_is_executor_saturated(error: BaseException) -> bool`

### `_start_open_loops_passes(pass_requests: List[Tuple[Any, ...]]) -> List['asyncio.Task[None]']`

Queue the day's open-loops passes off the recap critical path; returns their tasks.

Each request is ``(uid, date_str, start_utc, end_utc, tz_name)`` returned
by ``_send_summary_notification`` after that user's recap work — summary,
push, backfill and webhook — completed. Nothing here is awaited by the
recap loop: passes wait for one of ``OPEN_LOOPS_PASS_CONCURRENCY`` slots,
then run on ``open_loops_executor`` under ``OPEN_LOOPS_PASS_BUDGET_SECONDS``
(past it the coroutine abandons the worker; a thread cannot be cancelled).
``_drain_open_loops_passes`` settles them once per job. Nothing here ever
touches a recap recipient metric, ``counters.timed_out``,
``DAILY_SUMMARY_MAX_ABANDONED_USERS`` or user ordering. The pass's own
per-day claim bounds what an abandoned worker can spend.

### `async _drain_open_loops_passes(budget_seconds: Optional[float] = None) -> None`

Wait once for every queued pass; cancel and count what misses the budget.

### `_send_summary_notification(user_data: Tuple[Any, ...]) -> Optional[Tuple[str, str, Any, Any, Optional[str]]]`

One user's recap work. Returns the open-loops pass request, or None.

The recap's own steps — generation, push, backfill walk, webhook — all
complete (or raise) inside this function. The open-loops daily pass is
deliberately NOT among them: it runs on its own executor and budget after
this worker finishes (see ``_start_open_loops_passes``), so a slow pass
can never delay the webhook, spend the user's 90 s recap budget or defer
another user's recap. The return value carries
``(uid, date_str, start_utc, end_utc, tz_name)`` only when the pass should
run — never for a day another worker owns or a budget already declined.

### `async _send_bulk_summary_notification(users: List[Tuple[Any, ...]], *, deadline: Optional[float] = None, stats: Optional[DailySummaryJobStats] = None, target_hour: Optional[int] = None, cursor_key: Optional[str] = None, cohort_utc: Optional[datetime] = None) -> bool`

Send one hour group's summaries. Returns True if the whole group was served.

Isolation is per user, not per batch: a provider error, a context overflow,
or a wedged call is recorded against that uid and the remaining users in the
same batch still complete. A user who exceeds the per-user budget is
abandoned (a worker thread cannot be cancelled) rather than allowed to hold
the batch barrier for the rest of the run.

That per-user budget now covers the backfill walk as well as the current day,
so a user with holes can spend up to
``1 + _DAILY_SUMMARY_BACKFILL_GENERATE_CAP`` generations inside one timeout.

### `async _get_wear_recipients(target_time: str) -> List[Any]`

### `_get_timezones_at_time(target_time: str) -> List[str]`
