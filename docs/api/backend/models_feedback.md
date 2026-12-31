# `models.feedback`

<small>`models/feedback.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/feedback.py)</small>

Models for the unified product-feedback ledger.

Every thumbs-up/down the product collects — chat answers, floating-bar voice
answers, conversation summaries, memory keep/discard — lands in one append-only
`feedback_events` collection with a uniform envelope. Before this ledger the
four surfaces wrote three different shapes (or, for memory review, only a
mutable state field with no timestamp), so "show me yesterday's thumbs-down"
had no single query to run.

The ledger deliberately stores no message text. Chat text is encrypted at rest
per user (`utils/encryption.derive_key`), and the point of the daily report is
to make negative feedback reviewable *without* creating a second, unencrypted
copy of user conversations. The ledger and the report store pointers; the text
is decrypted on demand, per request, by the admin context endpoint.

**`SUMMARY_FEEDBACK_REASONS`** = `frozenset({MobileFeedbackReason.summary_inaccurate, MobileFeedbackReason.summary_incomplete, MobileFeedbackReason.summar`

**`RECORDING_FEEDBACK_REASONS`** = `frozenset({MobileFeedbackReason.recording_missing_audio, MobileFeedbackReason.recording_poor_transcription, MobileFeedba`

**`MAX_COMMENT_LENGTH`** = `1000`


## class `FeedbackSurface(str, Enum)`

Where the rating was given. Distinct from `platform` (macOS/mobile).

- **`chat_text`** = `'chat_text'`
- **`chat_voice`** = `'chat_voice'`
- **`conversation_summary`** = `'conversation_summary'`
- **`chat_notification`** = `'chat_notification'`
- **`memory`** = `'memory'`
- **`recording_quality`** = `'recording_quality'`

## class `FeedbackTargetKind(str, Enum)`

Which collection `target_id` points into. Drives context resolution.

- **`chat_message`** = `'chat_message'`
- **`conversation`** = `'conversation'`
- **`memory`** = `'memory'`
- **`recording`** = `'recording'`

## class `FeedbackReason(str, Enum)`

Structured reason for a thumbs-down.

The first five match the values the mobile client has always sent to
`POST /v1/users/analytics/chat_message`; keeping them identical means the
ledger and the legacy `analytics` rows stay comparable. The remaining five
are desktop-only reason chips for proactive-notification cards (focus,
insight, task, memory) — a distinct taxonomy from a chat answer's, added
alongside the mobile five rather than folded into them so neither surface's
categories are diluted by the other's.

- **`too_verbose`** = `'too_verbose'`
- **`incorrect_or_hallucination`** = `'incorrect_or_hallucination'`
- **`not_helpful_or_irrelevant`** = `'not_helpful_or_irrelevant'`
- **`didnt_follow_instructions`** = `'didnt_follow_instructions'`
- **`other`** = `'other'`
- **`not_about_me`** = `'not_about_me'`
- **`already_done`** = `'already_done'`
- **`wrong_facts`** = `'wrong_facts'`
- **`bad_timing`** = `'bad_timing'`
- **`not_useful`** = `'not_useful'`

## class `MobileFeedbackKind(str, Enum)`

Explicit mobile feedback surfaces with separate reason taxonomies.

- **`summary_helpfulness`** = `'summary_helpfulness'`
- **`recording_quality`** = `'recording_quality'`

## class `MobileFeedbackReason(str, Enum)`

Closed reasons mobile can attach to explicit output feedback.

Reasons intentionally describe the failure mode rather than asking a
model to classify free text.  Positive feedback can omit a reason;
negative feedback may send one of these values only.

- **`summary_inaccurate`** = `'summary_inaccurate'`
- **`summary_incomplete`** = `'summary_incomplete'`
- **`summary_irrelevant`** = `'summary_irrelevant'`
- **`summary_wrong_context`** = `'summary_wrong_context'`
- **`summary_other`** = `'summary_other'`
- **`recording_missing_audio`** = `'recording_missing_audio'`
- **`recording_poor_transcription`** = `'recording_poor_transcription'`
- **`recording_wrong_speaker`** = `'recording_wrong_speaker'`
- **`recording_delayed_or_stuck`** = `'recording_delayed_or_stuck'`
- **`recording_fragmented_or_duplicated`** = `'recording_fragmented_or_duplicated'`
- **`recording_other`** = `'recording_other'`

## class `FeedbackEvent(BaseModel)`

One rating action, as stored. Append-only: a user who flips thumbs-down
to thumbs-up produces a second event rather than erasing the first, because
the moment the answer disappointed them is the thing worth reviewing.

- **`id`** = `str`
- **`uid`** = `str`
- **`surface`** = `FeedbackSurface`
- **`target_kind`** = `FeedbackTargetKind`
- **`target_id`** = `str`
- **`value`** = `int`
- **`created_at`** = `datetime`
- **`reason`** = `Optional[FeedbackReason | MobileFeedbackReason]`
- **`comment`** = `Optional[str]`
- **`platform`** = `Optional[str]`
- **`app_version`** = `Optional[str]`
- **`app_id`** = `Optional[str]`
- **`chat_session_id`** = `Optional[str]`
- **`target_created_at`** = `Optional[datetime]`
- **`langsmith_run_id`** = `Optional[str]`
- **`prompt_name`** = `Optional[str]`
- **`prompt_commit`** = `Optional[str]`
- **`feedback_id`** = `Optional[str]`
- **`feedback_kind`** = `Optional[MobileFeedbackKind]`
- **`app_build`** = `Optional[str]`
- **`client_app_namespace`** = `Optional[str]`
- **`client_app_profile`** = `Optional[str]`
- **`backend_release`** = `Optional[str]`
- **`model_name`** = `Optional[str]`
- **`model_version`** = `Optional[str]`
- **`trace_id`** = `Optional[str]`
- **`correlation_id`** = `Optional[str]`
- **`related_conversation_id`** = `Optional[str]`

## class `MobileFeedbackRequest(BaseModel)`

Authenticated, idempotent mobile summary/recording feedback write.

- **`schema_version`** = `Literal['mobile_feedback.v1']`
- **`feedback_id`** = `str`
- **`kind`** = `MobileFeedbackKind`
- **`target_kind`** = `Optional[Literal['conversation', 'recording']]`
- **`target_id`** = `str`
- **`value`** = `Literal[-1, 1]`
- **`reason`** = `Optional[MobileFeedbackReason]`
- **`comment`** = `Optional[str]`
- **`app_version`** = `Optional[str]`
- **`app_build`** = `Optional[str]`
- **`platform`** = `Optional[str]`
- **`client_app_namespace`** = `Optional[str]`
- **`client_app_profile`** = `Optional[str]`
- **`correlation_id`** = `Optional[str]`

**Internal methods**

### `_trim_identifiers(cls, value: str) -> str`

`@field_validator('feedback_id', 'target_id')` `@classmethod`

### `_validate_reason_surface(self) -> 'MobileFeedbackRequest'`

`@model_validator(mode='after')`

## class `MobileFeedbackReceipt(BaseModel)`

- **`schema_version`** = `Literal['mobile_feedback_receipt.v1']`
- **`feedback_id`** = `str`
- **`event_id`** = `str`
- **`created`** = `bool`
- **`persisted`** = `Literal[True]`

## class `FeedbackContextTurn(BaseModel)`

A pointer to one turn near the rated one. Carries no text.

- **`message_id`** = `str`
- **`sender`** = `str`
- **`created_at`** = `datetime`
- **`chat_session_id`** = `Optional[str]`
- **`position`** = `str`
- **`seconds_from_rated`** = `int`

## class `FeedbackContextPointer(BaseModel)`

The resolved context window for one negative event — ids only.

- **`event_id`** = `str`
- **`uid`** = `str`
- **`target_kind`** = `FeedbackTargetKind`
- **`target_id`** = `str`
- **`turns`** = `List[FeedbackContextTurn]`
- **`follow_up_count`** = `int`
- **`follow_up_window_seconds`** = `int`
- **`truncated_before`** = `bool`
- **`truncated_after`** = `bool`
- **`resolution_error`** = `Optional[str]`

## class `FeedbackReportEntry(BaseModel)`

One thumbs-down in a daily report.

- **`event`** = `FeedbackEvent`
- **`context`** = `FeedbackContextPointer`

## class `FeedbackReport(BaseModel)`

A materialized daily report. Pointers only — no conversation text.

- **`date`** = `str`
- **`generated_at`** = `datetime`
- **`total_negative`** = `int`
- **`counts_by_surface`** = `dict[str, int]`
- **`counts_by_reason`** = `dict[str, int]`
- **`counts_by_platform`** = `dict[str, int]`
- **`entries`** = `List[FeedbackReportEntry]`
- **`truncated`** = `bool`

## class `FeedbackContextTurnText(BaseModel)`

A hydrated turn: pointer plus the decrypted text. Never persisted.

- **`message_id`** = `str`
- **`sender`** = `str`
- **`created_at`** = `datetime`
- **`position`** = `str`
- **`seconds_from_rated`** = `int`
- **`text`** = `str`

## class `FeedbackContextHydrated(BaseModel)`

On-demand decryption result for one event's context window.

- **`event_id`** = `str`
- **`target_kind`** = `FeedbackTargetKind`
- **`target_id`** = `str`
- **`turns`** = `List[FeedbackContextTurnText]`
- **`unavailable`** = `List[str]`
