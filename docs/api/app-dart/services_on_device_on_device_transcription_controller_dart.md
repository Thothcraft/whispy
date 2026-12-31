# `on_device_transcription_controller.dart`

<small>`services/on_device/on_device_transcription_controller.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/on_device/on_device_transcription_controller.dart)</small>

## class `OnDeviceTranscriptionController extends ChangeNotifier`

State every on-device transcription surface reads: whether the feature is on for this reader,
their settings, the speech model, the latest scheduling decision and per-conversation
provenance.

[isActive] is false until [ensureLoaded] reads [OnDeviceOverflowGate]; while it is false every
surface renders nothing, so with the flag off nothing changes for anyone.

The WAL runner owns processing; this controller shares scheduling and persisted provenance.

### `markRunFailure(bool failed)`

### `setPendingSeconds(int seconds)`

### `setProgress(double value)`

### `_syncNativeCustody()`

### `_load()`

### `updateSettings(OnDeviceSettings settings)`

### `provenanceFor(String conversationId)`

Provenance for a conversation transcribed on this phone, or null.

### `recordProvenance(String conversationId, OnDeviceProvenance provenance)`

Called by the on-device pipeline when it finishes a conversation.

### `dispose()`
