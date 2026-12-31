# `start_trimmed_text.dart`

<small>`pages/episodes/start_trimmed_text.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/episodes/start_trimmed_text.dart)</small>

## class `StartTrimmedText extends StatelessWidget`

Running text that keeps its newest words visible: when the runs do not fit
in [maxLines], the oldest words are dropped and a leading "…" stands in for
them, so a live line reads "…the words just said" instead of ending mid-sentence.
Cuts prefer word boundaries, falling back to graphemes for unspaced text.

### `build(BuildContext context)`

### `fits(int from)`

### `firstFit(List<int> cuts)`

### `_span(int from, bool trimmed, TextStyle style)`
