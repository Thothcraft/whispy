# `live_preview_coverage.dart`

<small>`services/live_preview/live_preview_coverage.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/live_preview/live_preview_coverage.dart)</small>

## class `LivePreviewCoverage`

Final offsets are relative to the server conversation, never the Home
capture timer. Union coverage preserves holes when batches land out of order.

### `_mergedFinalSpans(List<TranscriptSegment> finals, DateTime origin)`

### `excludeCovered(List<LivePreviewLine> lines)`

### `settledByEnd(DateTime? endAt)`

### `untimedExpired(LivePreviewLine line)`

### `_isSortedByStart(Iterable<_TimeSpan> spans)`

### `_areCandidatesSortedByStart(List<_PreviewCandidate> candidates)`

## class `_PreviewCandidate`
