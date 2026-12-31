# `transcript_segment.dart`

<small>`backend/schema/transcript_segment.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/backend/schema/transcript_segment.dart)</small>

## class `TranscriptSegment`

### `toString()`

### `getTimestampString()`

### `toJson()`

### `canDisplaySeconds(List<TranscriptSegment> segments)`

Whether no segment starts or ends after a later one: the pairwise check
`a.start > b.end || a.end > b.start` for every earlier `a`, in one pass
against the largest earlier start and end (opening a 1,200-line
conversation used to cost 720k pair comparisons on the UI isolate).

### `getDisplaySpeakerId(int speakerId, List<TranscriptSegment> segments)`

The "Speaker N" number shown for [speakerId] in the conversation made of [segments].

Dense and 1-based in order of first appearance, skipping the owner and Omi (see
[SpeakerNames]): canonical ids keep their gaps (provider restarts allocate new identities),
the display does not. Assigning a person keeps everyone's number; tagging a speaker as the
owner removes them from the count.
