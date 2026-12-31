# `database.feedback`

<small>`database/feedback.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/feedback.py)</small>

Storage for the unified feedback ledger and the daily thumbs-down report.

Firestore layout:

  Collection: feedback_events — Document ID: uuid4

    One append-only row per rating action, across all four rating surfaces.
    Shape is `models.feedback.FeedbackEvent`. No conversation text is stored
    here; `target_id` plus `chat_session_id` are the coordinates a reader uses
    to fetch context through the admin API, which decrypts on demand.

  Collection: feedback_reports — Document ID: YYYY-MM-DD (UTC)

    One materialized daily report, shape `models.feedback.FeedbackReport`.
    Entries hold event envelopes and *pointers* to the surrounding turns —
    message ids, senders, timestamps. Still no text.

Both collections live outside the per-user `users/{uid}` tree on purpose: they
are operator data, read by admin.omi.me and by anyone with Firestore access in
the GCP project, and never served to an end user.

**`FEEDBACK_EVENTS_COLLECTION`** = `'feedback_events'`

**`FEEDBACK_REPORTS_COLLECTION`** = `'feedback_reports'`

**`_DOCUMENT_ID_FIELD`** = `'__name__'`

**`MAX_REPORT_ENTRIES`** = `500`

**`RAW_FETCH_LIMIT`** = `MAX_REPORT_ENTRIES * 4`

**`MAX_REPORT_DOCUMENT_BYTES`** = `800 * 1024`

**`_VALID_VALUES`** = `frozenset({-1, 0, 1})`


## class `FeedbackPersistenceError(RuntimeError)`

A durable explicit feedback write could not be confirmed.

## class `FeedbackIdempotencyConflict(ValueError)`

A client reused a feedback id for a different immutable event.

## Functions

### `record_feedback_event(uid: str, surface: FeedbackSurface, target_kind: FeedbackTargetKind, target_id: str, value: int, *, reason: Optional[str] = None, comment: Optional[str] = None, platform: Optional[str] = None, app_version: Optional[str] = None, app_id: Optional[str] = None, chat_session_id: Optional[str] = None, target_created_at: Optional[datetime] = None, langsmith_run_id: Optional[str] = None, prompt_name: Optional[str] = None, prompt_commit: Optional[str] = None, event_id: Optional[str] = None, feedback_id: Optional[str] = None, feedback_kind: Optional[MobileFeedbackKind] = None, app_build: Optional[str] = None, client_app_namespace: Optional[str] = None, client_app_profile: Optional[str] = None, backend_release: Optional[str] = None, model_name: Optional[str] = None, model_version: Optional[str] = None, trace_id: Optional[str] = None, correlation_id: Optional[str] = None, related_conversation_id: Optional[str] = None, create_only: bool = False, raise_on_error: bool = False) -> Optional[str]`

Append one rating to the ledger. Returns the event id, or None on failure.

Never raises: a rating write must not fail the user's request. Every caller
already persists the rating to its own store first, so a dropped ledger row
costs us a report line, not the user's feedback.

### `record_feedback_event_idempotent(uid: str, surface: FeedbackSurface, target_kind: FeedbackTargetKind, target_id: str, value: int, *, feedback_id: str, reason: Optional[str] = None, comment: Optional[str] = None, platform: Optional[str] = None, app_version: Optional[str] = None, app_id: Optional[str] = None, chat_session_id: Optional[str] = None, target_created_at: Optional[datetime] = None, langsmith_run_id: Optional[str] = None, prompt_name: Optional[str] = None, prompt_commit: Optional[str] = None, feedback_kind: Optional[MobileFeedbackKind] = None, app_build: Optional[str] = None, client_app_namespace: Optional[str] = None, client_app_profile: Optional[str] = None, backend_release: Optional[str] = None, model_name: Optional[str] = None, model_version: Optional[str] = None, trace_id: Optional[str] = None, correlation_id: Optional[str] = None, related_conversation_id: Optional[str] = None) -> tuple[str, bool]`

Create one durable mobile feedback row, atomically and idempotently.

The feedback id is scoped to the authenticated user and hashed into a
Firestore-safe document id.  Retries read back the existing immutable row;
reuse with a different payload raises ``FeedbackIdempotencyConflict``.
Unlike the legacy best-effort writers, this path raises on an unconfirmed
write so the mobile client can retry instead of receiving a false success.

### `get_feedback_event(event_id: str) -> Optional[FeedbackEvent]`

### `list_negative_events(start_at: datetime, end_at: datetime, limit: int = MAX_REPORT_ENTRIES + 1) -> List[FeedbackEvent]`

Every thumbs-down in [start_at, end_at), oldest first.

Fetches one more than the caller's cap so the caller can tell "exactly the
cap" apart from "more than the cap" without a second query.

### `save_report(report: FeedbackReport) -> None`

### `get_report(date: str) -> Optional[FeedbackReport]`

### `list_report_dates(limit: int = 30) -> List[str]`

Most recent report dates, newest first. Document ids are ISO dates, so
ordering by document id is the same as ordering by date.

### `entry_from(event: FeedbackEvent, context: Any) -> FeedbackReportEntry`

## Internal functions

### `_normalized_reason(reason: Optional[str]) -> Optional[str]`

Keep `reason` only when it is one the report can bucket.

`POST /v1/users/analytics/chat_message` takes `reason` as a free-form query
string, so a typo or a client sending a new value reaches this far. Writing
it through would make the whole row unreadable later: `FeedbackEvent` parses
`reason` as an enum, the read boundary drops rows that fail to parse, and
the thumbs-down would silently vanish from the report. Dropping just the
bad field keeps the rating, which is the part we cannot reconstruct.

### `_idempotent_event_id(uid: str, feedback_id: str) -> str`
