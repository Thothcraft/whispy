# `watch_recording_receipt.dart`

<small>`services/capture/watch_recording_receipt.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/capture/watch_recording_receipt.dart)</small>

## Functions

### `watchRecordingOwner(Directory directory, String fileName)`

Only committed native receipts make Watch recovery copies discoverable.
This prevents account adoption and a scan between .bin publication and the
durable receipt from processing/deleting audio before custody is recorded.
