# `conversation_activity_strip.dart`

<small>`pages/conversation_detail/widgets/conversation_activity_strip.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversation_detail/widgets/conversation_activity_strip.dart)</small>

## class `ConversationActivityStrip extends StatefulWidget`

A server-side processing pass on the open conversation, under the tab row: a hairline progress
bar and one line saying so.

While the reader's own reprocess runs, the Summary tab's "Summarizing with …" state is the one
progress surface, so this draws only when another tab is on screen — a request started from the
Transcript tab (the ⋯ menu, the speaker refresh) still shows progress.

While the server reports the conversation as processing, the strip re-reads it every
[pollInterval] (at most [maxPolls] times) so the result replaces the strip without the reader
leaving and coming back. When the reads run out it says it is still working, with Try Again, and
reads again when the app comes back to the front (X12). On v3 it names the step, "Transcribing…"
then "Writing summary…"; the page's LiveConversationRefresher and the LiveSummarySection own
those reads, so the strip does not poll for them.

## class `_ConversationActivityStripState extends State<ConversationActivityStrip> with WidgetsBindingObserver`

### `initState()`

### `dispose()`

### `didChangeAppLifecycleState(AppLifecycleState state)`

### `_resume()`

Try Again, or back in the front: read now and poll again with a fresh budget.

### `_syncPolling(ConversationDetailProvider provider, ServerConversation? conversation)`

### `_start(ConversationDetailProvider provider, String processingId)`

### `build(BuildContext context)`
