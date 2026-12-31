# `stt_result.dart`

<small>`models/stt_result.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/models/stt_result.dart)</small>

## class `SttSegment`

A single segment of transcribed text with timing - matches backend TranscriptSegment

### `toTranscriptSegmentJson()`

## class `SttTranscriptionResult`

## Functions

### `_extractSpeakerId(dynamic value)`

Helper to extract numeric speaker ID from various formats

### `_extractSpeakerLabel(dynamic value, int speakerId)`

### `_extractBool(dynamic value)`

### `_extractNullableString(dynamic value)`

### `_extractTranslations(dynamic value)`

### `_schemaValue(dynamic json, String? configuredPath, String fallbackPath)`

### `mergeTranscriptSegmentsBySpeaker(Iterable<SttSegment> sourceSegments)`
