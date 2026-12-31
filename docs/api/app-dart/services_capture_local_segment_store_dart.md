# `local_segment_store.dart`

<small>`services/capture/local_segment_store.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/capture/local_segment_store.dart)</small>

## class `LocalSegmentStore`

Durable live-caption segments for S21 / S22.

File-backed JSON under application-support `local_segments/`, not
sqflite/Drift — `app/` has no SQLite plugin today and this shard must
not add a native dependency. The bytes on disk are the v5 hash payload
(speaker, speaker_id, is_user, person_id, text) plus timings/ids S22
will need. [release] deletes a session after the projection is accepted.

### `resolveDirectory()`

### `_fileFor(Directory dir, String sessionId)`

### `replaceSession(String sessionId, List<TranscriptSegment> segments)`

### `loadSession(String sessionId)`

### `loadDigest(String sessionId)`

### `release(String sessionId)`

### `_segmentToJson(TranscriptSegment segment)`

### `_segmentFromJson(Map<String, dynamic> json)`
