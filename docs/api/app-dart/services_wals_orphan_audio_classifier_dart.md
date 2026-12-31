# `orphan_audio_classifier.dart`

<small>`services/wals/orphan_audio_classifier.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/wals/orphan_audio_classifier.dart)</small>

## class `OrphanAudioFrameCache`

Derived framing results only; never ownership, references or deletion proof.
Process-local and replaced with the current corpus after each census.

## class `_CachedAudioFrames`

## class `RecordingOrphanCensus`

Device-local data only. Export [summary], never this object or its candidates.

### `acknowledgeReclaimUnlink()`

Only call immediately after this queue turn unlinked a Documents orphan,
with no await since sourcesUnchanged(). Source-file stamps stay immutable.

### `sourcesUnchanged()`

Small metadata-only commit fence. No directory walk on the capture queue.
A new/removed receipt or index changes its parent directory stamp.

## class `OrphanAudioFile`

### `reclaimSkipReason(DateTime now)`

Independent of the adoption owner class: multiple accounts may reclaim.

### `unchanged()`

## Functions

### `_strictFrameCount(String path, int expectedBytes)`

Streaming strict framing, off the UI isolate. Unlike native crash recovery,
a valid prefix does not make a malformed/truncated tail adoptable.

### `orphanClassificationSummary(List<OrphanAudioFile> files, int phoneSeconds)`
