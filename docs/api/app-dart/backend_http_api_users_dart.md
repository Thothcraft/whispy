# `users.dart`

<small>`backend/http/api/users.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/backend/http/api/users.dart)</small>

## enum `MobileFeedbackKind`

## enum `MobileFeedbackTargetKind`

The server-owned object used to verify the feedback target. Recording
quality can be attached to a conversation when the client only has the
conversation projection; the server must then verify that conversation
directly rather than guessing a recording-session identity.

## enum `MobileFeedbackReason`

## class `MobileFeedbackReceipt`

Persist explicit, content-free mobile feedback through the idempotent
feedback ledger. The caller can reuse [feedbackId] when retrying a 503.

## class `PeopleListResponse`

### `fromResponse(http.Response response)`

## class `DailySummarySettings`

## class `RegenerateDailySummaryResult`

Regenerate a daily summary in place. Backend re-runs generation for the
summary's date and overwrites the same doc. Returns the refreshed
summary on success, null on failure.
Backend route: POST /v1/users/daily-summaries/{summary_id}/regenerate.
Returns a `RegenerateResult` carrying the new summary or a structured
error so the UI can distinguish "no conversations" / cooldown / other.

## class `MentorNotificationSettings`

## Functions

### `_mobileFeedbackKindValue(MobileFeedbackKind kind) => switch (kind)`

### `_mobileFeedbackTargetKindValue(MobileFeedbackTargetKind kind) => switch (kind)`

### `_mobileFeedbackReasonValue(MobileFeedbackReason reason) => switch (reason)`

### `webhooksStatus()`

### `setRecordingPermission(bool value)`

### `getStoreRecordingPermission()`

### `deletePermissionAndRecordings()`

### `setPrivateCloudSyncEnabled(bool value)`

### `getPrivateCloudSyncEnabled()`

Returns the server's private-cloud-sync flag, or `null` when the value
could not be fetched (no response / non-200). Never coerce a fetch failure
into `false` — callers must preserve the last known state instead of
silently flipping the toggle off on a transient network error.

### `createPerson(String name)`

### `updatePersonName(String personId, String newName)`

### `setPersonPinned(String personId, bool pinned)`

Pins or unpins a person. True when the server stored it.

### `deletePerson(String personId)`

### `deletePersonSpeechSample(String personId, int sampleIndex)`

### `getHasConversationSummaryRating(String conversationId)`

### `getAvailableLanguages()`

Picker options as name -> code, in server order. Null on any failure.

### `getUserPrimaryLanguage()`

### `setUserPrimaryLanguage(String languageCode)`

Returns the server-decided `single_language_mode` on success, null on
failure. The server derives eligibility from the live STT capability
policy (#10022) — clients must not re-decide it locally.

### `setPreferredSummarizationAppServer(String appId)`

### `clearPreferredSummarizationAppServer()`

Clears the server preferred summary template, so automatic processing uses Omi's own summary.

### `getUsageDeviceTimeZone()`

### `getTrainingDataOptIn()`

Returns `null` on a failed fetch, so a transient error is not read as a user
who never opted in.

### `setTrainingDataOptIn()`

### `getTranscriptionPreferences()`

### `getUserSubscription()`

### `getDailySummarySettings()`

### `getDailySummary(String summaryId)`

### `regenerateDailySummary(String summaryId)`

### `deleteDailySummary(String summaryId)`

Delete a daily summary by id. Returns true on success.
Backend route: DELETE /v1/users/daily-summaries/{summary_id}.

### `getUserOnboardingState()`

### `getMentorNotificationSettings()`

### `setMentorNotificationSettings(int frequency)`

### `getFairUseStatus()`
