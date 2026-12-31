# `live_summary_section.dart`

<small>`pages/conversation_detail/widgets/live_summary_section.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversation_detail/widgets/live_summary_section.dart)</small>

## class `LiveSummarySection extends StatefulWidget`

The summary of a v3 conversation that is still going or still being written.

The first deliberate, hydrated opening of Summary can request one live recap.
A stored recap is shown without starting a stream. The detail page refreshes live speech and pending transcription; once
the transcript is ready, keep the normal final-summary streaming handoff.

### `speechEligible(ServerConversation conversation)`

### `wants(ServerConversation? conversation)`

A v3 conversation in progress, ended with its transcript still arriving, or one whose summary is
being written.

## enum `_Phase`

## class `_LiveSummarySectionState extends State<LiveSummarySection> with WidgetsBindingObserver`

### `initState()`

### `didUpdateWidget(covariant LiveSummarySection oldWidget)`

### `_observeSummaryOpen()`

### `_landed(ServerConversation c)`

The stored summary moved on since the page opened, or the conversation is done.

### `_begin()`

### `_catchUp(LiveRecapTrigger trigger)`

### `setState(()`

### `keep()`

### `unawaited(widget.refresh().then((ok)`

### `_startPolling()`

### `next()`

### `_keep(String overview)`

### `_written()`

### `_fail()`

No summary could be written now. With an older summary stored the page shows it; with none,
this section offers to try again rather than leaving the page's generic Generate button on a
conversation that is still going.

### `_retry()`

### `_finish()`

### `_active(bool active)`

### `_stop()`

### `_stopRequest()`

### `didChangeAppLifecycleState(AppLifecycleState state)`

### `dispose()`

### `build(BuildContext context)`

### `_markdown(Structured structured)`

### `_coveredSpeechUnchanged(ServerConversation current)`

### `_buildLive(BuildContext context)`

## class `_SummarySkeleton extends StatefulWidget`

Three soft lines where the summary will be.

## class `_SummarySkeletonState extends State<_SummarySkeleton> with SingleTickerProviderStateMixin`

### `dispose()`

### `build(BuildContext context)`
