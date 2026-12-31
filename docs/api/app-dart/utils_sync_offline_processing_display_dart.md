# `offline_processing_display.dart`

<small>`utils/sync/offline_processing_display.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/sync/offline_processing_display.dart)</small>

## class `OfflineProcessingDisplay`

User-facing math for offline sync / upload progress.

Progress must read as **completed** (0% → 100%), never remaining.
Counters must read as **processed/total** (e.g. 25/100), never negative
or a single-file denominator when many recordings are queued.
