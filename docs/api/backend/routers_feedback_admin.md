# `routers.feedback_admin`

<small>`routers/feedback_admin.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/feedback_admin.py)</small>

Admin endpoints for the daily thumbs-down report.

Access is deliberately narrow. Every route here requires the `X-Admin-Key`
header to match the backend `ADMIN_KEY`, the same gate `fair_use_admin` uses.
The only caller is admin.omi.me, whose route handlers add the key server-side
after checking the browser's Firebase token against `adminData/{uid}` — so
reaching this data needs both an admin account on admin.omi.me and a key that
lives only in Cloud Run's runtime secrets. Nothing here is reachable with a
user's Firebase token.

The context route is the one place negative-feedback conversation text is
decrypted. It decrypts one event's window per request and returns it without
persisting it, which is why the stored report holds pointers only.

**`ADMIN_KEY`** = `os.getenv('ADMIN_KEY', '')`


## class `FeedbackReportDatesResponse(BaseModel)`

- **`dates`** = `List[str]`

## class `FeedbackReportGenerateResponse(BaseModel)`

- **`date`** = `str`
- **`total_negative`** = `int`
- **`truncated`** = `bool`

## Functions

### `list_feedback_reports(admin_id: str = Depends(_verify_admin_key), limit: int = Query(default=30, ge=1, le=90))`

`@router.get('/v1/admin/feedback/reports', tags=['admin'], response_model=FeedbackReportDatesResponse)`

Dates that have a materialized report, newest first.

### `get_feedback_report(report_date: str, admin_id: str = Depends(_verify_admin_key))`

`@router.get('/v1/admin/feedback/reports/{report_date}', tags=['admin'], response_model=FeedbackReport)`

One day's report: counts plus pointer windows. Carries no message text.

### `generate_feedback_report(report_date: str, admin_id: str = Depends(_verify_admin_key))`

`@router.post('/v1/admin/feedback/reports/{report_date}/generate', tags=['admin'], response_model=FeedbackReportGenerateResponse)` `@read_origin('job:feedback_report_generate')`

Build (or rebuild) one day's report.

This is the scheduler's entry point and also the manual backfill path: a
day whose nightly run failed can be regenerated as long as its events are
still in the ledger.

### `generate_yesterdays_feedback_report(admin_id: str = Depends(_verify_admin_key))`

`@router.post('/v1/admin/feedback/reports/generate-yesterday', tags=['admin'], response_model=FeedbackReportGenerateResponse)` `@read_origin('job:feedback_report_yesterday')`

Nightly cron target — no date arithmetic in the scheduler config.

### `get_feedback_event_context(event_id: str, report_date: Optional[str] = Query(default=None, description='Report containing this event. Given, the stored pointer window is reused.'), admin_id: str = Depends(_verify_admin_key))`

`@router.get('/v1/admin/feedback/events/{event_id}/context', tags=['admin'], response_model=FeedbackContextHydrated)`

Decrypt and return the conversation around one thumbs-down.

This is the only endpoint that returns user conversation text. Each call is
logged with the event id and the admin key hash, so reads of user chat are
attributable after the fact.

## Internal functions

### `_verify_admin_key(x_admin_key: str = Header(..., alias='X-Admin-Key'), x_admin_user: Optional[str] = Header(default=None, alias='X-Admin-User')) -> str`

Constant-time admin key check. Returns the identity to log.

`ADMIN_KEY` is one shared secret, so its hash identifies the *deployment*,
not the person — an audit line carrying only that cannot say which admin
read a user's chat, which is the whole point of auditing this route.
admin.omi.me therefore forwards the caller's Firebase uid as `X-Admin-User`
alongside the key, server-side, after it has already verified that uid
against `adminData/{uid}`. The uid is untrusted on its own (anything
holding the key could set it) but it is not a second gate — it is the
attribution that makes an authorized read traceable to a person.

### `_parse_date(value: str) -> date_cls`

Parse a report date, rejecting anything that is not a real date.

Returns the `date` rather than the caller's string on purpose: report
documents are keyed by canonical `YYYY-MM-DD`, and `strptime` happily
accepts unpadded `2026-9-1`. Looking a report up by the raw input would
then 404 against a report that exists. Callers use `.isoformat()`.
