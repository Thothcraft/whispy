# `summary_tab.dart`

<small>`pages/conversation_detail/widgets/summary_tab.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversation_detail/widgets/summary_tab.dart)</small>

## class `SummaryTab extends StatefulWidget`

## class `_SummaryTabState extends State<SummaryTab> with AutomaticKeepAliveClientMixin`

### `_openConversation(BuildContext context, String id)`

A moment recorded in another conversation of the same episode opens that conversation.

### `build(BuildContext context)`

## class `SummaryFeedbackPrompt extends StatefulWidget`

A sparse, object-level usefulness prompt for generated summaries. The
attempt starts when the prompt is actually eligible/visible and only
completes successfully after the server accepts the rating.

## class `RecordingQualityFeedbackPrompt extends StatefulWidget`

A separate recording-quality prompt keeps audio/transcription problems
distinct from usefulness of the generated summary. The recording target is
the conversation's server-owned recording-session key.

## class `_RecordingQualityFeedbackPromptState extends State<RecordingQualityFeedbackPrompt>`

### `initState()`

### `_loadEligibility()`

### `_claimIfVisible()`

### `_performClaim(String id, int identityEpoch)`

### `_ensureExposed()`

### `setState(()`

### `_dismiss()`

### `_openFeedbackSheet()`

Opens the quick feedback sheet. Picking an option there submits through
[_submit]; closing the sheet without a choice leaves the prompt as-is.

### `dispose()`

### `build(BuildContext context)`

## class `_SummaryFeedbackPromptState extends State<SummaryFeedbackPrompt>`

### `initState()`

### `didUpdateWidget(covariant SummaryFeedbackPrompt oldWidget)`

### `_loadEligibility()`

### `_claimIfVisible()`

### `_performClaim(String id, int identityEpoch)`

### `_ensureExposed()`

### `setState(()`

### `_dismiss()`

### `_openFeedbackSheet()`

Opens the quick feedback sheet. Picking an option there submits through
[_submit]; closing the sheet without a choice leaves the prompt as-is.

### `dispose()`

### `build(BuildContext context)`

### `_buildPrompt(BuildContext context)`
