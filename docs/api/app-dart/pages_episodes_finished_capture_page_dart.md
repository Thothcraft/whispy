# `finished_capture_page.dart`

<small>`pages/episodes/finished_capture_page.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/episodes/finished_capture_page.dart)</small>

## class `FinishedCapturePage extends StatefulWidget`

What Finish opens when the capture's conversation is not made yet: with conversations v3 the
server makes it from the recording once that is transcribed (1 to 10 minutes for batch audio).
The page says it is processing and turns into that conversation's page as soon as it is listed.

### `match(Iterable<ServerConversation> rows, String recordingId)`

The conversation made from [recordingId]: the newest one holding a piece of it, which is the
one on top of Home. A recording document itself, or a row with no piece of it (an unrelated
sync copy), never matches.

### `discarded(Iterable<ServerConversation> rows, String recordingId)`

True when the server discarded what was made from [recordingId] (too short or no speech) and
kept nothing: a discarded conversation holding a piece of it, or the recording itself marked
discarded, with no kept conversation. The page then ends at once instead of waiting (C6).

## class `_FinishedCapturePageState extends State<FinishedCapturePage> with WidgetsBindingObserver`

### `initState()`

### `didChangeAppLifecycleState(AppLifecycleState state)`

### `dispose()`

### `_check()`

### `_defaultFetch()`

A failed list read throws, so it counts as a failed read rather than "not there yet".

### `_retryReads()`

Try Again after failed reads: read now, and keep polling until the wait runs out.

### `setState(()`

### `_expire()`

After [FinishedCapturePage.maxWait] it stops polling and says so; Home shows the conversation
whenever it lands, and a resume still reads once.

### `_open(ServerConversation found)`

### `_backToHome()`

### `build(BuildContext context)`
