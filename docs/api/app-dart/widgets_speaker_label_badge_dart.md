# `speaker_label_badge.dart`

<small>`widgets/speaker_label_badge.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/widgets/speaker_label_badge.dart)</small>

## class `SpeakerLabelBadge extends StatelessWidget`

Beside a speaker's name: a check when the user decided the label, "Likely" when Omi guessed it,
nothing for an unnamed speaker.

### `build(BuildContext context)`

## class `SpeakerLikelyConfirm extends StatelessWidget`

Under the first line Omi named by voice: two light chips, Yes and "Not Maya", that answer
"Sounds like Maya" (the "Likely" badge beside the name asks it; screen readers hear it). Either
answer applies to every line from that voice.

### `build(BuildContext context)`

## Functions

### `firstAutoLabelSegmentIds(List<TranscriptSegment> segments)`

The first line of each automatically named person (not the owner) in [segments]: where the
transcript asks "Sounds like Maya" once, instead of on every line that voice speaks.
