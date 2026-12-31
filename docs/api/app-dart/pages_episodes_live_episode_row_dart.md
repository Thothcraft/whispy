# `live_episode_row.dart`

<small>`pages/episodes/live_episode_row.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/episodes/live_episode_row.dart)</small>

## class `LiveEpisodeRow extends StatefulWidget`

Home's live episode: the first row of Today. An outlined card, quieter than the filled rows
around it: a tile with the running length ("24m"), the episode's title,
and on line two the newest preview words (trimmed at the start) or "2 people · topic".
It scrolls with the list; there is no overlay and nothing sticks to the header. Opens the live
episode.

## class `_LiveEpisodeRowState extends State<LiveEpisodeRow>`

### `_previewCoverage(CaptureProvider capture)`

### `_peopleCount(CaptureProvider capture)`

How many people the transcript names: the owner plus speakers resolved to the user's people,
as the live page's header names them. Raw diarization ids are not people (a long session
hands out hundreds), so unresolved voices never count. Recounted only when the transcript or
the people list changes; the row itself rebuilds every second for its clock.

### `initState()`

### `dispose()`

### `build(BuildContext context)`

### `previewText()`

### `open()`

### `reconnect()`

### `_textTail(Iterable<String> lines)`

The newest preview words, a few lines' worth: enough to fill one trimmed line.

### `_tileLength(Duration running, AppLocalizations l10n)`

The tile's coarse length: seconds for the first minute, then whole minutes, then hours.

## class `_DurationTile extends StatelessWidget`

The live row's outlined tile: the running length alone, in ink, no colour (David, 10-27: no dot).
Before a length exists it holds the breathing dot.

### `build(BuildContext context)`
