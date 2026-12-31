# `transcript_hash.dart`

<small>`utils/transcript_hash.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/transcript_hash.dart)</small>

## class `CanonicalTranscriptSegment`

## Functions

### `_stripOrDefault(String? raw, [String defaultValue = ''])`

### `derivedSpeakerId(String canonicalSpeaker)`

### `canonicalizeTranscriptSegment(TranscriptSegment segment)`

### `_frame(String value)`

### `canonicalTranscriptBytes(Iterable<CanonicalTranscriptSegment> parts)`

### `transcriptSha256FromCanonical(Iterable<CanonicalTranscriptSegment> parts)`

### `transcriptSha256(Iterable<TranscriptSegment> segments)`

### `transcriptSha256FromMaps(Iterable<Map<String, Object?>> segments)`
