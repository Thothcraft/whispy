# `live_preview_transcript.dart`

<small>`pages/episodes/live_preview_transcript.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/episodes/live_preview_transcript.dart)</small>

## class `LivePreviewTranscript extends StatelessWidget`

The live transcript surface for a local-preview session: final transcript
segments first (when any arrived), then the "Live on this phone" divider,
then the preview lines it does not already cover — provisional, on-device
text that the batch transcript replaces. Words the recognizer may still
revise are drawn in secondary text; settled words in primary text. No
speaker labels: preview text has no speaker attribution.

With no on-device engine it is a calm line of text, not an error and not a
setup prompt, with a settings link only where the platform can deep-link to
its speech settings.

### `build(BuildContext context)`

## class `_Lines extends StatefulWidget`

## class `_LinesState extends State<_Lines>`

Reads top-down and follows the newest words while the reader is at the
bottom; scrolling up to reread stops the follow until they return.

### `initState()`

### `didUpdateWidget(covariant _Lines oldWidget)`

### `dispose()`

### `build(BuildContext context)`

## class `_Waiting extends StatelessWidget`

### `build(BuildContext context)`

## class `_NoEngine extends StatelessWidget`

Admitted, but this phone has no on-device engine: a quiet line that says when
words arrive and — only where the platform can deep-link to its speech
settings (a denied speech permission is the one case both platforms
can open) — the link that turns live text on.

### `build(BuildContext context)`
