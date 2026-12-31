# `conversations.dart`

<small>`backend/http/api/conversations.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/backend/http/api/conversations.dart)</small>

## class `ReprocessSuccess extends ReprocessResult`

## class `ReprocessBusy extends ReprocessResult`

Another writer holds the conversation's processing claim (HTTP 409
`conversation_processing_in_progress`).

## class `ReprocessTranscriptionPending extends ReprocessResult`

The audio has not been transcribed, so a summary retry cannot help. Two server answers mean
this: HTTP 200 with the conversation back in Home step `transcribing` (still inside its
transcription window; [conversation] is that copy, to apply as is), and HTTP 409
`transcription_pending` (past the window; no copy). Neither promises the audio will be
transcribed.

## class `ReprocessRateLimited extends ReprocessResult`

The hourly reprocess limit (HTTP 429). [retryAfter] when the server said how long.

## class `ReprocessFailed extends ReprocessResult`

Anything else: transport failure, 5xx (502 `app_result_failed` when the selected template
returned nothing), an app the server will not run, an unacknowledged speaker receipt, an
undecodable body.

## extension `_Let <T> on T`

## class `ConversationApi`

Typed conversation list/detail. Legacy [getConversations]/[getConversationById]
stay for unmigrated callers; 403/503/missing are distinct here instead of null.

### `_rows(List<ServerConversation> rows, int rejectedRows, bool truncated)`

## class `TranscriptsResponse`

### `readSegments(String key)`

## enum `CaptureGroupSeparationResult`

## class `UploadFilesResult`

Outcome of an upload-only POST to /v2/sync-local-files.
Exactly one of [jobId] (HTTP 202 — audio received, processing in the
background; reconcile later) or [completed] (HTTP 200 fast-path — server
already returned the result synchronously) is non-null.

## class `SyncUploadHttpException implements Exception`

## enum `SyncRateLimitKind`

Server-provided classification for a sync upload HTTP 429.

Fair use is deliberately opt-in: an unknown, proxy-generated, or platform
429 is an edge throttle unless the response carries Omi's explicit capacity reason.

## class `SyncRateLimitedException implements Exception`

Thrown when a sync upload is rate-limited (HTTP 429).
[retryAfterSeconds] is the server's Retry-After when provided.
[reasonCode] is the bounded `X-Omi-Rate-Limit-Reason` header when present.

## class `SyncRecoveryWindowExceededException implements Exception`

Thrown when the server permanently refuses a recording because its capture
time is older than the automatic-recovery window (HTTP 422
`backfill_lookback_exceeded`). No amount of retrying can make this upload
succeed, so callers must stop re-offering the file instead of spending the
recording's retry budget on it.

## class `SyncInvalidCaptureTimeException implements Exception`

Thrown when the server refuses an upload because its filename carries a
capture time it will not accept (HTTP 400 `invalid_capture_time`): before
2024-01-01 or in the future. The audio is fine — only its claimed time is
not. The app never deletes or renames the file for this: the row parks on
attention with the reason kept, and a retry resends it unchanged, which a
later server-side widening of the clock window can still accept.

## class `SyncUploadIncompleteException implements Exception`

A synchronous upload response that durably reached the server but did not
transcribe every segment. Callers keep the local WAL and retry it; the
backend deduplicates any segments that already succeeded.

## enum `SyncJobFetchOutcome`

Why a single job-status fetch did not yield a usable status.
- [notFound]  : 404/403 — job expired, unknown, or not ours. Unrecoverable
for this job_id; the caller must fall back to re-upload.
- [throttled] : 429 — stop the pass and honor the account cooldown.
- [transient] : network/5xx/null — retry later, job may still be alive.
Includes the 503 returned while backfill finalization is
still retrying: the WAL stays `uploaded`, and this poll is
not an upload failure.

## enum `ConversationSearchResultOutcome`

## class `ConversationSearchResult`

A search response keeps transport/parse failures distinct from an empty,
successful result. An empty list is valid data only when [outcome] is
[ConversationSearchResultOutcome.success].

## class `MergeConversationsResponse`

Response from the merge conversations API

## Functions

### `isRetryableInProgressConversationResponse(http.Response? response)`

### `processInProgressConversation()`

### `parseConversationListBody(List<dynamic> decoded)`

Maps a decoded list body (decode the UTF-8 bytes first so multi-byte
characters survive) into conversations.

### `_detailCode(String body)`

The `detail.code` of an error body (`{"detail": {"code": ..., "message": ...}}`), if any.

### `conversationDeleteRetryDelay(http.Response response, DateTime Function() now)`

### `unlinkCalendarEvent(String conversationId)`

### `linkCalendarEvent(String conversationId, String eventId)`

Link a specific Google Calendar event to a conversation.
Returns the linked CalendarEventLink if successful, null otherwise.

### `autoLinkCalendarEvent(String conversationId)`

Auto-link a conversation to the best overlapping Google Calendar event.
Returns the linked CalendarEventLink if found, null otherwise.

### `parseHiddenNoiseCounts(Object? body)`

`{"days": [{"date": "2026-10-27", "count": 5}, ...]}` → local day keys.

### `decodeConversationDetail(String body)`

### `getConversationPhotoImage(String conversationId, String photoId)`

Fetches conversation-lifetime photo bytes for storage-backed photos. Legacy
inline base64 photos continue to render without a network round trip.

### `updateConversationTitle(String conversationId, String title)`

### `updateConversationSegmentText(String conversationId, String segmentId, String text)`

### `updateConversationSummary(String conversationId, String? appId, String content)`

### `getConversationTranscripts(String conversationId)`

### `setConversationStarred(String conversationId, bool starred)`

### `separateConversationFromCaptureGroup(String conversationId)`

Separates [conversationId] from the capture group (one event recorded by
several devices) it belongs to. Sticky on the server: the recording is never
regrouped with the members it left. `unchanged` means it was not grouped.

### `setConversationActionItemState(String conversationId, List<int> actionItemsIdx, List<bool> values)`

### `deleteConversationActionItem(String conversationId, ActionItem item)`

### `_createSyncCaptureManifest(List<File> files, String conversationId)`

### `isSyncRecoveryWindowExceededResponse(http.Response response)`

### `requireCompleteSyncUpload(SyncLocalFilesResponse response)`

### `_parseRetryAfterSeconds(http.Response response)`

Parse a Retry-After header expressed in delta-seconds. Returns null for an
absent or non-integer (HTTP-date) value; the caller falls back to a default.

### `syncRateLimitKindForResponse(http.Response response)`

Classifies a sync 429 without relying on human-readable error text.

The application-generated restriction response carries this bounded header.
Everything else is an unclassified throttle, not evidence of global capacity.

### `syncRateLimitReasonCode(http.Response response)`

Bounded `X-Omi-Rate-Limit-Reason` value, or null when the header is absent.

### `isPacedSyncAdmissionReasonCode(String? reasonCode)`

Account-scoped admission pacing the backend asks the client to wait out.

These reasons stay pending and retry on Retry-After without spending a WAL
retry; they are not a second failure taxonomy.

### `isSyncUploadRateLimitResponse(http.Response response)`

Upload responses that are admission throttles rather than processing failures.

Every 429 is a throttle. A 503 is a throttle only when the backend scopes it
with a recognized admission reason. Unknown 503 reasons remain generic,
including job-status finalization retry and `sync_dispatch_unavailable`.

### `isSyncContentInProgressResponse(http.Response response)`

### `syncContentInProgressResult(http.Response response)`

### `syncJobFetchOutcomeForStatusCode(int statusCode)`

### `fetchSyncJobStatus(String jobId)`

Single GET of a sync job's status — no polling loop. The reconciler owns
the polling cadence and decides what to do per [SyncJobFetchOutcome].

### `testConversationPrompt(String prompt, String conversationId)`

### `getConversationSuggestedApps(String conversationId)`

The templates the server suggests for this conversation; null when the request failed (an
empty list is a real "no suggestions").

### `seedOnboardingConversation()`

Creates the "Get Started with Omi" conversation that opens the `pocket` onboarding's Home.
Idempotent on the server; false on any failure (Home then simply starts empty).
