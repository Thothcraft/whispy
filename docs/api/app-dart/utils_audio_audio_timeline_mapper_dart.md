# `audio_timeline_mapper.dart`

<small>`utils/audio/audio_timeline_mapper.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/audio/audio_timeline_mapper.dart)</small>

## class `ConversationAudioSpan`

Maps between the conversation's wall-clock timeline and the dense playback
artifact (one MP3 per conversation, inter-part gaps collapsed).

Spans come from the backend's `conversation_audio` stamp; `wallOffset` is
seconds relative to conversation.startedAt — the same basis as
TranscriptSegment.start — and `artifactOffset` is seconds into the MP3.

## class `AudioTimelineMapper`

### `wallToArtifact(double wallSeconds)`

Wall-clock seconds -> MP3 seconds. A position inside a collapsed gap
snaps forward to the next span's start; before/after the timeline clamps.

Use this for scrubber interaction. Segment taps must use
[wallToArtifactStrict] so a tap in a collapsed gap does not jump into a
later span (#4471).

### `wallToArtifactStrict(double wallSeconds)`

Wall-clock seconds -> MP3 seconds only when [wallSeconds] falls inside a
span. Returns null in collapsed gaps / outside the timeline (macOS
CapturePlayback contract). Half-open: [wallOffset, wallEnd).

### `wallToArtifactStrictInclusive(double wallSeconds)`

Like [wallToArtifactStrict] but inclusive of each span's [ConversationAudioSpan.wallEnd]
so a segment's stop time on a span boundary still maps.

### `artifactToWall(double artifactSeconds)`

MP3 seconds -> wall-clock seconds.
