# `live_capture_card.dart`

<small>`pages/conversations/widgets/live_capture_card.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversations/widgets/live_capture_card.dart)</small>

## class `LiveCaptureCard extends StatelessWidget`

The one capture status and control surface on Home: what is recording now.

The listening pill ([compact]) is one line: a small source glyph, a live dot, the short
[status], and the latest words. It does not show how long the pendant has been connected —
that clock is not the conversation. A problem ([explanation] set) turns the dot and the status
amber and replaces the preview with [detail]; tapping that text opens a sheet that explains it.
Trailing: Pause while live, Resume only when [paused]. A [note] sits under the line only when set.

Calls and Transcribe Later keep the stacked card: a source circle, the status, and the elapsed
time of *that* recording (the call, or audio saved so far), because those clocks are the thing
on screen.

### `formatElapsed(Duration d)`

### `build(BuildContext context)`

### `_buildPill(BuildContext context)`

One line: glyph, live dot, status, the latest words, Pause. A problem replaces the words
with [detail] and turns the dot and the status amber.

### `LayoutBuilder(builder: (context, constraints)`

### `_pillPreview(BuildContext context, String preview, bool problem)`

### `_buildStacked(BuildContext context)`
